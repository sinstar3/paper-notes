# -*- coding: utf-8 -*-
import fitz, os

base = r'E:\Paper\多视图聚类\论文翻译与复现\【2024-TNNLS√】One-Step Multiview Clustering via Adaptive Graph Learning and Spectral Rotation'
pdf = os.path.join(base, 'One-Step_Multiview_Clustering_via_Adaptive_Graph_Learning_and_Spectral_Rotation.pdf')
imgs = os.path.join(base, '基于自适应图学习与谱旋转的一步式多视图聚类', 'images')
d = fitz.open(pdf)
# Table I: page 8, top rules y=84.9 / bottom y=158.3, x 135.6-476.4; include caption above (y~58)
d[7].get_pixmap(matrix=fitz.Matrix(3,3), clip=fitz.Rect(130, 55, 482, 162)).save(os.path.join(imgs,'original-table-1.png'))
# Table II: page 9, spans full two columns x 148.5-463.5? No: rules x=148.5-463.5 (single column width).
# Actually TABLE II in source spans BOTH columns: header text at x=289, rules x=148.5-463.5.
# From block dump: table header "TABLE II" y=58, title y=70; rules y=81.8..717.7? Those wide rules are Table II rows.
# Check: page9 rules >300 wide at y 81.8,95.5,186.5,277.5,368.5,459.4,550.4,641.5 -> Table II body y=81.8 to 641.5
d[8].get_pixmap(matrix=fitz.Matrix(2.5,2.5), clip=fitz.Rect(145, 55, 467, 645)).save(os.path.join(imgs,'original-table-2.png'))
# Table III: page 9, rules y=689.0 (top), 703.4, 717.7 (bottom), x 58-290.9; caption at y=678
d[8].get_pixmap(matrix=fitz.Matrix(3,3), clip=fitz.Rect(54, 674, 295, 722)).save(os.path.join(imgs,'original-table-3.png'))
for n in (1,2,3):
    print('original-table-%d.png saved'%n)
