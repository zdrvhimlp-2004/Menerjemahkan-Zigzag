# -*- coding: utf-8 -*-
"""Baca teks Arab dari PDF Mutun Thalibil 'Ilm.
Font-nya memakai kode huruf buatan sendiri (salin-tempel jadi rusak), jadi tiap
bentuk huruf (glyph) dipetakan di bawah ini sesuai urutan nomor glyph yang dipakai
di Mustawa 1, lalu baris disusun ulang dari posisi (kanan ke kiri)."""
import io, sys, collections, unicodedata
import pymupdf
from fontTools.cffLib import CFFFontSet
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen

D = '٠ ١ ٢ ٣ ٤ ٥ ٦ ٧ ٨ ٩'
def L(s): return s.split()
def rep(*pairs): return [c for c, n in pairs for _ in range(n)]
H = L('ً ٌ ٍ َ ُ ِ ّ ْ')
MAPS = {
 'Adv_Lots_Ma': L('! ( ) ، - ' + D + ' : ؛ ؟ ء آ أ ؤ إ ئ ا ب ة ت ث ج ح د ذ ر ز س ش ص ض ط ع غ [ ] ف ق ك ل م ن ه و ى ي') + H + [''] + L('» « ﷺ'),
 'Adv_Lots_Ba': L('! ( ) * ، - ' + D + ' : ؛ ؟ ء آ أ ؤ إ ئ ا ب ة ت ث ج ح د ذ ر ز س ش ص ض ط ع [ ] ف ق ك ل م ن ه و ى ي') + H + [''] + L('ﷺ'),
 'Adv.Fan5Bd': L('❖ + ، ' + D + ' : ً ٌ َ ُ ّ ْ َّ ُّ ِّ') + rep(('ء',1),('آ',1),('أ',1),('ؤ',2),('إ',1),('ئ',2),('ا',2),('ب',4),('ة',2),('ت',4),('ث',1),('ج',4),('ح',4),('خ',2),('د',2),('ذ',2),('ر',2),('ز',2),('س',2),('ش',2),('ص',2),('ض',2),('',2),('ط',3),('ظ',2),('ع',4),('غ',3),('ف',4),('ق',4),('ك',4),('ل',4),('م',4),('ن',4),('ه',4),('و',2),('ى',2),('ي',3),('لا',2),('لأ',1),('لإ',1),('لآ',1)),
 'Font323': rep(('آ',1),('لآ',2),('أ',1),('لأ',2),('ؤ',1),('إ',1),('لإ',1),('ئ',2),('ا',1),('لا',2),('ب',3),('ة',1),('ت',3),('ث',3),('ج',3),('ح',3),('خ',3),('د',1),('ذ',1),('ر',1),('ز',1),('س',3),('ش',3),('ص',3),('ض',3),('ط',3),('ظ',3),('ع',3),('غ',3),('ف',3),('ق',3),('ك',3)),
 'Font260': rep(('آ',1),('لآ',1),('أ',1),('لأ',1),('ؤ',1),('إ',1),('لإ',1),('ئ',3),('ا',1),('لا',2),('ب',3),('ة',1),('ت',3),('ث',3),('ج',3),('ح',3),('خ',3),('د',1),('ذ',1),('ر',1),('ز',1),('س',3),('ش',3),('ص',3),('ض',3),('ط',3),('ظ',3),('ع',3),('غ',3),('ف',3),('ق',3),('ك',3)),
}
_tail = rep(('ل',3),('م',3),('ن',3),('ه',3),('و',1),('ى',1),('ي',3)) + ['ٌّ','ٍّ','َّ','ُّ','ِّ']
MAPS['Font324'] = _tail + ['.'] + ['رضي الله عنهم','رضي الله عنه','عليه السلام','رحمه الله','رضي الله عنها','رضي الله عنهما']
MAPS['Font261'] = _tail + ['رضي الله عنهم']
MAPS['AdvTimes'] = ['.']

def warna(c):
    """merah tiap kitab sedikit berbeda; samakan jadi satu nilai"""
    return (0.926, 0.0, 0.5) if c[0] > 0.8 and c[1] < 0.3 else c

WASLA = '\ue000'           # tanda hamzah washal di atas alif (Bulughul Maram)
MARKS = set('ًٌٍَُِّْ' + WASLA)
def is_mark(t): return bool(t) and all(c in MARKS for c in t)
DIGITS = set(D.split())

def outlines(doc, xref):
    """nomor glyph -> (bentuk garis, kotak batas)"""
    cff = CFFFontSet(); cff.decompile(io.BytesIO(doc.extract_font(xref)[3]), None)
    top = cff[cff.fontNames[0]]
    out = {}
    for g, n in enumerate(top.charset):
        rec = RecordingPen(); box = BoundsPen(None); cs = top.CharStrings[n]
        cs.draw(rec); cs.draw(box)
        out[g] = (repr(rec.value), box.bounds or (0, 0, 0, 0))
    return out

class Book:
    def __init__(self, path, ref=None, first=6, extra=None, extra_ref=()):
        """ref = PDF Mustawa 1 (acuan nomor glyph); path = PDF yang dibaca."""
        self.doc = pymupdf.open(path)
        self.fonts = {}
        ref = pymupdf.open(ref or path)
        used = collections.defaultdict(set); xref = {}
        for i in range(first, len(ref)):
            for s in ref[i].get_texttrace():
                used[s['font']].update(g for _, g, _, _ in s['chars'])
            for f in ref[i].get_fonts(): xref.setdefault(f[3].split('+')[-1], f[0])
        # nomor glyph berbeda di tiap PDF, jadi huruf dikenali dari bentuk garisnya
        txref = collections.defaultdict(set)
        for i in range(len(self.doc)):
            for f in self.doc[i].get_fonts(): txref[f[3].split('+')[-1]].add(f[0])
        self.baru = {}
        for name, table in MAPS.items():
            gids = sorted(used[name])
            assert len(gids) == len(table), (name, len(gids), len(table))
            shapes = outlines(ref, xref[name])
            known = {shapes[g][0]: (t, shapes[g][1]) for g, t in zip(gids, table)}
            # bentuk yang sudah dikenali di kitab lain: (path PDF, {font: {nomor glyph: huruf}})
            for other, ex in extra_ref:
                if name not in ex: continue
                od = pymupdf.open(other)
                ox = next(f[0] for i in range(len(od)) for f in od[i].get_fonts() if f[3].split('+')[-1] == name)
                osh = outlines(od, ox)
                for g, t in ex[name].items(): known[osh[g][0]] = (t, osh[g][1])
            if not txref[name]: continue
            assert len(txref[name]) == 1, ('dua subset', name)
            mine = outlines(self.doc, next(iter(txref[name])))
            self.fonts[name] = {g: known[k] for g, (k, _) in mine.items() if k in known}
            # huruf yang tidak ada di Mustawa 1: didaftarkan per kitab (nomor glyph -> huruf)
            for g, t in (extra or {}).get(name, {}).items():
                self.fonts[name][g] = (t, mine[g][1])
            self.baru[name] = [g for g, (k, _) in mine.items() if k not in known]

    def lines(self, pno):
        base, marks, unknown = [], [], []
        for s in self.doc[pno].get_texttrace():
            m = self.fonts.get(s['font'])
            for u, g, (ox, oy), bb in s['chars']:
                if s['font'].startswith('Advzy') or s['font'] == 'Adv_IslSymb':
                    # huruf mushaf (ayat) ditandai dulu; simbol Islam = "عز وجل"
                    base.append(dict(t='§' if s['font'][0:5] == 'Advzy' else ' عز وجل', pos=False, x0=bb[0], x1=bb[2],
                                     oy=oy, size=s['size'], color=warna(s['color']), font=s['font'], cx=ox, cy=oy))
                    continue
                if not m or g not in m:
                    unknown.append((s['font'], g, ox, oy, s['size'])); continue
                t, (x0, y0, x1, y1) = m[g]
                k = s['size'] / 1000
                c = dict(t=t, pos=(s['font'] == 'Adv.Fan5Bd'), x0=bb[0], x1=bb[2], oy=oy, size=s['size'], color=warna(s['color']), font=s['font'],
                         cx=ox + (x0 + x1) / 2 * k, cy=oy - (y0 + y1) / 2 * k)
                (marks if is_mark(t) else base).append(c)
        # baris = kelompok huruf dengan garis dasar yang sama
        lines = []
        for c in sorted(base, key=lambda c: c['oy']):
            if lines and c['oy'] - lines[-1]['y'] < c['size'] * 0.45:
                lines[-1]['c'].append(c)
            else:
                lines.append({'y': c['oy'], 'c': [c]})
        for ln in lines:
            # garis dasar = posisi huruf berukuran terbesar (bukan angka catatan kaki yang naik)
            big = max(c['size'] for c in ln['c'])
            ys = sorted(c['oy'] for c in ln['c'] if c['size'] > big - 0.5)
            ln['y'] = ys[len(ys) // 2]
            ln['c'].sort(key=lambda c: -(c['x0'] + c['x1']) / 2)
            cs = []
            for c in ln['c']:
                if c['t'] in ('لا', 'لأ', 'لإ', 'لآ'):
                    mid = c['x0'] + (c['x1'] - c['x0']) * 0.5
                    cs += [dict(c, t='ل', x0=mid), dict(c, t=c['t'][1], x1=mid, lig=True)]
                else:
                    cs.append(c)
            ln['c'] = []
            for c in cs:
                if not c['t'] and ln['c'] and ln['c'][-1]['x0'] - c['x1'] < c['size'] * 0.13:
                    ln['c'][-1]['x0'] = min(ln['c'][-1]['x0'], c['x0'])
                elif c['t']:
                    ln['c'].append(c)
            cs = ln['c']
            for c in cs: c['m'] = []
        lines = [l for l in lines if l['c']]
        for mk in marks:
            if not lines: break
            # harakat hanya boleh menempel ke baris dengan ukuran huruf yang sama (judul vs isi)
            cand = [l for l in lines if any(abs(c['size'] - mk['size']) < 1.5 and c['t'] != '§' for c in l['c'])] or lines
            if mk['pos']:       # Fan5Bd: fathah dan kasrah satu glyph, dibedakan dari letaknya
                ln = min(cand, key=lambda l: abs(l['y'] - mk['size'] * 0.25 - mk['cy']))
            else:               # kasrah punya glyph sendiri; letak asalnya di bawah garis dasar
                off = 0.1 if ('\u0650' in mk['t'] or '\u064d' in mk['t']) and '\u0651' not in mk['t'] else -0.55
                ln = min(cand, key=lambda l: abs(mk['oy'] - (l['y'] + mk['size'] * off)))
            host = min(ln['c'], key=lambda c: (max(c['x0'] - mk['cx'], mk['cx'] - c['x1'], 0), abs((c['x0'] + c['x1']) / 2 - mk['cx'])))
            t = mk['t']
            if mk['pos'] and mk['cy'] > ln['y'] - mk['size'] * 0.05:      # di bawah garis dasar = kasrah
                t = t.replace('َ', 'ِ').replace('ً', 'ٍ')
            if host.get('lig') and t != WASLA and (host['t'] == 'ا' or ('ِ' in t and host['t'] != 'إ')):
                host = ln['c'][ln['c'].index(host) - 1]      # milik lam
            if host['t'] == '§': continue          # harakat milik huruf mushaf: ayatnya diisi terpisah
            host['m'].append(t)
            host.setdefault('mk', []).append((mk['oy'], t, mk['cx']))
        # dua harakat pada satu huruf: yang paling bawah sebenarnya milik huruf di baris berikutnya
        V = set('ًٌٍَُِْ')
        for i, ln in enumerate(lines[:-1]):
            for c in ln['c']:
                v = [m for m in c.get('mk', []) if V & set(m[1])]
                if len(v) < 2 or len({m[1] for m in v}) < 2: continue
                oy, t, cx = max(v)
                h = min(lines[i + 1]['c'], key=lambda d: (max(d['x0'] - cx, cx - d['x1'], 0), abs((d['x0'] + d['x1']) / 2 - cx)))
                if lines[i + 1]['y'] - oy < c['size'] * 1.6 and not V & set(''.join(h['m'])):
                    c['m'].remove(t); h['m'].append(t)
        for ln in lines:
            out, prev, was = [], None, False
            for c in ln['c']:
                if prev is not None and prev['x0'] - c['x1'] > c['size'] * (0.08 if prev['t'][-1:] in 'اأإآدذرزوؤءةى' else 0.035): out.append(' ')
                marks_ = ''.join(sorted(set(''.join(c['m'])), key=lambda ch: ch != 'ّ'))
                red = str(c['color']).startswith('(0.92')
                if red != was:
                    out.append('\x01' if red else '\x02'); was = red
                t = c['t']
                if WASLA in marks_:
                    marks_ = marks_.replace(WASLA, '')
                    if t == 'ا': t = 'ٱ'
                out.append(t + marks_); prev = c
            if was: out.append('\x02')
            s = ''.join(out)
            s = __import__('re').sub('§[§ ]*§|§', '§', s)
            # deretan angka dibaca kiri ke kanan
            import re
            s = re.sub('[٠-٩]{2,}', lambda m: m.group(0)[::-1], s)
            ln['rich'] = unicodedata.normalize('NFC', s)
            ln['text'] = ln['rich'].replace('\x01', '').replace('\x02', '')
            col = collections.Counter(str(c['color']) for c in ln['c'])
            ln['color'] = col.most_common(1)[0][0]
            ln['size'] = max(c['size'] for c in ln['c'])
            ln['x0'] = min(c['x0'] for c in ln['c']); ln['x1'] = max(c['x1'] for c in ln['c'])
        return lines, unknown

if __name__ == '__main__':
    b = Book(sys.argv[1])
    for p in map(int, sys.argv[2:]):
        lines, unk = b.lines(p - 1)
        print('=== pdf', p, 'tak dikenal:', collections.Counter((u[0], u[1]) for u in unk))
        for l in lines: print(round(l['y']), round(l['size']), l['color'][:18], '|', l['text'])
