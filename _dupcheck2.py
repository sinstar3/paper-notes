# -*- coding: utf-8 -*-
import os, re, hashlib, sys
from collections import defaultdict
from reportlab import *  # noqa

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

out = []
by_md5 = defaultdict(list)
for p in files:
    by_md5[md5(p)].append(p)

out.append('总 PDF: %d  唯一内容: %d' % (len(files), len(by_md5)))
out.append('')
out.append('===== 内容完全相同的重复组 =====')
n = 0
for h, ps in by_md5.items():
    if len(ps) > 1:
        n += 1
        for p in ps:
            out.append('  ' + p.replace(root + '\\', ''))
        out.append('  ---')
out.append('重复组数: %d' % n)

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

out.append('')
out.append('===== 规范化同名（内容可能不同）=====')
for k, ps in sorted(by_norm.items()):
    if len(ps) > 1 and len(set(md5(p) for p in ps)) > 1:
        out.append('  [%s]' % k)
        for p in ps:
            out.append('      %s   (%s)' % (p.replace(root + '\\', ''), md5(p)[:8]))

with open(r'E:\Paper\多视图聚类\论文翻译与复现\_dupcheck.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print('written')
