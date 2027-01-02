"""Ambil teks ayat (edisi quran-simple, api.alquran.cloud) sesuai ayat_spec_mustawa2.py
dan tulis ayat_mustawa2.py.   python3 tools/mutun/ambil_ayat.py quran-simple.json"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ayat_spec_mustawa2 import S
Q = {s['number']: [a['text'].strip('\ufeff \n') for a in s['ayahs']] for s in json.load(open(sys.argv[1], encoding='utf-8'))['data']['surahs']}
def n(w):
    w = re.sub('[^\u0621-\u064a\u0671 ]', '', w)
    return re.sub('[أإآٱ]', 'ا', w).replace('ى', 'ي').replace('ة', 'ه')
out = {}
for p, specs in S.items():
    out[p] = []
    for sp in specs:
        s, a, b, w0, w1 = sp[:5]; buka, tutup = sp[5:] or (True, True)
        words = []
        for i in range(a, b + 1):
            t = Q[s][i - 1].split()
            if i == 1 and s != 1: t = t[4:]          # basmalah di depan ayat pertama
            if i > a: words.append('*')
            t = [w for w in t if w != '۞']
            words += t
        if w0:
            cari = [n(w) for w in w0.split()]
            k = [j for j in range(len(words)) if [n(w) for w in words[j:j + len(cari)]] == cari]; assert k, (p, sp, 'awal'); words = words[k[0]:]
        if w1:
            k = [j for j, w in enumerate(words) if n(w) == n(w1)]; assert k, (p, sp, 'akhir'); words = words[:k[-1] + 1]
        out[p].append(('﴿' if buka else '') + ' '.join(words) + ('﴾' if tutup else ''))
with open(os.path.join(HERE, 'ayat_mustawa2.py'), 'w', encoding='utf-8') as f:
    f.write('# dibuat oleh ambil_ayat.py - jangan diubah langsung\nAYAT = {\n')
    for p, v in out.items(): f.write(' %d: %r,\n' % (p, v))
    f.write('}\n')
for p, v in out.items():
    for t in v: print(p, len(t.split()), t[:40], '…', t[-30:])
