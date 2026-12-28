

import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np
from typing import List, Tuple, Dict, Optional
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

class EfficientConsensusClusteringModule(nn.Module):

    
    def __init__(self, 
                 n_clusters: int,
                 n_landmarks: int = 512,
                 n_hashes: int = 32,
                 top_k: int = 50,
                 alpha: float = 0.4,
                 beta: float = 0.3,
                 gamma: float = 0.3):
        super().__init__()
        
        self.n_clusters = n_clusters
        self.n_landmarks = n_landmarks
        self.n_hashes = n_hashes
        self.top_k = top_k
        

        self.alpha = nn.Parameter(torch.tensor(alpha))
        self.beta = nn.Parameter(torch.tensor(beta))
        self.gamma = nn.Parameter(torch.tensor(gamma))
        

        self.cluster_weight = nn.Parameter(torch.tensor(1.0))
        
    def forward(self, 
                fused_rep: torch.Tensor,
                adj_list: List[torch.Tensor],
                view_reps: List[torch.Tensor],
                enhanced_reps: List[torch.Tensor]) -> Dict:

        n_nodes = fused_rep.shape[0]
        device = fused_rep.device
        

        feature_sim = self._compute_feature_similarity(fused_rep)
        

        topology_sim = self._compute_topology_similarity(adj_list)
        

        cross_view_sim = self._compute_cross_view_similarity(
            enhanced_reps, adj_list
        )
        

        consensus_graph = self._build_consensus_graph(
            feature_sim, topology_sim, cross_view_sim
        )
        

        cluster_labels, spectral_embeddings = self._nystrom_spectral_clustering(
            consensus_graph
        )
        

        loss_cluster = self._compute_clustering_loss(
            spectral_embeddings, cluster_labels
        )
        
        return {
            'cluster_labels': cluster_labels,
            'consensus_graph': consensus_graph,
            'feature_sim': feature_sim,
            'topology_sim': topology_sim,
            'cross_view_sim': cross_view_sim,
            'spectral_embeddings': spectral_embeddings,
            'loss_cluster': loss_cluster
        }
    
    def _compute_feature_similarity(self, fused_rep):

        n_nodes = fused_rep.shape[0]
        device = fused_rep.device
        

        if not hasattr(self, '_lsh_initialized') or not self._lsh_initialized:
            self._init_lsh(fused_rep)
            self._lsh_initialized = True
        

        feature_sim = torch.zeros((n_nodes, n_nodes), device=device)
        

        for i in range(n_nodes):

            similar_indices = self._lsh_query(fused_rep[i], k=self.top_k)
            

            for j in similar_indices:
                if i != j:
                    sim = F.cosine_similarity(
                        fused_rep[i].unsqueeze(0),
                        fused_rep[j].unsqueeze(0)
                    )
                    feature_sim[i, j] = sim
                    feature_sim[j, i] = sim
        

        feature_sim = self._sparsify_matrix(feature_sim, self.top_k)
        
        return feature_sim
    
    def _init_lsh(self, features):

        n_nodes, d = features.shape
        self._lsh_tables = []
        

        torch.manual_seed(42)
        for _ in range(self.n_hashes):

            proj_vec = torch.randn(d, device=features.device)
            proj_vec = proj_vec / torch.norm(proj_vec)
            self._lsh_tables.append(proj_vec)
        

        self._lsh_hashes = []
        for proj_vec in self._lsh_tables:

            projections = torch.matmul(features, proj_vec)

            hashes = (projections > 0).long()
            self._lsh_hashes.append(hashes)
        

        self._lsh_hashes = torch.stack(self._lsh_hashes, dim=1)  # (n, L)
    
    def _lsh_query(self, query_vector, k=50):

        if not hasattr(self, '_lsh_hashes'):
            return list(range(min(k, self._lsh_hashes.shape[0])))
        

        query_hashes = []
        for proj_vec in self._lsh_tables:
            projection = torch.dot(query_vector, proj_vec)
            hash_val = 1 if projection > 0 else 0
            query_hashes.append(hash_val)
        
        query_hashes = torch.tensor(query_hashes, device=query_vector.device)
        

        distances = torch.sum(self._lsh_hashes != query_hashes.unsqueeze(0), dim=1)
        

        _, indices = torch.topk(-distances, k=min(k, distances.shape[0]))
        
        return indices.cpu().numpy()
    
    def _compute_topology_similarity(self, adj_list):

        n_nodes = adj_list[0].shape[0]
        n_views = len(adj_list)
        device = adj_list[0].device
        
        topology_sim = torch.zeros((n_nodes, n_nodes), device=device)
        
        for v in range(n_views):
            adj = adj_list[v]
            

            sparse_adj = self._sparsify_matrix(adj, self.top_k)
            

            topology_sim += sparse_adj
        

        topology_sim = topology_sim / n_views
        
        return topology_sim
    
    def _compute_cross_view_similarity(self, enhanced_reps, adj_list):

        n_nodes = enhanced_reps[0].shape[0]
        n_views = len(enhanced_reps)
        device = enhanced_reps[0].device
        
        cross_view_sim = torch.zeros((n_nodes, n_nodes), device=device)
        

        for v in range(n_views):

            adj_v = adj_list[v]
            

            rows, cols = torch.where(adj_v > 0)
            

            for i, j in zip(rows.cpu().numpy(), cols.cpu().numpy()):
                if i != j:
                    sim = F.cosine_similarity(
                        enhanced_reps[v][i].unsqueeze(0),
                        enhanced_reps[v][j].unsqueeze(0)
                    )
                    cross_view_sim[i, j] = cross_view_sim[i, j] + sim
        

        for i in range(n_nodes):
            for j in range(n_nodes):
                if i != j and cross_view_sim[i, j] > 0:

                    common_views = 0
                    for v in range(n_views):
                        if adj_list[v][i, j] > 0:
                            common_views += 1
                    
                    if common_views > 0:
                        cross_view_sim[i, j] = cross_view_sim[i, j] / common_views
        
        return cross_view_sim
    
    def _build_consensus_graph(self, feature_sim, topology_sim, cross_view_sim):

        weights = F.softmax(torch.stack([self.alpha, self.beta, self.gamma]), dim=0)
        alpha_norm, beta_norm, gamma_norm = weights[0], weights[1], weights[2]
        

        consensus_graph = (
            alpha_norm * feature_sim +
            beta_norm * topology_sim +
            gamma_norm * cross_view_sim
        )
        

        consensus_graph = (consensus_graph + consensus_graph.t()) / 2
        

        consensus_graph = torch.clamp(consensus_graph, min=0)
        
        return consensus_graph
    
    def _nystrom_spectral_clustering(self, consensus_graph):

        n_nodes = consensus_graph.shape[0]
        device = consensus_graph.device
        

        consensus_np = consensus_graph.cpu().numpy()
        

        nystrom_embeddings = self._nystrom_approximation(consensus_np)
        

        kmeans = KMeans(
            n_clusters=self.n_clusters,
            random_state=42,
            n_init=20,
            max_iter=300
        )
        
        cluster_labels = kmeans.fit_predict(nystrom_embeddings)
        

        cluster_labels = torch.from_numpy(cluster_labels).to(device)
        spectral_embeddings = torch.from_numpy(nystrom_embeddings).to(device)
        
        return cluster_labels, spectral_embeddings
    
    def _nystrom_approximation(self, similarity_matrix):

        n = similarity_matrix.shape[0]
        m = self.n_landmarks
        

        np.random.seed(42)
        landmark_indices = np.random.choice(n, size=min(m, n), replace=False)
        

        W = similarity_matrix[landmark_indices][:, landmark_indices]  # m×m
        C = similarity_matrix[:, landmark_indices]  # n×m
        

        try:

            W_reg = W + 1e-6 * np.eye(W.shape[0])
            W_inv = np.linalg.pinv(W_reg)
            

            U_w, Sigma_w, _ = np.linalg.svd(W)
            U_w = U_w[:, :self.n_clusters]
            Sigma_w = np.diag(np.sqrt(Sigma_w[:self.n_clusters]))
            

            B = C @ U_w @ np.linalg.pinv(Sigma_w)
            U_b, Sigma_b, _ = np.linalg.svd(B, full_matrices=False)
            

            approx_eigenvectors = U_b[:, :self.n_clusters]
            
        except np.linalg.LinAlgError:

            np.random.seed(42)
            approx_eigenvectors = np.random.randn(n, self.n_clusters)
        
        return approx_eigenvectors
    
    def _compute_clustering_loss(self, embeddings, labels):

        unique_labels = torch.unique(labels)
        if len(unique_labels) < 2:
            return torch.tensor(0.0, device=embeddings.device)
        
        try:

            embeddings_np = embeddings.cpu().numpy()
            labels_np = labels.cpu().numpy()
            
            silhouette = silhouette_score(embeddings_np, labels_np)
            

            loss = -silhouette
            
        except ValueError:
            loss = torch.tensor(0.0, device=embeddings.device)
        
        return self.cluster_weight * loss
    
    def _sparsify_matrix(self, matrix, k):

        n = matrix.shape[0]
        device = matrix.device
        

        values, indices = torch.topk(matrix, k=min(k, n), dim=1)
        

        sparse_matrix = torch.zeros_like(matrix)
        for i in range(n):
            sparse_matrix[i, indices[i]] = values[i]
        
        return sparse_matrix