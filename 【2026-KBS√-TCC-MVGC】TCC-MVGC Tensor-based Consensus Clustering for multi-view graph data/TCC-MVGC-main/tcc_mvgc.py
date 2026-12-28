import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np
from typing import List, Tuple, Dict, Optional
import math

from .tensor_module import TensorRepresentationModule
from .fusion_module import CollaborativeFusionModule
from .clustering_module import EfficientConsensusClusteringModule
from .theoretical_guarantees import TheoreticalGuarantees

class TCCMVGC(nn.Module):

    def __init__(self, 
                 n_views: int,
                 input_dims: List[int],
                 n_clusters: int,
                 hidden_dim: int = 256,
                 tucker_ranks: List[int] = [64, 32, 8],
                 n_roles: int = 3,
                 K_hop: int = 3,
                 temperature: float = 0.1,
                 alpha: float = 0.4,
                 beta: float = 0.3,
                 gamma: float = 0.3,
                 n_landmarks: int = 512,
                 n_hashes: int = 32,
                 top_k: int = 50):

        super().__init__()
        

        self.n_views = n_views
        self.n_clusters = n_clusters
        self.hidden_dim = hidden_dim
        self.tucker_ranks = tucker_ranks
        self.n_roles = n_roles
        self.K_hop = K_hop
        self.temperature = temperature
        self.alpha = alpha
        self.beta = beta
        self.gamma = gamma
        self.n_landmarks = n_landmarks
        self.n_hashes = n_hashes
        self.top_k = top_k
        

        self.tensor_module = TensorRepresentationModule(
            input_dims=input_dims,
            hidden_dim=hidden_dim,
            tucker_ranks=tucker_ranks,
            K_hop=K_hop,
            temperature=temperature
        )
        

        self.fusion_module = CollaborativeFusionModule(
            n_views=n_views,
            hidden_dim=hidden_dim,
            n_roles=n_roles
        )
        
        self.clustering_module = EfficientConsensusClusteringModule(
            n_clusters=n_clusters,
            n_landmarks=n_landmarks,
            n_hashes=n_hashes,
            top_k=top_k,
            alpha=alpha,
            beta=beta,
            gamma=gamma
        )
        
        self.lambda_tensor = nn.Parameter(torch.tensor(1.0))
        self.lambda_collab = nn.Parameter(torch.tensor(1.0))
        self.lambda_cluster = nn.Parameter(torch.tensor(1.0))
        

        self.theoretical = TheoreticalGuarantees(
            n_views=n_views,
            n_nodes=None,
            hidden_dim=hidden_dim,
            tucker_ranks=tucker_ranks
        )
        

        self._initialize_parameters()
    
    def _initialize_parameters(self):

        for name, param in self.named_parameters():
            if 'weight' in name and param.dim() > 1:
                nn.init.xavier_uniform_(param)
            elif 'bias' in name:
                nn.init.zeros_(param)
    
    def forward(self, 
                adj_list: List[torch.Tensor],
                feature_list: List[torch.Tensor],
                true_labels: Optional[torch.Tensor] = None) -> Dict:

        n_nodes = adj_list[0].shape[0]
        device = adj_list[0].device
        

        self.theoretical.n_nodes = n_nodes
        
        outputs = {
            'n_nodes': n_nodes,
            'device': device
        }
        

        tensor_outputs = self.tensor_module(adj_list, feature_list)
        outputs.update({
            'tensor_recon': tensor_outputs['tensor_recon'],      # 重建张量
            'view_reps': tensor_outputs['view_reps'],           # 各视图表示Z^v
            'loss_tensor': tensor_outputs['loss_tensor'],       # L_tensor
            'prototypes': tensor_outputs['prototypes']          # 原型p^v
        })
        

        fusion_outputs = self.fusion_module(tensor_outputs['view_reps'])
        outputs.update({
            'fused_rep': fusion_outputs['fused_rep'],           # 融合表示Z_fused
            'role_assignments': fusion_outputs['role_assignments'], # R^v
            'fusion_weights': fusion_outputs['fusion_weights'], # w_i^v
            'enhanced_reps': fusion_outputs['enhanced_reps'],   # Z_enhanced^v
            'loss_collab': fusion_outputs['loss_collab']        # L_collab
        })
        

        clustering_outputs = self.clustering_module(
            fused_rep=fusion_outputs['fused_rep'],
            adj_list=adj_list,
            view_reps=tensor_outputs['view_reps'],
            enhanced_reps=fusion_outputs['enhanced_reps']
        )
        outputs.update({
            'cluster_labels': clustering_outputs['cluster_labels'],   # 聚类标签
            'consensus_graph': clustering_outputs['consensus_graph'], # S_consensus
            'feature_sim': clustering_outputs['feature_sim'],         # S_feature
            'topology_sim': clustering_outputs['topology_sim'],       # S_topology
            'cross_view_sim': clustering_outputs['cross_view_sim'],   # S_cross-view
            'spectral_embeddings': clustering_outputs['spectral_embeddings'], # 谱嵌入
            'loss_cluster': clustering_outputs['loss_cluster']        # L_cluster
        })
        

        total_loss = (
            outputs['loss_tensor'] * F.softmax(self.lambda_tensor, dim=0) +
            outputs['loss_collab'] * F.softmax(self.lambda_collab, dim=0) +
            outputs['loss_cluster'] * F.softmax(self.lambda_cluster, dim=0)
        )
        outputs['total_loss'] = total_loss
        

        theoretical_outputs = self.theoretical.compute_all_guarantees(
            tensor_outputs['tensor_recon'],
            fusion_outputs['fused_rep'],
            clustering_outputs['consensus_graph'],
            outputs['loss_tensor'],
            outputs['loss_collab'],
            outputs['loss_cluster']
        )
        outputs.update(theoretical_outputs)
        

        if true_labels is not None:
            from src.utils.metrics import compute_all_metrics
            metrics = compute_all_metrics(
                outputs['cluster_labels'].cpu().numpy(),
                true_labels.cpu().numpy()
            )
            outputs.update(metrics)
            
            # 计算论文中报告的4个主要指标
            outputs['ACC'] = metrics['accuracy']
            outputs['NMI'] = metrics['nmi']
            outputs['ARI'] = metrics['ari']
            outputs['F1'] = metrics['f1_macro']
        
        return outputs
    
    def compute_losses(self, outputs: Dict) -> Dict:

        return {
            'total': outputs['total_loss'],
            'tensor': outputs['loss_tensor'],
            'collab': outputs['loss_collab'],
            'cluster': outputs['loss_cluster']
        }

class TCCMVGCLight(nn.Module):

    def __init__(self, n_views, input_dims, n_clusters, hidden_dim=128):
        super().__init__()
        self.full_model = TCCMVGC(
            n_views=n_views,
            input_dims=input_dims,
            n_clusters=n_clusters,
            hidden_dim=hidden_dim,
            tucker_ranks=[32, 16, 4],
            n_roles=2,
            K_hop=2,
            n_landmarks=256,
            n_hashes=16
        )
    
    def forward(self, adj_list, feature_list, true_labels=None):
        return self.full_model(adj_list, feature_list, true_labels)