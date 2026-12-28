

import torch
import torch.nn as nn
import torch.nn.functional as F
import math
from typing import List, Tuple, Dict

class CollaborativeFusionModule(nn.Module):

    
    def __init__(self, n_views, hidden_dim=256, n_roles=3):
        super().__init__()
        
        self.n_views = n_views
        self.hidden_dim = hidden_dim
        self.n_roles = n_roles
        

        self.role_nets = nn.ModuleList([
            nn.Sequential(
                nn.Linear(hidden_dim, 128),
                nn.ReLU(),
                nn.Linear(128, n_roles)
            ) for _ in range(n_views)
        ])
        

        self.cross_attentions = nn.ModuleList([
            MultiHeadCrossAttention(hidden_dim, num_heads=4)
            for _ in range(n_views)
        ])
        

        self.lambda_residual = nn.Parameter(torch.tensor(0.1))
        

        self.compatibility_nets = nn.ModuleList([
            nn.Sequential(
                nn.Linear(hidden_dim + n_roles, 128),
                nn.ReLU(),
                nn.Linear(128, 1)
            ) for _ in range(n_views)
        ])
        

        self.consistency_weight = nn.Parameter(torch.tensor(1.0))
        
    def forward(self, view_reps):

        n_nodes = view_reps[0].shape[0]
        device = view_reps[0].device
        
        # ========== 步骤1: 角色特化 ==========
        role_assignments = self._role_specialization(view_reps)
        

        enhanced_reps, attention_weights = self._cross_view_knowledge_exchange(
            view_reps, role_assignments
        )
        

        fused_rep, fusion_weights = self._adaptive_fusion(
            enhanced_reps, role_assignments
        )
        

        loss_collab = self._consistency_loss(enhanced_reps, role_assignments)
        
        return {
            'fused_rep': fused_rep,
            'role_assignments': role_assignments,
            'fusion_weights': fusion_weights,
            'enhanced_reps': enhanced_reps,
            'attention_weights': attention_weights,
            'loss_collab': loss_collab
        }
    
    def _role_specialization(self, view_reps):

        role_assignments = []
        
        for v in range(self.n_views):
            Z_v = view_reps[v]  # (n, d)
            

            graph_rep = torch.mean(Z_v, dim=0)  # (d,)
            

            role_logits = self.role_nets[v](graph_rep)  # (C,)
            

            role_probs = F.softmax(role_logits, dim=-1)  # (C,)
            
            role_assignments.append(role_probs)
        

        return torch.stack(role_assignments, dim=0)
    
    def _cross_view_knowledge_exchange(self, view_reps, role_assignments):

        enhanced_reps = []
        attention_weights_list = []
        
        for v in range(self.n_views):

            Q = view_reps[v]  # (n, d)
            

            other_views = [view_reps[u] for u in range(self.n_views) if u != v]
            K = torch.cat(other_views, dim=0)  # (n*(V-1), d)
            V = K.clone()
            

            attn_output, attention_weights = self.cross_attentions[v](
                Q, K, V, role_assignments[v]
            )
            

            Z_enhanced_v = Q + self.lambda_residual * attn_output
            
            enhanced_reps.append(Z_enhanced_v)
            attention_weights_list.append(attention_weights)
        
        return enhanced_reps, attention_weights_list
    
    def _adaptive_fusion(self, enhanced_reps, role_assignments):

        n_nodes = enhanced_reps[0].shape[0]
        device = enhanced_reps[0].device
        
        fused_features = []
        all_weights = []
        
        for i in range(n_nodes):

            node_features = []
            for v in range(self.n_views):
                node_features.append(enhanced_reps[v][i])  # (d,)
            
            node_features = torch.stack(node_features, dim=0)  # (V, d)
            

            weights = []
            for v in range(self.n_views):

                node_rep = node_features[v]
                role_vec = role_assignments[v]
                

                combined = torch.cat([node_rep, role_vec], dim=0)  # (d+C,)
                

                compatibility = self.compatibility_nets[v](combined)  # (1,)
                weights.append(compatibility)
            
            weights = torch.stack(weights, dim=0)  # (V, 1)
            weights = F.softmax(weights.squeeze(-1), dim=0)  # (V,)
            

            fused = torch.sum(weights.unsqueeze(1) * node_features, dim=0)  # (d,)
            
            fused_features.append(fused)
            all_weights.append(weights)
        

        fused_rep = torch.stack(fused_features, dim=0)  # (n, d)
        fusion_weights = torch.stack(all_weights, dim=0)  # (n, V)
        
        return fused_rep, fusion_weights
    
    def _consistency_loss(self, enhanced_reps, role_assignments):

        n_views = len(enhanced_reps)
        device = enhanced_reps[0].device
        
        if n_views < 2:
            return torch.tensor(0.0, device=device)
        
        loss = 0
        count = 0
        

        for i in range(n_views):
            for j in range(i + 1, n_views):

                probs_i = F.softmax(enhanced_reps[i], dim=-1)
                probs_j = F.softmax(enhanced_reps[j], dim=-1)
                

                kl_ij = F.kl_div(
                    torch.log(probs_i + 1e-8),
                    probs_j,
                    reduction='batchmean'
                )
                
                kl_ji = F.kl_div(
                    torch.log(probs_j + 1e-8),
                    probs_i,
                    reduction='batchmean'
                )
                
                loss += (kl_ij + kl_ji) / 2
                count += 1
        
        if count > 0:
            loss = loss / count
        
        return self.consistency_weight * loss


class MultiHeadCrossAttention(nn.Module):

    
    def __init__(self, hidden_dim, num_heads=4):
        super().__init__()
        assert hidden_dim % num_heads == 0
        
        self.hidden_dim = hidden_dim
        self.num_heads = num_heads
        self.head_dim = hidden_dim // num_heads
        

        self.W_q = nn.Linear(hidden_dim, hidden_dim)
        self.W_k = nn.Linear(hidden_dim, hidden_dim)
        self.W_v = nn.Linear(hidden_dim, hidden_dim)
        self.W_o = nn.Linear(hidden_dim, hidden_dim)
        

        self.scale = math.sqrt(self.head_dim)
        
    def forward(self, Q, K, V, role_assignment=None):

        n_q = Q.shape[0]
        n_k = K.shape[0]
        

        Q_transformed = self.W_q(Q)  # (n_q, d)
        K_transformed = self.W_k(K)  # (n_k, d)
        V_transformed = self.W_v(V)  # (n_k, d)
        

        Q_heads = Q_transformed.view(n_q, self.num_heads, self.head_dim).transpose(0, 1)  # (h, n_q, d/h)
        K_heads = K_transformed.view(n_k, self.num_heads, self.head_dim).transpose(0, 1)  # (h, n_k, d/h)
        V_heads = V_transformed.view(n_k, self.num_heads, self.head_dim).transpose(0, 1)  # (h, n_k, d/h)
        

        scores = torch.matmul(Q_heads, K_heads.transpose(-2, -1)) / self.scale  # (h, n_q, n_k)
        

        if role_assignment is not None:

            role_bias = self._compute_role_bias(role_assignment, n_q, n_k)
            scores = scores + role_bias
        

        attention_weights = F.softmax(scores, dim=-1)  # (h, n_q, n_k)
        

        attn_output = torch.matmul(attention_weights, V_heads)  # (h, n_q, d/h)
        

        attn_output = attn_output.transpose(0, 1).contiguous().view(n_q, self.hidden_dim)  # (n_q, d)
        

        attn_output = self.W_o(attn_output)
        

        avg_attention = attention_weights.mean(dim=0)  # (n_q, n_k)
        
        return attn_output, avg_attention
    
    def _compute_role_bias(self, role_assignment, n_q, n_k):

        role_bias = torch.ones(self.num_heads, n_q, n_k, device=role_assignment.device)
        return role_bias * 0.1