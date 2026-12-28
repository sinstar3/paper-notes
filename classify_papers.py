# -*- coding: utf-8 -*-
import os, stat, hashlib, shutil

dest = r'E:\Paper\文献'
wx = r'D:\Datas\xwechat_files\wxid_zk73frbjmuhi22_a670\msg\file'

# (源文件绝对路径, 目标分类目录名)
pairs = [
    # 源2: E:\Paper\文献 根目录散落 PDF
    (os.path.join(dest, 'A New Sparse Collaborative Low-Rank Prior Knowledge.pdf'), '图像处理'),
    (os.path.join(dest, 'Adaptive Guidance for Local Training in Heterogeneous Federated Learning.pdf'), '联邦学习'),
    (os.path.join(dest, 'Alternating Distillation and Resource-Adaptive Pruning for Federated Large Model Adaptation(1).pdf'), '联邦学习'),
    (os.path.join(dest, 'Alternating Distillation and Resource-Adaptive Pruning for Federated Large Model Adaptation.pdf'), '联邦学习'),
    (os.path.join(dest, 'Breaking the Periodicity Assumption - Robust Tensorial Multi-View Clustering via Graph-Spectral Low-Rank Learning.pdf'), '聚类'),
    (os.path.join(dest, 'Causal Information Minimization for Robust Multi-View Clustering.pdf'), '聚类'),
    (os.path.join(dest, 'CTP-FL - Common-Trajectory Gradient Prediction for Federated Learning.pdf'), '联邦学习'),
    (os.path.join(dest, 'Discrete Bipartite Ensemble Clustering.pdf'), '聚类'),
    (os.path.join(dest, 'Double Schatten-p Norm Constrained Tensor Decomposition for Multi-View Clustering.pdf'), '聚类'),
    (os.path.join(dest, 'Fast Bipartite Graph Clustering.pdf'), '聚类'),
    (os.path.join(dest, 'Gaussian-Mixture-Regularized Residual-Driven Fuzzy C-Means Clustering for Image Segmentation.pdf'), '聚类'),
    (os.path.join(dest, 'Generative Incomplete Multiview Representation Learning with Learnable Graph.pdf'), '聚类'),
    (os.path.join(dest, 'GlobalLocal_Fusion_With_Semantic_Information_Guidance_for_Accurate_Small_Object_Detection_in_UAV_Aerial_Images.pdf'), '目标检测'),
    (os.path.join(dest, 'Hard Sample Contrastive Aware Model for Deep Graph Clustering.pdf'), '聚类'),
    (os.path.join(dest, 'Latent Multi-View Subspace Clustering with Hierarchical Anchor Projection and Tensorized Anchor Matrices.pdf'), '聚类'),
    (os.path.join(dest, 'Liu 等 - 2025 - ESOD Efficient Small Object Detection on High-Resolution Images(1).pdf'), '目标检测'),
    (os.path.join(dest, 'Low-Rank Tensor Enhanced High-Order Bipartite Graph for Multi-View Clustering.pdf'), '聚类'),
    (os.path.join(dest, 'Multi-View Clustering with Adaptive Order Proximity Graphs.pdf'), '聚类'),
    (os.path.join(dest, 'Multi-view Subspace Clustering via Integrating Consensus Structure and View-specific Modulation.pdf'), '聚类'),
    (os.path.join(dest, 'Multiview Clustering Integrating Biorthogonal Nonnegative Tensor Factorization and Anchor Graph Learning.pdf'), '聚类'),
    (os.path.join(dest, 'Not All but the Right Ones - Energy-Guided Representation Learning for Incomplete Multiview Clustering.pdf'), '聚类'),
    (os.path.join(dest, 'pFedAux - Personalizing Subgraph Federated Learning with Privacy-Preserving Projections.pdf'), '联邦学习'),
    (os.path.join(dest, 'Scalable Anchor Graph Clustering with Size-Constrained Assignments.pdf'), '聚类'),
    (os.path.join(dest, 'Self-supervised Trusted Dual Information Bottleneck for Multi-modal Clustering.pdf'), '聚类'),
    (os.path.join(dest, 'Tensor-Guided Anchor Factorization for Federated Multi-View Clustering.pdf'), '联邦学习'),
    (os.path.join(dest, 'Towards Fuzzy Multi-View Clustering via Probabilistic Spectral Embedding with Dynamic Hypergraph.pdf'), '聚类'),
    (os.path.join(dest, 'Transformer-Driven Joint Learning for Multi-View Fuzzy K-Means Clustering.pdf'), '聚类'),
    # 源1: 微信 2026-10
    (os.path.join(wx, '2026-10', '26-Simultaneous_Noise-Suppression_and_Entry-Completion_A_Tensor-Based_Approach_for_Incomplete_Multi-View_Clustering.pdf'), '聚类'),
    (os.path.join(wx, '2026-10', 'Bidirectional Adaptive Multilevel Locality Learning for Multi-View Graph Clustering.pdf'), '聚类'),
    (os.path.join(wx, '2026-10', 'Consistency-Guided Anchor in Multi-view Subspace Clustering with Prior-Aware Tensor Norm.pdf'), '聚类'),
    (os.path.join(wx, '2026-10', 'GDSMVC - Gated Disentanglement with Structural and Semantic Constraints for Deep Multiview Clustering.pdf'), '聚类'),
    (os.path.join(wx, '2026-10', 'Graph-Guided Tensor Shrinkage with Adaptive Representative Graph Fusion for Multi-View Clustering(2).pdf'), '聚类'),
    (os.path.join(wx, '2026-10', 'Gravitation and Causality Guided Multi-View Unsupervised Feature Selection.pdf'), '特征提取'),
    (os.path.join(wx, '2026-10', 'Learning to Refer - Inference-Time Collaboration in Decentralization Federated Learning.pdf'), '联邦学习'),
    (os.path.join(wx, '2026-10', 'Learning to Select Features with Manifold Deep Unfolding PCA.pdf'), '特征提取'),
    (os.path.join(wx, '2026-10', 'Low-Rank_Tensor_Graph_Learning_for_Multi-View_Subspace_Clustering.pdf'), '聚类'),
    (os.path.join(wx, '2026-10', 'Multi-View Visible-Hidden Fuzzy Clustering via Michaelis-Menten Type Rotated Tensor Rank.pdf'), '聚类'),
    (os.path.join(wx, '2026-10', 'Non-Negative Tensor Factorization Based Bi-Clustering on Anchor Graphs(1).pdf'), '聚类'),
    (os.path.join(wx, '2026-10', 'Scalable Multi-View Subspace Clustering Based on Complementary Consensus Representation and Tensorized Constraint.pdf'), '聚类'),
    (os.path.join(wx, '2026-10', 'Simultaneous Noise-Suppression and Entry-Completion - A Tensor-Based Approach for Incomplete Multi-View Clustering.pdf'), '聚类'),
    (os.path.join(wx, '2026-10', 'Spatially Adaptive Multi-Frequency Graph Representation and Evolution for Hyperspectral Image Clustering(1).pdf'), '聚类'),
    (os.path.join(wx, '2026-10', 'Spatially Adaptive Multi-Frequency Graph Representation and Evolution for Hyperspectral Image Clustering.pdf'), '聚类'),
    (os.path.join(wx, '2026-10', 'Split Federated Unlearning.pdf'), '联邦学习'),
    (os.path.join(wx, '2026-10', 'Structure-Preserving Discriminative Representation Recovery for Incomplete Multi-View Clustering.pdf'), '聚类'),
    (os.path.join(wx, '2026-10', 'Topology-Driven Stream Clustering via Hierarchical Nearest Neighbor Chains.pdf'), '聚类'),
    (os.path.join(wx, '2026-10', 'Vertical Federated Fuzzy Clustering via Orthogonal Semi-Nonnegative Tensor Factorization.pdf'), '联邦学习'),
    # 源1: 微信 2026-11
    (os.path.join(wx, '2026-11', '2212.00262v1.pdf'), '图像处理'),
    (os.path.join(wx, '2026-11', 'Consistency-Guided Selective Completion with Distribution-Aware Weighting for Incomplete Multiview Clustering.pdf'), '聚类'),
    # 源1: 微信 2026-05 毕业论文
    (os.path.join(wx, '2026-05', '毕业论文.pdf'), '聚类'),
    (os.path.join(wx, '2026-05', '终稿.pdf'), '聚类'),
    (os.path.join(wx, '2026-05', '终稿(1).pdf'), '聚类'),
]

def clear_ro(p):
    try:
        os.chmod(p, stat.S_IWRITE)
    except OSError:
        pass

def md5(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(65536), b''):
            h.update(chunk)
    return h.hexdigest()

def remove_source(p):
    """复制/校验通过后删除源：先清只读属性。"""
    if not os.path.exists(p):
        return True
    clear_ro(p)
    try:
        os.remove(p)
        return True
    except OSError as e:
        return False

moved = 0; skipped = 0; renamed = 0; deleted_dup = 0; failed = 0
new_dirs = []
log = []

for src, cat in pairs:
    if not os.path.exists(src):
        continue
    d = os.path.join(dest, cat)
    if not os.path.isdir(d):
        os.makedirs(d, exist_ok=True)
        new_dirs.append(cat)
    base = os.path.basename(src)
    target = os.path.join(d, base)

    # 目标已存在：内容相同则只删源；不同则加序号
    if os.path.exists(target):
        if md5(src) == md5(target):
            if remove_source(src):
                log.append('【残留清理】删除源(内容已一致)：%s' % base)
                deleted_dup += 1
            else:
                log.append('【删除失败】%s' % base)
                failed += 1
        else:
            i = 1
            stem, ext = os.path.splitext(base)
            while True:
                nb = stem + ' (%d)' % i + ext
                target = os.path.join(d, nb)
                if not os.path.exists(target):
                    break
                i += 1
            shutil.copy2(src, target)
            if remove_source(src):
                log.append('【重名加序号】%s -> %s' % (base, nb))
                renamed += 1
            else:
                log.append('【复制完成但删源失败】%s -> %s' % (base, nb))
                failed += 1
        continue

    # 目标不存在：复制并删源
    shutil.copy2(src, target)
    if remove_source(src):
        log.append('【移动】%s -> [%s]' % (base, cat))
        moved += 1
    else:
        log.append('【复制完成但删源失败】%s -> [%s]' % (base, cat))
        failed += 1

print('================= 归档结果 =================')
print('移动: %d | 重名加序号: %d | 残留清理: %d | 删除失败: %d' % (moved, renamed, deleted_dup, failed))
print('新建目录: ' + ('、'.join(sorted(set(new_dirs))) if new_dirs else '无'))
print('================= 明细 =================')
for line in log:
    print(line)
