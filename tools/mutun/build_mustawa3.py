# -*- coding: utf-8 -*-
"""Halaman transkrip Arab Mutun Thalibil 'Ilm, Mustawa 3.
   python3 tools/mutun/build_mustawa3.py    (perlu: pymupdf, fonttools)"""
import os, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from glyph_mustawa2 import EXTRA as EXTRA2
from glyph_mustawa3 import EXTRA
from ayat_mustawa3 import AYAT
from halaman import DIR
from bangun import bangun

N = 'النُّسَخُ المُعْتَمَدَةُ فِي التَّحْقِيقِ'
nfc = lambda x: unicodedata.normalize('NFC', x)
# salah baca karena baris syair sangat rapat, dibetulkan menurut gambar halaman
BETUL = {p: [(nfc(a), nfc(b)) for a, b in v] for p, v in {
    173: [('فِي تَحْرِيم', 'فِي تَحْرِيمِ'), ('؛َ', '؛')], 191: [('احْتِرَام ', 'احْتِرَامِ '), ('وَتَغْيِيَرِ', 'وَتَغْيِيرِ')],
    193: [('القُرَآنِ', 'القُرْآنِ'), ('بشَيْءٍ', 'بِشَيْءٍ')], 227: [('النَّبيِّ', 'النَّبِيِّ')],
    29: [('أَحَقّ', 'أَحَقّْ')], 114: [('غَيْرَهَ', 'غَيْرَهُ'), ('بغَيْرِ', 'بِغَيْرِ')], 195: [('عَلَىعِلْمٍ', 'عَلَى عِلْمٍ')], 188: [('عَنْهَا؛فَلَا', 'عَنْهَا؛ فَلَا')],
}.items()}
bangun('متون طالب العلم - المستوى الثالث.pdf',
       os.path.join(DIR, 'متون طالب العلم - المستوى الثالث (5 - 232).html'), 7, 234,
       matn={13: ('tuhfah', 'تُحْفَةُ الأَطْفَالِ فِي تَجْوِيدِ القُرْآنِ'), 37: ('shurut', 'شُرُوطُ الصَّلَاةِ وَأَرْكَانُهَا وَوَاجِبَاتُهَا'),
             75: ('tauhid', 'كِتَابُ التَّوْحِيدِ')},
       subs={15: [N], 39: [N], 77: [N], 45: ['شُرُوطُ الصَّلَاةِ'], 58: ['أَرْكَانُ الصَّلَاةِ'], 72: ['الوَاجِبَاتُ']},
       basmalah={23, 45, 85}, skip={234}, ayat=AYAT, extra=EXTRA,
       extra_ref=[(os.path.join(DIR, 'متون طالب العلم - المستوى الثاني.pdf'), EXTRA2)],
       judul=('مُتُونُ طَالِبِ العِلْمِ', 'متون طالب العلم ٣'),
       ket='جَمَعَ وَرَتَّبَ د. عَبْدُ المُحْسِنِ بْنُ مُحَمَّدٍ القَاسِمِ · المُسْتَوَى الثَّالِثُ · النَّصُّ العَرَبِيُّ (ص %s - %s)', betul=BETUL)
