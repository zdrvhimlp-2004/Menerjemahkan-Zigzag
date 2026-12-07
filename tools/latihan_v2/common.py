# -*- coding: utf-8 -*-
"""Pembangun umum latihan pilihan ganda (2 pilihan) untuk folder 'Semester 5 (Versi 2)'.
Templat: latihan nahwu (Syarh Ibnu Aqil). Soal: (bab, pertanyaan, jawaban benar, jawaban salah, penjelasan).
Posisi jawaban benar diacak tetap (seed) agar hasilnya selalu sama."""
import json, os, random, re, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
V2 = os.path.join(ROOT, 'Data', 'Data Lughoh per Semester', 'Semester 5 (Versi 2)')
TPL = os.path.join(V2, 'النحو (5)', 'Kitab Syarh Ibnu Aqil (Latihan Bab 1-10)(Hlm 42-189).html')


def build(Q, BAB, out_path, seed, repl, expect=None, check=False):
    """Q: daftar (bab, q, benar, salah, e). repl: daftar (lama, baru) untuk templat."""
    rnd = random.Random(seed)
    items = []
    for b, t, ok, no, e in sorted(Q, key=lambda x: x[0]):          # urut per bab (sort stabil)
        assert ok != no, t
        o, a = [ok, no], 0
        if rnd.random() < 0.5:
            o.reverse(); a = 1
        items.append({'b': b, 'q': t, 'o': o, 'a': a, 'e': e})
    n = len(items)
    cnt = Counter(i['b'] for i in items)
    assert set(cnt) == {int(k) for k in BAB}, (sorted(cnt), sorted(BAB))
    if expect is not None:
        assert dict(cnt) == expect, (dict(cnt), expect)
    s = open(TPL, encoding='utf8').read()
    s = s.replace('<b id="nSoal">100</b>', '<b id="nSoal">%d</b>' % n)
    s = s.replace('<span id="tot">100</span>', '<span id="tot">%d</span>' % n)
    s = s.replace('<div style="color:var(--muted)">dari 100</div>', '<div style="color:var(--muted)">dari %d</div>' % n)
    for old, new in repl:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    data = json.dumps({'items': items, 'bab': {str(k): v for k, v in BAB.items()}}, ensure_ascii=False, separators=(',', ':'))
    lines = s.split('\n')
    idx = [i for i, l in enumerate(lines) if l.startswith('const DATA = ')]
    assert len(idx) == 1
    lines[idx[0]] = 'const DATA = ' + data + ';'
    s = '\n'.join(lines)
    for sisa in ('Aqil', 'عَقِيلٍ', 'Nahwu', 'syarhibnuaqil', 'Idhafah'):
        assert sisa not in s, sisa
    if check:
        print(n, 'soal', dict(sorted(cnt.items())), 'posisi benar', dict(Counter(i['a'] for i in items)))
        return
    with open(out_path, 'w', encoding='utf8') as f:
        f.write(s)
    print('tulis', out_path)
    print(n, 'soal', dict(sorted(cnt.items())), 'posisi benar', dict(Counter(i['a'] for i in items)))
