# -*- coding: utf-8 -*-
"""Halaman transkrip Arab Zadul Mustaqni' (Mustawa 6).
   python3 tools/mutun/build_zad.py    (perlu: pymupdf, fonttools)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from glyph_mustawa2 import EXTRA as EXTRA2
from glyph_mustawa3 import EXTRA as EXTRA3
from glyph_mustawa4 import EXTRA as EXTRA4
from glyph_mustawa5 import EXTRA as EXTRA5
from glyph_bulugh import EXTRA as EXTRA6
from glyph_zad import EXTRA
from ayat_mustawazad import AYAT
from halaman import DIR
from bangun import bangun

# harakat yang bergeser dari letaknya
GANTI = [('،(?=[ء-ي])', '، '), ('([.،:؛»])\u0650', r'\1'), ('ِْإ', 'ْإِ'), ('آْ', 'ْآ'), ('إ(?![\u064b-\u0652])', 'إِ')]
bangun('المستوى السادس (٢) - زاد المستقنع.pdf',
       os.path.join(DIR, 'المستوى السادس (٢) - زاد المستقنع (5 - 383).html'), 7, 385,
       matn={15: ('musannif', 'مُقَدِّمَةُ المُصَنِّفِ')},
       subs={11: ['النُّسَخُ المُعْتَمَدَةُ فِي التَّحْقِيقِ']}, basmalah=set(), skip=set(), ayat=AYAT, extra=EXTRA,
       extra_ref=[(os.path.join(DIR, 'متون طالب العلم - المستوى %s.pdf' % n), e) for n, e in
                  (('الثاني', EXTRA2), ('الثالث', EXTRA3), ('الرابع', EXTRA4), ('الخامس', EXTRA5))]
                 + [(os.path.join(DIR, 'المستوى السادس (١) - بلوغ المرام.pdf'), EXTRA6)],
       judul=('زَادُ المُسْتَقْنِعِ فِي اخْتِصَارِ المُقْنِعِ', 'زاد المستقنع'),
       ket='لِمُوسَى بْنِ أَحْمَدَ الحَجَّاوِيِّ · تَحْقِيقُ د. عَبْدِ المُحْسِنِ بْنِ مُحَمَّدٍ القَاسِمِ · المُسْتَوَى السَّادِسُ · النَّصُّ العَرَبِيُّ (ص %s - %s)',
       atas=70, besar=(20, 32), jeda=29, catatan=12, ganti=GANTI, kitab=27)
