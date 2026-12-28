# -*- coding: utf-8 -*-
import os, sys, re, subprocess

root = r'E:\Paper\文献'
pdftotext = r'D:\Interpreter\texlive\bin\windows\pdftotext.exe'

files = []
for dp, dn, fn in os.walk(root):
    for f in fn:
        if f.lower().endswith('.pdf'):
            files.append(os.path.join(dp, f))
files.sort()

out = []
for p in files:
    rel = p.replace(root + '\\', '')
    try:
        r = subprocess.run([pdftotext, '-f', '1', '-l', '1', '-q', p, '-'],
                           capture_output=True, timeout=15)
        txt = (r.stdout or b'').decode('utf-8', 'ignore')
    except Exception as e:
        txt = ''
        r = None
    # 取前 15 行非空
    lines = [l.strip() for l in txt.splitlines() if l.strip()][:15]
    out.append((rel, lines))

# 写到文件供阅读
with open(r'E:\Paper\多视图聚类\论文翻译与复现\_firstpages.txt', 'w', encoding='utf-8') as fo:
    for rel, lines in out:
        fo.write('#### ' + rel + '\n')
        for l in lines:
            fo.write('   ' + l[:200] + '\n')
        fo.write('\n')
print('done', len(out))
