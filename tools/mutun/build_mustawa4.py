# -*- coding: utf-8 -*-
"""Halaman transkrip Arab Mutun Thalibil 'Ilm, Mustawa 4.
   python3 tools/mutun/build_mustawa4.py    (perlu: pymupdf, fonttools)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from glyph_mustawa2 import EXTRA as EXTRA2
from glyph_mustawa3 import EXTRA as EXTRA3
from glyph_mustawa4 import EXTRA
from ayat_mustawa4 import AYAT
from halaman import DIR
from bangun import bangun

N = 'النُّسَخُ المُعْتَمَدَةُ فِي التَّحْقِيقِ'
BETUL = {}
bangun('متون طالب العلم - المستوى الرابع.pdf',
       os.path.join(DIR, 'متون طالب العلم - المستوى الرابع (5 - 210).html'), 7, 212,
       matn={13: ('bayquniyyah', 'مَنْظُومَةُ البَيْقُونِيِّ فِي مُصْطَلَحِ الحَدِيثِ'),
             31: ('ilbiri', 'قَصِيدَةُ أَبِي إِسْحَاقَ الإِلْبِيرِيِّ فِي الزُّهْدِ وَالحَثِّ عَلَى طَلَبِ العِلْمِ'),
             59: ('ajurrumiyyah', 'المُقَدِّمَةُ الآجُرُّومِيَّةُ فِي عِلْمِ العَرَبِيَّةِ'), 113: ('wasithiyyah', 'العَقِيدَةُ الوَاسِطِيَّةُ')},
       subs={15: [N], 33: [N], 61: [N], 115: [N], 23: ['مَتْنُ المَنْظُومَةِ'], 39: ['نَصُّ القَصِيدَةِ'], 67: ['[أَقْسَامُ الكَلَامِ]'], 121: ['مَتْنُ العَقِيدَةِ']},
       basmalah={23, 39, 67, 121}, skip=set(), ayat=AYAT, extra=EXTRA,
       extra_ref=[(os.path.join(DIR, 'متون طالب العلم - المستوى الثاني.pdf'), EXTRA2),
                  (os.path.join(DIR, 'متون طالب العلم - المستوى الثالث.pdf'), EXTRA3)],
       judul=('مُتُونُ طَالِبِ العِلْمِ', 'متون طالب العلم ٤'),
       ket='جَمَعَ وَرَتَّبَ د. عَبْدُ المُحْسِنِ بْنُ مُحَمَّدٍ القَاسِمِ · المُسْتَوَى الرَّابِعُ · النَّصُّ العَرَبِيُّ (ص %s - %s)', betul=BETUL, pisah={135: [82]})
