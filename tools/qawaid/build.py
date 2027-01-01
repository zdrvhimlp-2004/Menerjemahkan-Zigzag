# -*- coding: utf-8 -*-
"""Bangun halaman transkrip Arab Syarh al-Qawa'id al-Arba'.
   python3 tools/qawaid/build.py   (CSS & skrip disalin dari halaman Versi 2 Ilmu Lughah 3)"""
import os, re, html
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
DIR = os.path.join(ROOT, 'Data', 'Data Mengajar')
TPL = os.path.join(ROOT, 'Data', 'Data Lughoh per Semester', 'Semester 5 (Versi 2)', 'علم اللغة (3)', 'علم اللغة 3 (1 - 37).html')
PDF = 'شرح-متن-القواعد-الأربع-د.-عبدالعزيز-بن-ريس-الريس.pdf'
OUT = os.path.join(DIR, 'شرح متن القواعد الأربع لعبدالعزيز الريس (1 - 16).html')
AR = lambda n: str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))
MAXW = 8
INLINE = re.compile(r'\{[^}]*\}?|«[^»]*»?|\*\*.*?\*\*|\[[^\]]*\]\.?|[^\s{«*\[]+|\S')

def tokens(s):
    """-> [(kata, jenis)] ; jenis: '', 'q' ayat, 'h' hadits, 'b' tebal, 'ref'"""
    out = []
    for m in INLINE.finditer(s):
        t, glued = m.group(0), m.start() > 0 and not s[m.start() - 1].isspace()
        if t[0] == '{':
            ws, k = t.strip('{}').split(), 'q'
            ws[0] = '﴿' + ws[0]
            if t.endswith('}'): ws[-1] += '﴾'
        elif t[0] == '«': ws, k = t.split(), 'h'
        elif t.startswith('**'): ws, k = t.strip('*').split(), 'b'
        elif t[0] == '[': ws, k = [t], 'ref'
        else: ws, k = [t], ''
        if glued and out and re.fullmatch(r'[\)\.،:؛؟"»]+', t):
            out[-1][0] += t; continue
        if out and out[-1][0] in ('(', '"'):
            ws[0] = out.pop()[0] + ws[0]
        out += [[w, k] for w in ws]
    return out

def lines(toks):
    cur = []
    for i, t in enumerate(toks):
        cur.append(t)
        nxt = toks[i + 1] if i + 1 < len(toks) else None
        if nxt is None: break
        if nxt[1] == 'ref' or (len(toks) - i - 1) <= 2: continue
        end = re.search(r'[\.،:؛؟!]$', t[0])
        if (end and len(cur) >= 4) or len(cur) >= MAXW:
            yield cur; cur = []
    if cur: yield cur

def render(line):
    runs = []
    for w, k in line:
        if runs and runs[-1][0] == k: runs[-1][1].append(w)
        else: runs.append((k, [w]))
    out = []
    for k, ws in runs:
        t = html.escape(' '.join(ws), quote=False)
        t = re.sub(r'(https?://\S+)', r'<a href="\1" dir="ltr">\1</a>', t)
        out.append({'q': '<span class="q">%s</span>', 'h': '<span class="h">%s</span>', 'b': '<strong>%s</strong>',
                    'ref': '<span class="ref">%s</span>'}.get(k, '%s') % t)
    return ' '.join(out)

def ayat(x): return '<div class="ayat"><p class="ar" lang="ar">%s</p></div>' % x

body, toc, page = [], [], 0
def marker():
    return ('<div class="hal" id="hal-%d" data-kitab="%d"><span dir="ltr">Hlm. %d</span>'
            '<button type="button" class="hal__pdf" data-pdf="%d" title="PDF"><i class="fa-solid fa-file-pdf"></i> PDF</button></div>') % (page, page, page, page + 2)
for raw in open(os.path.join(HERE, 'data.txt'), encoding='utf-8'):
    s = raw.strip()
    if not s: continue
    if s.startswith('==='):
        if page: body.append(marker())          # penanda di akhir halaman, seperti nomor di kitab
        page = int(s.split()[1]); continue
    kind, rest = s.split(' ', 1)
    if kind in ('##', '###'):
        hid, title = [x.strip() for x in rest.split('|')]
        if kind == '##':
            toc.append([hid, title, page, []])
            body.append('<header class="bab" id="%s"><h2 class="bab__ar" lang="ar">%s</h2></header>' % (hid, title))
        else:
            toc[-1][3].append((hid, title, page))
            body.append('<h3 class="sub" id="%s" lang="ar">%s</h3>' % (hid, title))
        continue
    inner = ''.join(ayat(render(l)) for l in lines(tokens(rest)))
    cls = {'p:': 'blk blk-p', 'li:': 'blk blk-li', 'matn:': 'blk blk-nz', 'fn:': 'blk blk-fn', 'c:': 'blk blk-c'}[kind]
    body.append('<div class="%s">%s</div>' % (cls, inner))
body.append(marker())

items = []
for i, (hid, title, pg, subs) in enumerate(toc, 1):
    li = ''.join('<li><a href="#%s"><span class="toc__a" lang="ar">%s</span><span class="toc__ref">Hlm. %d</span></a></li>' % x for x in subs)
    items.append('<li class="toc__bab"><details><summary><span class="toc__no">%d.</span><a class="toc__ar" lang="ar" href="#%s">%s</a>'
                 '<span class="toc__meta">Hlm. %d</span></summary>\n%s</details></li>' % (i, hid, title, pg, '<div class="toc__sec"><ol>%s</ol></div>' % li if li else ''))

tpl = open(TPL, encoding='utf-8').read()
head = tpl[:tpl.index('<section class="isi">')].replace('../../../../assets/', '../../assets/')
head = re.sub(r'<title>.*?</title>', '<title>شرح القواعد الأربع — النص العربي</title>', head)
head = head.replace('</style>', '  .blk-c { text-align: center; }\n  .blk-fn { border-top: 1px solid var(--border); margin-top: 1.2rem; }\n'
                    '  .blk-fn .ayat .ar { font-size: clamp(1.1rem, 0.9rem + 1vw, 1.45rem); color: var(--muted); }\n'
                    '  .ayat .ar a { font-size: 0.6em; overflow-wrap: anywhere; color: var(--muted); }\n</style>', 1)
tail = tpl[tpl.index('<button type="button" id="btn-legend"'):].replace('../../../../assets/', '../../assets/')
tail = tail.replace('src:"علم اللغة 3.pdf"', 'src:"%s"' % PDF)
sw = lambda c, t: '<li><span class="sw %s" lang="ar">%s</span></li>' % (c, t)
legend = ''.join([sw('sw--isi', 'الشَّرْحُ'), sw('sw--nz', 'الْمَتْنُ'), sw('q', 'آيَةٌ'), sw('h', 'حَدِيثٌ'), sw('sw--isi', '<strong>عُنْوَانٌ</strong>')])
page_html = head + '''<section class="isi">
  <div class="isi__wrap">
    <h1 class="isi__judul">شَرْحُ الْقَوَاعِدِ الْأَرْبَعِ</h1>
    <p class="isi__ket" lang="ar">إِعْدَادُ فَضِيلَةِ الشَّيْخِ د. عَبْدِ الْعَزِيزِ الرَّيِّسِ · النَّصُّ الْعَرَبِيُّ فَقَطْ (%s صَفْحَةً بِحَسَبِ أَرْقَامِ الصَّفَحَاتِ فِي الْأَصْلِ)</p>

    <dialog id="legend-modal" class="modal" aria-label="دليل الألوان">
      <button type="button" class="modal__close" data-close aria-label="إغلاق">&times;</button>
      <section class="legend" aria-label="دليل الألوان">
        <h2 class="legend__judul" lang="ar">دَلِيلُ الْأَلْوَانِ</h2>
        <ul>%s</ul>
      </section>
    </dialog>
    <dialog id="fihris-modal" class="modal modal--wide" aria-label="الفهرس">
      <button type="button" class="modal__close" data-close aria-label="إغلاق">&times;</button>
      <nav class="daftar-isi" id="fihris" aria-label="Fihris">
        <div class="daftar-isi__head">
          <h2 class="daftar-isi__judul"><span lang="ar">الْفِهْرِسُ</span></h2>
          <button type="button" class="toc__btn" id="toc-toggle" data-open="0">فتح الكل</button>
        </div>
<ol class="toc">
%s
</ol>
      </nav>
    </dialog>
%s
  </div>
</section>

''' % (AR(page), legend, '\n'.join(items), '\n'.join(body)) + tail
open(OUT, 'w', encoding='utf-8').write(page_html)
print(page, 'halaman,', len(toc), 'bab,', page_html.count('class="ayat"'), 'baris')
