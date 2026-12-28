# -*- coding: utf-8 -*-
"""
规范命名 E:\Paper\文献 下所有 PDF —— 最终执行脚本。
策略：
  1. 应用确定性改名（EXACT 表 + 自动规则），冲突时按 MD5 处理：
     - 同内容 -> 删除多余副本
     - 异内容 -> 保留原有无后缀者，另一个加 (1)
  2. 不做无依据的标题补写。
"""
import os, re, sys, hashlib, shutil
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

root = r'E:\Paper\文献'

# ---------- 确定性改名表 ----------
EXACT = {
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
    r'聚类\Low-Rank_Tensor_Graph_Learning_for_Multi-View_Subspace_Clustering.pdf':
        'Low-Rank Tensor Graph Learning for Multi-View Subspace Clustering.pdf',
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
    r'时间序列\A Multiview Coupled Tensor Decomposition for Lightweight Online Adaptive Traffic Prediction.pdf':
        'A Multi-View Coupled Tensor Decomposition for Lightweight Online Adaptive Traffic Prediction.pdf',
    r'聚类\完整\多视图\张量低秩约束\【2026-arXiv】HTNN-MSC：Multi-View Subspace Clustering with a Hyperbolic Tangent Tensor Low-Rank Surrogate.pdf':
        '【2026-arXiv】HTNN-MSC - Multi-View Subspace Clustering with a Hyperbolic Tangent Tensor Low-Rank Surrogate.pdf',
    r'聚类\完整\多视图\张量低秩约束\【2026-TIP】SimMTC：Simple Multi-view Tensor Clustering.pdf':
        '【2026-TIP】SimMTC - Simple Multi-view Tensor Clustering.pdf',
}

def md5(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for c in iter(lambda: f.read(65536), b''):
            h.update(c)
    return h.hexdigest()

def auto_new(name):
    new = name
    m = re.match(r'^(\d+)[\.\- ](.+\.pdf)$', new)
    if m:
        new = m.group(2)
    new = re.sub(r'^\d+(?=【)', '', new)
    if '_' in new:
        new = new.replace('_', ' ')
    new = re.sub(r'\s*\(\d+\)(?=\.pdf$)', '', new)
    return new if new != name else None

# ---------- 收集 ----------
files = []
for dp, dn, fn in os.walk(root):
    for f in fn:
        if f.lower().endswith('.pdf'):
            files.append(os.path.join(dp, f))
files.sort()

# 目标名
target = {}  # path -> newname
for p in files:
    rel = p.replace(root + '\\', '')
    if rel in EXACT:
        target[p] = EXACT[rel]
    else:
        a = auto_new(os.path.basename(p))
        target[p] = a if a else os.path.basename(p)

# 冲突消解改用"同目录同内容"前置合并：
# 1) 全量按 (目录, md5) 去重，同内容只保留"名称最简"的一份（无 (1) 后缀优先，其次名短）
from collections import defaultdict

by_md5 = defaultdict(list)
for p in files:
    by_md5[(os.path.dirname(p), md5(p))].append(p)

deleted = []
survivor = []   # 去重后幸存者
for (d, h), ps in by_md5.items():
    if len(ps) == 1:
        survivor.append(ps[0])
        continue
    # 排序：不含 (n) 后缀优先, 再按名字长度
    ps.sort(key=lambda x: (bool(re.search(r'\(\d+\)\.pdf$', os.path.basename(x))), len(os.path.basename(x))))
    keep = ps[0]
    survivor.append(keep)
    for p in ps[1:]:
        deleted.append(p)

# 2) 幸存者再按目标名分组，若撞名（异内容）则加序号
groups = defaultdict(list)
for p in survivor:
    groups[(os.path.dirname(p), target[p])].append(p)

final = {}
for (d, nn), ps in groups.items():
    if len(ps) == 1:
        final[ps[0]] = nn
        continue
    stem = os.path.splitext(nn)[0]
    # 规则：原本不带 (n) 后缀的保留 nn；原本带 (n) 后缀的尽量保留原序号
    plain = [p for p in ps if not re.search(r'\(\d+\)\.pdf$', os.path.basename(p))]
    if plain:
        basis = plain[0]
        final[basis] = nn
        for p in ps:
            if p == basis:
                continue
            m = re.search(r'\((\d+)\)\.pdf$', os.path.basename(p))
            k = int(m.group(1)) if m else 1
            final[p] = '%s (%d).pdf' % (stem, k)
    else:
        for p in ps:
            m = re.search(r'\((\d+)\)\.pdf$', os.path.basename(p))
            k = int(m.group(1)) if m else 1
            final[p] = '%s (%d).pdf' % (stem, k) if k > 0 else nn

print('删除重复副本:', len(deleted))
for p in deleted:
    print('   DEL ' + p.replace(root + '\\', ''))

# 冲突后最终名
print('')
from collections import Counter
c = Counter(final.values())
print('改名映射预览(仅变化):')
nchg = 0
for p in files:
    nn = final.get(p)
    if nn is None:
        continue
    if nn != os.path.basename(p):
        nchg += 1
        print('   %s -> %s' % (os.path.basename(p), nn))
print('变化数:', nchg)

if '--apply' in sys.argv:
    import stat
    # 1) 删除重复（先清只读）
    for p in deleted:
        try:
            os.chmod(p, stat.S_IWRITE)
        except OSError:
            pass
        try:
            os.remove(p)
        except OSError as e:
            print('DEL FAIL:', p, e)
    # 2) 改名（临时名避免互撞）
    moves = [(p, os.path.join(os.path.dirname(p), final[p])) for p in files if p in final and final[p] != os.path.basename(p)]
    tmp = []
    for src, dst in moves:
        t = dst + '.tmprename'
        os.rename(src, t)
        tmp.append((t, dst))
    for t, dst in tmp:
        if os.path.exists(dst):
            print('SKIP 目标已存在:', dst)
            continue
        os.rename(t, dst)
    print('执行完成: 改名 %d, 删除 %d' % (len(moves), len(deleted)))
