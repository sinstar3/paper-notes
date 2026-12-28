import torch
import torch.nn as nn


class SoftClusterAssignment(nn.Module):
    """软聚类分配层：基于t分布计算样本到各聚类中心的软分配概率

    参数:
        num_cluster: 聚类数量
        hidden_dim: 特征向量维度
        alpha: t分布的自由度参数，控制分布的尖锐程度
        centroid: 可选的初始聚类中心，若为None则随机初始化
    """
    def __init__(
        self,
        num_cluster: int,
        hidden_dim: int,
        alpha: float = 1.0,
        centroid: torch.Tensor = None,
    ):
        super(SoftClusterAssignment, self).__init__()
        self.num_cluster = num_cluster
        self.hidden_dim = hidden_dim
        self.alpha = alpha

        if centroid is None:
            initial_centroid = torch.zeros(num_cluster, hidden_dim, dtype=torch.float)
            nn.init.normal_(initial_centroid, mean=0.0, std=0.01)
        else:
            initial_centroid = centroid.detach().clone()   # 避免影响外部张量

        # 关键：必须注册为 Parameter，才能被优化器更新
        self.centroid = nn.Parameter(initial_centroid)

    def forward(self, z):
        """前向传播：计算软聚类分配矩阵Q

        q_ij = (1 + ||z_i - c_j||^2 / alpha)^(-(alpha+1)/2) / sum_j(...)
        """
        # 自动适配设备（与 centroid 同一设备）
        z = z.to(self.centroid.device)
        # 计算平方距离 (batch, num_cluster)
        diff = torch.sum((z.unsqueeze(1) - self.centroid) ** 2, dim=2)
        # 计算 t-分布相似度
        numerator = (1.0 + diff / self.alpha) ** (-(self.alpha + 1.0) / 2.0)
        q = numerator / torch.sum(numerator, dim=1, keepdim=True)
        return q
