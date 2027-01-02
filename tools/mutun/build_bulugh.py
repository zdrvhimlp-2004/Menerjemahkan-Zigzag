# -*- coding: utf-8 -*-
"""Halaman transkrip Arab Bulughul Maram (Mustawa 6).
   python3 tools/mutun/build_bulugh.py    (perlu: pymupdf, fonttools)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from glyph_mustawa2 import EXTRA as EXTRA2
from glyph_mustawa3 import EXTRA as EXTRA3
from glyph_mustawa4 import EXTRA as EXTRA4
from glyph_mustawa5 import EXTRA as EXTRA5
from glyph_bulugh import EXTRA
from ayat_mustawabulugh import AYAT
from halaman import DIR
from bangun import bangun

BETUL = {177: [('«ِقَدْ', '«قَدْ')], 206: [('أَشْبَهَهُ.ِ', 'أَشْبَهَهُ.')]}
GANTI = [('(رضي الله عنهما|رضي الله عنه)ِ', r'\1'), ('ِْإ', 'ْإِ'), ('آْ', 'ْآ'), ('إ(?![\u064b-\u0652])', 'إِ')]      # harakat yang bergeser dari letaknya
bangun('المستوى السادس (١) - بلوغ المرام.pdf',
       os.path.join(DIR, 'المستوى السادس (١) - بلوغ المرام (5 - 364).html'), 7, 366,
       matn={15: ('musannif', 'مُقَدِّمَةُ الْمُصَنِّفِ'),
             17: ('kitab1', 'كِتَابُ الطَّهَارَةِ'),
             48: ('kitab2', 'كِتَابُ الصَّلَاةِ'),
             125: ('kitab3', 'كِتَابُ الْجَنَائِزِ'),
             135: ('kitab4', 'كِتَابُ الزَّكَاةِ'),
             149: ('kitab5', 'كِتَابُ الصِّيَامِ'),
             160: ('kitab6', 'كِتَابُ الْحَجِّ'),
             179: ('kitab7', 'كِتَابُ الْبُيُوعِ'),
             228: ('kitab8', 'كِتَابُ النِّكَاحِ'),
             251: ('kitab9', 'كِتَابُ الطَّلَاقِ'),
             272: ('kitab10', 'كِتَابُ الْجِنَايَاتِ'),
             286: ('kitab11', 'كِتَابُ الْحُدُودِ'),
             301: ('kitab12', 'كِتَابُ الْجِهَادِ'),
             314: ('kitab13', 'كِتَابُ الْأَطْعِمَةِ'),
             322: ('kitab14', 'كِتَابُ الْأَيْمَانِ، وَالنُّذُورِ'),
             327: ('kitab15', 'كِتَابُ الْقَضَاءِ'),
             335: ('kitab16', 'كِتَابُ الْعِتْقِ'),
             339: ('kitab17', 'كِتَابُ الْجَامِعِ')},
       subs={10: ['النُّسَخُ الْمُعْتَمَدَةُ فِي التَّحْقِيقِ']}, basmalah=set(), skip=set(), ayat=AYAT, extra=EXTRA,
       extra_ref=[(os.path.join(DIR, 'متون طالب العلم - المستوى %s.pdf' % n), e) for n, e in
                  (('الثاني', EXTRA2), ('الثالث', EXTRA3), ('الرابع', EXTRA4), ('الخامس', EXTRA5))],
       judul=('بُلُوغُ الْمَرَامِ مِنْ أَدِلَّةِ الْأَحْكَامِ', 'بلوغ المرام'),
       ket='لِلْحَافِظِ ابْنِ حَجَرٍ · تَحْقِيقُ د. عَبْدِ المُحْسِنِ بْنِ مُحَمَّدٍ القَاسِمِ · المُسْتَوَى السَّادِسُ · النَّصُّ العَرَبِيُّ (ص %s - %s)',
       betul=BETUL, atas=70, besar=(20, 28), jeda=27, catatan=12, ganti=GANTI)
