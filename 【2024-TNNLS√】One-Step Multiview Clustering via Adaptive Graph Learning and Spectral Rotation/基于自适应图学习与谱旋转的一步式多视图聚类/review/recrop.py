# -*- coding: utf-8 -*-
import fitz, os

base = r'E:\Paper\多视图聚类\论文翻译与复现\【2024-TNNLS√】One-Step Multiview Clustering via Adaptive Graph Learning and Spectral Rotation'
pdf = os.path.join(base, 'One-Step_Multiview_Clustering_via_Adaptive_Graph_Learning_and_Spectral_Rotation.pdf')
imgs = os.path.join(base, '基于自适应图学习与谱旋转的一步式多视图聚类', 'images')
d = fitz.open(pdf)
# Panel image blocks: fig3 y=174.8-280.6, fig4 y=341.0-446.8 (x 70.5-550)
# Include (a)(b)(c) labels below panels; exclude "Fig. 3." caption at y=320 / "Fig. 4." at y=486
d[7].get_pixmap(matrix=fitz.Matrix(3, 3), clip=fitz.Rect(60, 172, 560, 316)).save(os.path.join(imgs, 'fig3.png'))
print('fig3 recropped: y=172-316')
