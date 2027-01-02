# -*- coding: utf-8 -*-
"""Halaman transkrip Arab Mutun Thalibil 'Ilm, Mustawa 2.
   python3 tools/mutun/build_mustawa2.py    (perlu: pymupdf, fonttools)"""
import os, re, sys, html, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from decode import Book
from glyph_mustawa2 import EXTRA
from ayat_mustawa2 import AYAT
from halaman import DIR, AR, penanda, bab, tulis

PDF = 'متون طالب العلم - المستوى الثاني.pdf'
REF = os.path.join(DIR, 'الأذكار والآداب - المستوى الأول.pdf')
FIRST, LAST = 7, 165
SKIP = {19, 59, 79, 95}                 # halaman kode QR rekaman
# halaman judul berupa gambar, jadi judulnya ditulis di sini: halaman PDF -> (id, judul)
MATN = {13: ('thalatha', 'ثَلَاثَةُ الأُصُولِ'), 53: ('qawaid', 'القَوَاعِدُ الأَرْبَعُ'), 73: ('nawaqid', 'نَوَاقِضُ الإِسْلَامِ'),
        87: ('arbain', 'الأَرْبَعُونَ'), 153: ('ziyadah', 'زِيَادَةُ ابْنِ رَجَبٍ الحَنْبَلِيِّ')}
NUSAKH = {15, 55, 75, 89}               # awal daftar naskah (judulnya gambar)
BASMALAH = {21, 61, 81}                 # basmalah berupa gambar
OUT = os.path.join(DIR, 'متون طالب العلم - المستوى الثاني (%d - %d).html' % (FIRST - 2, LAST - 2))

book = Book(os.path.join(DIR, PDF), ref=REF, extra=EXTRA)
body, cats, blk = [], [], None          # cats = [id, judul, hlm, [sub]]
SAMBUNG = '[\\s*\x01\x02]*'

def flush():
    global blk
    if blk:
        out = []
        for raw in blk[1]:
            h = html.escape(raw, quote=False)
            h = re.sub('§(?:%s§)*' % SAMBUNG, lambda m: '\x03%s\x04' % quran.pop(0), h)
            opened = h.count('\x01') - h.count('\x02')          # warna merah yang terpotong saat digabung
            h = h.replace('\x01', '<span class="mr">').replace('\x02', '</span>') + '</span>' * max(opened, 0)
            h = h.replace('\x03', '<span class="q">').replace('\x04', '</span>')
            out.append('<div class="ayat"><p class="ar" lang="ar">%s</p></div>' % h)
        body.append('<div class="blk %s">%s</div>' % (blk[0], ''.join(out)))
    blk = None

def add(kind, raw, new=False):
    """baris ayat yang terpotong di beberapa baris PDF digabung jadi satu"""
    global blk
    if blk and blk[0] == kind and re.search('§%s$' % SAMBUNG, blk[1][-1]) and re.match('%s§' % SAMBUNG, raw):
        blk[1][-1] += ' ' + raw; return
    if new or not blk or blk[0] != kind:
        flush(); blk = [kind, []]
    blk[1].append(raw)

def sub(sid, label, hlm):
    flush()
    cats[-1][3].append((sid, label, hlm))
    body.append('<h3 class="sub" id="%s" lang="ar">%s</h3>' % (sid, html.escape(label)))

quran = []
for p in range(FIRST, LAST + 1):
    if p == FIRST:
        cats.append(['muqaddimah', 'المُقَدِّمَةُ', p - 2, []]); body.append(bab('muqaddimah', 'المُقَدِّمَةُ'))
    if p in MATN:
        cid, title = MATN[p]
        cats.append([cid, title, p - 2, []]); body.append(bab(cid, title))
    if p in SKIP: continue
    lines, _ = book.lines(p - 1)
    lines = [l for l in lines if l['y'] > 42]          # buang judul lari + nomor halaman
    if not lines: continue
    quran = list(AYAT.get(p, []))
    if p in NUSAKH: sub('h%d' % p, 'النُّسَخُ المُعْتَمَدَةُ فِي التَّحْقِيقِ', p - 2)
    if p in BASMALAH: add('blk-c', 'بِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيمِ', True); flush()
    i, prev_y = 0, None
    while i < len(lines):
        l = lines[i]; t = l['text'].strip()
        head = lambda l: 16.5 < l['size'] < 19.5 and '§' not in l['text'] and not l['text'].startswith('❖') and l['color'].startswith('(0.92')
        if head(l):
            j, parts = i, []
            while j < len(lines) and head(lines[j]):
                parts.append(lines[j]['text'].strip()); j += 1
            sub('h%d-%d' % (p, i), ' '.join(parts), p - 2)
            i, prev_y = j, None
            continue
        if t.startswith('❖'): add('blk-c', l['rich'], True); flush()
        elif l['size'] < 11: add('blk-fn', l['rich'])
        else:
            new = bool(re.match(r'([٠-٩]+ -|\*)', t)) or (prev_y is not None and l['y'] - prev_y > 21)
            add('blk-p', l['rich'], new); prev_y = l['y']
        i += 1
    flush()
    assert not quran, ('ayat tersisa', p, quran)
    body.append(penanda(p - 2, p))

page = tulis(OUT, PDF, ('مُتُونُ طَالِبِ العِلْمِ', 'متون طالب العلم ٢'),
             'جَمَعَ وَرَتَّبَ د. عَبْدُ المُحْسِنِ بْنُ مُحَمَّدٍ القَاسِمِ · المُسْتَوَى الثَّانِي · النَّصُّ العَرَبِيُّ (ص %s - %s)' % (AR(FIRST - 2), AR(LAST - 2)),
             [('sw--isi', 'النَّصُّ'), ('mr', 'المَطْبُوعُ بِالأَحْمَرِ'), ('q', 'آيَةٌ')], cats, body)
print(len(cats), 'kelompok', sum(len(c[3]) for c in cats), 'bab', page.count('class="ayat"'), 'baris', page.count('class="q"'), 'ayat')
print([(c[1], len(c[3])) for c in cats]); print('sisa tanda:', len(re.findall('[§\x01\x02\x03\x04]', page)))
