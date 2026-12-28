# -*- coding: utf-8 -*-
"""直接在当前目录状态上模拟重命名，检测冲突"""
import os, re

root = r'E:\Paper\文献'
rename_py = r'E:\Paper\多视图聚类\论文翻译与复现\_rename_preview.py'
src = open(rename_py, encoding='utf-8').read()

# 提取 EXACT 字典（在源码中）
ns = {}
m = re.search(r'EXACT\s*=\s*\{(.*?)\n\}', src, re.S)
code = 'EXACT = {' + m.group(1) + '\n}'
exec(code, {}, ns)
EXACT = ns['EXACT']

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

files = []
for dp, dn, fn in os.walk(root):
    for f in fn:
        if f.lower().endswith('.pdf'):
            files.append((os.path.join(dp, f), dp, f))

# 目标名
targets = {}   # path -> newname
for p, dp, f in files:
    rel = p.replace(root + '\\', '')
    if rel in EXACT:
        targets[p] = EXACT[rel]
    else:
        a = auto_new(f)
        targets[p] = a if a else f

# 冲突检测：同一目录同一新名
from collections import defaultdict
bykey = defaultdict(list)
for p, dp, f in files:
    bykey[(dp, targets[p])].append(p)

conf = {k: v for k, v in bykey.items() if len(v) > 1}
print('冲突组数:', len(conf))
for (dp, nn), ps in sorted(conf.items()):
    print('  [%s] -> %s' % (os.path.relpath(dp, root), nn))
    for p in ps:
        print('      ' + os.path.basename(p))

# 也检测：新名与"未改名文件"撞（改名后文件覆盖别的现存文件）
existing_names = defaultdict(set)
for p, dp, f in files:
    existing_names[dp].add(f)
print('')
print('=== 改名后与原地未改名文件同名 ===')
for p, dp, f in files:
    nn = targets[p]
    if nn != f and nn in existing_names[dp]:
        # 是否恰好是那对(旧名与新名互为配对)？
        print('  %s  -> %s' % (f, nn))
