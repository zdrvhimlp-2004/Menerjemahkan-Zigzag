# -*- coding: utf-8 -*-
"""Halaman transkrip Arab Mutun Thalibil 'Ilm, Mustawa 5.
   python3 tools/mutun/build_mustawa5.py    (perlu: pymupdf, fonttools)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from glyph_mustawa2 import EXTRA as EXTRA2
from glyph_mustawa3 import EXTRA as EXTRA3
from glyph_mustawa4 import EXTRA as EXTRA4
from glyph_mustawa5 import EXTRA
from ayat_mustawa5 import AYAT
from halaman import DIR
from bangun import bangun

N = 'النُّسَخُ المُعْتَمَدَةُ فِي التَّحْقِيقِ'
T = 'النَّصُّ المُحَقَّقُ'                       # sebutan di daftar isi kitab
# nomor naskah berhuruf Latin terbaca terbalik
BETUL = {65: [('8003ro', 'or3008')], 83: [('363.rA', 'Ar.363')], 85: [('835sm', 'ms538'), ('66sm', 'ms66')],
         114: [('الاءِ', 'الإِ')], 139: [('541SM', 'MS145')]}
bangun('متون طالب العلم - المستوى الخامس.pdf',
       os.path.join(DIR, 'متون طالب العلم - المستوى الخامس (5 - 186).html'), 7, 188,
       matn={13: ('waraqat', 'الوَرَقَاتُ فِي أُصُولِ الفِقْهِ'), 61: ('hikam', 'عُنْوَانُ الحِكَمِ'),
             81: ('bughyah', 'بُغْيَةُ البَاحِثِ فِي عِلْمِ المَوَارِثِ'), 135: ('thahawiyyah', 'عَقِيدَةُ الإِمَامِ أَبِي جَعْفَرٍ الطَّحَاوِيِّ')},
       subs={15: [N], 63: [N], 83: [N], 137: [N], 21: [T], 69: [T], 87: [T], 143: [T]},
       basmalah={21, 69, 87, 143}, skip=set(), ayat=AYAT, extra=EXTRA,
       extra_ref=[(os.path.join(DIR, 'متون طالب العلم - المستوى %s.pdf' % n), e) for n, e in
                  (('الثاني', EXTRA2), ('الثالث', EXTRA3), ('الرابع', EXTRA4))],
       judul=('مُتُونُ طَالِبِ العِلْمِ', 'متون طالب العلم ٥'),
       ket='جَمَعَ وَرَتَّبَ د. عَبْدُ المُحْسِنِ بْنُ مُحَمَّدٍ القَاسِمِ · المُسْتَوَى الخَامِسُ · النَّصُّ العَرَبِيُّ (ص %s - %s)', betul=BETUL)
