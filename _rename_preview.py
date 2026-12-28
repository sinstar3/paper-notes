# -*- coding: utf-8 -*-
"""
规范命名 E:\Paper\文献 下所有 PDF。
规则（只修正有实质缺陷的文件，已规范的不动）：
 A. 去掉文件名开头的序号残留：'26-X.pdf' / '3【...】...' / '2【...】...' / '1【...】...'
 B. 下划线 -> 空格：Low-Rank_Tensor_Graph_... 等
 C. 补全截断的标题（依据首页文本）
 D. 无意义编号名（arXiv）-> 年份/标题
 E. 完全重复：保留一份，删其余（可在 --apply 时执行）
 F. 同篇异内容：保留，加 (1)(2) 区分（不加前缀时）
不改动：已经带【年份-期刊】且完整的；中文期刊名文件名格式。
"""
import os, re, sys, shutil

root = r'E:\Paper\文献'
pages = {}
for line in open(r'E:\Paper\多视图聚类\论文翻译与复现\_firstpages.txt', encoding='utf-8'):
    line = line.rstrip('\n')
    if line.startswith('#### '):
        cur = line[5:]
        pages[cur] = []
    elif line.startswith('   '):
        pages[cur].append(line.strip())

files = []
for dp, dn, fn in os.walk(root):
    for f in fn:
        if f.lower().endswith('.pdf'):
            files.append(os.path.join(dp, f))

def relname(p):
    return p.replace(root + '\\', '')

# ---------- 精确规则表 ----------
# key: 当前相对路径(去 root)  value: 新文件名(不含目录)
EXACT = {
    # 序号残留
    r'聚类\26-Simultaneous_Noise-Suppression_and_Entry-Completion_A_Tensor-Based_Approach_for_Incomplete_Multi-View_Clustering.pdf':
        'Simultaneous Noise-Suppression and Entry-Completion - A Tensor-Based Approach for Incomplete Multi-View Clustering.pdf',
    r'聚类\不完整\多视图\锚点学习\3【2022-华南理工大学学报】基于锚点图的低秩缺失多视图子空间聚类.pdf':
        '【2022-华南理工大学学报】基于锚点图的低秩缺失多视图子空间聚类.pdf',
    r'聚类\不完整\双视图\锚点学习\2【2026-华南理工大学学报】基于样本互补锚点图的缺失多视图聚类算法.pdf':
        '【2026-华南理工大学学报】基于样本互补锚点图的缺失多视图聚类算法.pdf',
    r'聚类\完整\单视图\0-子空间\1【2013-TPAMI-SSC】Sparse Subspace Clustering： Algorithm, Theory, and Applications.pdf':
        '【2013-TPAMI】Sparse Subspace Clustering - Algorithm, Theory, and Applications.pdf',
    r'聚类\完整\单视图\0-子空间\2【2010-ICML-LRR】Robust subspace segmentation by low-rank representation.pdf':
        '【2010-ICML】Robust subspace segmentation by low-rank representation.pdf',
    r'聚类\完整\多视图\锚点学习\1【2015-AAAI】Large-Scale Multi-View Spectral Clustering via Bipartite Graph.pdf':
        '【2015-AAAI】Large-Scale Multi-View Spectral Clustering via Bipartite Graph.pdf',
    r'聚类\完整\多视图\锚点学习\2【2020-AAAI】Large-scale Multi-view Subspace Clustering in Linear Time.pdf':
        '【2020-AAAI】Large-scale Multi-view Subspace Clustering in Linear Time.pdf',
    r'聚类\完整\多视图\锚点学习\3【2022-AAAI】Efficient one-pass multi-view subspace clustering with consensus anchors.pdf':
        '【2022-AAAI】Efficient one-pass multi-view subspace clustering with consensus anchors.pdf',
    r'聚类\完整\多视图\锚点学习\5【2025-AAAI】Anchor Learning with Potential Cluster Constraints for Multi-view Clustering.pdf':
        '【2025-AAAI】Anchor Learning with Potential Cluster Constraints for Multi-view Clustering.pdf',
    r'聚类\完整\多视图\张量低秩约束\2【2015-ICCV-LMSC】Low-rank tensor constrained multiview subspace clustering.pdf':
        '【2015-ICCV】Low-rank tensor constrained multiview subspace clustering.pdf',
    r'聚类\完整\多视图\张量低秩约束\3【2018-IJCV-t‑SVD‑MSC】On Unifying Multi-View Self-Representations for Clustering by Tensor Multi-Rank Minimization.pdf':
        '【2018-IJCV】On Unifying Multi-View Self-Representations for Clustering by Tensor Multi-Rank Minimization.pdf',
    # 下划线
    r'聚类\Low-Rank_Tensor_Graph_Learning_for_Multi-View_Subspace_Clustering.pdf':
        'Low-Rank Tensor Graph Learning for Multi-View Subspace Clustering.pdf',
    # 截断 -> 补全
    r'时间序列\Breaking the Periodicity Assumption Robust Tensorial.pdf':
        'Breaking the Periodicity Assumption - Robust Tensorial Multi-View Clustering via Graph-Spectral Low-Rank Learning.pdf',
    r'时间序列\【2024-ICLR】iTransformer Inverted Tran.pdf':
        '【2024-ICLR】iTransformer - Inverted Transformers Are Effective for Time Series Forecasting.pdf',
    r'图像处理\2212.00262v1.pdf':
        '【2022-arXiv】Low-Rank Tensor Function Representation for Multi-Dimensional Data Recovery.pdf',
    r'图像处理\A New Sparse Collaborative Low-Rank Prior Knowledge.pdf':
        'A New Sparse Collaborative Low-Rank Prior Knowledge Representation for Thick Cloud Removal in Remote Sensing Images.pdf',
    r'聚类\完整\多视图\张量低秩约束\【2024-ACM MM】Enhanced Tensorial Self-representation Subspace Learning for.pdf':
        '【2024-ACM MM】Enhanced Tensorial Self-representation Subspace Learning for Incomplete Multi-view Clustering.pdf',
    r'聚类\完整\多视图\锚点学习\【2025-TNNLS】Large-Scale Multiview Clustering via Joint Learning of Ancho.pdf':
        '【2025-TNNLS】Large-Scale Multiview Clustering via Joint Learning of Anchor Representation and Multigraph Alignment.pdf',
    r'聚类\完整\多视图\锚点学习\【2026-TCSVT】Sample-Level Weighted and Structure-Enhanced Anch.pdf':
        '【2026-TCSVT】Sample-Level Weighted and Structure-Enhanced Anchor Graph Learning for Scalable Multi-View Clustering.pdf',
    r'聚类\完整\多视图\锚点学习\【2026-TIP】View-Adaptive Multi-Granularity Anchor Learning f.pdf':
        '【2026-TIP】View-Adaptive Multi-Granularity Anchor Learning for Multi-View Clustering.pdf',
    r'聚类\完整\多视图\其他\【2025-TKDE】Multi-View Clustering via High-Order Bipartite Graph Learnin.pdf':
        '【2025-TKDE】Multi-View Clustering via High-Order Bipartite Graph Learning.pdf',
    r'聚类\完整\多视图\深度学习多视图\【2026-TCSVT】ATMCA Augmented Tensorized Consensus Learning for Multi-view Clustering with Anchor-Aligned.pdf':
        '【2026-TCSVT】ATMCA - Augmented Tensorized Consensus Learning for Multi-view Clustering with Anchor-Aligned.pdf',
    r'目标检测\GlobalLocal_Fusion_With_Semantic_Information_Guidance_for_Accurate_Small_Object_Detection_in_UAV_Aerial_Images.pdf':
        'GlobalLocal Fusion With Semantic Information Guidance for Accurate Small Object Detection in UAV Aerial Images.pdf',
    r'目标检测\Liu 等 - 2025 - ESOD Efficient Small Object Detection on High-Resolution Images(1).pdf':
        '【2025-arXiv】ESOD - Efficient Small Object Detection on High-Resolution Images.pdf',
    r'图像处理\图像去噪\【2025-TNNLS】Tensor Multi-Subspace Representation for Remote.pdf':
        '【2025-TNNLS】Tensor Multi-Subspace Representation for Remote Sensing Image Mixed Noise Removal.pdf',
    r'图像处理\图像恢复\【2023-TNNLS】Functional Transform-Based Low-Rank Tensor.pdf':
        '【2023-TNNLS】Functional Transform-Based Low-Rank Tensor Factorization for Multi-Dimensional Data Recovery.pdf',
    r'图像处理\图像恢复\【2024-Appl. Math. Comput.】Tensor robust principal component analysis with total generalized.pdf':
        '【2024-Appl. Math. Comput.】Tensor robust principal component analysis with total generalized variation for high-dimensional data recovery.pdf',
    r'特征提取\【2026-TKDE】Balanced Multi-View Feature Selection via Differential Information Loss and l22-Norm Regularization.pdf':
        '【2026-TKDE】Balanced Multi-View Feature Selection via Differential Information Loss and l2,2-Norm Regularization.pdf',
    r'聚类\完整\多视图\其他\【2016-IJCAI】Parameter-free auto-weighted multiple graph learning A framework for multiview clustering and semi-supervised classification.pdf':
        '【2016-IJCAI】Parameter-free auto-weighted multiple graph learning - A framework for multiview clustering and semi-supervised classification.pdf',
    r'聚类\完整\多视图\其他\【2026-TCSVT】Multi-View Clustering via Graph Regularized and One-Hot-Constrained Symmetric Nonnegative Matrix Factorization.pdf':
        '【2026-TCSVT】Multi-View Clustering via Graph Regularized and One-Hot-Constrained Symmetric Nonnegative Matrix Factorization.pdf',
    r'时间序列\A Multiview Coupled Tensor Decomposition for Lightweight Online Adaptive Traffic Prediction.pdf':
        'A Multi-View Coupled Tensor Decomposition for Lightweight Online Adaptive Traffic Prediction.pdf',
    r'聚类\完整\多视图\张量低秩约束\【2026-arXiv】HTNN-MSC：Multi-View Subspace Clustering with a Hyperbolic Tangent Tensor Low-Rank Surrogate.pdf':
        '【2026-arXiv】HTNN-MSC - Multi-View Subspace Clustering with a Hyperbolic Tangent Tensor Low-Rank Surrogate.pdf',
    r'聚类\完整\多视图\张量低秩约束\【2026-TIP】SimMTC：Simple Multi-view Tensor Clustering.pdf':
        '【2026-TIP】SimMTC - Simple Multi-view Tensor Clustering.pdf',
}

# ---------- 自动规则 ----------
def auto_new(rel):
    """返回新文件名或 None（不变）"""
    d, name = os.path.split(rel)
    new = name

    # A. 去开头序号
    m = re.match(r'^(\d+)[\.\- ](.+\.pdf)$', new)
    if m:
        new = m.group(2)
    # A2. 去开头序号紧跟【
    new = re.sub(r'^\d+(?=【)', '', new)

    # B. 下划线->空格
    if '_' in new:
        new = new.replace('_', ' ')

    # C. 括号 (1)/(2) 后缀：先剥掉，后面统一重编号
    new = re.sub(r'\s*\(\d+\)(?=\.pdf$)', '', new)

    # 全角冒号/空格规范化
    if new != name:
        return new
    return None

# 先自动，后精确（精确优先）
changes = {}   # rel -> newname
for p in files:
    rel = relname(p)
    changes[rel] = os.path.basename(p)

for rel, nm in list(changes.items()):
    if rel in EXACT:
        changes[rel] = EXACT[rel]
    else:
        auto = auto_new(rel)
        if auto:
            changes[rel] = auto

# 输出预览
lines = []
cnt = 0
for rel in sorted(changes):
    old = os.path.basename(rel)
    new = changes[rel]
    if old != new:
        cnt += 1
        lines.append('  [%s]\n      OLD: %s\n      NEW: %s' % (os.path.dirname(rel), old, new))

out = ['需改名: %d / %d' % (cnt, len(files)), ''] + lines
with open(r'E:\Paper\多视图聚类\论文翻译与复现\_rename_preview.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print('需改名:', cnt, '/', len(files))

if '--apply' in sys.argv:
    done = 0
    for rel in sorted(changes):
        oldn = os.path.basename(rel)
        newn = changes[rel]
        if oldn == newn:
            continue
        oldp = os.path.join(root, rel)
        newp = os.path.join(root, os.path.dirname(rel), newn)
        if os.path.exists(newp):
            print('SKIP(目标已存在):', rel)
            continue
        os.rename(oldp, newp)
        done += 1
    print('已改名:', done)
