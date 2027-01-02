# -*- coding: utf-8 -*-
"""Kerangka halaman transkrip (CSS & skrip disalin dari halaman Versi 2 Ilmu Lughah 3)."""
import os, re, html
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
DIR = os.path.join(ROOT, 'Data', 'Data Mengajar')
TPL = os.path.join(ROOT, 'Data', 'Data Lughoh per Semester', 'Semester 5 (Versi 2)', 'علم اللغة (3)', 'علم اللغة 3 (1 - 37).html')
AR = lambda n: str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))

def penanda(hlm, pdf):
    # chip kedua berbunyi "Hlm. PDF N"; halaman.js membaca angka terakhir, jadi halaman kitab ditaruh tersembunyi di belakang
    return ('<div class="hal" id="hal-%d" data-kitab="%d"><span><i class="hal__t">Hlm. </i>%d<i class="hal__t"> · %d</i></span>'
            '<button type="button" class="hal__pdf" data-pdf="%d" aria-label="Lihat PDF asli" title="Lihat PDF asli"></button></div>' % (hlm, hlm, pdf, hlm, pdf))

def bab(cid, judul):
    return '<header class="bab" id="%s"><h2 class="bab__ar" lang="ar">%s</h2></header>' % (cid, html.escape(judul))

def tulis(out, pdf, judul, ket, legenda, cats, body):
    """cats = [id, judul, hlm, [(id, judul, hlm)]]"""
    items = []
    for i, (cid, title, pg, subs) in enumerate(cats, 1):
        li = ''.join('<li><a href="#%s"><span class="toc__a" lang="ar">%s</span><span class="toc__ref">Hlm. %d</span></a></li>' % (a, html.escape(b), c) for a, b, c in subs)
        items.append('<li class="toc__bab"><details><summary><span class="toc__no">%d.</span><a class="toc__ar" lang="ar" href="#%s">%s</a>'
                     '<span class="toc__meta">Hlm. %d</span></summary>\n%s</details></li>' % (i, cid, html.escape(title), pg, '<div class="toc__sec"><ul>%s</ul></div>' % li if li else ''))
    tpl = open(TPL, encoding='utf-8').read()
    head = tpl[:tpl.index('<section class="isi">')].replace('../../../../assets/', '../../assets/')
    head = re.sub(r'<title>.*?</title>', '<title>%s — النص العربي</title>' % judul[1], head)
    head = head.replace('</style>', '''  .blk-c { text-align: center; }
  .blk-fn { border-top: 1px solid var(--border); margin-top: 1.2rem; }
  .blk-fn .ayat .ar { font-size: clamp(1.05rem, 0.9rem + 0.9vw, 1.35rem); color: var(--muted); }
  .blk-fn + .blk-fn { border-top: none; margin-top: 0; }
  .ayat .ar .mr, .legend .mr { color: var(--c); }
</style>''', 1)
    tail = tpl[tpl.index('<button type="button" id="btn-legend"'):].replace('../../../../assets/', '../../assets/')
    tail = tail.replace('src:"علم اللغة 3.pdf"', 'src:"%s"' % pdf)
    page = head + '''<section class="isi">
  <div class="isi__wrap">
    <h1 class="isi__judul">%s</h1>
    <p class="isi__ket" lang="ar">%s</p>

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

''' % (judul[0], ket, ''.join('<li><span class="sw %s" lang="ar">%s</span></li>' % l for l in legenda), '\n'.join(items), '\n'.join(body)) + tail
    open(out, 'w', encoding='utf-8').write(page)
    return page
