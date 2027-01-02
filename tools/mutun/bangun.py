# -*- coding: utf-8 -*-
"""Perakit halaman transkrip Mutun Thalibil 'Ilm Mustawa 2 ke atas (dipakai build_mustawaN.py)."""
import os, re, html
from decode import Book
from halaman import DIR, AR, penanda, bab, tulis

REF = os.path.join(DIR, 'الأذكار والآداب - المستوى الأول.pdf')
SAMBUNG = '[\\s*\x01\x02]*'

def bangun(pdf, out, first, last, matn, subs, basmalah, skip, ayat, extra, extra_ref, judul, ket, betul={}, pisah={},
           atas=42, besar=(15.4, 19.5), jeda=21, catatan=11, ganti=(), kitab=None):
    # atas = batas judul lari, besar = ukuran huruf judul bab, jeda = jarak baris paragraf baru,
    # catatan = huruf lebih kecil dari ini adalah catatan kaki, ganti = (pola, pengganti) seluruh halaman,
    # kitab = judul bab sebesar ini atau lebih menjadi kelompok tersendiri di Fihris
    book = Book(os.path.join(DIR, pdf), ref=REF, extra=extra, extra_ref=extra_ref)
    body, cats, quran = [], [], []          # cats = [id, judul, hlm, [sub]]
    blk = [None]
    open_sub = [None]                       # judul bab yang berakhiran ayat: lengkapi dengan awal ayatnya

    def flush():
        if blk[0]:
            kind, raws = blk[0]; out_ = []
            for raw in raws:
                h = html.escape(raw, quote=False)
                def isi(m):
                    assert quran, ('ayat kurang', p, raws)
                    q = quran.pop(0)
                    if open_sub[0]:
                        i, sid, label, hlm = open_sub[0]; open_sub[0] = None
                        label += ' ' + ' '.join(q.split()[:4]).rstrip('﴾') + ' …﴾'
                        cats[-1][3][-1] = (sid, label, hlm)
                        body[i] = '<h3 class="sub" id="%s" lang="ar">%s</h3>' % (sid, html.escape(label))
                    return '\x03%s\x04' % q
                h = re.sub('§(?:%s§)*' % SAMBUNG, isi, h)
                opened = h.count('\x01') - h.count('\x02')          # warna merah yang terpotong saat digabung
                h = '<span class="mr">' * max(-opened, 0) + h.replace('\x01', '<span class="mr">').replace('\x02', '</span>') + '</span>' * max(opened, 0)
                h = h.replace('\x03', '<span class="q">').replace('\x04', '</span>')
                out_.append('<div class="ayat"><p class="ar" lang="ar">%s</p></div>' % h)
            body.append('<div class="blk %s">%s</div>' % (kind, ''.join(out_)))
        blk[0] = None

    def add(kind, raw, new=False):
        """ayat yang terpotong di beberapa baris PDF digabung jadi satu"""
        b = blk[0]
        if b and b[0] == kind and re.search('§%s$' % SAMBUNG, b[1][-1]) and re.match('%s§' % SAMBUNG, raw):
            b[1][-1] += ' ' + raw; return
        if new or not b or b[0] != kind:
            flush(); blk[0] = (kind, [])
        blk[0][1].append(raw)

    def sub(sid, label, hlm):
        flush()
        cats[-1][3].append((sid, label, hlm))
        body.append('<h3 class="sub" id="%s" lang="ar">%s</h3>' % (sid, html.escape(label)))
        open_sub[0] = (len(body) - 1, sid, label, hlm) if label.endswith(':') else None

    def kepala(l):
        return besar[0] < l['size'] < besar[1] and '§' not in l['text'] and not l['text'].startswith('❖') and l['color'].startswith('(0.92')

    for p in range(first, last + 1):
        if p == first:
            cats.append(['muqaddimah', 'المُقَدِّمَةُ', p - 2, []]); body.append(bab('muqaddimah', 'المُقَدِّمَةُ'))
        if p in matn:
            cid, title = matn[p]
            cats.append([cid, title, p - 2, []]); body.append(bab(cid, title))
        if p in skip: continue
        lines, _ = book.lines(p - 1)
        # buang judul lari + nomor halaman, dan sisa tanda kecil yang berdiri sendiri
        lines = [l for l in lines if l['y'] > atas and not (l['size'] < 10 and len(re.sub('[\u064b-\u0652 ]', '', l['text'])) < 3 and len(set(l['text']) - set('ءه ِ')) == 0)]
        if not lines: continue
        if any('التَّسْجِيلَاتُ' in l['text'] for l in lines): continue        # halaman kode QR rekaman
        for l in lines:
            for k in ('rich', 'text'):          # harakat nyasar yang menempel pada tanda ayat
                l[k] = re.sub('§[\u064b-\u0652]+', '§', l[k])
                l[k] = l[k].replace('الِإ', 'الإِ')
                for a, b in ganti: l[k] = re.sub(a, b, l[k])
            for a, b in betul.get(p, []):
                l['rich'], l['text'] = l['rich'].replace(a, b), l['text'].replace(a, b)
        quran[:] = ayat.get(p, [])
        for s in subs.get(p, []): sub('h%d' % p, s, p - 2)
        if p in basmalah: add('blk-c', 'بِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيمِ', True); flush()
        i, prev_y, num = 0, None, None
        while i < len(lines):
            l = lines[i]; t = l['text'].strip()
            if re.fullmatch(r'\[[٠-٩]+\]', t):
                num = t; i += 1; continue
            if kepala(l) and t != 'وَبِهِ أَسْتَعِينُ':
                j, parts = i, []
                while j < len(lines) and kepala(lines[j]):
                    parts.append(lines[j]['text'].strip()); j += 1
                label = ' '.join(parts)
                if kitab and l['size'] >= kitab:
                    flush(); cid = 'kitab%d' % p; open_sub[0] = None
                    cats.append([cid, label, p - 2, []]); body.append(bab(cid, label))
                    i, prev_y = j, None
                    continue
                sub('h%d-%d' % (p, i), '%s %s' % (num, label) if num else label, p - 2)
                i, prev_y, num = j, None, None
                continue
            if round(l['y']) in pisah.get(p, ()): flush()      # dua ayat di paragraf berbeda
            if t.startswith('❖') or t == 'وَبِهِ أَسْتَعِينُ': add('blk-c', l['rich'], True); flush()
            elif l['size'] < catatan: add('blk-fn', l['rich'], bool(re.match(r'\([٠-٩]\)', t)))
            else:
                new = bool(re.match(r'([٠-٩]+ -|\*)', t)) or (prev_y is not None and l['y'] - prev_y > jeda)
                add('blk-p', l['rich'], new); prev_y = l['y']
            i += 1
        flush()
        assert not quran, ('ayat tersisa', p, quran)
        body.append(penanda(p - 2, p))

    page = tulis(out, pdf, judul, ket % (AR(first - 2), AR(last - 2)),
                 [('sw--isi', 'النَّصُّ'), ('mr', 'المَطْبُوعُ بِالأَحْمَرِ'), ('q', 'آيَةٌ')], cats, body)
    print(len(cats), 'kelompok', sum(len(c[3]) for c in cats), 'bab', page.count('class="ayat"'), 'baris', page.count('class="q"'), 'ayat',
          '| sisa tanda:', len(re.findall('[§\x01\x02\x03\x04]', page)))
    for c in cats: print(' ', c[1], len(c[3]), [s[1] for s in c[3]][:80])
