$ErrorActionPreference = 'Stop'
$dest = 'E:\Paper\文献'
$wx = 'D:\Datas\xwechat_files\wxid_zk73frbjmuhi22_a670\msg\file'

# 每项: @(源文件完整路径, 目标分类目录名)
$pairs = @(
  # ---- 源2: E:\Paper\文献 根目录散落 PDF ----
  @("$dest\A New Sparse Collaborative Low-Rank Prior Knowledge.pdf", '图像处理'),
  @("$dest\Adaptive Guidance for Local Training in Heterogeneous Federated Learning.pdf", '联邦学习'),
  @("$dest\Alternating Distillation and Resource-Adaptive Pruning for Federated Large Model Adaptation(1).pdf", '联邦学习'),
  @("$dest\Alternating Distillation and Resource-Adaptive Pruning for Federated Large Model Adaptation.pdf", '联邦学习'),
  @("$dest\Breaking the Periodicity Assumption - Robust Tensorial Multi-View Clustering via Graph-Spectral Low-Rank Learning.pdf", '聚类'),
  @("$dest\Causal Information Minimization for Robust Multi-View Clustering.pdf", '聚类'),
  @("$dest\CTP-FL - Common-Trajectory Gradient Prediction for Federated Learning.pdf", '联邦学习'),
  @("$dest\Discrete Bipartite Ensemble Clustering.pdf", '聚类'),
  @("$dest\Double Schatten-p Norm Constrained Tensor Decomposition for Multi-View Clustering.pdf", '聚类'),
  @("$dest\Fast Bipartite Graph Clustering.pdf", '聚类'),
  @("$dest\Gaussian-Mixture-Regularized Residual-Driven Fuzzy C-Means Clustering for Image Segmentation.pdf", '聚类'),
  @("$dest\Generative Incomplete Multiview Representation Learning with Learnable Graph.pdf", '聚类'),
  @("$dest\GlobalLocal_Fusion_With_Semantic_Information_Guidance_for_Accurate_Small_Object_Detection_in_UAV_Aerial_Images.pdf", '目标检测'),
  @("$dest\Hard Sample Contrastive Aware Model for Deep Graph Clustering.pdf", '聚类'),
  @("$dest\Latent Multi-View Subspace Clustering with Hierarchical Anchor Projection and Tensorized Anchor Matrices.pdf", '聚类'),
  @("$dest\Liu 等 - 2025 - ESOD Efficient Small Object Detection on High-Resolution Images(1).pdf", '目标检测'),
  @("$dest\Low-Rank Tensor Enhanced High-Order Bipartite Graph for Multi-View Clustering.pdf", '聚类'),
  @("$dest\Multi-View Clustering with Adaptive Order Proximity Graphs.pdf", '聚类'),
  @("$dest\Multi-view Subspace Clustering via Integrating Consensus Structure and View-specific Modulation.pdf", '聚类'),
  @("$dest\Multiview Clustering Integrating Biorthogonal Nonnegative Tensor Factorization and Anchor Graph Learning.pdf", '聚类'),
  @("$dest\Not All but the Right Ones - Energy-Guided Representation Learning for Incomplete Multiview Clustering.pdf", '聚类'),
  @("$dest\pFedAux - Personalizing Subgraph Federated Learning with Privacy-Preserving Projections.pdf", '联邦学习'),
  @("$dest\Scalable Anchor Graph Clustering with Size-Constrained Assignments.pdf", '聚类'),
  @("$dest\Self-supervised Trusted Dual Information Bottleneck for Multi-modal Clustering.pdf", '聚类'),
  @("$dest\Tensor-Guided Anchor Factorization for Federated Multi-View Clustering.pdf", '联邦学习'),
  @("$dest\Towards Fuzzy Multi-View Clustering via Probabilistic Spectral Embedding with Dynamic Hypergraph.pdf", '聚类'),
  @("$dest\Transformer-Driven Joint Learning for Multi-View Fuzzy K-Means Clustering.pdf", '聚类'),

  # ---- 源1: 微信目录 (2026-10) ----
  @("$wx\2026-10\26-Simultaneous_Noise-Suppression_and_Entry-Completion_A_Tensor-Based_Approach_for_Incomplete_Multi-View_Clustering.pdf", '聚类'),
  @("$wx\2026-10\Bidirectional Adaptive Multilevel Locality Learning for Multi-View Graph Clustering.pdf", '聚类'),
  @("$wx\2026-10\Consistency-Guided Anchor in Multi-view Subspace Clustering with Prior-Aware Tensor Norm.pdf", '聚类'),
  @("$wx\2026-10\GDSMVC - Gated Disentanglement with Structural and Semantic Constraints for Deep Multiview Clustering.pdf", '聚类'),
  @("$wx\2026-10\Graph-Guided Tensor Shrinkage with Adaptive Representative Graph Fusion for Multi-View Clustering(2).pdf", '聚类'),
  @("$wx\2026-10\Gravitation and Causality Guided Multi-View Unsupervised Feature Selection.pdf", '特征提取'),
  @("$wx\2026-10\Learning to Refer - Inference-Time Collaboration in Decentralization Federated Learning.pdf", '联邦学习'),
  @("$wx\2026-10\Learning to Select Features with Manifold Deep Unfolding PCA.pdf", '特征提取'),
  @("$wx\2026-10\Low-Rank_Tensor_Graph_Learning_for_Multi-View_Subspace_Clustering.pdf", '聚类'),
  @("$wx\2026-10\Multi-View Visible-Hidden Fuzzy Clustering via Michaelis-Menten Type Rotated Tensor Rank.pdf", '聚类'),
  @("$wx\2026-10\Non-Negative Tensor Factorization Based Bi-Clustering on Anchor Graphs(1).pdf", '聚类'),
  @("$wx\2026-10\Scalable Multi-View Subspace Clustering Based on Complementary Consensus Representation and Tensorized Constraint.pdf", '聚类'),
  @("$wx\2026-10\Simultaneous Noise-Suppression and Entry-Completion - A Tensor-Based Approach for Incomplete Multi-View Clustering.pdf", '聚类'),
  @("$wx\2026-10\Spatially Adaptive Multi-Frequency Graph Representation and Evolution for Hyperspectral Image Clustering(1).pdf", '聚类'),
  @("$wx\2026-10\Spatially Adaptive Multi-Frequency Graph Representation and Evolution for Hyperspectral Image Clustering.pdf", '聚类'),
  @("$wx\2026-10\Split Federated Unlearning.pdf", '联邦学习'),
  @("$wx\2026-10\Structure-Preserving Discriminative Representation Recovery for Incomplete Multi-View Clustering.pdf", '聚类'),
  @("$wx\2026-10\Topology-Driven Stream Clustering via Hierarchical Nearest Neighbor Chains.pdf", '聚类'),
  @("$wx\2026-10\Vertical Federated Fuzzy Clustering via Orthogonal Semi-Nonnegative Tensor Factorization.pdf", '联邦学习'),

  # ---- 源1: 微信目录 (2026-11) ----
  @("$wx\2026-11\2212.00262v1.pdf", '图像处理'),
  @("$wx\2026-11\Consistency-Guided Selective Completion with Distribution-Aware Weighting for Incomplete Multiview Clustering.pdf", '聚类'),

  # ---- 源1: 微信目录 (2026-05) 毕业论文 ----
  @("$wx\2026-05\毕业论文.pdf", '聚类'),
  @("$wx\2026-05\终稿.pdf", '聚类'),
  @("$wx\2026-05\终稿(1).pdf", '聚类')
)

$moved = 0; $skipped = 0; $renamed = 0; $newDirs = @()
$log = @()

foreach ($p in $pairs) {
  $src = $p[0]; $cat = $p[1]
  if (-not (Test-Path -LiteralPath $src)) { $log += "【缺失跳过】$src"; continue }
  $dir = Join-Path $dest $cat
  if (-not (Test-Path -LiteralPath $dir)) {
    New-Item -ItemType Directory -Path $dir | Out-Null
    $newDirs += $cat
  }
  $base = Split-Path -Leaf $src
  $target = Join-Path $dir $base
  if (Test-Path -LiteralPath $target) {
    $h1 = (Get-FileHash -LiteralPath $src -Algorithm MD5).Hash
    $h2 = (Get-FileHash -LiteralPath $target -Algorithm MD5).Hash
    if ($h1 -eq $h2) {
      $log += "【跳过-内容相同】$base"
      $skipped++
      continue
    }
    $i = 1
    do {
      $newbase = [IO.Path]::GetFileNameWithoutExtension($base) + " ($i)" + [IO.Path]::GetExtension($base)
      $target = Join-Path $dir $newbase
      $i++
    } while (Test-Path -LiteralPath $target)
    $log += "【重名加序号】$base -> $newbase"
    $renamed++
  }
  Move-Item -LiteralPath $src -Destination $target
  $log += "【移动】$base -> [$cat]"
  $moved++
}

Write-Output "================= 归档结果 ================="
Write-Output "移动: $moved | 跳过(内容相同): $skipped | 重名加序号: $renamed"
if ($newDirs) { Write-Output ("新建目录: " + ($newDirs -join '、')) } else { Write-Output "新建目录: 无" }
Write-Output "================= 明细 ================="
$log | ForEach-Object { Write-Output $_ }
