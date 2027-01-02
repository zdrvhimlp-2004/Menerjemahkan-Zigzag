# -*- coding: utf-8 -*-
"""Halaman transkrip Arab Mutun Thalibil 'Ilm, Mustawa 2.
   python3 tools/mutun/build_mustawa2.py    (perlu: pymupdf, fonttools)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from glyph_mustawa2 import EXTRA
from ayat_mustawa2 import AYAT
from halaman import DIR
from bangun import bangun

N = 'النُّسَخُ المُعْتَمَدَةُ فِي التَّحْقِيقِ'
bangun('متون طالب العلم - المستوى الثاني.pdf',
       os.path.join(DIR, 'متون طالب العلم - المستوى الثاني (5 - 163).html'), 7, 165,
       # halaman judul berupa gambar, jadi judulnya ditulis di sini: halaman PDF -> (id, judul)
       matn={13: ('thalatha', 'ثَلَاثَةُ الأُصُولِ'), 53: ('qawaid', 'القَوَاعِدُ الأَرْبَعُ'), 73: ('nawaqid', 'نَوَاقِضُ الإِسْلَامِ'),
             87: ('arbain', 'الأَرْبَعُونَ'), 153: ('ziyadah', 'زِيَادَةُ ابْنِ رَجَبٍ الحَنْبَلِيِّ')},
       subs={15: [N], 55: [N], 75: [N], 89: [N], 21: ['نَصُّ المَتْنِ'], 61: ['نَصُّ المَتْنِ'], 81: ['نَصُّ المَتْنِ']}, basmalah={21, 61, 81}, skip=set(), ayat=AYAT, extra=EXTRA, extra_ref=(),
       judul=('مُتُونُ طَالِبِ العِلْمِ', 'متون طالب العلم ٢'),
       ket='جَمَعَ وَرَتَّبَ د. عَبْدُ المُحْسِنِ بْنُ مُحَمَّدٍ القَاسِمِ · المُسْتَوَى الثَّانِي · النَّصُّ العَرَبِيُّ (ص %s - %s)')
