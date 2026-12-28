
import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np
from typing import List, Tuple, Dict
import math

class TensorRepresentationModule(nn.Module):

    
    def __init__(self, 
                 input_dims: List[int],
                 hidden_dim: int = 256,
                 tucker_ranks: List[int] = [64, 32, 8],
                 K_hop: int = 3,
                 temperature: float = 0.1):
        super().__init__()
        
        self.hidden_dim = hidden_dim
        self.tucker_ranks = tucker_ranks
        self.K_hop = K_hop
        self.temperature = temperature
        self.n_views = len(input_dims)
        

        self.gcn_layers = nn.ModuleList([
            MultiScaleGCN(input_dim, hidden_dim, K_hop)
            for input_dim in input_dims
        ])
        

        self.core_tensor = nn.Parameter(
            torch.randn(*tucker_ranks) * 0.01
        )
        

        self.U_node = None
        self.U_feature = nn.Parameter(
            torch.randn(hidden_dim, tucker_ranks[1]) * 0.01
        )
        self.U_view = nn.Parameter(
            torch.randn(self.n_views, tucker_ranks[2]) * 0.01
        )
        

        self.theta = nn.Parameter(torch.ones(K_hop + 1) / (K_hop + 1))
        
        #
        self.prototypes = nn.Parameter(
            torch.randn(self.n_views, hidden_dim) * 0.01
        )
        

        self.rank_weights = nn.Parameter(torch.ones(3))
        
    def forward(self, adj_list, feature_list):
        n_nodes = adj_list[0].shape[0]
        device = adj_list[0].device
        

        view_reps = []
        normalized_adjs = []
        
        for v in range(self.n_views):

            adj = adj_list[v]
            normalized_adj = self._normalize_adj(adj)
            normalized_adjs.append(normalized_adj)
            

            features = feature_list[v]
            view_rep = self.gcn_layers[v](normalized_adj, features, self.theta)
            view_reps.append(view_rep)
        

        tensor = torch.stack(view_reps, dim=2)  # (n, d, V)
        

        if self.U_node is None or self.U_node.shape[0] != n_nodes:
            self.U_node = nn.Parameter(
                torch.randn(n_nodes, self.tucker_ranks[0], device=device) * 0.01
            )
        

        core_tensor, U1, U2, U3 = tucker_decomposition(
            tensor, 
            self.tucker_ranks,
            max_iter=50,
            tol=1e-6
        )
        

        self.U_node.data = U1
        self.U_feature.data = U2
        self.U_view.data = U3
        

        tensor_recon = tucker_reconstruct(core_tensor, [U1, U2, U3])
        

        loss_tensor = self._tensor_contrastive_loss(
            view_reps, tensor_recon, self.prototypes
        )
        

        adaptive_ranks = adaptive_rank_selection(
            tensor, 
            self.rank_weights,
            max_ranks=self.tucker_ranks
        )
        
        return {
            'tensor_recon': tensor_recon,
            'view_reps': view_reps,
            'normalized_adjs': normalized_adjs,
            'core_tensor': core_tensor,
            'factor_matrices': [U1, U2, U3],
            'loss_tensor': loss_tensor,
            'prototypes': self.prototypes,
            'adaptive_ranks': adaptive_ranks
        }
    
    def _normalize_adj(self, adj: torch.Tensor) -> torch.Tensor:

        adj = adj + torch.eye(adj.shape[0], device=adj.device)
        

        degree = torch.sum(adj, dim=1)
        degree_inv_sqrt = 1.0 / torch.sqrt(degree + 1e-8)
        degree_inv_sqrt = torch.diag(degree_inv_sqrt)
        

        normalized = torch.mm(torch.mm(degree_inv_sqrt, adj), degree_inv_sqrt)
        return normalized
    
    def _tensor_contrastive_loss(self, view_reps, tensor_recon, prototypes):

        n_nodes = view_reps[0].shape[0]
        n_views = len(view_reps)
        device = view_reps[0].device
        
        total_loss = 0
        
        for v in range(n_views):

            Z_v = view_reps[v]  # (n, d)
            

            p_pos = prototypes[v]  # (d,)
            
            for i in range(n_nodes):
                z_i_v = Z_v[i]  # (d,)
                

                pos_sim = F.cosine_similarity(z_i_v.unsqueeze(0), 
                                             p_pos.unsqueeze(0)) / self.temperature
                

                all_sims = []
                for u in range(n_views):
                    p_u = prototypes[u]
                    sim = F.cosine_similarity(z_i_v.unsqueeze(0), 
                                            p_u.unsqueeze(0)) / self.temperature
                    all_sims.append(sim)
                
                all_sims = torch.stack(all_sims)  # (V,)
                

                numerator = torch.exp(pos_sim)
                denominator = torch.sum(torch.exp(all_sims))
                
                loss = -torch.log(numerator / (denominator + 1e-8))
                total_loss += loss
        
        return total_loss / (n_nodes * n_views)


class MultiScaleGCN(nn.Module):

    
    def __init__(self, input_dim, hidden_dim, K_hop):
        super().__init__()
        self.input_dim = input_dim
        self.hidden_dim = hidden_dim
        self.K_hop = K_hop
        
        # 可学习的权重矩阵 W_k ∈ ℝ^{d×d}
        self.W = nn.ParameterList([
            nn.Parameter(torch.randn(input_dim, hidden_dim) * 0.01)
            for _ in range(K_hop + 1)
        ])
        
    def forward(self, normalized_adj, features, theta):

        n_nodes = features.shape[0]
        device = features.device
        

        result = torch.zeros(n_nodes, self.hidden_dim, device=device)
        

        result += theta[0] * torch.matmul(features, self.W[0])
        

        A_power = torch.eye(n_nodes, device=device)
        for k in range(1, self.K_hop + 1):
            A_power = torch.matmul(A_power, normalized_adj)
            propagated = torch.matmul(A_power, features)
            result += theta[k] * torch.matmul(propagated, self.W[k])
        

        result = F.relu(result)
        
        return result



def tucker_decomposition(tensor, ranks, max_iter=100, tol=1e-6):

    n, d, V = tensor.shape
    device = tensor.device
    

    U = [
        torch.randn(n, ranks[0], device=device),
        torch.randn(d, ranks[1], device=device),
        torch.randn(V, ranks[2], device=device)
    ]
    

    for iteration in range(max_iter):
        #
        for mode in range(3):

            other_modes = [j for j in range(3) if j != mode]
            X_unfold = unfold(tensor, mode)
            

            kr_product = None
            for j in other_modes:
                if kr_product is None:
                    kr_product = U[j]
                else:
                    kr_product = torch.kron(kr_product, U[j])
            

            U[mode] = torch.lstsq(X_unfold, kr_product.t())[0]
            U[mode] = U[mode].t()
            

            U[mode] = orthogonalize(U[mode])
        

        reconstructed = tucker_reconstruct_tensor(tensor, U)
        error = torch.norm(tensor - reconstructed) / torch.norm(tensor)
        
        if error < tol:
            break
    

    core = compute_core_tensor(tensor, U)
    
    return core, U[0], U[1], U[2]

def tucker_reconstruct(core, factor_matrices):

    result = core
    for i, factor in enumerate(factor_matrices):
        result = torch.tensordot(result, factor, dims=([0], [0]))
    return result

def tucker_reconstruct_tensor(tensor, factor_matrices):

    core = compute_core_tensor(tensor, factor_matrices)
    return tucker_reconstruct(core, factor_matrices)

def compute_core_tensor(tensor, factor_matrices):

    core = tensor
    for i, factor in enumerate(factor_matrices):
        core = torch.tensordot(core, factor.t(), dims=([0], [0]))
    return core

def unfold(tensor, mode):

    if mode == 0:
        return tensor.reshape(tensor.shape[0], -1)
    elif mode == 1:
        return tensor.transpose(0, 1).reshape(tensor.shape[1], -1)
    else:  # mode == 2
        return tensor.transpose(0, 2).reshape(tensor.shape[2], -1)

def orthogonalize(matrix):

    U, _, V = torch.svd(matrix)
    return U @ V.t()

def adaptive_rank_selection(tensor, rank_weights, max_ranks):

    ranks = []
    for mode in range(3):

        X_unfold = unfold(tensor, mode)
        

        _, S, _ = torch.svd(X_unfold)
        

        energy = torch.cumsum(S**2, dim=0) / torch.sum(S**2)
        

        target_energy = rank_weights[mode].item()
        rank = torch.sum(energy < target_energy).item() + 1
        

        rank = min(rank, max_ranks[mode])
        ranks.append(rank)
    
    return ranks