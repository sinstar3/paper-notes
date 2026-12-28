# 深度子空间聚类网络 (Deep-subspace-clustering-networks)

我们发表在 NIPS'17 上的论文的 Tensorflow 实现：

Pan Ji*, Tong Zhang*, Hongdong Li, Mathieu Salzmann, Ian Reid. Deep Subspace Clustering Networks. in NIPS'17.

应大家的要求，这里发布了一个未经打磨的代码版本（注意！我甚至不确定上传的是不是最新版本...）。如果时间允许，可能会发布一个注释更完善、代码更整洁的版本。

预训练阶段需要特别注意的是**早停（early-stopping）**策略，也就是说一旦重建图像的质量达到合理水平（从视觉上判断），就应该停止训练。这会使后续的微调步骤更加容易。

我们注意到当前版本由于 SVD 的非唯一性存在数值不稳定的问题。欢迎提出任何解决建议。

## C 的对角约束（即 diag(C)=0）

如果在 C 上使用 L-2 正则化，对角约束（diag(C)=0）不是必要的（参见 [这篇论文](https://www.researchgate.net/publication/261989058_Efficient_Dense_Subspace_Clustering)）。如果使用 L-1 正则化，则对角约束是必要的，以避免平凡解（参见 [这篇论文](https://arxiv.org/abs/1203.1005)）。

这里发布的代码是用于 L-2 正则化的版本（即 DSC-Net-L2），因此 C 上没有对角约束。然而，实现对角约束很简单。假设编码器后的潜在表示为 Z，在传递给解码器之前，您可以使用一个简单的技巧：
```
tf.matmul((C-tf.diag(tf.diag_part(C))),Z)
```
其中 C 的对角元素被设置为零。

## 依赖项

Tensorflow, numpy, sklearn, munkres, scipy.

代码已在 Tensorflow 1.1 - Tensorflow 1.4 上测试通过；更高版本可能会导致不同的结果。

## 许可证

对于学术用途，代码以宽松的 BSD 许可证发布。对于任何商业用途，请联系作者。

## 联系方式

Pan Ji, peterji530@gmail.com
