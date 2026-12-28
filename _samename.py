# -*- coding: utf-8 -*-
import os, re, hashlib
from collections import defaultdict

root = r'E:\Paper\文献'
files = []
for dp, dn, fn in os.walk(root):
    for f in fn:
        if f.lower().endswith('.pdf'):
            files.append(os.path.join(dp, f))

def md5(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for c in iter(lambda: f.read(65536), b''):
            h.update(c)
    return h.hexdigest()

def norm(name):
    s = os.path.splitext(name)[0]
    s = re.sub(r'^【[^】]*】', '', s)
    s = re.sub(r'^\d+[\.\- ]?', '', s)
    s = re.sub(r'\s*\(\d+\)$', '', s)
    s = s.replace('_', ' ')
    s = re.sub(r'[：:]\s*', ' ', s)
    return re.sub(r'\s+', ' ', s).strip().lower()

by_norm = defaultdict(list)
for p in files:
    by_norm[norm(os.path.basename(p))].append(p)

lines = ['===== 同名异内容组（保留全部，用 (1)(2) 区分）=====']
for k, ps in sorted(by_norm.items()):
    if len(ps) > 1 and len(set(md5(p) for p in ps)) > 1:
        lines.append('  [' + k + ']')
        for p in sorted(ps):
            lines.append('      %-10d %s' % (os.path.getsize(p), p.replace(root + '\\', '')))

with open(r'E:\Paper\多视图聚类\论文翻译与复现\_samename.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('written')
