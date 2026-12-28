# -*- coding: utf-8 -*-
r"""
论文整理自动任务（每两周运行一次）。

功能：
  1. 扫描两个来源目录里的 *.pdf：
       - D:\Datas\xwechat_files\wxid_zk73frbjmuhi22_a670\msg\file
       - E:\Paper\文献（其根目录下散落的 PDF；以及各主题目录下待规范/待去重的）
  2. 对来源里的新 PDF：判定主题分类（关键词规则，匹配不到归 其他），移动到 E:\Paper\文献\<主题>\
     分类目录不存在则新建。
  3. 规范命名：从首页/文件名提取年份与期刊，补【年-刊】前缀（已有前缀的不动）。
  4. 去重：
       - 同 MD5（字节完全相同）→ 保留一份
       - 可提取文本完全一致（仅下载时间戳/内嵌资源不同的重复）→ 保留一份
       - 同名同题但为 预印本/作者版 与 正式版：删除预印本，保留正式版
  5. 记录日志到 _scheduler_logs\ 。

运行：python classify_weekly.py            （正常执行）
      python classify_weekly.py --dry-run  （只报告不执行）
"""
import os, re, sys, stat, hashlib, shutil, subprocess, datetime, json, unicodedata

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

DEST = r'E:\Paper\文献'
WX = r'D:\Datas\xwechat_files\wxid_zk73frbjmuhi22_a670\msg\file'
LOGDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_scheduler_logs')
DRY = '--dry-run' in sys.argv

# ---- 主题分类关键词（按顺序，先匹配先得；匹配不到 → 其他） ----
CAT_RULES = [
    ('联邦学习', ['federated', 'fed-', 'fed ', 'fl ', 'privacy-preserving', 'federated learning', '联邦']),
    ('强化学习', ['reinforcement', 'q-learning', 'policy gradient', 'dqn', '强化学习']),
    ('时间序列', ['time series', 'temporal', 'forecasting', 'traffic prediction', 'time-series', '序列预测']),
    ('目标检测', ['object detection', 'detector', 'yolo', 'ssd', 'small object detection', '目标检测']),
    ('特征提取', ['feature selection', 'feature extraction', 'feature engineering', 'representation learning', '特征选择']),
    ('图像处理', ['image denoising', 'image restoration', 'super-resolution', 'image segmentation', 'remote sensing image', 'cloud removal', 'hyperspectral', '图像去噪']),
    ('光热发电', ['solar power', 'sunlight', 'heliostat', '光热']),
    ('优化算法', ['genetic algorithm', 'optimization algorithm', 'simulated annealing', '优化算法']),
    ('深度学习', ['deep learning', 'neural network', 'transformer', 'cnn', '深度学习']),
    ('迁移学习', ['transfer learning', 'transfer', '迁移学习']),
    ('自监督学习', ['self-supervised', 'contrastive learning', '自监督']),
    ('监督学习', ['supervised learning', 'classification', '监督学习']),
    ('聚类', ['clustering', 'cluster', 'multi-view', 'multiview', 'subspace clustering', 'spectral clustering', '聚类']),
]
FALLBACK_CAT = '其他'

# ---- 非论文 PDF 识别（简历、成绩单、通知、试卷、报名表等）----
NONPAPER_KW = ['简历', 'resume', 'curriculum vitae', '成绩', '成绩单', '培养方案', '奖学金', '评审管理办法',
               '通知', '通知单', '招聘', '投递', '报名', '复试', '推免', '调档', '档案', '校园网', '网络故障',
               '宽带', '数模', '考研', '模拟测试', '位次', '获奖', '获奖', '教学档案', '志愿者', '结题报告',
               '实施方案', '使用规定', '说明（老师', '教材', '课程表', '作息', '教务', '函', '申请表',
               '模型与算法基础', '讲义', '课件', '真题', '习题', '答案']
# 论文型 PDF 的判定：首页/正文 或 文件名 必须出现学术特征
ACADEMIC_KW = ['abstract', 'introduction', 'conclusion', 'references', 'methodology', 'experiments', 'algorithm',
               'clustering', 'federated', 'reinforcement', 'transformer', 'neural', 'machine learning', 'deep learning',
               'ieee', 'doi', 'proceedings', 'journal', 'arxiv', 'subspace', 'optimization', 'classification',
               '摘要', '关键词', '论文', '参考文献', '引言', '实验', '算法', '模型', '定理', '证明', '聚类', '学习',
               '研究', '方法', 'theorem', 'lemma', 'dataset', 'baseline', 'loss function', 'matching', 'attention']

# 已有主题目录（用于把新论文归位；未列出的建新目录）
EXISTING_CATS = ['聚类', '联邦学习', '特征提取', '强化学习', '时间序列', '图像处理',
                 '优化算法', '光热发电', '深度学习', '自监督学习', '迁移学习', '监督学习',
                 '目标检测', '组会', '其他']


def clear_ro(p):
    try:
        os.chmod(p, stat.S_IWRITE)
    except OSError:
        pass


def md5(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def pdftext(p):
    try:
        r = subprocess.run(['pdftotext', '-q', p, '-'],
                           capture_output=True, text=True, encoding='utf-8', errors='replace')
        return r.stdout
    except Exception:
        return ''


def norm_text(t):
    return re.sub(r'[^a-z0-9\u4e00-\u9fff]', '', t.lower())


def board_text(p):
    """取首页文本用。"""
    try:
        r = subprocess.run(['pdftotext', '-f', '1', '-l', '1', '-q', p, '-'],
                           capture_output=True, text=True, encoding='utf-8', errors='replace')
        return ' '.join(r.stdout.split())
    except Exception:
        return ''


def is_paper(fname, first_text):
    """判断这份 PDF 是否为论文型（排除简历/成绩单/通知等）。"""
    low = fname.lower()
    for kw in NONPAPER_KW:
        if kw.lower() in low:
            return False
    t = first_text.lower()
    score = sum(1 for kw in ACADEMIC_KW if kw in t)
    return score >= 2


def classify(name, first_text):
    low = (name + ' ' + first_text).lower()
    for cat, kws in CAT_RULES:
        for kw in kws:
            if kw in low:
                return cat
    return FALLBACK_CAT


# ---------- 规范化命名：前缀 ----------
JOURNALS = {
    'TPAMI': r'TRANSACTIONS ON PATTERN ANALYSIS AND MACHINE INTELLIGENCE|Pattern Analysis and Machine Intelligence',
    'TKDE': r'TRANSACTIONS ON KNOWLEDGE AND DATA ENGINEERING|Knowledge and Data Engineering',
    'TNNLS': r'TRANSACTIONS ON NEURAL NETWORKS AND LEARNING SYSTEMS|Neural Networks and Learning Systems',
    'TCSVT': r'TRANSACTIONS ON CIRCUITS AND SYSTEMS FOR VIDEO TECHNOLOGY|Circuits and Systems for Video Technology',
    'TIP': r'TRANSACTIONS ON IMAGE PROCESSING',
    'TMM': r'TRANSACTIONS ON MULTIMEDIA',
    'TGRS': r'TRANSACTIONS ON GEOSCIENCE AND REMOTE SENSING',
    'TFUZZ': r'TRANSACTIONS ON FUZZY SYSTEMS',
    'TCC': r'TRANSACTIONS ON CLOUD COMPUTING',
    'ICLR': r'ICLR',
    'ICML': r'ICML',
    'CVPR': r'CVPR',
    'NeurIPS': r'NeurIPS',
    'AAAI': r'AAAI',
    'IJCAI': r'IJCAI',
    'Pattern Recognition': r'Pattern Recognition',
    'Neurocomputing': r'Neurocomputing',
    'Information Fusion': r'Information Fusion',
    'Neural Networks': r'Neural Networks',
    'Signal Processing': r'Signal Processing',
    'Remote Sens': r'Remote Sens',
    'arXiv': r'arXiv',
}


def guess_prefix(p, base):
    """若文件名没有【...】前缀，尝试从首页推断 【年份-期刊】；返回 (prefix, year, journal) 或 None。"""
    if re.match(r'^【\d{4}-', base):
        return None
    bt = board_text(p)
    t = ' '.join(bt.split())
    # 年份
    yr = None
    m = re.search(r'(?:VOL\.\s*\d+[^,]*,\s*NO\.\s*\d+[^,]*,|VOL\s*\d+[,，]?\s*)(?:[A-Z]+ \d{1,2},?\s*)?(20\d\d)', t)
    if m: yr = m.group(1)
    if not yr:
        m = re.search(r'(20\d\d)[,，]?[ ]*(?:第|期|卷)|(20\d\d)\s*\(\d{4}\)\s*\d+', t)
        if m: yr = m.group(1)
    if not yr:
        m = re.search(r'(20\d\d)', t)
        if m: yr = m.group(1)
    if not yr:
        return None
    jr = None
    for name, pat in JOURNALS.items():
        if re.search(pat, t, re.I):
            jr = name
            break
    if not jr:
        return None
    return '【%s-%s】' % (yr, jr)


# ---------- 去重 ----------
def is_published(t):
    """首页看起来是正式版（非预印/作者版）。"""
    if 'accepted for inclusion' in t.lower() or 'author\'s version which has not been' in t.lower():
        return False
    # 有期卷页 或 DOI 正式
    if re.search(r'VOL\.\s*\d+[\s,]*NO\.\s*\d+', t):
        return True
    if 'journal pre-proof' in t.lower():
        return False
    if re.search(r'IEEE TRANSACTIONS ON .*?201\d|20\d\d', t) and ('IEEE' in t.upper()):
        return True
    return False


def is_preprint(t):
    tl = t.lower()
    return ('arxiv:' in tl) or ('preprint' in tl) or ('accepted' in tl and 'author' in tl) or ('author\'s version' in tl)


def pick_keeper(group):
    """同题多份里选保留哪一份；返回 index。优先正式版 > 非预印 > 最大的。"""
    best = 0
    best_score = (-1, -1)
    for i, p in enumerate(group):
        t = board_text(p)
        pub = 1 if is_published(t) else 0
        pre = 0 if is_preprint(t) else 1
        sz = os.path.getsize(p)
        score = (pub, pre, sz)
        if score > best_score:
            best_score, best = score, i
    return best


def main():
    os.makedirs(LOGDIR, exist_ok=True)
    ts = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    log = []
    def L(msg):
        log.append(msg); print(msg)

    L('===== 论文整理任务 %s%s =====' % (ts, ' (dry-run)' if DRY else ''))

    # 阶段 A：从微信来源取新 PDF
    moved = 0
    if os.path.isdir(WX):
        for dp, dn, fn in os.walk(WX):
            for f in fn:
                if not f.lower().endswith('.pdf'):
                    continue
                src = os.path.join(dp, f)
                try:
                    first = board_text(src)
                    if not is_paper(f, first):
                        L('非论文，跳过: %s' % f)
                        continue
                    cat = classify(f, first)
                    d = os.path.join(DEST, cat)
                    os.makedirs(d, exist_ok=True)
                    target = os.path.join(d, f)
                    # 源是否已存在同样内容（md5）
                    if os.path.exists(target) and md5(src) == md5(target):
                        L('微信源与库中相同，删源: %s' % f)
                        if not DRY:
                            clear_ro(src); os.remove(src)
                        continue
                    newname = f
                    pref = guess_prefix(src, f)
                    if pref:
                        newname = pref + f
                    if not DRY:
                        if os.path.exists(os.path.join(d, newname)):
                            stem, ext = os.path.splitext(newname); i = 1
                            while os.path.exists(os.path.join(d, stem + ' (%d)' % i + ext)):
                                i += 1
                            newname = stem + ' (%d)' % i + ext
                        shutil.copy2(src, os.path.join(d, newname))
                        clear_ro(src); os.remove(src)
                    L('新论文 -> [%s] %s' % (cat, newname))
                    moved += 1
                except Exception as e:
                    L('处理失败 %s: %r' % (f, e))

    # 阶段 B：扫描库内无前缀的英文 PDF → 补前缀
    added_pref = 0
    for dp, dn, fn in os.walk(DEST):
        for f in fn:
            if not f.lower().endswith('.pdf'):
                continue
            if re.match(r'^【\d{4}-', f):
                continue
            if re.search(r'[\u4e00-\u9fff]', f):
                continue  # 中文论文不强制前缀
            p = os.path.join(dp, f)
            pref = guess_prefix(p, f)
            if pref:
                L('补前缀: %s -> %s' % (f, pref + f))
                if not DRY:
                    newp = os.path.join(dp, pref + f)
                    if os.path.exists(newp):
                        stem, ext = os.path.splitext(pref + f); i = 1
                        while os.path.exists(os.path.join(dp, stem + ' (%d)' % i + ext)):
                            i += 1
                        newp = os.path.join(dp, stem + ' (%d)' % i + ext)
                    clear_ro(p); os.rename(p, newp)
                added_pref += 1

    # 阶段 C：去重（MD5）——同 MD5 保留一份（优先非根目录/更具体目录）
    allpdf = []
    for dp, dn, fn in os.walk(DEST):
        for f in fn:
            if f.lower().endswith('.pdf'):
                allpdf.append(os.path.join(dp, f))
    hmap = {}
    for p in allpdf:
        try: hmap.setdefault(md5(p), []).append(p)
        except Exception: pass
    dup_md5 = 0
    for h, ps in hmap.items():
        if len(ps) > 1:
            ps.sort(key=lambda x: (-len(x.split(os.sep)), x))
            keep = ps[0]
            for p in ps[1:]:
                L('MD5重复删除: %s (保留 %s)' % (p, keep))
                if not DRY:
                    clear_ro(p); os.remove(p)
                dup_md5 += 1

    # 阶段 D：去重（文本一致）
    allpdf = []
    for dp, dn, fn in os.walk(DEST):
        for f in fn:
            if f.lower().endswith('.pdf'):
                allpdf.append(os.path.join(dp, f))
    tmap = {}
    for p in allpdf:
        try: tmap.setdefault(norm_text(pdftext(p)), []).append(p)
        except Exception: pass
    dup_txt = 0
    for h, ps in tmap.items():
        if len(ps) > 1:
            ps.sort(key=lambda x: (-len(x.split(os.sep)), x))
            keep = ps[0]
            for p in ps[1:]:
                L('文本重复删除: %s (保留 %s)' % (p, keep))
                if not DRY:
                    clear_ro(p); os.remove(p)
                dup_txt += 1

    # 阶段 E：同题（去前缀后同名）异内容 → 删预印本/作者版，保留正式版
    bybase = {}
    for p in allpdf:
        if not os.path.exists(p):
            continue
        b = os.path.basename(p)
        key = re.sub(r'^【\d{4}-([^】]*)】', '', b)
        if os.path.exists(p):
            bybase.setdefault(key, []).append(p)
    del_preprint = 0
    for key, ps in bybase.items():
        if len(ps) > 1:
            k = pick_keeper(ps)
            for i, p in enumerate(ps):
                if i == k:
                    continue
                if is_preprint(board_text(p)) and is_published(board_text(ps[k])):
                    L('删除预印本/作者版: %s (保留 %s)' % (p, ps[k]))
                    if not DRY:
                        clear_ro(p); os.remove(p)
                    del_preprint += 1

    L('===== 完成: 新增移入=%d 补前缀=%d MD5去重=%d 文本去重=%d 删预印本=%d ====='
      % (moved, added_pref, dup_md5, dup_txt, del_preprint))
    with open(os.path.join(LOGDIR, 'run_%s.log' % ts), 'w', encoding='utf-8') as f:
        f.write('\n'.join(log))


if __name__ == '__main__':
    main()
