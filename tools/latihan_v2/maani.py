# -*- coding: utf-8 -*-
"""Bangun 'Ilmu Al Maani (Latihan Bab 1-12).html' di Semester 5 (Versi 2), folder البلاغة (5).
Cakupan: 12 maudhu'at Balaghah 5, mengikuti talkhis 'تلخيص علم المعاني (الموضوعات 1 - 12) (15 صفحة)'.
Rujukan: kitab «علم المعاني» (Basyuni Abdul Fattah Fayyud); qashr dari «ملخص البلاغة (علم المعاني)».
Jalankan: python3 tools/latihan_v2/maani.py [--check]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import V2, build

OUT = os.path.join(V2, 'البلاغة (5)', 'Ilmu Al Maani (Latihan Bab 1-12).html')

BAB = {
    1: "Ahwal at-Tarakib: Musnad Mufrad/Jumlah, Fi'l/Ism",
    2: "At-Ta'rif wat-Tankir",
    3: "Adz-Dzikr wal-Hadzf",
    4: "At-Taqdim wat-Ta'khir",
    5: "At-Taqyid bil-Maf'ul wasy-Syarth",
    6: "At-Takhshish bi-idhafah wal-Washf",
    7: "At-Ta'kid",
    8: "Khuruj al-Kalam 'ala Khilafi Muqtadha azh-Zhahir",
    9: "Nushush Tathbiqiyyah (Uslub-uslub di Atas)",
    10: "Al-Qashr: Ta'rif, Arkan, Anwa', Thuruq",
    11: "Nushush Tathbiqiyyah 'ala al-Qashr",
    12: "Muraja'at wa Tathbiqat",
}

Q = []
def q(b, t, ok, no, e): Q.append((b, t, ok, no, e))

# ============ 1. أحوال التراكيب ============
q(1, 'فِي «زَيْدٌ مُنْطَلِقٌ» جَاءَ الْمُسْنَدُ مُفْرَدًا؛ فَمَا الْغَرَضُ مِنْهُ؟',
  'مُجَرَّدُ الْإِخْبَارِ عَنِ الْمُسْنَدِ إِلَيْهِ', 'تَقْوِيَةُ الْحُكْمِ وَتَأْكِيدُهُ',
  "Musnad mufrad hanya mengabarkan musnad ilaih. Taqwiyat al-hukm adalah tujuan jumlah ghairu sababiyyah (ص١٨٣).")
q(1, 'فِي «مُحَمَّدٌ أَبُوهُ كَرِيمٌ» الْمُسْنَدُ جُمْلَةٌ سَبَبِيَّةٌ؛ مَا غَرَضُهَا؟',
  'وَصْلُ الْمُسْنَدِ إِلَيْهِ بِآبَائِهِ وَأَنَّهُ وَرِثَ الْمَآثِرَ عَنْهُمْ', 'إِفَادَةُ التَّجَدُّدِ وَالِاسْتِمْرَارِ',
  "Jumlah sababiyyah (dhamir kembali ke mubtada' tapi bukan musnad ilaih) menyambung subjek dengan leluhurnya, mis. «Khalid aba'uhu abthal».")
q(1, 'مَا غَرَضُ الْمُسْنَدِ الْجُمْلَةِ غَيْرِ السَّبَبِيَّةِ فِي «مُحَمَّدٌ يُعْطِي الْجَزِيلَ»؟',
  'تَقْوِيَةُ الْحُكْمِ', 'التَّحْقِيرُ',
  "Dhamir dalam khabar kembali ke musnad ilaih sehingga hukum menjadi kuat (ص١٨٣).")
q(1, 'إِذَا أُورِدَ الْمُسْنَدُ اسْمًا فَإِنَّهُ يُفِيدُ بِمَعُونَةِ السِّيَاقِ:',
  'الثُّبُوتَ وَالدَّوَامَ', 'الْحُدُوثَ وَالتَّجَدُّدَ',
  "Ism = tsubut & dawam; fi'l (mudhari') = hudus & tajaddud (ص١٨٤).")
q(1, 'لِمَ جَاءَ الْفِعْلُ «يَرْزُقُكُمْ» فِي ﴿هَلْ مِنْ خَالِقٍ غَيْرُ اللَّهِ يَرْزُقُكُمْ﴾؟',
  'لِتَجَدُّدِ الرِّزْقِ وَاسْتِمْرَارِهِ', 'لِثُبُوتِ الرِّزْقِ وَدَوَامِهِ الْمُطْلَقِ',
  "Rezeki datang terus-menerus dan terbarui; seandainya «raziqukum» (ism) tidak menunjukkan tajaddud itu (Fathir: 3).")
q(1, 'لِمَ جَاءَ الْمُسْنَدُ اسْمًا فِي ﴿وَكَلْبُهُمْ بَاسِطٌ ذِرَاعَيْهِ بِالْوَصِيدِ﴾؟',
  'لِإِفَادَةِ ثُبُوتِ الْبَسْطِ وَدَوَامِهِ', 'لِإِفَادَةِ حُدُوثِ الْبَسْطِ وَتَجَدُّدِهِ',
  "«Basithun» (ism fa'il) menunjukkan keadaan yang tetap; «yabsuthu» tidak mengandung itu (Al-Kahfi: 18).")
q(1, 'فِي ﴿أَوَلَمْ يَرَوْا إِلَى الطَّيْرِ فَوْقَهُمْ صَافَّاتٍ وَيَقْبِضْنَ﴾ جَاءَ «صَافَّاتٍ» اسْمًا وَ«يَقْبِضْنَ» فِعْلًا لِأَنَّ:',
  'الْأَصْلَ فِي الطَّيَرَانِ صَفُّ الْأَجْنِحَةِ، وَالْقَبْضَ طَارِئٌ عَلَى الْبَسْطِ', 'الْقَبْضَ هُوَ الْأَصْلُ وَالصَّفَّ طَارِئٌ عَلَيْهِ',
  "Menurut az-Zamakhsyari: terbang itu asalnya merentangkan sayap (ism), sedangkan melipatnya terjadi sewaktu-waktu (fi'l) (Al-Mulk: 19).")
q(1, 'لِمَ قِيلَ ﴿آمَنَّا﴾ فِعْلِيَّةً وَ﴿إِنَّا مَعَكُمْ﴾ اسْمِيَّةً مُؤَكَّدَةً فِي حَقِّ الْمُنَافِقِينَ؟',
  'لِأَنَّ إِيمَانَهُمْ ظَاهِرٌ عَارِضٌ، وَكُفْرَهُمْ رَاسِخٌ ثَابِتٌ', 'لِأَنَّ إِيمَانَهُمْ رَاسِخٌ، وَكُفْرَهُمْ عَارِضٌ',
  "Jumlah ismiyyah lebih kuat (tsubut & dawam) daripada fi'liyyah; kekafiran mereka mengakar dan imannya hanya lahiriah (Al-Baqarah: 14).")

# ============ 2. التعريف والتنكير ============
q(2, 'مَا الْغَرَضُ الْبَلَاغِيُّ لِلتَّعْرِيفِ بِالضَّمِيرِ لِلْمُتَكَلِّمِ فِي «أَنَا النَّبِيُّ لَا كَذِبْ»؟',
  'الْفَخْرُ وَالِاعْتِدَادُ بِالنَّفْسِ', 'الْعِتَابُ وَاللَّوْمُ',
  "Dhamir mutakallim: uns/tala'uf atau fakhr & i'tidad bin-nafs. 'Itab adalah ciri dhamir mukhathab (ص١١٢).")
q(2, 'فِي «أَبُو الْخَيْرِ جَارُكَ» وَ«أَنْفُ النَّاقَةِ حَضَرَ» جَاءَ التَّعْرِيفُ بِالْعَلَمِيَّةِ لِـ:',
  'التَّعْظِيمِ (بِالْكُنْيَةِ) وَالْإِهَانَةِ (بِاللَّقَبِ)', 'التَّفَاؤُلِ وَالتَّطَيُّرِ',
  "'Alam dipakai untuk ta'zhim atau ihanah lewat kunyah dan laqab (ص١١٦). Tafa'ul/tathayyur contohnya: «Sa'dun fi darika» / «as-Saffah qadim».")
q(2, 'يُشْتَرَطُ فِي التَّعْرِيفِ بِالْمَوْصُولِ:',
  'عِلْمُ الْمُتَكَلِّمِ وَالْمُخَاطَبِ بِالصِّلَةِ', 'كَوْنُ الصِّلَةِ جُمْلَةً اسْمِيَّةً دَائِمًا',
  "Syarat maushul: mukhathab mengetahui shilah (hubungan yang sudah dikenal). Shilah bisa fi'liyyah maupun ismiyyah (ص١١٨).")
q(2, 'مِنْ أَغْرَاضِ التَّعْرِيفِ بِالْمَوْصُولِ:',
  'الْإِيمَاءُ إِلَى وَجْهِ بِنَاءِ الْخَبَرِ، وَالتَّشْوِيقُ، وَاسْتِهْجَانُ التَّصْرِيحِ بِالِاسْمِ', 'الْإِيجَازُ بِإِحْضَارِ الْمُسْنَدِ إِلَيْهِ بِأَخْصَرِ طَرِيقٍ',
  "Iimaa' ke wajh bina' al-khabar, tasywiq, dan istihjan tasrih termasuk tujuan maushul. Ijaz adalah tujuan idhafah (ص١١٨، ١٣٢).")
q(2, 'مَا الْغَرَضُ مِنَ التَّعْرِيفِ بِاسْمِ الْإِشَارَةِ؟',
  'تَمْيِيزُ الْمُسْنَدِ إِلَيْهِ أَكْمَلَ تَمْيِيزٍ حَتَّى يَصِيرَ كَالْمُشَاهَدِ', 'إِخْفَاءُ الْأَمْرِ عَنْ غَيْرِ الْمُخَاطَبِ',
  "Isyarah: kamal tamyiz, ta'zhim/tahqir lewat qurb dan bu'd, tajsid al-ma'nawiyyat, talkhish. Ikhfa' adalah tujuan maushul (ص١٢٣).")
q(2, 'فِي ﴿ذَلِكَ الْكِتَابُ لَا رَيْبَ فِيهِ﴾ اسْتُعْمِلَ اسْمُ الْإِشَارَةِ لِلْبَعِيدِ لِـ:',
  'التَّعْظِيمِ وَعُلُوِّ الْمَنْزِلَةِ', 'التَّحْقِيرِ وَالْإِهَانَةِ',
  "Bu'd (jauh) dipakai untuk menunjukkan ketinggian derajat (ta'zhim).")
q(2, 'فِي «غَرَسْتُ شَجَرَةً فَأَثْمَرَتِ الشَّجَرَةُ» تَكُونُ «أَلْ» فِي «الشَّجَرَةُ»:',
  'لِلْعَهْدِ الْخَارِجِيِّ (الصَّرِيحِيِّ)', 'لِلْجِنْسِ',
  "Pohon yang disebut sebelumnya diulang dengan «al» = 'ahd kharijiy sharihiy. Jenis: «ar-rajulu khairun minal mar'ah».")
q(2, 'يُفِيدُ التَّعْرِيفُ بِالْإِضَافَةِ فِي «أَهْلُ مِصْرَ كِرَامٌ»:',
  'الْإِغْنَاءَ عَنْ تَفْصِيلٍ يَتَعَذَّرُ', 'الْعَهْدَ الذِّهْنِيَّ',
  "idhafah mengganti perincian yang mustahil (menyebut satu per satu penduduk Mesir) (ص١٣٢).")
q(2, 'لِمَ جَاءَ «رَجُلٌ» نَكِرَةً فِي ﴿وَجَاءَ مِنْ أَقْصَى الْمَدِينَةِ رَجُلٌ يَسْعَى﴾؟',
  'لِإِفَادَةِ أَنَّهُ فَرْدٌ غَيْرُ مُعَيَّنٍ لَا غَرَضَ فِي تَعْيِينِهِ', 'لِلتَّحْقِيرِ',
  "Tankir musnad ilaih: fard ghairu mu'ayyan (Al-Qashash: 20).")
q(2, 'التَّنْكِيرُ فِي «حَيَاةٌ» مِنْ ﴿وَلَكُمْ فِي الْقِصَاصِ حَيَاةٌ﴾ يُفِيدُ:',
  'التَّعْظِيمَ', 'التَّقْلِيلَ',
  "Nakirah di sini bermakna kehidupan yang agung dan besar (Al-Baqarah: 179).")
q(2, 'مَا مَعْنَى التَّنْكِيرِ فِي ﴿وَرِضْوَانٌ مِنَ اللَّهِ أَكْبَرُ﴾؟',
  'التَّقْلِيلُ: أَيْ رِضْوَانٌ قَلِيلٌ مِنْهُ أَكْبَرُ مِنَ الْجَنَّاتِ', 'التَّكْثِيرُ: رِضْوَانٌ كَثِيرٌ',
  "Taqlil: sedikit saja ridha Allah sudah lebih besar dari surga (At-Taubah: 72).")
q(2, 'تَنْكِيرُ الْمُسْنَدِ فِي ﴿هُدًى لِلْمُتَّقِينَ﴾ يُفِيدُ:',
  'التَّفْخِيمَ وَالتَّعْظِيمَ', 'التَّحْقِيرَ وَالتَّهْوِينَ',
  "Hidayah yang tidak terjangkau hakikatnya (Al-Baqarah: 2). Tankir musnad: tidak bermaksud qashr/'ahd, tafkhim, atau tahqir (contoh tahqir: «idza huwa amsa hilbatan») (ص١٨٨).")
q(2, 'مَا الْغَرَضُ مِنْ تَعْرِيفِ الْمُسْنَدِ فِي «زَيْدٌ الشَّاعِرُ»؟',
  'إِفَادَةُ الْقَصْرِ ادِّعَاءً وَمُبَالَغَةً', 'مُجَرَّدُ الْإِخْبَارِ',
  "Musnad ma'rifah → 'ahd atau qashr idda'i/mubalaghah; musnad nakirah → mujarrad ikhbar (ص١٨٨).")

# ============ 3. الذكر والحذف ============
q(3, 'مَا شَرْطَا الْحَذْفِ الْبَلَاغِيِّ؟',
  'قَرِينَةٌ تَدُلُّ عَلَى الْمَحْذُوفِ، وَسِرٌّ بَلَاغِيٌّ يُرَجِّحُهُ عَلَى الذِّكْرِ', 'كَوْنُ الْمَحْذُوفِ فَاعِلًا، وَوُجُودُ أَدَاةِ شَرْطٍ',
  "Tanpa qarinah, hadzf membuat makna kabur; tanpa sirr balaghi tidak ada alasan memilihnya.")
q(3, 'أَيُّ مَا يَلِي لَيْسَ مِنَ الْمَزَايَا الْعَامَّةِ لِلْحَذْفِ؟',
  'التَّفْصِيلُ وَالْإِطْنَابُ', 'الْإِيجَازُ',
  "Tiga faedah umum hadzf: ijaz, membangkitkan imajinasi mukhathab, dan menghindari 'abats. Tafshil/ithnab justru lawan ijaz.")
q(3, 'حُذِفَ الْمُسْنَدُ إِلَيْهِ فِي ﴿وَقَالَتْ عَجُوزٌ عَقِيمٌ﴾ (أَيْ: أَنَا عَجُوزٌ) لِـ:',
  'ضِيقِ الْمَقَامِ مِنْ تَعَجُّبٍ أَوْ حُزْنٍ', 'كَمَالِ الظُّهُورِ',
  "Hadzf karena dhiq al-maqam (heran/sedih) (Adz-Dzariyat: 29).")
q(3, 'سَبَبُ حَذْفِ الْمُسْنَدِ إِلَيْهِ فِي ﴿كَلَّا إِذَا بَلَغَتِ التَّرَاقِيَ﴾ (أَيِ: الرُّوحُ):',
  'ظُهُورُهُ وَدَلَالَةُ السِّيَاقِ عَلَيْهِ', 'ضِيقُ الْمَقَامِ',
  "Subjek (ruh) sudah jelas dari konteks (Al-Qiyamah: 26); sama halnya «hatta tawarat bil-hijab» (Shad: 32).")
q(3, 'مِنْ أَغْرَاضِ بِنَاءِ الْفِعْلِ لِلْمَفْعُولِ (حَذْفِ الْفَاعِلِ):',
  'الْخَوْفُ عَلَيْهِ أَوْ مِنْهُ، أَوِ الْجَهْلُ بِهِ، أَوْ سُرْعَةُ الِامْتِثَالِ', 'تَوْكِيدُ نِسْبَةِ الْفِعْلِ إِلَيْهِ',
  "Contoh: «wa qila ya ardhubla'i ma'aki... wa ghidha al-ma'u wa qudhiya al-amr» (Hud: 44).")
q(3, 'لِمَ ذُكِرَ الْمُسْنَدُ إِلَيْهِ «أُولَئِكَ» مَرَّتَيْنِ فِي ﴿أُولَئِكَ عَلَى هُدًى مِنْ رَبِّهِمْ وَأُولَئِكَ هُمُ الْمُفْلِحُونَ﴾؟',
  'لِزِيَادَةِ التَّقْرِيرِ وَالْإِيضَاحِ', 'لِضِيقِ الْمَقَامِ',
  "Dzikr musnad ilaih padahal ada qarinah = taqrir & idhah, tasjil, ithalah, taladzdzudz (Al-Baqarah: 5; ص١٠٨).")
q(3, 'ذُكِرَ الْمُسْنَدُ إِلَيْهِ فِي ﴿هِيَ عَصَايَ أَتَوَكَّأُ عَلَيْهَا﴾ لِـ:',
  'إِطَالَةِ الْكَلَامِ لِلتَّلَذُّذِ بِمُنَاجَاةِ الْمَحْبُوبِ', 'التَّعْرِيضِ بِغَبَاوَةِ السَّامِعِ',
  "Musa 'alaihissalam memperpanjang jawaban karena menikmati bermunajat (Thaha: 18).")
q(3, 'ذُكِرَ الْمُسْنَدُ فِي ﴿قَالَ بَلْ فَعَلَهُ كَبِيرُهُمْ هَذَا﴾ لِـ:',
  'التَّعْرِيضِ بِغَبَاوَةِ السَّامِعِ', 'تَعَجُّلِ الْمَسَرَّةِ',
  "Ibrahim menyindir kebodohan kaum yang menyembah berhala (Al-Anbiya': 63).")
q(3, 'حُذِفَ الْمُسْنَدُ فِي ﴿وَاللَّهُ وَرَسُولُهُ أَحَقُّ أَنْ يُرْضُوهُ﴾ لِـ:',
  'تَعْظِيمِ الْمُسْنَدِ إِلَيْهِ', 'ضِيقِ الْمَقَامِ وَخَوْفِ فَوَاتِ الْفُرْصَةِ',
  "Hadzf musnad: dhiq, ta'zhim musnad ilaih, ittiba' isti'mal, ta'kid/ikhtishash (At-Taubah: 62).")
q(3, 'سِرُّ حَذْفِ الْمُسْنَدِ فِي ﴿قُلْ لَوْ أَنْتُمْ تَمْلِكُونَ خَزَائِنَ رَحْمَةِ رَبِّي﴾:',
  'التَّأْكِيدُ وَالِاخْتِصَاصُ', 'ضِيقُ الْمَقَامِ',
  "Aslinya «law tamlikun tamlikun» (Al-Isra': 100): dengan menghilangkan fi'l pertama, dhamir munfashil menguatkan ikhtishash.")

# ============ 4. التقديم والتأخير ============
q(4, 'مَاذَا يُفِيدُ تَقْدِيمُ الْمُسْنَدِ إِلَيْهِ بَعْدَ أَدَاةِ النَّفْيِ فِي «مَا أَنَا قُلْتُ هَذَا الشِّعْرَ»؟',
  'نَفْيُ الْفِعْلِ عَنِ الْمُقَدَّمِ وَإِثْبَاتُهُ لِغَيْرِهِ', 'نَفْيُ الْفِعْلِ عَنْ كُلِّ أَحَدٍ',
  "Menurut 'Abdul Qahir: menafikan perbuatan dari yang didahulukan, menetapkan perbuatan itu terjadi, dan ada pelaku lain (ص١٥١).")
q(4, 'لِمَ كَانَتْ عِبَارَةُ «مَا أَنَا قُلْتُ هَذَا الشِّعْرَ وَلَا قَالَهُ أَحَدٌ» خَطَأً؟',
  'لِأَنَّهَا تَتَنَاقَضُ: أَثْبَتَتْ وُقُوعَ الْفِعْلِ ثُمَّ نَفَتْهُ عَنْ كُلِّ أَحَدٍ', 'لِأَنَّ «لَا» لَا تَدْخُلُ عَلَى الْفِعْلِ الْمَاضِي',
  "Pola «ma ana qultu» menetapkan bahwa perbuatan itu terjadi (oleh orang lain); menegasikannya dari semua orang bertentangan.")
q(4, 'أَيُّ الْعِبَارَاتِ التَّالِيَةِ صَحِيحَةٌ؟',
  'مَا أَنَا قُلْتُ هَذَا الشِّعْرَ بَلْ قَالَهُ غَيْرِي', 'مَا أَنَا قُلْتُ شِعْرًا قَطُّ',
  "Yang kedua salah karena menafikan hal yang umum (qat-tu) padahal pola ini mengakui ada yang mengatakannya; perbaikannya «ma qultu syi'ran qatt».")
q(4, 'تَقْدِيمُ الْمُسْنَدِ إِلَيْهِ عَلَى الْخَبَرِ الْفِعْلِيِّ الْمُثْبَتِ مِثْلُ «أَنَا فَعَلْتُ» يُفِيدُ:',
  'الِاخْتِصَاصَ أَوِ التَّوْكِيدَ وَتَقْوِيَةَ الْحُكْمِ بِحَسَبِ السِّيَاقِ', 'النَّفْيَ دَائِمًا',
  "Pada itsbat: ikhtishash atau taukid; siyaq yang menentukan (ص١٥٤).")
q(4, 'التَّقْدِيمُ فِي ﴿فَهُمْ لَا يُؤْمِنُونَ﴾ [يس: ٧] جَاءَ لِـ:',
  'التَّوْكِيدِ وَتَقْوِيَةِ الْحُكْمِ', 'الِاخْتِصَاصِ فَقَطْ',
  "Maksudnya menguatkan penafian iman; bukan pengkhususan (Yasin: 7).")
q(4, '«مِثْلُكَ لَا يَبْخَلُ» كِنَايَةٌ عَنْ:',
  'نَفْيِ الْبُخْلِ عَنِ الْمُخَاطَبِ نَفْسِهِ', 'نَفْيِ الْبُخْلِ عَنْ شَخْصٍ آخَرَ يُشْبِهُهُ',
  "Tidak dimaksudkan orang lain yang serupa (ص١٦١).")
q(4, 'مَا مَعْنَى «كُلُّ ذَلِكَ لَمْ يَكُنْ»؟',
  'عُمُومُ السَّلْبِ: لَمْ يَقَعْ شَيْءٌ مِنْ ذَلِكَ', 'سَلْبُ الْعُمُومِ: وَقَعَ بَعْضُهُ وَلَمْ يَقَعْ بَعْضُهُ',
  "Kull + nafi = 'umum as-salb; nafi + kull = salb al-'umum (ص١٦٣).")
q(4, 'مَا مَعْنَى «مَا كُلُّ مَا يَتَمَنَّى الْمَرْءُ يُدْرِكُهُ»؟',
  'سَلْبُ الْعُمُومِ: يُدْرِكُ بَعْضَ مَا يَتَمَنَّى وَلَا يُدْرِكُ بَعْضَهُ', 'عُمُومُ السَّلْبِ: لَا يُدْرِكُ شَيْئًا مِمَّا يَتَمَنَّى',
  "Nafi mendahului kull, sehingga yang dinafikan adalah keseluruhannya (sebagian terpenuhi) — salb al-'umum.")
q(4, 'لِمَ قُدِّمَ الْمُسْنَدُ «لَكُمْ» فِي ﴿لَكُمْ دِينُكُمْ وَلِيَ دِينِ﴾؟',
  'لِإِفَادَةِ الْقَصْرِ: دِينُكُمْ مَقْصُورٌ عَلَيْكُمْ وَدِينِي عَلَيَّ', 'لِلتَّشْوِيقِ إِلَى الْمُسْنَدِ إِلَيْهِ',
  "Taqdim musnad antara lain untuk qashr (Al-Kafirun: 6).")
q(4, 'تَقْدِيمُ الْمَفْعُولِ «إِيَّاكَ» فِي ﴿إِيَّاكَ نَعْبُدُ﴾ يُفِيدُ:',
  'الِاخْتِصَاصَ: قَصْرَ الْعِبَادَةِ عَلَى اللَّهِ', 'التَّوْكِيدَ فَقَطْ دُونَ اخْتِصَاصٍ',
  "Taqdim ma'mul 'ala 'amil umumnya ikhtishash (Al-Fatihah: 5).")
q(4, 'لِمَ قُدِّمَ ضَمِيرُ الْمُخَاطَبِينَ فِي ﴿نَحْنُ نَرْزُقُكُمْ وَإِيَّاهُمْ﴾ [الأنعام: ١٥١]؟',
  'لِأَنَّ الْخِطَابَ لِلْفُقَرَاءِ (مِنْ إِمْلَاقٍ) فَرِزْقُهُمْ أَهَمُّ', 'لِأَنَّ الْخِطَابَ لِلْأَغْنِيَاءِ فَرِزْقُ الْأَوْلَادِ أَهَمُّ',
  "Di Al-An'am 151 (min imlaq) rezeki orang tua didahulukan; di Al-Isra' 31 (khasyyata imlaq) rezeki anak didahulukan.")
q(4, 'فِي «زَيْدًا عَرَفْتُهُ» إِذَا قُدِّرَ الْعَامِلُ الْمُفَسِّرُ بَعْدَ الْمَنْصُوبِ (زَيْدًا عَرَفْتُ عَرَفْتُهُ) أَفَادَ:',
  'التَّخْصِيصَ', 'التَّوْكِيدَ',
  "Jika muqaddar sesudah manshub = takhshish; jika sebelumnya («'araftu zaidan 'araftuhu») = taukid (ص٢٣٧).")

# ============ 5. التقييد بالمفعول والشرط ============
q(5, 'مَا الْغَرَضُ الْأَسَاسِيُّ مِنْ تَقْيِيدِ الْفِعْلِ بِالْمَفْعُولِ وَسَائِرِ الْقُيُودِ؟',
  'تَرْبِيَةُ الْفَائِدَةِ أَيْ تَكْثِيرُهَا', 'اخْتِصَارُ الْعِبَارَةِ',
  "Makin banyak qayd, makin besar faedah; maqam yang menentukan (ص٢١٧).")
q(5, 'الْقَيْدُ «بِأَفْوَاهِكُمْ» فِي ﴿ذَلِكُمْ قَوْلُكُمْ بِأَفْوَاهِكُمْ﴾ يُفِيدُ:',
  'تَأْكِيدَ الْإِنْكَارِ وَالزَّجْرَ', 'الِاحْتِرَازَ عَنْ قَوْلٍ بِغَيْرِ الْفَمِ',
  "Qayd menguatkan pengingkaran dan celaan (Al-Ahzab: 4 dan sejenisnya).")
q(5, 'حُذِفَ الْمَفْعُولُ فِي ﴿هَلْ يَسْتَوِي الَّذِينَ يَعْلَمُونَ وَالَّذِينَ لَا يَعْلَمُونَ﴾ لِـ:',
  'إِثْبَاتِ الْمَعْنَى لِلْفَاعِلِ فِي نَفْسِهِ بِلَا مَفْعُولٍ مُعَيَّنٍ', 'اسْتِهْجَانِ ذِكْرِهِ',
  "Fi'l mutaaddi diperlakukan seperti lazim: yang berilmu vs yang tidak berilmu secara mutlak (Az-Zumar: 9).")
q(5, 'سِرُّ حَذْفِ الْمَفْعُولِ فِي ﴿مَنْ يَشَأِ اللَّهُ يُضْلِلْهُ﴾ هُوَ:',
  'الْإِيضَاحُ بَعْدَ الْإِبْهَامِ', 'التَّعْمِيمُ فِي كُلِّ شَيْءٍ',
  "Pada «man yasya'» maf'ul muqaddar (idhlalahu), lalu dijelaskan oleh jawab syarath (Al-An'am: 39).")
q(5, 'الْأَدَاةُ الَّتِي يُشْتَرَطُ فِيهَا الْقَطْعُ بِوُقُوعِ الشَّرْطِ هِيَ:',
  'إِذَا', 'إِنْ',
  "«Idza» untuk yang pasti/kuat terjadi (biasanya fi'l madhi); «in» untuk yang diragukan atau jarang (ص١٩٧).")
q(5, 'الْأَصْلُ فِي «إِنْ» الشَّرْطِيَّةِ أَنْ تَدْخُلَ عَلَى:',
  'الْمُضَارِعِ، وَالشَّرْطُ غَيْرُ مَقْطُوعٍ بِوُقُوعِهِ', 'الْمَاضِي، وَالشَّرْطُ مَقْطُوعٌ بِوُقُوعِهِ',
  "In = syarat yang tidak diyakini terjadi, asalnya masuk pada mudhari'.")
q(5, '«لَوْ» تُفِيدُ فِي الْأَصْلِ:',
  'الشَّرْطَ فِي الْمَاضِي مَعَ الْقَطْعِ بِانْتِفَاءِ الشَّرْطِ وَالْجَوَابِ', 'الشَّرْطَ فِي الْمُسْتَقْبَلِ مَعَ التَّرَدُّدِ',
  "Law: imtina' al-jawab li imtina' asy-syarth; kedua jumlahnya madhi (ص٢١٢).")
q(5, 'لِمَ قِيلَ ﴿إِذَا جَاءَتْهُمُ الْحَسَنَةُ﴾ وَ﴿إِنْ تُصِبْهُمْ سَيِّئَةٌ﴾؟',
  'لِأَنَّ الْحَسَنَةَ كَثِيرَةُ الْوُقُوعِ وَالسَّيِّئَةَ نَادِرَةٌ', 'لِأَنَّ السَّيِّئَةَ مُحَقَّقَةُ الْوُقُوعِ وَالْحَسَنَةَ مَشْكُوكٌ فِيهَا',
  "Hasanah (ma'rifah dengan al jinsiyyah) banyak terjadi → idza + madhi; sayyi'ah (nakirah) jarang → in + mudhari' (Al-A'raf: 131).")
q(5, 'فِي ﴿لَوْ كَانَ فِيهِمَا آلِهَةٌ إِلَّا اللَّهُ لَفَسَدَتَا﴾ تَدُلُّ «لَوْ» عَلَى:',
  'امْتِنَاعِ الْفَسَادِ لِامْتِنَاعِ تَعَدُّدِ الْآلِهَةِ', 'تَحَقُّقِ الْفَسَادِ لِتَحَقُّقِ الشَّرْطِ',
  "Karena tidak ada tuhan selain Allah, kerusakan tidak terjadi (Al-Anbiya': 22).")
q(5, 'اسْتُعْمِلَتْ «إِنْ» فِي ﴿وَإِنْ كُنْتُمْ فِي رَيْبٍ مِمَّا نَزَّلْنَا﴾ مَوْضِعَ «إِذَا» لِـ:',
  'التَّوْبِيخِ عَلَى الرَّيْبِ', 'التَّفَاؤُلِ',
  "Tanzil al-muhaqqaq manzilat ghair al-muhaqqaq: bisa karena istib'ad, istitsqal, atau taubikh — di sini taubikh (Al-Baqarah: 23).")

# ============ 6. التخصيص بالإضافة والوصف ============
q(6, 'مَا الْغَرَضُ مِنْ تَخْصِيصِ الْمُسْنَدِ بِالْوَصْفِ أَوْ بِالْإِضَافَةِ؟',
  'تَرْبِيَةُ الْفَائِدَةِ وَتَكْثِيرُهَا', 'التَّعْظِيمُ دَائِمًا',
  "Karena ziyadat al-mabna tadullu 'ala katsrat al-ma'na (ص١٩٣).")
q(6, '«زُهَيْرٌ شَاعِرُ حِكْمَةٍ» مِثَالٌ لِتَخْصِيصِ الْمُسْنَدِ بـِ:',
  'الْإِضَافَةِ', 'الْوَصْفِ',
  "«Sya'iru hikmatin» = idhafah; «sya'irun faris» = washf.")
q(6, '«امْرُؤُ الْقَيْسِ شَاعِرٌ فَارِسٌ» مِثَالٌ لِتَخْصِيصِ الْمُسْنَدِ بـِ:',
  'الْوَصْفِ', 'الْإِضَافَةِ',
  "«Faris» adalah sifat bagi musnad «sya'irun».")
q(6, 'فِي ﴿مَا كَانَ مُحَمَّدٌ أَبَا أَحَدٍ مِنْ رِجَالِكُمْ وَلَكِنْ رَسُولَ اللَّهِ وَخَاتَمَ النَّبِيِّينَ﴾ جَاءَ الْمُسْنَدُ مُخَصَّصًا بِالْإِضَافَةِ لِـ:',
  'تَكْثِيرِ الْفَائِدَةِ وَالتَّعْظِيمِ', 'التَّحْقِيرِ',
  "Musnad dikhususkan dengan idhafah untuk banyak faedah, lalu dima'rifatkan untuk ta'zhim (Al-Ahzab: 40).")
q(6, 'مِنْ أَغْرَاضِ وَصْفِ الْمُسْنَدِ إِلَيْهِ إِذَا كَانَ نَكِرَةً:',
  'تَقْلِيلُ الِاشْتِرَاكِ', 'رَفْعُ احْتِمَالِ غَيْرِهِ فَقَطْ',
  "Pada ma'rifah: takhshish (rafa' ihtimal ghairih); pada nakirah: taqlil al-isytirak (ص١٤١).")

# ============ 7. التأكيد ============
q(7, 'يُلْقَى الْخَبَرُ بِلَا تَوْكِيدٍ إِذَا كَانَ الْمُخَاطَبُ:',
  'خَالِيَ الذِّهْنِ (ابْتِدَائِيٌّ)', 'مُتَرَدِّدًا فِي الْحُكْمِ',
  "Tiga adhrub: ibtida'i (khali dzihn, tanpa taukid), thalabi (ragu, satu penguat), inkari (ingkar, penguat sebanyak ingkarnya) (ص٤٤).")
q(7, 'الضَّرْبُ الطَّلَبِيُّ مِنَ الْخَبَرِ هُوَ مَا يُخَاطَبُ بِهِ:',
  'الْمُتَرَدِّدُ فِي الْحُكْمِ، وَيُؤَكَّدُ بِمُؤَكِّدٍ وَاحِدٍ اسْتِحْسَانًا', 'الْمُنْكِرُ، وَيُؤَكَّدُ بِأَكْثَرَ مِنْ مُؤَكِّدٍ وُجُوبًا',
  "Thalabi: satu penguat (mis. «inna Zaidan munthaliq»), inkari: penguat wajib sesuai kadar ingkar.")
q(7, 'الضَّرْبُ الْإِنْكَارِيُّ مِثَالُهُ:',
  'وَاللَّهِ إِنَّ زَيْدًا لَمُنْطَلِقٌ', 'زَيْدٌ مُنْطَلِقٌ',
  "Dengan sumpah, inna, dan lam = tiga penguat untuk mukhathab yang menolak.")
q(7, 'جَاءَ الْخَبَرُ مُؤَكَّدًا فِي ﴿وَلَا تُخَاطِبْنِي فِي الَّذِينَ ظَلَمُوا إِنَّهُمْ مُغْرَقُونَ﴾ لِأَنَّ:',
  'الْمُخَاطَبَ نُزِّلَ مَنْزِلَةَ الْمُتَرَدِّدِ بَعْدَ الْأَمْرِ بِصُنْعِ الْفُلْكِ', 'الْمُخَاطَبَ مُنْكِرٌ حَقِيقَةً',
  "Kalimat sebelumnya membuat mukhathab tersulut tanya, sehingga khali dzihn diperlakukan seperti ragu (Hud: 37).")
q(7, 'يُؤَكَّدُ الْمُسْنَدُ إِلَيْهِ بِـ«كُلُّهُمْ» فِي «جَاءَ الْقَوْمُ كُلُّهُمْ» لِـ:',
  'تَأْكِيدِ الْعُمُومِ وَرَفْعِ احْتِمَالِ التَّجَوُّزِ', 'دَفْعِ تَوَهُّمِ السَّهْوِ',
  "Kulluhum mengukuhkan makna 'umum dan menolak dugaan majaz (hanya sebagian). Dugaan lupa/sahw ditepis dengan pengulangan lafzhi («ja'ani Muhammadun Muhammad»).")
q(7, 'فِي «جَاءَنِي مُحَمَّدٌ مُحَمَّدٌ» التَّوْكِيدُ اللَّفْظِيُّ يَدْفَعُ:',
  'تَوَهُّمَ السَّهْوِ أَوِ الْغَلَطِ', 'تَوَهُّمَ التَّجَوُّزِ فِي الْإِسْنَادِ',
  "Dugaan tajawwuz ditepis dengan «nafsuhu/'ainuhu» (ص١٤٣).")
q(7, 'مَعَ النَّكِرَةِ فِي ﴿وَكُلَّ شَيْءٍ فَصَّلْنَاهُ تَفْصِيلًا﴾ تَكُونُ «كُلَّ»:',
  'تَأْسِيسًا لِأَنَّ الشُّمُولَ لَا يُفَادُ إِلَّا بِهَا', 'تَوْكِيدًا لِأَنَّ الشُّمُولَ مُفَادٌ بِدُونِهَا',
  "Dengan ma'rifah, kull = taukid; dengan nakirah, kull = ta'sis (Al-Isra': 12).")

# ============ 8. خروج الكلام على خلاف مقتضى الظاهر ============
q(8, 'جَاءَ فَاعِلُ «نِعْمَ» ضَمِيرًا مُسْتَتِرًا فِي «نِعْمَ رَجُلًا زَيْدٌ» لِـ:',
  'الْإِيضَاحِ بَعْدَ الْإِبْهَامِ (تَمْيِيزٌ يُفَسِّرُهُ)', 'التَّعْرِيضِ بِغَبَاوَةِ الْمُخَاطَبِ',
  "Dhamir mubham lalu dijelaskan; termasuk bentuk wadh' al-mudhmar maudhi' al-mudhhar (ص٢٤٦).")
q(8, 'مَا سِرُّ الْإِتْيَانِ بِضَمِيرِ الشَّأْنِ فِي ﴿قُلْ هُوَ اللَّهُ أَحَدٌ﴾؟',
  'تَفْخِيمُ الشَّأْنِ وَتَثْبِيتُهُ فِي النَّفْسِ', 'التَّحْقِيرُ',
  "Dhamir yang belum jelas rujukannya membuat pendengar menanti penjelasan, sehingga hal itu terasa besar.")
q(8, 'فِي ﴿قُلْ هُوَ اللَّهُ أَحَدٌ * اللَّهُ الصَّمَدُ﴾ وُضِعَ الْمُظْهَرُ «اللَّهُ» مَوْضِعَ الْمُضْمَرِ لِـ:',
  'زِيَادَةِ التَّمْكِينِ وَالتَّقْرِيرِ', 'كَمَالِ الْإِبْهَامِ',
  "Wadh' al-mudhhar maudhi' al-mudhmar: kamal 'inayah, ta'ridh bi-ghabawah, kamal zhuhur, tamkin & taqrir (ص٢٤٨).")
q(8, 'الِالْتِفَاتُ عِنْدَ الْجُمْهُورِ هُوَ:',
  'التَّعْبِيرُ عَنْ مَعْنًى بِطَرِيقٍ مِنَ التَّكَلُّمِ أَوِ الْخِطَابِ أَوِ الْغَيْبَةِ بَعْدَ التَّعْبِيرِ عَنْهُ بِطَرِيقٍ آخَرَ مِنْهَا', 'تَقْدِيمُ مَا حَقُّهُ التَّأْخِيرُ',
  "Iltifat = perpindahan antara tiga thariq tersebut; Sakaki menambah kasus muqtadha azh-zhahir (ص٢٥٣).")
q(8, 'أَوَّلُ مَنْ أَطْلَقَ تَسْمِيَةَ «الِالْتِفَاتِ» هُوَ:',
  'الْأَصْمَعِيُّ', 'السَّكَّاكِيُّ',
  "Al-Asma'i, dalam «iltifatat Jarir»; as-Sakkaki memperluas definisinya.")
q(8, 'نَوْعُ الِالْتِفَاتِ فِي ﴿وَمَا لِيَ لَا أَعْبُدُ الَّذِي فَطَرَنِي وَإِلَيْهِ تُرْجَعُونَ﴾:',
  'مِنَ التَّكَلُّمِ إِلَى الْخِطَابِ', 'مِنَ الْخِطَابِ إِلَى الْغَيْبَةِ',
  "Mula-mula ia menyatakan keheranan atas dirinya (istimalah), lalu menoleh memperingatkan mereka (Yasin: 22).")
q(8, 'فِي ﴿إِنَّا أَعْطَيْنَاكَ الْكَوْثَرَ فَصَلِّ لِرَبِّكَ﴾ الِالْتِفَاتُ:',
  'مِنَ التَّكَلُّمِ إِلَى الْغَيْبَةِ', 'مِنَ الْغَيْبَةِ إِلَى الْخِطَابِ',
  "«Fashalli li rabbika» padahal asalnya «lana»; menyebut «rabb» mendorong shalat (Al-Kautsar: 1–2).")
q(8, 'فِي ﴿مَالِكِ يَوْمِ الدِّينِ * إِيَّاكَ نَعْبُدُ﴾ الِالْتِفَاتُ:',
  'مِنَ الْغَيْبَةِ إِلَى الْخِطَابِ', 'مِنَ التَّكَلُّمِ إِلَى الْغَيْبَةِ',
  "Pujian ghaibah berubah menjadi sapaan langsung: tambah khusyu' dan taqarrub (Al-Fatihah: 4–5).")
q(8, 'فِي ﴿فَسُقْنَاهُ إِلَى بَلَدٍ مَيِّتٍ فَأَحْيَيْنَا بِهِ الْأَرْضَ﴾ بَعْدَ ﴿أَرْسَلَ الرِّيَاحَ﴾ الِالْتِفَاتُ:',
  'مِنَ الْغَيْبَةِ إِلَى التَّكَلُّمِ لِأَهَمِّيَّةِ السَّوْقِ وَالْإِحْيَاءِ', 'مِنَ الْخِطَابِ إِلَى الْغَيْبَةِ',
  "Perpindahan dari «arsala» (ghaibah) ke «fasuqnahu... fa-ahyaina» (takallum) untuk menonjolkan kekuasaan (Fathir: 9).")
q(8, 'فِي ﴿فَإِنْ يَصْبِرُوا فَالنَّارُ مَثْوًى لَهُمْ﴾ بَعْدَ ﴿فَأَصْبَحْتُمْ مِنَ الْخَاسِرِينَ﴾ الِالْتِفَاتُ:',
  'مِنَ الْخِطَابِ إِلَى الْغَيْبَةِ لِإِبْعَادِهِمْ عَنْ سَاحَةِ الْخِطَابِ', 'مِنَ الْغَيْبَةِ إِلَى الْخِطَابِ لِلتَّقَرُّبِ',
  "Perpindahan dari «fa-ashbahtum» (khithab) ke «yashbiru» (ghaibah) (Fushshilat: 23–24).")
q(8, 'التَّعْبِيرُ عَنِ الْمُسْتَقْبَلِ بِالْمَاضِي فِي ﴿وَنُفِخَ فِي الصُّورِ فَصَعِقَ﴾ سِرُّهُ:',
  'تَحَقُّقُ الْوُقُوعِ', 'اسْتِحْضَارُ الصُّورَةِ',
  "Mustaqbal → madhi untuk tahaqquq al-wuqu' (Az-Zumar: 68); madhi → mudhari' untuk istihdhar ash-shurah.")
q(8, 'فِي ﴿أَرْسَلَ الرِّيَاحَ فَتُثِيرُ سَحَابًا﴾ عُبِّرَ عَنِ الْمَاضِي بِالْمُضَارِعِ لِـ:',
  'اسْتِحْضَارِ الصُّورَةِ الْعَجِيبَةِ الدَّالَّةِ عَلَى الْقُدْرَةِ', 'تَحَقُّقِ الْوُقُوعِ',
  "«Fatutsiru» menghadirkan gambaran awan yang bergerak seolah terlihat sekarang (Fathir: 9).")
q(8, 'أُسْلُوبُ الْحَكِيمِ يَشْمَلُ:',
  'تَلَقِّيَ الْمُخَاطَبِ بِغَيْرِ مَا يَتَرَقَّبُ، وَتَلَقِّيَ السَّائِلِ بِغَيْرِ مَا يَتَطَلَّبُ', 'التَّعْبِيرَ بِالْأَمْرِ عَنِ الْخَبَرِ دَائِمًا',
  "Uslub al-hakim: membawa ucapan lawan bicara pada selain maksudnya, atau menjawab penanya dengan yang lebih penting baginya (ص٢٦٦).")
q(8, '﴿يَسْأَلُونَكَ عَنِ الْأَهِلَّةِ قُلْ هِيَ مَوَاقِيتُ لِلنَّاسِ وَالْحَجِّ﴾ مِنْ أُسْلُوبِ الْحَكِيمِ لِأَنَّ:',
  'السُّؤَالَ عَنِ السَّبَبِ أُجِيبَ بِالْحِكْمَةِ لِأَنَّهَا الْأَهَمُّ لَهُمْ', 'السُّؤَالَ أُجِيبَ بِمَا سَأَلُوا عَنْهُ تَمَامًا',
  "Mereka bertanya tentang sebab perubahan bulan sabit; dijawab tentang manfaatnya (Al-Baqarah: 189). Hajjaj–Ibnul Qab'atsa adalah contoh jenis pertama.")

# ============ 9. نصوص تطبيقية على الأساليب السابقة ============
q(9, 'مَا أَوَّلُ خُطْوَةٍ فِي التَّحْلِيلِ الْبَلَاغِيِّ لِلنَّصِّ؟',
  'قِرَاءَةُ الْمَقَامِ وَحَالِ الْمُخَاطَبِ', 'اسْتِخْرَاجُ الصُّوَرِ الْبَيَانِيَّةِ فَقَطْ',
  "Urutan: maqam & hal mukhathab → musnad ilaih → musnad → muta'alliqat → khuruj 'an muqtadha azh-zhahir → bandingkan dengan pengganti (talkhis hlm 12).")
q(9, 'فِي ﴿وَجَاءَ مِنْ أَقْصَى الْمَدِينَةِ رَجُلٌ يَسْعَى﴾ جَاءَ الْفِعْلُ «يَسْعَى» مُضَارِعًا لِـ:',
  'اسْتِحْضَارِ الْحَدَثِ وَتَجَدُّدِهِ', 'ثُبُوتِ السَّعْيِ وَدَوَامِهِ',
  "Mudhari' = hudus & tajaddud (Yasin: 20).")
q(9, 'تَقْدِيمُ الْجَارِّ «إِلَيْهِ» فِي ﴿وَإِلَيْهِ تُرْجَعُونَ﴾ يُفِيدُ:',
  'الِاخْتِصَاصَ: لَا يَرْجِعُ النَّاسُ إِلَّا إِلَى اللَّهِ', 'الِالْتِفَاتَ',
  "Taqdim ma'mul (jar-majrur) 'ala 'amilnya = ikhtishash (ص٢٣٧). Iltifat-nya terletak pada perpindahan takallum → khithab.")
q(9, 'فِي ﴿إِنَّمَا نَحْنُ مُسْتَهْزِئُونَ﴾ أُسْلُوبُ:',
  'الْقَصْرِ بِـ«إِنَّمَا»', 'الِالْتِفَاتِ',
  "Innama termasuk thuruq qashr; maqshur 'alaih = yang terakhir.")
q(9, 'فِي ﴿اللَّهُ يَسْتَهْزِئُ بِهِمْ﴾ تَقْدِيمُ الْمُسْنَدِ إِلَيْهِ عَلَى الْخَبَرِ الْفِعْلِيِّ يُفِيدُ:',
  'تَقْوِيَةَ الْحُكْمِ وَتَأْكِيدَهُ', 'نَفْيَ الْفِعْلِ',
  "Pada itsbat, taqdim musnad ilaih = taqwiyat al-hukm/ikhtishash (ص١٥٤).")
q(9, 'فِي بَيْتِ الْمُتَنَبِّي «وَمَا أَنَا أَسْقَمْتُ جِسْمِي بِهِ * وَلَا أَنَا أَضْرَمْتُ فِي الْقَلْبِ نَارَا» أُفِيدَ:',
  'الِاخْتِصَاصُ: نَفْيُ الْفِعْلِ عَنْهُ وَإِثْبَاتُهُ لِغَيْرِهِ', 'التَّوْكِيدُ فَقَطْ',
  "Pola «ma ana fa'altu» (ص١٥١): menafikan dari Mutanabbi, menetapkan pelakunya orang lain.")
q(9, 'عِنْدَ تَحْلِيلِ نَصٍّ يُقَارِنُ الدَّارِسُ بَيْنَ الصِّيغَةِ الْوَارِدَةِ وَالصِّيغَةِ الْبَدِيلَةِ لِيَسْتَخْرِجَ:',
  'السِّرَّ الْبَلَاغِيَّ الَّذِي يُفِيدُهُ التَّعْبِيرُ الْوَارِدُ دُونَ غَيْرِهِ', 'الْخَطَأَ النَّحْوِيَّ فِي الْجُمْلَةِ',
  "Misal membandingkan «ar-rajulu» dengan «wa raawadathu imra'atul 'aziz»: yang dicari adalah rahasia balaghinya.")

# ============ 10. القصر ============
q(10, 'عَرَّفَ الْبَلَاغِيُّونَ الْقَصْرَ اصْطِلَاحًا بِأَنَّهُ:',
  'تَخْصِيصُ شَيْءٍ بِشَيْءٍ بِطَرِيقٍ مَخْصُوصٍ', 'تَقْيِيدُ الْفِعْلِ بِالْمَفْعُولِ',
  "Qayd «bi-thariq makhshush» mengecualikan pengkhususan tanpa thuruq qashr.")
q(10, 'الْقَصْرُ فِي اللُّغَةِ بِمَعْنَى:',
  'الْحَبْسُ، كَمَا فِي ﴿حُورٌ مَقْصُورَاتٌ فِي الْخِيَامِ﴾', 'الْقَطْعُ وَالْفَصْلُ',
  "Maqshurat = terkurung/terpelihara; mereka menjaga pandangan hanya pada suami (Ar-Rahman: 72).")
q(10, 'أَرْكَانُ الْقَصْرِ:',
  'الْمَقْصُورُ، وَالْمَقْصُورُ عَلَيْهِ، وَالطَّرِيقُ (مَعَ الْمَنْفِيِّ عَنْهُ)', 'الْمُسْنَدُ، وَالْمُسْنَدُ إِلَيْهِ، وَالْمُتَعَلِّقَاتُ فَقَطْ',
  "Arkan qashr: maqshur, maqshur 'alaih, (manfi 'anhu), dan thariq.")
q(10, 'فِي «مَا شَاعِرٌ إِلَّا زُهَيْرٌ» الْمَقْصُورُ وَالْمَقْصُورُ عَلَيْهِ:',
  'الْمَقْصُورُ: الشَّاعِرِيَّةُ، وَالْمَقْصُورُ عَلَيْهِ: زُهَيْرٌ (صِفَةٌ عَلَى مَوْصُوفٍ)', 'الْمَقْصُورُ: زُهَيْرٌ، وَالْمَقْصُورُ عَلَيْهِ: الشَّاعِرِيَّةُ',
  "Maqshur 'alaih = yang setelah illa. Sifat dibatasi pada mawshuf = qashr shifat 'ala mawshuf.")
q(10, '«مَا زُهَيْرٌ إِلَّا شَاعِرٌ» مِنْ قَصْرِ:',
  'مَوْصُوفٍ عَلَى صِفَةٍ', 'صِفَةٍ عَلَى مَوْصُوفٍ',
  "Zuhair (mawshuf) dibatasi pada sifat 'penyair' saja (bukan sifat lain, mis. 'kaatib').")
q(10, 'الْقَصْرُ الْحَقِيقِيُّ الِادِّعَائِيُّ مِثَالُهُ:',
  '﴿إِنَّمَا يَخْشَى اللَّهَ مِنْ عِبَادِهِ الْعُلَمَاءُ﴾', 'زُهَيْرٌ شَاعِرٌ لَا كَاتِبٌ',
  "Penafian umum yang dilandasi mubalaghah (kenyataannya ada selain ulama yang takut kepada Allah) (Fathir: 28).")
q(10, 'الْقَصْرُ الْإِضَافِيُّ هُوَ مَا يَكُونُ الْمَنْفِيُّ فِيهِ:',
  'مُعَيَّنًا بِالنِّسْبَةِ إِلَى شَيْءٍ آخَرَ', 'عَامًّا يَشْمَلُ كُلَّ مَا سِوَى الْمَقْصُورِ عَلَيْهِ',
  "Idhafi: manfi tertentu; haqiqi: manfi umum.")
q(10, 'قَصْرُ الْقَلْبِ يُخَاطَبُ بِهِ:',
  'مَنْ يَعْتَقِدُ عَكْسَ الْحُكْمِ', 'مَنْ يَعْتَقِدُ الشَّرِكَةَ',
  "Qalb = lawan keyakinan; ifrad = menyangka ada syirkah; ta'yin = ragu di antara dua (Mulakhkhas ص١٨).")
q(10, 'قَصْرُ الْإِفْرَادِ يُخَاطَبُ بِهِ:',
  'مَنْ يَعْتَقِدُ الشَّرِكَةَ بَيْنَ شَيْئَيْنِ فِي الْحُكْمِ', 'الْمُتَرَدِّدُ بَيْنَ شَيْئَيْنِ لَا يَدْرِي أَيُّهُمَا',
  "Contoh: «Muhammad al-jawad la 'Ali» bagi yang menyangka keduanya sama-sama dermawan.")
q(10, 'قَصْرُ التَّعْيِينِ يُخَاطَبُ بِهِ:',
  'الْمُتَرَدِّدُ فِي تَعْيِينِ الْمَقْصُورِ عَلَيْهِ بَيْنَ أَمْرَيْنِ', 'مَنْ يَعْتَقِدُ عَكْسَ الْحُكْمِ',
  "Contoh: «a'Amrun am Bakrun? innama an-najihu 'Amrun».")
q(10, 'أَيُّ مَا يَلِي لَيْسَ مِنَ الطُّرُقِ الْأَرْبَعَةِ الْأَصْلِيَّةِ لِلْقَصْرِ؟',
  'الِالْتِفَاتُ', 'النَّفْيُ وَالِاسْتِثْنَاءُ',
  "Empat thuruq: 'athf (la/bal/lakin), nafi-istitsna', innama, taqdim. Dhamir fashl dan ta'rif dengan al ditambahkan sebagian ulama (ص٢٢).")
q(10, 'فِي الْقَصْرِ بِـ«إِنَّمَا» يَكُونُ الْمَقْصُورُ عَلَيْهِ:',
  'الْمُؤَخَّرَ دَائِمًا', 'الْمُقَدَّمَ دَائِمًا',
  "«Innama al-'alimu Muhammadun»: yang terakhir = maqshur 'alaih (ص٢٦).")
q(10, 'مِنْ شُرُوطِ الْعَطْفِ بِـ«لَا» فِي الْقَصْرِ:',
  'أَنْ يَكُونَ الْمَعْطُوفُ مُفْرَدًا، وَأَلَّا يَسْبِقَهَا نَفْيٌ أَوْ نَهْيٌ', 'أَنْ يُسْبَقَ بِنَفْيٍ وَيَلِيَهَا جُمْلَةٌ',
  "«La» harus didahului itsbat dan ma'thufnya mufrad; «bal/lakin» justru sesudah nafi/nahy (ص٢٣).")
q(10, 'فِي الْقَصْرِ بِالنَّفْيِ وَالِاسْتِثْنَاءِ يَكُونُ الْمَقْصُورُ عَلَيْهِ:',
  'مَا بَعْدَ «إِلَّا»', 'مَا قَبْلَ «إِلَّا»',
  "«Ma Muhammadun illa rasulun»: ar-rasul = maqshur 'alaih (ص٢٦).")

# ============ 11. نصوص تطبيقية على القصر ============
q(11, '﴿وَمَا مُحَمَّدٌ إِلَّا رَسُولٌ قَدْ خَلَتْ مِنْ قَبْلِهِ الرُّسُلُ﴾ نَوْعُهُ:',
  'قَصْرُ مَوْصُوفٍ عَلَى صِفَةٍ، إِضَافِيٌّ (إِفْرَادٌ)', 'قَصْرُ صِفَةٍ عَلَى مَوْصُوفٍ، حَقِيقِيٌّ',
  "Muhammad dibatasi pada sifat risalah (tidak kekal) (Ali 'Imran: 144).")
q(11, 'مَا طَرِيقُ الْقَصْرِ فِي ﴿إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ﴾؟',
  'التَّقْدِيمُ', 'النَّفْيُ وَالِاسْتِثْنَاءُ',
  "Mendahulukan ma'mul (iyyaka) atas 'amil.")
q(11, 'مَا طَرِيقُ الْقَصْرِ فِي «بِيضُ الصَّفَائِحِ لَا سُودُ الصَّحَائِفِ»؟',
  'الْعَطْفُ بِـ«لَا»', 'إِنَّمَا',
  "«La sudu ash-shahaif» meniadakan sifat pada ma'thuf.")
q(11, 'مَا طَرِيقُ الْقَصْرِ فِي ﴿أَصْحَابُ الْجَنَّةِ هُمُ الْفَائِزُونَ﴾؟',
  'ضَمِيرُ الْفَصْلِ', 'التَّقْدِيمُ',
  "«Hum» berada di antara mubtada' dan khabar → dhamir fashl (Al-Hasyr: 20).")
q(11, 'اجْتَمَعَ فِي ﴿وَعِنْدَهُ مَفَاتِحُ الْغَيْبِ لَا يَعْلَمُهَا إِلَّا هُوَ﴾:',
  'طَرِيقَانِ لِلْقَصْرِ: التَّقْدِيمُ وَالنَّفْيُ وَالِاسْتِثْنَاءُ (لِلتَّأْكِيدِ)', 'طَرِيقٌ وَاحِدٌ هُوَ إِنَّمَا',
  "Pengulangan thariq qashr memperkuat hakikat (Al-An'am: 59).")
q(11, 'فِي «مَا أَنَا قُلْتُ هَذَا الشِّعْرَ» الطَّرِيقُ الْمُفِيدُ لِلِاخْتِصَاصِ هُوَ:',
  'تَقْدِيمُ الْمُسْنَدِ إِلَيْهِ بَعْدَ أَدَاةِ النَّفْيِ', 'الْعَطْفُ بِـ«بَلْ»',
  "Taqdim musnad ilaih yang diikuti nafi (ص١٥١، Mulakhkhas ص٢٧).")

# ============ 12. مراجعات وتطبيقات ============
q(12, 'مَا الْفَرْقُ بَيْنَ «كُلُّ ذَلِكَ لَمْ يَكُنْ» وَ«لَمْ يَكُنْ كُلُّ ذَلِكَ»؟',
  'الْأَوَّلُ عُمُومُ السَّلْبِ وَالثَّانِي سَلْبُ الْعُمُومِ', 'الْأَوَّلُ سَلْبُ الْعُمُومِ وَالثَّانِي عُمُومُ السَّلْبِ',
  "Kull sebelum nafi = nafi total; nafi sebelum kull = nafi sebagian.")
q(12, 'فِي «إِنَّمَا ضَرَبَ زَيْدًا مُحَمَّدٌ» الْمَقْصُورُ عَلَيْهِ هُوَ:',
  'مُحَمَّدٌ', 'زَيْدًا',
  "Innama → muakhkhar = maqshur 'alaih; maksudnya pemukulan terhadap Zaid hanya dari Muhammad.")
q(12, 'الْفَرْقُ بَيْنَ ﴿وَمَا مُحَمَّدٌ إِلَّا رَسُولٌ﴾ وَ﴿مَا الْمَسِيحُ إِلَّا رَسُولٌ﴾ فِي النَّوْعِ يُعْرَفُ مِنْ:',
  'حَالِ الْمُخَاطَبِينَ فِي السِّيَاقِ', 'اخْتِلَافِ أَدَاةِ الْقَصْرِ بَيْنَهُمَا',
  "Ibaratnya sama, jenisnya berbeda: ifrad bagi sahabat, qalb bagi Nashrani.")
q(12, 'وَظِيفَةُ «إِنْ» وَ«إِذَا» وَ«لَوْ» فِي بَابِ الشَّرْطِ تُرَتَّبُ هَكَذَا:',
  'إِذَا لِلْمَقْطُوعِ، وَإِنْ لِلْمُتَرَدَّدِ، وَلَوْ لِلْمُمْتَنِعِ', 'إِذَا لِلْمُمْتَنِعِ، وَإِنْ لِلْمَقْطُوعِ، وَلَوْ لِلْمُتَرَدَّدِ',
  "Ringkasan topik 5: idza = pasti, in = ragu, law = mustahil/imtina'.")
q(12, 'لِمَ جَاءَ الْمُسْنَدُ إِلَيْهِ مُعَرَّفًا بِالْمَوْصُولِ فِي «الَّذِي يَخْرُجُ مِنَ السَّبِيلَيْنِ نَاقِضٌ لِلْوُضُوءِ»؟',
  'لِلْإِيمَاءِ إِلَى وَجْهِ بِنَاءِ الْخَبَرِ (أَنَّ الْخُرُوجَ هُوَ عِلَّةُ النَّقْضِ)', 'لِاسْتِهْجَانِ التَّصْرِيحِ بِالِاسْمِ',
  "Shilah («yakhruju minas-sabilain») menjadi 'illat hukum: itulah iimaa' ila wajh bina' al-khabar (ص١١٨).")

EXPECT = {1: 8, 2: 13, 3: 10, 4: 12, 5: 10, 6: 5, 7: 7, 8: 14, 9: 7, 10: 14, 11: 6, 12: 5}

REPL = [
    ('<title>Latihan Syarh Ibnu Aqil (Nahwu 5) — Bab 1–10</title>',
     "<title>Latihan Ilmu Al Maani (Balaghah 5) — Bab 1–12 (Maudhu'at)</title>"),
    ('اخْتِبَارُ شَرْحِ ابْنِ عَقِيلٍ', 'اخْتِبَارُ عِلْمِ الْمَعَانِي'),
    ("Latihan pilihan ganda &middot; Al-Idhafah sampai Af'al at-Tafdhil (Bab 1–10) &middot; Tingkat 5",
     "Latihan pilihan ganda &middot; Seluruh maudhu'at (Bab 1–12) &middot; Balaghah 5"),
    ('اخْتِبَارِ شَرْحِ ابْنِ عَقِيلٍ', 'اخْتِبَارِ عِلْمِ الْمَعَانِي'),
    ("'syarhibnuaqil.pengaturan'", "'ilmulmaani.v2.pengaturan'"),
]

if __name__ == '__main__':
    build(Q, BAB, OUT, 20261209, REPL, EXPECT, check='--check' in sys.argv)
