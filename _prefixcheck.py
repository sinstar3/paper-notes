# -*- coding: utf-8 -*-
"""检查【年份-期刊】前缀的文件：首页文本中是否能找到该年份/期刊线索"""
import os, re

root = r'E:\Paper\文献'
txtfile = r'E:\Paper\多视图聚类\论文翻译与复现\_firstpages.txt'

# 读 firstpages
pages = {}
cur = None
for line in open(txtfile, encoding='utf-8'):
    if line.startswith('#### '):
        cur = line[5:].strip()
        pages[cur] = ''
    elif cur and line.startswith('   '):
        pages[cur] += line.strip() + ' '

bad = []
for rel, body in pages.items():
    m = re.match(r'^【(\d{4})-([^】]+)】(.*)$', rel.split('\\')[-1])
    if not m:
        continue
    year, venue, rest = m.group(1), m.group(2), m.group(3)
    ok_year = year in body
    # 期刊名做宽松比对（去空格等）
    vn = re.sub(r'[^A-Za-z0-9\u4e00-\u9fff]', '', venue)
    ok_venue = vn.lower() in re.sub(r'[^A-Za-z0-9\u4e00-\u9fff]', '', body).lower()
    if not ok_year or not ok_venue:
        bad.append((rel, year, venue, ok_year, ok_venue))

out = ['带【年份-期刊】前缀的文件共 %d 个' % sum(1 for r in pages if '【' in r.split('\\')[-1])]
out.append('首页校验不符的:')
for b in bad:
    out.append('  [年%s 刊%s] %s' % ('OK' if b[3] else 'X', 'OK' if b[4] else 'X', b[0]))
with open(r'E:\Paper\多视图聚类\论文翻译与复现\_prefixcheck.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print('done', len(out))
