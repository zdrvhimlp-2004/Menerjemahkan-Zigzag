# -*- coding: utf-8 -*-
"""Halaman transkrip Arab al-Adzkar wal-Adab (Mutun Thalibil 'Ilm, Mustawa 1).
   python3 tools/mutun/build_mustawa1.py    (perlu: pymupdf, fonttools)"""
import os, re, sys, html, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from decode import Book
from ayat_mustawa1 import AYAT
from halaman import tulis
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
DIR = os.path.join(ROOT, 'Data', 'Data Mengajar')
PDF = 'الأذكار والآداب - المستوى الأول.pdf'
TPL = os.path.join(ROOT, 'Data', 'Data Lughoh per Semester', 'Semester 5 (Versi 2)', 'علم اللغة (3)', 'علم اللغة 3 (1 - 37).html')
FIRST, LAST, SKIP = 7, 268, {10}        # halaman PDF berisi; 10 = halaman kode QR rekaman
OUT = os.path.join(DIR, 'الأذكار والآداب - المستوى الأول (%d - %d).html' % (FIRST - 2, LAST - 2))
AR = lambda n: str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))

# salah baca huruf (hamzah/harakat bergeser), dibetulkan menurut gambar halaman
BETUL = {
 16: [('مَلَا', 'مَلَأٍ')], 44: [('المَلَِأ', 'المَلَأِ')], 158: [('النَّبِيَُّ', 'النَّبِيُّ')],
 191: [('لِيَبْدَا', 'لِيَبْدَأِ')], 226: [('امَْرِئٍ', 'امْرِئٍ')], 235: [('سِبَابَُ', 'سِبَابُ')],
 260: [('إِلًَّا', 'إِلَّا')], 261: [('ﷺ:َ', 'ﷺ:')],
}
def betul(p, x):
    for a, b in BETUL.get(p, []):
        x = x.replace(unicodedata.normalize('NFC', a), unicodedata.normalize('NFC', b))
    return x.replace('الِإ', 'الإِ').replace('شُرِ عَ', 'شُرِعَ')

book = Book(os.path.join(DIR, PDF))
body, cats, blk = [], [], None          # cats = [id, judul, hlm, [sub]]

def flush():
    global blk
    if blk and blk[1]:
        body.append('<div class="blk %s">%s</div>' % (blk[0], ''.join(blk[1])))
    blk = None

def add(kind, h, new=False):
    global blk
    if new or not blk or blk[0] != kind:
        flush(); blk = [kind, []]
    blk[1].append('<div class="ayat"><p class="ar" lang="ar">%s</p></div>' % h)

def render(rich, quran):
    h = html.escape(rich, quote=False)
    h = re.sub('§', lambda m: '\x03%s\x04' % quran.pop(0), h)
    h = h.replace('\x01', '<span class="mr">').replace('\x02', '</span>')
    return h.replace('\x03', '<span class="q">').replace('\x04', '</span>')

for p in range(FIRST, LAST + 1):
    if p in SKIP: continue
    lines, _ = book.lines(p - 1)
    quran = list(AYAT.get(p, []))
    lines = [l for l in lines if l['y'] > 42]          # buang judul lari + nomor halaman
    lines = [l for l in lines if l['text'].strip() not in ('ءِ', 'ءٍ ءٍ')]
    for l in lines:
        l['text'], l['rich'] = betul(p, l['text']), betul(p, l['rich'])
    i, prev_y, num = 0, None, None
    while i < len(lines):
        l = lines[i]; t = l['text'].strip(); size = l['size']
        if re.fullmatch(r'\[[٠-٩]+\]', t):
            num = t; i += 1; continue
        if size > 15 and not t.startswith('❖'):        # judul (bisa dua baris)
            j, parts = i, []
            while j < len(lines) and lines[j]['size'] > 15 and not lines[j]['text'].startswith('❖'):
                parts.append(lines[j]['text'].strip()); j += 1
            title = re.sub(r'\s+', ' ', ' '.join(parts))
            flush()
            if size > 25:
                if not cats or cats[-1][1] != title:
                    cats.append(['k%d' % (len(cats) + 1), title, p - 2, []])
                    body.append('<header class="bab" id="%s"><h2 class="bab__ar" lang="ar">%s</h2></header>' % (cats[-1][0], html.escape(title)))
            else:
                if not cats:
                    cats.append(['k1', title, p - 2, []])
                    body.append('<header class="bab" id="k1"><h2 class="bab__ar" lang="ar">%s</h2></header>' % html.escape(title))
                sid = 'h%d' % p
                label = '%s %s' % (num, title) if num else title
                cats[-1][3].append((sid, label, p - 2))
                body.append('<h3 class="sub" id="%s" lang="ar">%s</h3>' % (sid, html.escape(label)))
            i, num, prev_y = j, None, None
            continue
        h = render(l['rich'], quran)
        if t.startswith('❖'): add('blk-c', h, True); flush()
        elif size < 10: add('blk-fn', h, re.match(r'\([١]\)', t) is not None)
        else:
            new = bool(re.match(r'[٠-٩]+ -', t)) or (prev_y is not None and l['y'] - prev_y > 23)
            add('blk-p', h, new); prev_y = l['y']
        if p == FIRST and i == 0 and not cats:
            flush()
        i += 1
    assert not quran, (p, quran)
    flush()
    body.append('<div class="hal" id="hal-%d" data-kitab="%d"><span><i class="hal__t">Hlm. </i>%d</span>'
                '<button type="button" class="hal__pdf" data-pdf="%d" aria-label="Lihat PDF asli" title="Lihat PDF asli"></button></div>' % (p - 2, p - 2, p - 2, p))
    if p == FIRST:                                      # judul "المقدمة" ada di gambar hiasan
        cats.append(['muqaddimah', 'المُقَدِّمَةُ', p - 2, []])
        body.insert(0, '<header class="bab" id="muqaddimah"><h2 class="bab__ar" lang="ar">المُقَدِّمَةُ</h2></header>')

page = tulis(OUT, PDF, ('الأَذْكَارُ وَالآدَابُ', 'الأذكار والآداب'),
             'جَمَعَ وَرَتَّبَ د. عَبْدُ المُحْسِنِ بْنُ مُحَمَّدٍ القَاسِمِ · المُسْتَوَى الأَوَّلُ · النَّصُّ العَرَبِيُّ (ص %s - %s)' % (AR(FIRST - 2), AR(LAST - 2)),
             [('sw--isi', 'النَّصُّ'), ('mr', 'الحَدِيثُ'), ('q', 'آيَةٌ')], cats, body)
print(len(cats), 'kelompok', sum(len(c[3]) for c in cats), 'bab', page.count('class="ayat"'), 'baris')
print([c[1] for c in cats])
left = re.findall('[§\x01\x02]', page); print('sisa tanda:', len(left), 'ayat:', page.count('class="q"'))
