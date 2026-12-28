# -*- coding: utf-8 -*-
import os, re, html, urllib.parse

root = r"E:\Paper\多视图聚类\论文翻译与复现"

def safe_listdir(p):
    try:
        return os.listdir(p)
    except (PermissionError, NotADirectoryError, OSError):
        return []

def find_html(top):
    """返回 (相对路径rel, 中文标题) 或 (None, None)。只查两层，避免深遍历权限问题。"""
    for s2 in safe_listdir(top):
        if s2.endswith('-HTML') and os.path.isfile(os.path.join(top, s2, 'index.html')):
            rel = os.path.relpath(os.path.join(top, s2, 'index.html'), root).replace('\\', '/')
            return rel, s2[:-5]
    for s2 in safe_listdir(top):
        p2 = os.path.join(top, s2)
        if not os.path.isdir(p2):
            continue
        for s3 in safe_listdir(p2):
            if s3.endswith('-HTML') and os.path.isfile(os.path.join(p2, s3, 'index.html')):
                rel = os.path.relpath(os.path.join(p2, s3, 'index.html'), root).replace('\\', '/')
                return rel, s3[:-5]
    return None, None

def categorize(en, zh):
    s = (en + ' ' + zh).lower()
    cats = []
    if any(k in s for k in ['survey', '综述']): cats.append('综述')
    if any(k in s for k in ['tensor', 'tucker', 't-svd', 'tsvd', '张量']): cats.append('张量')
    if any(k in s for k in ['anchor', '锚']): cats.append('锚点')
    if any(k in s for k in ['contrastive', '对比']): cats.append('对比')
    if any(k in s for k in ['diffusion', '扩散']): cats.append('扩散')
    if any(k in s for k in ['deep', '深度', 'embedding', 'neural', 'variational', 'network']): cats.append('深度')
    if any(k in s for k in ['hypergraph', 'bipartite', 'graph', '图']): cats.append('图')
    if any(k in s for k in ['spectral', '谱']): cats.append('谱')
    if any(k in s for k in ['subspace', '子空间']): cats.append('子空间')
    if any(k in s for k in ['matrix factorization', '矩阵分解', 'nonnegative', '非负']): cats.append('矩阵分解')
    if not cats:
        cats.append('其他')
    return cats

def parse(name):
    m = re.match(r'^【(.*?)】', name)
    inner = m.group(1) if m else ''
    year = re.match(r'^(\d{4})', inner)
    year = year.group(1) if year else ''
    venue = re.sub(r'√', '', inner)
    venue = re.sub(r'^\d{4}-', '', venue)
    en = name.split('】', 1)[1] if '】' in name else name
    return {
        'name': name,
        'year': year,
        'venue': venue,
        'en': en.strip(),
        'read': '√' in name,
        'is_dataset': name.startswith('【Dataset】'),
        'is_manuscript': '手稿' in name,
    }

def main():
    items = []
    for d in sorted(os.listdir(root)):
        full = os.path.join(root, d)
        if not os.path.isdir(full):
            continue
        info = parse(d)
        info['rel'], info['zh'] = find_html(full)
        info['rep'] = 'code' in safe_listdir(full)
        info['translated'] = info['rel'] is not None
        info['cats'] = categorize(info['en'], info['zh'] or '')
        items.append(info)

    papers = [i for i in items if not i['is_dataset']]
    datasets = [i for i in items if i['is_dataset']]
    translated = [i for i in papers if i['translated']]
    untranslated = [i for i in papers if not i['translated']]
    n_read = sum(1 for i in papers if i['read'])
    n_rep = sum(1 for i in papers if i['rep'])

    # 按年份分组
    def by_year(lst):
        d = {}
        for i in lst:
            d.setdefault(i['year'] or '其他', []).append(i)
        return d

    def esc(t):
        return html.escape(t or '', quote=True)

    def qurl(rel):
        # 保留中文原样（GitHub/本地 file:// 对 UTF-8 路径最可靠），仅空格编码为 %20
        return rel.replace(' ', '%20')

    def cat_chips(cats):
        return ''.join('<span class="chip">%s</span>' % esc(c) for c in cats)

    def status_badges(i):
        b = []
        if i['rep']:
            b.append('<span class="badge rep">已复现</span>')
        if i['read']:
            b.append('<span class="badge read">已精读</span>')
        if not i['rep'] and not i['read']:
            b.append('<span class="badge tr">已翻译</span>')
        return ''.join(b)

    cards_html = []
    for year in sorted(by_year(translated), reverse=True):
        lst = by_year(translated)[year]
        cards_html.append('<section class="group" id="y%s"><h2>%s <span class="cnt">%d 篇</span></h2><div class="grid">' % (year, esc(year), len(lst)))
        for i in lst:
            title = i['zh'] or i['en']
            en_line = ('<p class="en">%s</p>' % esc(i['en'])) if (i['zh'] and i['en'] != i['zh']) else ''
            cards_html.append(
                '<a class="card" href="%s" target="_blank" rel="noopener" data-title="%s" data-cats="%s">'
                '<div class="card-top"><span class="venue">%s</span></div>'
                '<h3>%s</h3>%s'
                '<div class="meta">%s</div>'
                '<div class="chips">%s</div></a>' % (
                    qurl(i['rel']), esc((title + ' ' + i['en'] + ' ' + i['venue']).lower()), ','.join(i['cats']),
                    esc(i['venue']), esc(title), en_line, status_badges(i), cat_chips(i['cats'])
                ))
        cards_html.append('</div></section>')

    untranslated_html = []
    ut = by_year(untranslated)
    for year in sorted(ut, reverse=True):
        lst = ut[year]
        untranslated_html.append('<section class="group" id="ut%s"><h2>%s <span class="cnt">%d 篇</span></h2><ul class="utlist">' % (year, esc(year), len(lst)))
        for i in lst:
            title = i['en'] or i['name']
            untranslated_html.append(
                '<li data-title="%s" data-cats="%s"><span class="venue v2">%s</span>%s</li>' % (
                    esc(title.lower()), ','.join(i['cats']), esc(i['venue']), esc(title)
                ))
        untranslated_html.append('</ul></section>')

    ds_html = []
    if datasets:
        ds_html.append('<section class="group"><h2>数据集</h2><ul class="utlist">')
        for i in datasets:
            ds_html.append('<li data-title="dataset"><span class="venue v2">Dataset</span>%s</li>' % esc(i['en']))
        ds_html.append('</ul></section>')

    css = """
*{box-sizing:border-box;margin:0;padding:0}
:root{--ink:#1f2937;--muted:#6b7280;--line:#e5e7eb;--bg:#f7f8fa;--brand:#1d4ed8;--brand-bg:#eff6ff}
body{font-family:-apple-system,"Segoe UI","Microsoft YaHei",sans-serif;color:var(--ink);background:var(--bg);line-height:1.5}
header{position:sticky;top:0;z-index:10;background:rgba(255,255,255,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line);padding:20px 28px}
header h1{font-size:22px;font-weight:700}
header .sub{color:var(--muted);font-size:13px;margin-top:4px}
.stats{display:flex;gap:16px;flex-wrap:wrap;margin-top:12px;font-size:13px}
.stat{background:var(--brand-bg);color:var(--brand);padding:4px 12px;border-radius:999px;font-weight:600}
.toolbar{margin-top:14px;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
#search{flex:1;min-width:220px;max-width:420px;padding:9px 14px;border:1px solid var(--line);border-radius:10px;font-size:14px;outline:none}
#search:focus{border-color:var(--brand)}
.fbtn{border:1px solid var(--line);background:#fff;padding:7px 14px;border-radius:999px;font-size:13px;cursor:pointer;color:var(--ink)}
.fbtn:hover{border-color:var(--brand)}
.fbtn.active{background:var(--brand);color:#fff;border-color:var(--brand)}
main{padding:24px 28px 60px;max-width:1280px;margin:0 auto}
.group{margin-bottom:34px}
.group h2{font-size:18px;font-weight:700;margin-bottom:14px;display:flex;align-items:baseline;gap:8px;scroll-margin-top:140px}
.group .cnt{font-size:12px;color:var(--muted);font-weight:500}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}
.card{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px;text-decoration:none;color:var(--ink);display:flex;flex-direction:column;gap:8px;transition:box-shadow .15s,border-color .15s}
.card:hover{box-shadow:0 6px 20px rgba(0,0,0,.06);border-color:#c7d2fe}
.card-top{display:flex;align-items:center;gap:8px}
.venue{font-size:11px;font-weight:600;color:var(--brand);background:var(--brand-bg);padding:3px 9px;border-radius:6px;letter-spacing:.2px}
.venue.v2{font-size:11px}
.card h3{font-size:15px;font-weight:600;line-height:1.4}
.card .en{font-size:12px;color:var(--muted)}
.meta{display:flex;gap:6px;flex-wrap:wrap}
.badge{font-size:11px;font-weight:600;padding:2px 8px;border-radius:6px}
.badge.read{background:#ecfdf5;color:#047857}
.badge.rep{background:#eef2ff;color:#4338ca}
.badge.tr{background:#f3f4f6;color:#6b7280}
.chips{display:flex;gap:6px;flex-wrap:wrap;margin-top:2px}
.chip{font-size:11px;color:#64748b;background:#f1f5f9;padding:2px 8px;border-radius:6px}
.utlist{list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:10px}
.utlist li{background:#fff;border:1px dashed var(--line);border-radius:10px;padding:12px 14px;font-size:13.5px;color:var(--muted);display:flex;align-items:center;gap:10px}
.footer{color:var(--muted);font-size:12px;text-align:center;padding:8px 0 40px}
@media(max-width:640px){header{padding:16px}.grid,.utlist{grid-template-columns:1fr}}
"""

    js = """
<script>
(function(){
  var cat='all';
  var cards=[].slice.call(document.querySelectorAll('.card,.utlist li'));
  var groups=[].slice.call(document.querySelectorAll('section.group'));
  function apply(){
    var q=(document.getElementById('search').value||'').toLowerCase();
    cards.forEach(function(c){
      var t=(c.getAttribute('data-title')||'').toLowerCase();
      var cs=(c.getAttribute('data-cats')||'').split(',');
      var okQ=!q||t.indexOf(q)>=0;
      var okC=cat==='all'||cs.indexOf(cat)>=0;
      c.style.display=(okQ&&okC)?'':'none';
    });
    groups.forEach(function(g){
      var vis=[].slice.call(g.querySelectorAll('.card,.utlist li')).some(function(c){return c.style.display!=='none';});
      g.style.display=vis?'':'none';
    });
  }
  document.getElementById('search').addEventListener('input',apply);
  [].slice.call(document.querySelectorAll('.fbtn')).forEach(function(b){
    b.addEventListener('click',function(){
      [].slice.call(document.querySelectorAll('.fbtn')).forEach(function(x){x.classList.remove('active');});
      b.classList.add('active');cat=b.getAttribute('data-cat');apply();
    });
  });
})();
</script>
"""

    filter_btns = ''.join('<button class="fbtn%s" data-cat="%s">%s</button>' % (' active' if c == 'all' else '', c, esc(label)) for c, label in [
        ('all', '全部'), ('张量', '张量'), ('锚点', '锚点'), ('图', '图'), ('深度', '深度'),
        ('对比', '对比'), ('扩散', '扩散'), ('子空间', '子空间'), ('谱', '谱'), ('综述', '综述'), ('矩阵分解', '矩阵分解'), ('其他', '其他')
    ])

    doc = """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>多视图聚类论文库 · 导航索引</title>
<style>%s</style>
</head>
<body>
<header>
  <h1>多视图聚类论文库</h1>
  <div class="sub">论文翻译与复现 · 阅读笔记导航索引</div>
  <div class="stats">
    <span class="stat">论文 %d 篇</span>
    <span class="stat">有笔记 %d 篇</span>
    <span class="stat">已精读 %d 篇</span>
    <span class="stat">已复现 %d 篇</span>
    <span class="stat">待翻译 %d 篇</span>
  </div>
  <div class="toolbar">
    <input id="search" type="text" placeholder="搜索标题 / 会议 / 关键词…">
    <span>%s</span>
  </div>
</header>
<main>
%s
<h2 style="font-size:18px;font-weight:700;margin-bottom:14px">未翻译（无笔记）</h2>
%s
%s
<div class="footer">点击卡片在新标签页打开对应阅读笔记 · 生成时间 %s</div>
</main>
%s
</body>
</html>
""" % (
        css,
        len(papers), len(translated), n_read, n_rep, len(untranslated),
        filter_btns,
        '\n'.join(cards_html),
        '\n'.join(untranslated_html),
        '\n'.join(ds_html),
        __import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M'),
        js,
    )

    with open(os.path.join(root, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(doc)

    # README.md
    md = ['# 多视图聚类论文库（导航索引）', '',
          '共 %d 篇论文，其中 %d 篇有阅读笔记（HTML）、%d 篇已精读（√）、%d 篇已复现。' % (len(papers), len(translated), n_read, n_rep), '',
          '👉 [**在线导航页（GitHub Pages）**](https://sinstar3.github.io/paper-notes/)', '',
          '> 本地仓库的 index.html 需用浏览器直接打开（GitHub 网页会把它当源码显示，不会渲染）。', '']
    for year in sorted(by_year(translated), reverse=True):
        md.append('## %s' % year)
        md.append('')
        for i in by_year(translated)[year]:
            title = i['zh'] or i['en']
            link = qurl(i['rel'])
            flags = ''.join([
                ' 🧪复现' if i['rep'] else '',
                ' ✅精读' if i['read'] else '',
                ' 📖翻译' if not i['rep'] and not i['read'] else '',
            ])
            md.append('- [%s](%s) · %s%s' % (title, link, i['venue'], flags))
        md.append('')
    with open(os.path.join(root, 'README.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(md))

    # 校验链接
    missing = [i['rel'] for i in translated if not os.path.isfile(os.path.join(root, i['rel'].replace('/', os.sep)))]
    print('== 统计 ==')
    print('论文总数:', len(papers), '| 有笔记:', len(translated), '| 已精读:', n_read, '| 已复现:', n_rep, '| 待翻译:', len(untranslated), '| 数据集:', len(datasets))
    print('生成文件: index.html, README.md')
    print('链接校验: 缺失', len(missing), '个', missing if missing else '')

if __name__ == '__main__':
    main()
