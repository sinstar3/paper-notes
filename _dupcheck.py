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

# 1) 按内容分组找重复
by_md5 = defaultdict(list)
for p in files:
    by_md5[md5(p)].append(p)

print('== 内容完全相同的重复组 ==')
for h, ps in by_md5.items():
    if len(ps) > 1:
        for p in ps:
            print('   ' + p.replace(root + '\\', ''))
        print('   ---')

# 2) 按文件名规范化后分组（去前缀、去序号后缀、去下划线、转小写）找"同名异内容"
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

print('\n== 规范化同名（可能内容不同）==')
for k, ps in sorted(by_norm.items()):
    if len(ps) > 1:
        print('  [' + k + ']')
        for p in ps:
            print('      ' + p.replace(root + '\\', ''))

print('\n总 PDF:', len(files), ' 唯一内容:', len(by_md5))
