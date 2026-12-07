# -*- coding: utf-8 -*-
"""Bangun 'Kitab Syadza Al Urf (Latihan Bab 1-11)(Hlm 121-162).html' di Semester 5 (Versi 2).
Cakupan: seluruh maudhu'at صرف (4) (11 topik) berdasarkan «شذا العرف في فن الصرف» hlm. 121-162.
Jalankan: python3 tools/latihan_v2/sarf.py [--check]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import V2, build

OUT = os.path.join(V2, 'صرف (4)', 'Kitab Syadza Al Urf (Latihan Bab 1-11)(Hlm 121-162).html')

BAB = {
    1: "Gambaran Umum I'lal dan Ibdal",
    2: "I'lal pada Hamzah",
    3: "Kebalikannya: Hamzah Menjadi Ya' atau Waw",
    4: "I'lal pada Huruf Illah (Qalb, Fa' Ifti'al, Mim)",
    5: "I'lal bin-Naql",
    6: "I'lal bil-Hadzf",
    7: "Idgham dan Penerapannya",
    8: "Iltiqa' as-Sakinain (Bertemunya Dua Sukun)",
    9: "Al-Imalah dan Hukum-hukumnya",
    10: "Masail at-Tamrin",
    11: "Al-Waqf dan Hukum-hukum Pentingnya",
}

Q = []
def q(b, t, ok, no, e): Q.append((b, t, ok, no, e))

# ============ 1. فكرة عامة عن الإعلال والإبدال (مقدمة) ============
q(1, 'أَنْوَاعُ الْإِعْلَالِ ثَلَاثَةٌ، هِيَ:',
  'الْقَلْبُ وَالْإِسْكَانُ وَالْحَذْفُ', 'الْقَلْبُ وَالنَّقْلُ وَالْإِدْغَامُ',
  "I'lal punya tiga jenis: qalb (pengubahan), iskan (pensukunan), dan hadzf (penghapusan). Naql dan idgham dibahas sebagai bab tersendiri.")
q(1, 'الْإِبْدَالُ هُوَ:',
  'جَعْلُ حَرْفٍ مَكَانَ آخَرَ مُطْلَقًا', 'تَغْيِيرُ حَرْفِ الْعِلَّةِ لِلتَّخْفِيفِ فَقَطْ',
  "Ibdal berarti menaruh huruf apa pun di tempat huruf lain, tanpa dikhususkan pada huruf illah. Pengkhususan pada huruf illah adalah ciri i'lal bil-qalb.")
q(1, 'مَا الْعَلَاقَةُ بَيْنَ الْإِعْلَالِ بِالْقَلْبِ وَالْإِبْدَالِ؟',
  'كُلُّ إِعْلَالٍ بِالْقَلْبِ يُقَالُ لَهُ إِبْدَالٌ وَلَا عَكْسَ', 'كُلُّ إِبْدَالٍ يُقَالُ لَهُ إِعْلَالٌ وَلَا عَكْسَ',
  "Karena ibdal lebih umum: tiap i'lal (qalb) adalah ibdal, tetapi tidak setiap ibdal adalah i'lal.")
q(1, 'أَيُّ الْمِثَالَيْنِ يَنْفَرِدُ فِيهِ الْإِبْدَالُ دُونَ الْإِعْلَالِ؟',
  'اصْطَبَرَ وَادَّكَرَ', 'قَالَ وَرَمَى',
  "Pada «قَالَ» dan «رَمَى» keduanya berkumpul (i'lal sekaligus ibdal). Pada «اصْطَبَرَ» dan «ادَّكَرَ» hanya ibdal, sebab bukan huruf illah yang berubah.")
q(1, 'مَا الْفَرْقُ بَيْنَ الْإِبْدَالِ وَالْقَلْبِ عِنْدَ الْأُشْمُونِيِّ؟',
  'الْإِبْدَالُ إِزَالَةٌ وَالْقَلْبُ إِحَالَةٌ', 'الْإِبْدَالُ إِحَالَةٌ وَالْقَلْبُ إِزَالَةٌ',
  "Ibdal adalah penghilangan, sedangkan qalb adalah perubahan wujud; perubahan wujud hanya terjadi antar hal yang serupa, sehingga khusus pada huruf illah dan hamzah.")
q(1, 'الْحُرُوفُ الَّتِي تُبْدَلُ إِبْدَالًا شَائِعًا لِلْإِدْغَامِ هِيَ:',
  'جَمِيعُ الْحُرُوفِ إِلَّا الْأَلِفَ', 'حُرُوفُ الْعِلَّةِ فَقَطْ',
  "Ibdal yang lazim demi idgham terjadi pada semua huruf kecuali alif. Ada pula ibdal langka pada ح خ ع ق ض ذ.")
q(1, 'كَمْ عَدَدُ الْحُرُوفِ الَّتِي تُبْدَلُ إِبْدَالًا شَائِعًا لِغَيْرِ إِدْغَامٍ؟',
  'اثْنَانِ وَعِشْرُونَ حَرْفًا', 'ثَمَانِيَةَ عَشَرَ حَرْفًا',
  "22 huruf, terhimpun dalam «لَجِدَ صَرْفُ شَكْسٍ أَمِنَ طَيٍّ ثَوْبَ عِزَّتِهِ».")
q(1, 'الْحُرُوفُ الضَّرُورِيَّةُ فِي التَّصْرِيفِ مِنْ حُرُوفِ الْإِبْدَالِ تِسْعَةٌ يَجْمَعُهَا:',
  '«هَدَأْتُ مُوطِيًا»', '«سَأَلْتُمُونِيهَا»',
  "Sembilan huruf ibdal yang pokok dalam tashrif: ه د أ ت م و ط ي ا. «Sa'altumuniha» adalah penghimpun huruf ziyadah.")

# ============ 2. الإعلال في الهمزة ============
q(2, 'أَيُّ الْكَلِمَتَيْنِ أُعِلَّتْ عَيْنُهَا بِقَلْبِهَا هَمْزَةً؟',
  'قَائِلٌ', 'عَاوِرٌ',
  "«قَائِلٌ» asalnya «قَاوِلٌ» (isim fa'il dari «قَالَ» yang di-i'lal). Pada «عَاوِرٌ» (dari «عَوِرَ») 'ain-nya tetap sah mengikuti fi'ilnya agar tidak tertukar dengan «عَارٍ».")
q(2, 'جَمْعُ «مَعِيشَةٍ» هُوَ «مَعَايِشُ» بِلَا قَلْبٍ لِأَنَّ:',
  'الْمَدَّةَ فِي الْمُفْرَدِ أَصْلِيَّةٌ', 'الْمَدَّةَ فِي الْمُفْرَدِ زَائِدَةٌ',
  "Waw/ya menjadi hamzah setelah alif mafa'il jika mad pada mufrad zaidah («عَجُوزٌ» → «عَجَائِزُ»). Pada «مَعِيشَةٌ» ya-nya asli, maka tetap «مَعَايِشُ».")
q(2, 'أَيُّ الْجَمْعَيْنِ صَحِيحٌ قِيَاسًا؟',
  'صَحَائِفُ جَمْعُ «صَحِيفَةٍ»', 'صَحَايِفُ جَمْعُ «صَحِيفَةٍ»',
  "Ya mad zaidah pada mufrad menjadi hamzah setelah alif jamak: «صَحِيفَةٌ» → «صَحَائِفُ», «رِسَالَةٌ» → «رَسَائِلُ».")
q(2, 'أَصْلُ «أَوَائِلُ» جَمْعِ «أَوَّلٍ»:',
  'أَوَاوِلُ، قُلِبَتْ وَاوُهَا الثَّانِيَةُ هَمْزَةً', 'أَوَايِلُ، قُلِبَتْ يَاؤُهَا هَمْزَةً',
  "Dua huruf layyin yang mengapit alif mafa'il (kedua-duanya waw): «أَوَاوِلُ» → «أَوَائِلُ». Begitu pula «نَيَائِفُ» dan «سَيَائِدُ».")
q(2, 'أَيُّ هَذِهِ الْكَلِمَاتِ تُقْلَبُ وَاوُهَا الْأُولَى هَمْزَةً وُجُوبًا؟',
  'أَوَاصِلُ (جَمْعُ وَاصِلَةٍ)', 'وُوعِدَ (مِنْ وَاعَدَ مَبْنِيًّا لِلْمَجْهُولِ)',
  "Waw yang berada di awal sebelum waw lain yang asli diubah menjadi hamzah: «أَوَاصِلُ», «أَوَاقٍ», «الْأُولَى». Pada «وُوعِدَ» waw kedua tidak asli, jadi tidak diubah.")
q(2, 'تُبْدَلُ الْهَمْزَةُ مِنَ الْوَاوِ جَوَازًا إِذَا كَانَتِ الْوَاوُ:',
  'مَضْمُومَةً ضَمًّا لَازِمًا غَيْرَ مُشَدَّدَةٍ كَـ«وُجُوهٍ» وَ«أُجُوهٍ»', 'مَضْمُومَةً ضَمَّةَ إِعْرَابٍ كَـ«دَلْوٌ»',
  "Dhammah lazim saja yang dihitung; dhammah i'rab («هَذَا دَلْوٌ»), dhammah iltiqa' sakinain, dan waw bertasydid («التَّعَوُّذ») dikecualikan.")
q(2, 'الْوَاوُ الْمَكْسُورَةُ فِي أَوَّلِ الْكَلِمَةِ يَجُوزُ إِبْدَالُهَا هَمْزَةً، كَقَوْلِهِمْ فِي «وِسَادَةٍ»:',
  'إِسَادَةٌ', 'أُسَادَةٌ',
  "Contoh: «وِشَاحٌ» → «إِشَاحٌ», «وِفَادَةٌ» → «إِفَادَةٌ», «وِسَادَةٌ» → «إِسَادَةٌ».")
q(2, 'الْهَمْزَةُ فِي «مَاءٍ» مُبْدَلَةٌ مِنْ:',
  'هَاءٍ، بِدَلِيلِ تَصْغِيرِهِ عَلَى «مُوَيْهٍ» وَجَمْعِهِ عَلَى «أَمْوَاهٍ»', 'يَاءٍ، بِدَلِيلِ تَصْغِيرِهِ عَلَى «مُيَيٍّ»',
  "Hamzah pada «مَاءٌ» pengganti ha (asal «مَوَهٌ»); buktinya tashghir «مُوَيْهٌ» dan jamak «أَمْوَاهٌ».")

# ============ 3. في عكس ما تقدم (قلب الهمزة ياء أو واوا) ============
q(3, 'جَمْعُ «خَطِيئَةٍ» هُوَ «خَطَايَا»، وَيَحْتَاجُ إِلَى:',
  'خَمْسَةِ أَعْمَالٍ', 'ثَلَاثَةِ أَعْمَالٍ',
  "Urutannya: خَطَايِئُ → خَطَائِئُ/خَطَائِي → خَطَاءَى → خَطَاءَا → خَطَايَا (lima tahap).")
q(3, 'جَمْعُ «قَضِيَّةٍ» هُوَ «قَضَايَا»، وَيَصِلُ إِلَيْهِ بَعْدَ:',
  'أَرْبَعَةِ أَعْمَالٍ', 'خَمْسَةِ أَعْمَالٍ',
  "Empat tahap: قَضَايِي → قَضَائِي → قَضَاءَا → قَضَايَا.")
q(3, 'مَا أَصْلُ «مَطِيَّةٍ» الَّتِي جَمْعُهَا «مَطَايَا»؟',
  'مَطِيوَةٌ، مِنَ الْمَطَا وَهُوَ الظَّهْرُ، قُلِبَتْ وَاوُهَا يَاءً وَأُدْغِمَتْ', 'مَطِيَّةٌ مِنْ غَيْرِ أَصْلٍ',
  "Waw dan ya bertemu dengan yang pertama sukun, maka waw diubah ya lalu diidghamkan (seperti «سَيِّدٌ» dan «مَيِّتٌ»). Jamaknya «مَطَايَا» setelah lima tahap.")
q(3, 'فِي «هَرَاوَى» جَمْعِ «هِرَاوَةٍ» (الْعَصَا) قُلِبَتِ الْهَمْزَةُ وَاوًا:',
  'لِيَتَشَاكَلَ الْجَمْعُ مَعَ الْمُفْرَدِ', 'لِأَنَّهَا مُتَطَرِّفَةٌ بَعْدَ كَسْرَةٍ',
  "Lam mufrad «هِرَاوَةٌ» adalah waw yang tampak dan utuh, maka hamzah dikembalikan menjadi waw agar jamak serupa dengan mufradnya.")
q(3, 'مَا الْقِيَاسُ فِي جَمْعِ «مَنِيَّةٍ» الَّذِي شَذَّ فِيهِ قَوْلُهُمْ «الْمَنَائِي»؟',
  'الْمَنَايَا', 'الْمَنَاوِي',
  "Qiyasnya «الْمَنَايَا». Bentuk «الْمَنَائِي» (dalam bait Ubaidah bin Al-Harits) dan «خَطَائِئِي» menyimpang dari kaidah.")
q(3, 'إِذَا الْتَقَتْ هَمْزَتَانِ فِي كَلِمَةٍ وَاحِدَةٍ فَالَّتِي تُعَلُّ هِيَ:',
  'الثَّانِيَةُ، لِأَنَّ الثِّقَلَ لَا يَحْصُلُ إِلَّا بِهَا', 'الْأُولَى، لِأَنَّهَا أَسْبَقُ فِي اللَّفْظِ',
  "Yang di-i'lal adalah hamzah kedua, karena kesulitan ucapan baru terjadi dengannya.")
q(3, 'إِذَا كَانَتِ الْهَمْزَةُ الْأُولَى مُتَحَرِّكَةً وَالثَّانِيَةُ سَاكِنَةً:',
  'تُبْدَلُ الثَّانِيَةُ مِنْ جِنْسِ حَرَكَةِ الْأُولَى كَـ«آمَنْتُ» وَ«أُومِنُ» وَ«إِيمَانًا»', 'تُبْدَلُ الثَّانِيَةُ يَاءً دَائِمًا',
  "Asal «آمَنْتُ» adalah «أَأْمَنْتُ» (fathah → alif), «أُومِنُ» dari «أُؤْمِنُ» (dhammah → waw), «إِيمَانًا» dari «إِئْمَانًا» (kasrah → ya).")
q(3, 'إِذَا الْتَقَتْ هَمْزَتَانِ فِي مَوْضِعِ اللَّامِ وَالْأُولَى سَاكِنَةٌ:',
  'تُبْدَلُ الثَّانِيَةُ يَاءً مُطْلَقًا كَـ«قِرْأَيٍ» مِنْ «قَرَأَ»', 'تُدْغَمُ الْأُولَى فِي الثَّانِيَةِ',
  "Jika keduanya di posisi lam kalimat, hamzah kedua menjadi ya (mis. wazan «قِمَطْرٍ» dari «قَرَأَ» → «قِرْأَيٌ»). Idgham berlaku jika keduanya di posisi 'ain (mis. «سَآلٌ»).")

# ============ 4. الإعلال في حروف العلة ============
# أ- قلب الألف والواو ياء
q(4, 'تُقْلَبُ الْأَلِفُ يَاءً إِذَا وَقَعَتْ إِثْرَ كَسْرَةٍ فِي التَّكْسِيرِ، كَجَمْعِ «مِصْبَاحٍ»:',
  'مَصَابِيحُ', 'مَصَابِحُ',
  "Alif pada «مِصْبَاح» didahului kasrah, maka pada taksir menjadi ya: «مَصَابِيحُ».")
q(4, 'كَيْفَ تُصَغِّرُ «غُلَامًا» وَفْقَ قَاعِدَةِ قَلْبِ الْأَلِفِ يَاءً؟',
  'غُلَيِّمٌ', 'غُلَيْمٌ',
  "Alif setelah ya tashghir diubah menjadi ya lalu diidghamkan: «غُلَامٌ» → «غُلَيِّمٌ».")
q(4, 'أَيُّ الْكَلِمَتَيْنِ تُقْلَبُ وَاوُهَا يَاءً؟',
  'قِيَامٌ (أَصْلُهَا قِوَامٌ)', 'سِوَارٌ',
  "Waw 'ain mashdar dari fi'il yang di-i'lal, didahului kasrah dan diikuti alif, menjadi ya: «صِيَامٌ», «قِيَامٌ». «سِوَارٌ» bukan mashdar, jadi tetap.")
q(4, 'جَمْعُ «رَوْضٍ» هُوَ:',
  'رِيَاضٌ', 'رِوَاضٌ',
  "Waw sukun pada mufrad dan jamaknya mengandung alif, didahului kasrah: «سَوْطٌ» → «سِيَاطٌ», «حَوْضٌ» → «حِيَاضٌ». Tanpa alif waw tetap: «كُوزٌ» → «كِوَزَةٌ».")
q(4, 'الْيَاءُ فِي «أَعْطَيْتُ» أَصْلُهَا وَاوٌ قُلِبَتْ لِوُقُوعِهَا:',
  'طَرَفًا رَابِعَةً فَصَاعِدًا بَعْدَ فَتْحٍ', 'عَيْنًا بَعْدَ كَسْرَةٍ',
  "Waw berada di ujung, urutan keempat atau lebih, setelah fathah menjadi ya: «أَعْطَيْتُ», «زَكَّيْتُ», «مُعْطَيَانِ».")
q(4, 'لِمَاذَا قُلِبَتِ الْوَاوُ يَاءً فِي «مِيزَانٍ» وَ«مِيقَاتٍ»؟',
  'لِسُكُونِهَا مُفْرَدَةً إِثْرَ كَسْرَةٍ', 'لِتَحَرُّكِهَا وَانْفِتَاحِ مَا قَبْلَهَا',
  "Asalnya «مِوْزَانٌ» dan «مِوْقَاتٌ». Waw sukun, tunggal, dan setelah kasrah, maka menjadi ya. Tidak berlaku pada waw yang berharakat seperti «صِوَانٌ» atau waw yang berulang seperti «اجْلِوَّاذٌ».")
q(4, 'لِمَاذَا قُلِبَتِ الْوَاوُ يَاءً فِي «الدُّنْيَا» وَ«الْعُلْيَا»؟',
  'لِأَنَّهَا لَامُ «فُعْلَى» (بِضَمٍّ فَسُكُونٍ) وَصْفًا', 'لِأَنَّهَا عَيْنُ مَصْدَرٍ أُعِلَّ فِعْلُهُ',
  "Asalnya «الدُّنْوَى» (dari «دَنَا يَدْنُو»). Waw lam wazan fu'la berupa sifat diubah ya; sedangkan yang berupa isim tidak diubah, seperti «حُزْوَى» (nama tempat).")
q(4, 'تُقْلَبُ الْوَاوُ يَاءً وَتُدْغَمُ فِي «سَيِّدٍ» وَ«مَيِّتٍ» لِأَنَّ:',
  'الْوَاوَ وَالْيَاءَ اجْتَمَعَتَا وَسَبَقَتْ إِحْدَاهُمَا بِالسُّكُونِ', 'الْوَاوَ تَطَرَّفَتْ إِثْرَ كَسْرَةٍ',
  "Asalnya «سَيْوِدٌ» dan «مَيْوِتٌ»; waw dan ya bertemu dan yang pertama sukun asli, maka waw jadi ya dan diidghamkan.")
q(4, 'صَحَّتِ الْوَاوُ فِي «مَدْعُوٌّ» وَأُعِلَّتْ فِي «مَرْضِيٌّ» لِأَنَّ:',
  'عَيْنَ فِعْلِ الْأَوَّلِ مَفْتُوحَةٌ (دَعَا) وَعَيْنَ فِعْلِ الثَّانِي مَكْسُورَةٌ (رَضِيَ)', 'الْأَوَّلَ مَزِيدٌ وَالثَّانِيَ مُجَرَّدٌ',
  "Waw lam isim maf'ul diubah jika fi'ilnya berwazan fa'ila (kasrah 'ain): «مَرْضِيٌّ», «مَقْوِيٌّ عَلَيْهِ». Jika 'ain fi'il berfathah, waw tetap: «مَدْعُوٌّ», «مَغْزُوٌّ».")
# ب- قلب الألف والياء واوا
q(4, 'أَصْلُ «بُويِعَ» هُوَ «بُايِعَ»؛ قُلِبَتِ الْأَلِفُ وَاوًا لِـ:',
  'انْضِمَامِ مَا قَبْلَهَا', 'انْكِسَارِ مَا قَبْلَهَا',
  "Alif yang didahului dhammah diubah menjadi waw: «بَايَعَ» → «بُويِعَ», «ضَارَبَ» → «ضُورِبَ».")
q(4, 'أَصْلُ «مُوقِنٌ» هُوَ «مُيْقِنٌ»؛ قُلِبَتِ الْيَاءُ وَاوًا لِـ:',
  'سُكُونِهَا بَعْدَ ضَمَّةٍ', 'تَحَرُّكِهَا بَعْدَ فَتْحَةٍ',
  "Ya sukun yang didahului dhammah diubah menjadi waw: «أَيْقَنَ» → «مُوقِنٌ», «يُوسِرُ».")
# ج- قلب الواو والياء ألفا
q(4, 'أَصْلُ «قَالَ» هُوَ «قَوَلَ»؛ قُلِبَتِ الْوَاوُ أَلِفًا لِـ:',
  'تَحَرُّكِهَا وَانْفِتَاحِ مَا قَبْلَهَا', 'سُكُونِهَا بَعْدَ كَسْرَةٍ',
  "Waw/ya yang berharakat dan didahului fathah diubah menjadi alif dengan syarat-syarat tertentu.")
q(4, 'صَحَّتْ وَاوُ «اجْتَوَرُوا» (بِمَعْنَى تَجَاوَرُوا) لِأَنَّ:',
  'صِيغَةَ «افْتَعَلَ» هُنَا تَدُلُّ عَلَى التَّشَارُكِ', 'الْوَاوَ لَامُ الْكَلِمَةِ',
  "Waw 'ain tidak diubah pada ifta'ala yang bermakna saling melakukan: «اجْتَوَرُوا», «اشْتَوَرُوا». Jika tidak bermakna saling, wajib di-i'lal: «اخْتَانَ», «اخْتَارَ».")
q(4, 'إِذَا اجْتَمَعَ حَرْفَانِ يَسْتَحِقَّانِ الْإِعْلَالَ فِي كَلِمَةٍ كَـ«الْهَوَى» فَالْأَكْثَرُ:',
  'تَصْحِيحُ الْأَوَّلِ وَإِعْلَالُ الثَّانِي', 'إِعْلَالُ الْأَوَّلِ وَتَصْحِيحُ الثَّانِي',
  "Pada «هَوَى» waw ('ain) tetap dan ya (lam) diubah. Kebalikannya kadang terjadi, seperti «آيَةٌ» (asal «أَيَيَةٌ»). Ibnu Malik: «صَحِّحْ أَوَّلًا وَعَكْسٌ قَدْ يَحِقّ».")
q(4, 'صَحَّتْ عَيْنَا «جَوَلَانٍ» وَ«هَيَمَانٍ» لِأَنَّ آخِرَهُمَا:',
  'أَلِفٌ وَنُونٌ زَائِدَتَانِ مُخْتَصَّتَانِ بِالْأَسْمَاءِ', 'هَاءُ تَأْنِيثٍ',
  "Kata yang diakhiri tambahan khusus isim (alif-nun atau alif ta'nits) tidak di-i'lal: «جَوَلَانٌ», «هَيَمَانٌ», «صَوَرَى», «حَيَدَى».")
# د- فاء الافتعال وتاؤه
q(4, '«اتَّعَدَ» مِنَ الْوَعْدِ: مَاذَا حَدَثَ؟',
  'أُبْدِلَتْ فَاءُ الِافْتِعَالِ (الْوَاوُ) تَاءً وَأُدْغِمَتْ فِي تَاءِ الِافْتِعَالِ', 'أُبْدِلَتْ تَاءُ الِافْتِعَالِ وَاوًا',
  "Fa' ifti'al berupa waw/ya asli diubah ta dan diidghamkan: «اتَّعَدَ», «اتَّصَلَ», «اتَّسَرَ». Bila waw/ya itu pengganti hamzah tidak diubah: «إِيتَزَرَ», «أُوتُمِنَ».")
q(4, '«اصْطَبَرَ» مِنَ الصَّبْرِ: مَا سَبَبُ إِبْدَالِ التَّاءِ طَاءً؟',
  'وُقُوعُهَا بَعْدَ أَحَدِ أَحْرُفِ الْإِطْبَاقِ (ص ض ط ظ)', 'وُقُوعُهَا بَعْدَ الزَّايِ وَالدَّالِ',
  "Ta ifti'al diubah menjadi tha jika fa' kalimat adalah shad, dhad, tha, atau zha: «اصْطَبَرَ», «اضْطَرَبَ», «اطَّهَرَ», «اظْطَلَمَ».")
q(4, '«ازْدَجَرَ» مِنْ زَجَرَ: التَّاءُ فِيهَا أُبْدِلَتْ دَالًا لِأَنَّ فَاءَهَا:',
  'زَايٌ (وَكَذَا الدَّالُ وَالذَّالُ)', 'صَادٌ',
  "Jika fa' kalimat adalah dal, dzal, atau zay, ta ifti'al diubah dal: «ازْدَجَرَ», «ادَّانَ», «اذَّكَرَ/ادَّكَرَ».")
# هـ- إبدال الميم من الواو والنون
q(4, 'الْمِيمُ فِي «فَمٍ» بَدَلٌ مِنَ:',
  'الْوَاوِ وُجُوبًا إِذَا لَمْ يُضَفْ، بِدَلِيلِ تَكْسِيرِهِ عَلَى «أَفْوَاهٍ»', 'النُّونِ',
  "Mim pada «فَمٌ» pengganti waw (asal «فَوْهٌ») ketika tidak di-idhafahkan; jamaknya «أَفْوَاهٌ» mengembalikan huruf aslinya. Kadang tetap saat idhafah: «لَخُلُوفُ فَمِ الصَّائِمِ».")
q(4, 'تُبْدَلُ النُّونُ مِيمًا بِشَرْطِ سُكُونِهَا وَوُقُوعِهَا قَبْلَ:',
  'الْبَاءِ', 'التَّاءِ',
  "Nun sukun sebelum ba menjadi mim, contoh «انْبَعَثَ» dibaca «امْبَعَثَ» (iqlab dalam istilah qurra'). Syarat: nun sukun dan ba berada pada kata yang sama atau berbeda.")

# ============ 5. الإعلال بالنقل ============
q(5, 'الْإِعْلَالُ بِالنَّقْلِ هُوَ:',
  'نَقْلُ حَرَكَةِ حَرْفِ الْعِلَّةِ إِلَى السَّاكِنِ الصَّحِيحِ قَبْلَهُ', 'نَقْلُ حَرْفِ الْعِلَّةِ إِلَى آخِرِ الْكَلِمَةِ',
  "Naql adalah memindahkan harakat huruf illah ke huruf sahih yang sukun sebelumnya, seperti «يَقْوُمُ» → «يَقُومُ».")
q(5, 'يَمْتَنِعُ النَّقْلُ إِنْ كَانَ السَّاكِنُ مُعْتَلًّا كَـ:',
  'بَايَعَ وَبَيَّنَ وَعَوَّقَ', 'قَامَ وَبَاعَ',
  "Jika huruf sukun sebelumnya juga huruf illah, naql tidak terjadi: «بَايَعَ», «عَوَّقَ», «بَيَّنَ». Juga tidak pada fi'il ta'ajjub, mudha'af («ابْيَضَّ»), dan mu'tal lam («أَهْوَى»).")
q(5, 'لِمَاذَا لَمْ يُعَلَّ «مَا أَقْوَمَهُ» بِالنَّقْلِ؟',
  'لِأَنَّهُ فِعْلُ تَعَجُّبٍ', 'لِأَنَّهُ فِعْلٌ مُضَارِعٌ',
  "Fi'il ta'ajjub tidak di-i'lal dengan naql: «مَا أَبْيَنَهُ», «مَا أَقْوَمَهُ».")
q(5, '«مَقَامٌ» وَ«مَعَاشٌ» اسْمَانِ مُشْبِهَانِ لِلْمُضَارِعِ وَزْنًا؛ أَصْلُهُمَا:',
  'مَقْوَمٌ وَمَعْيِشٌ عَلَى زِنَةِ «مَذْهَبٍ»', 'مَقْوُومٌ وَمَعْيُوشٌ',
  "Mim ziyadah membedakannya dari wazan «أَفْعَلُ»; harakat waw/ya dipindah ke huruf sebelumnya lalu diubah alif: «مَقْوَمٌ» → «مَقَامٌ», «مَعْيِشٌ» → «مَعِيشٌ/مَعَاشٌ» menurut kaidah.")
q(5, 'أَيُّ الْكَلِمَتَيْنِ شَاذَّتَانِ فِي هَذَا الْبَابِ عِنْدَ الْجُمْهُورِ؟',
  'مَدْيَنٌ وَمَرْيَمٌ (وَالْقِيَاسُ مَدَانٌ وَمَرَامٌ)', 'مَقَامٌ وَمَعَاشٌ',
  "«مَدْيَنُ» dan «مَرْيَمُ» tidak diubah, padahal qiyasnya diubah; Al-Mubarrad menolak kesyadzan keduanya.")
q(5, 'أَصْلُ «إِقَامَةٍ» هُوَ:',
  'إِقْوَامٌ؛ حُذِفَتْ إِحْدَى الْأَلِفَيْنِ (الثَّانِيَةُ عَلَى الصَّحِيحِ) وَعُوِّضَ عَنْهَا بِالتَّاءِ', 'إِقْيَامٌ؛ حُذِفَتِ الْأُولَى وَعُوِّضَتْ بِالْيَاءِ',
  "Mashdar yang sewazan «إِفْعَالٌ» dan «اسْتِفْعَالٌ»: «إِقْوَامٌ» → «إِقَامٌ» (dua alif bertemu, satu dibuang) → «إِقَامَةٌ». Contoh lain «اسْتِقَامَةٌ».")
q(5, '«مَقُولٌ» وَ«مَبِيعٌ» اسْمَا مَفْعُولٍ مِنَ الْأَجْوَفِ؛ مَاذَا حَدَثَ فِيهِمَا؟',
  'حُذِفَ أَحَدُ الْمَدَّيْنِ، وَقُلِبَتِ الضَّمَّةُ كَسْرَةً فِي الْيَائِيِّ لِئَلَّا تَنْقَلِبَ الْيَاءُ وَاوًا', 'حُذِفَتِ الْفَاءُ وَبَقِيَتِ الْعَيْنُ وَاللَّامُ',
  "Harakat dipindah ke huruf sebelumnya, lalu salah satu dari dua huruf mad dibuang. Pada yang berasal dari ya, dhammah diubah kasrah agar ya tidak berubah menjadi waw sehingga tidak tertukar dengan yang berasal dari waw.")
q(5, 'بَنُو تَمِيمٍ يُصَحِّحُونَ الْيَائِيَّ مِنَ اسْمِ الْمَفْعُولِ، فَيَقُولُونَ:',
  'مَبْيُوعٌ وَمَدْيُونٌ وَمَخْيُوطٌ', 'مَبِيعٌ وَمَدِينٌ وَمَخِيطٌ',
  "Bani Tamim membiarkan bentuk ya-nya utuh; inilah juga logat umum orang Mesir: «فُلَانٌ مَدْيُونٌ». Bentuk kedua dipakai penduduk Hijaz (kaidah baku).")

# ============ 6. الإعلال بالحذف ============
q(6, 'الْفِعْلُ الثُّلَاثِيُّ الْمَكْسُورُ الْعَيْنِ الَّذِي عَيْنُهُ وَلَامُهُ مِنْ جِنْسٍ وَاحِدٍ، عِنْدَ إِسْنَادِهِ لِلضَّمِيرِ الْمُتَحَرِّكِ يَجُوزُ فِيهِ:',
  'ثَلَاثَةُ أَوْجُهٍ: الْإِتْمَامُ وَحَذْفُ الْعَيْنِ مَعَ النَّقْلِ وَبِدُونِ نَقْلٍ، كَـ«ظَلِلْتُ وَظِلْتُ وَظَلْتُ»', 'وَجْهَانِ فَقَطْ: الْإِتْمَامُ وَالْإِدْغَامُ',
  "Tiga bentuk: «ظَلِلْتُ» (utuh), «ظِلْتُ» (lam pertama dibuang, harakatnya dipindah ke huruf sebelumnya), dan «ظَلْتُ» (dibuang tanpa pemindahan).")
q(6, 'إِذَا زَادَ الْفِعْلُ عَلَى ثَلَاثَةِ أَحْرُفٍ كَـ«أَقْرَرْتُ»:',
  'يَتَعَيَّنُ الْإِتْمَامُ', 'يَجُوزُ الْحَذْفُ',
  "Jika fi'il lebih dari tiga huruf, wajib utuh: «أَقْرَرْتُ». Kata «أَحَسْتُ» untuk «أَحْسَسْتُ» termasuk syadz.")
q(6, '«حَلَلْتُ» فِعْلٌ ثُلَاثِيٌّ مَفْتُوحُ الْعَيْنِ:',
  'يَتَعَيَّنُ فِيهِ الْإِتْمَامُ', 'يَجُوزُ فِيهِ ثَلَاثَةُ أَوْجُهٍ',
  "Pada fi'il tsulatsi berfathah 'ain wajib utuh: «حَلَلْتُ». Bentuk «هَمْتُ» untuk «هَمَمْتُ» syadz.")
q(6, 'الْمُضَارِعُ وَالْأَمْرُ الْمَكْسُورُ الْعَيْنِ إِذَا اتَّصَلَ بِنُونِ النِّسْوَةِ يَجُوزُ فِيهِ:',
  'وَجْهَانِ: الْإِتْمَامُ وَالْحَذْفُ مَعَ النَّقْلِ، كَـ«يَقْرَرْنَ» وَ«يَقِرْنَ»', 'ثَلَاثَةُ أَوْجُهٍ مِثْلُ الْمَاضِي',
  "Hanya dua bentuk pertama: «يَقْرَرْنَ/يَقِرْنَ», «اقْرَرْنَ/قِرْنَ». Contoh dalam Al-Qur'an: ﴿وَقِرْنَ فِي بُيُوتِكُنَّ﴾, dan juga bacaan «وَقَرْنَ» (Nafi' dan 'Ashim).")
q(6, 'مِنَ الْحَذْفِ غَيْرِ الْقِيَاسِيِّ:',
  'حَذْفُ الْيَاءِ مِنْ «يَدٍ» وَ«دَمٍ» وَالْوَاوِ مِنِ «اسْمٍ» وَ«ابْنٍ»', 'حَذْفُ الْأَلِفِ مِنْ «قَالَ» لِالْتِقَاءِ السَّاكِنَيْنِ',
  "Contoh hadzf sima'i: ya dari «يَدٌ» dan «دَمٌ», waw dari «اسْمٌ», «ابْنٌ», «شَفَةٌ», dan ta dari «اسْطَاعَ» (asal «اسْتَطَاعَ»). Hadzf karena dua sukun adalah hadzf qiyasi, dibahas pada bab iltiqa' sakinain.")

# ============ 7. الإدغام وتطبيقات عليه ============
q(7, 'الْإِدْغَامُ فِي اللُّغَةِ:',
  'الْإِدْخَالُ', 'الْإِخْفَاءُ',
  "Secara istilah: mengucapkan dua huruf (yang pertama sukun, kedua berharakat) dari makhraj yang sama tanpa jeda, sehingga lidah naik dan turun sekali.")
q(7, 'يَدْخُلُ الْإِدْغَامُ فِي جَمِيعِ الْحُرُوفِ إِلَّا:',
  'الْأَلِفَ اللَّيِّنَةَ', 'الْهَمْزَةَ',
  "Idgham mencakup semua huruf kecuali alif layyinah, serta terjadi pada mutamatsilain dan mutaqaribain, dalam satu kata maupun dua kata.")
q(7, 'يَنْقَسِمُ الْإِدْغَامُ إِلَى:',
  'مُمْتَنِعٍ وَوَاجِبٍ وَجَائِزٍ', 'قِيَاسِيٍّ وَسَمَاعِيٍّ',
  "Tiga hukum idgham: mumtani' (terlarang), wajib, dan ja'iz (boleh).")
q(7, 'يَجِبُ الْإِدْغَامُ إِذَا سَكَنَ أَوَّلُ الْمِثْلَيْنِ وَتَحَرَّكَ الثَّانِي كَـ:',
  'جَدٍّ وَحَظٍّ', 'ظَلَلْتُ',
  "Jika yang pertama berharakat dan yang kedua sukun («ظَلَلْتُ») idgham terlarang. Pada «جَدٌّ» (asal «جَدْدٌ») idgham wajib.")
q(7, 'مِنْ شُرُوطِ وُجُوبِ إِدْغَامِ الْمِثْلَيْنِ الْمُتَحَرِّكَيْنِ أَنْ يَكُونَا:',
  'فِي كَلِمَةٍ وَاحِدَةٍ كَـ«مَدَّ» (أَصْلُهُ مَدَدَ)', 'فِي كَلِمَتَيْنِ كَـ«جَعَلَ لَكُمْ»',
  "Ada 11 syarat; yang pertama keduanya dalam satu kata. Pada dua kata hukumnya hanya boleh («جَعَلَ لَكُمْ»).")
q(7, 'يَمْتَنِعُ الْإِدْغَامُ فِي «قَرْدَدٍ» لِأَنَّهُ:',
  'مُلْحَقٌ بِجَعْفَرٍ', 'مَبْنِيٌّ لِلْمَجْهُولِ',
  "Idgham tidak berlaku pada wazan mulhaq: «قَرْدَدٌ» (mulhaq «جَعْفَرٌ»), «جِلْبِبٌ» (mulhaq «دَحْرَجَ»), «اقْعَنْسَسَ» (mulhaq «احْرَنْجَمَ»).")
q(7, 'يَجُوزُ الْإِدْغَامُ وَالْفَكُّ فِي:',
  '«حَيِيَ» وَ«عَيِيَ» وَ«اسْتَتَرَ» وَ«اخْصُصْ»', '«مَدَّ» وَ«حَبَّ»',
  "Tiga kondisi terakhir (huruf yang datang secara 'aridh, dua ya yang kedua lazim berharakat, dan dua ta pada ifta'ala) boleh diidghamkan maupun dipisah; «مَدَّ» dan «حَبَّ» wajib idgham.")
q(7, 'يَلْتَزِمُونَ الْفَكَّ فِي صِيغَةِ التَّعَجُّبِ:',
  '«أَحْبِبْ بِزَيْدٍ» وَ«أَشْدِدْ بِبَيَاضِ وَجْهِ الْمُتَّقِينَ»', '«أَحِبَّ بِزَيْدٍ» بِالْإِدْغَامِ',
  "Bentuk «أَفْعِلْ بِ» pada ta'ajjub wajib tidak diidghamkan, sedangkan «هَلُمَّ» diidghamkan karena berat susunannya.")
q(7, 'يَجِبُ فَكُّ الْإِدْغَامِ إِذَا اتَّصَلَ بِالْفِعْلِ:',
  'ضَمِيرُ رَفْعٍ مُتَحَرِّكٌ كَـ«شَدَدْنَا»', 'ضَمِيرُ نَصْبٍ مُتَّصِلٌ كَـ«رَدَّهُ»',
  "Jika bersambung dengan dhamir rafa' mutaharrik wajib fakk: «خَلَقْنَاهُمْ وَشَدَدْنَا أَسْرَهُمْ». Dhamir nashab tidak mengubahnya: «رَدَّهُ».")
q(7, 'يُقْرَأُ «وَمَنْ يَرْتَدِدْ مِنْكُمْ» بِالْفَكِّ، وَهِيَ لُغَةُ:',
  'الْحِجَازِيِّينَ، وَالْإِدْغَامُ لُغَةُ التَّمِيمِيِّينَ', 'التَّمِيمِيِّينَ، وَالْإِدْغَامُ لُغَةُ الْحِجَازِيِّينَ',
  "Pada mudhari' majzum dan amr berhukum sukun: Hijaz memisahkan («يَرْتَدِدْ», «وَاغْضُضْ»), Bani Tamim mengidghamkan («يَرْتَدَّ», «غُضَّ»).")
q(7, 'النُّونُ السَّاكِنَةُ تُدْغَمُ وُجُوبًا فِي سِتَّةِ أَحْرُفٍ، مِنْهَا:',
  'أَرْبَعَةٌ بِغُنَّةٍ وَهِيَ «يَنْمُو» وَاثْنَانِ بِلَا غُنَّةٍ وَهُمَا اللَّامُ وَالرَّاءُ', 'أَرْبَعَةٌ بِلَا غُنَّةٍ وَهِيَ «يَنْمُو» وَاثْنَانِ بِغُنَّةٍ',
  "Nun sukun diidghamkan: dengan ghunnah pada ي ن م و; tanpa ghunnah pada ل dan ر; berubah mim pada ب; jelas pada huruf halq; dan samar pada sisanya (lima keadaan).")

# ============ 8. التقاء الساكنين وتطبيقات عليه ============
q(8, 'إِذَا الْتَقَى سَاكِنَانِ فِي كَلِمَةٍ أَوْ كَلِمَتَيْنِ وَجَبَ التَّخَلُّصُ مِنْهُمَا:',
  'بِحَذْفِ أَوَّلِهِمَا أَوْ بِتَحْرِيكِهِ', 'بِحَذْفِ ثَانِيهِمَا دَائِمًا',
  "Dua sukun yang bertemu (kecuali yang diampuni) harus dihindari dengan membuang yang pertama atau memberinya harakat.")
q(8, 'تُحْذَفُ الْمَدَّةُ لَفْظًا وَخَطًّا فِي:',
  '«قُلْ» وَ«بِعْ» وَ«خَفْ»', '«يَغْزُو الْجَيْشُ»',
  "Dalam satu kata, huruf mad yang pertama dibuang dalam ucapan dan tulisan: «قُلْ», «بِعْ», «خَفْ». Yang kedua termasuk dua kata.")
q(8, 'فِي «يَغْزُو الْجَيْشُ» تُحْذَفُ الْوَاوُ:',
  'لَفْظًا لَا خَطًّا، لِأَنَّهُمَا فِي كَلِمَتَيْنِ', 'لَفْظًا وَخَطًّا',
  "Bila dua sukun berada di dua kata dan yang pertama huruf mad, ia dibuang dalam ucapan saja dan tetap ditulis: «يَرْمِي الرَّجُلُ», «رَكْعَتَا الْفَجْرِ».")
q(8, 'يُغْتَفَرُ الْتِقَاءُ السَّاكِنَيْنِ إِذَا كَانَ الْأَوَّلُ حَرْفَ لِينٍ وَالثَّانِي مُدْغَمًا فِي كَلِمَةٍ، نَحْوُ:',
  'الضَّالِّينَ وَدَابَّةٌ وَمَادَّةٌ', 'قُلِ الْحَقَّ',
  "Salah satu tiga kondisi yang diampuni. Kondisi lain: kata yang dieja satu-satu, dan kata yang diwaqafkan.")
q(8, 'مِنْ مَوَاضِعِ اغْتِفَارِ الْتِقَاءِ السَّاكِنَيْنِ مَا قُصِدَ سَرْدُهُ مِنَ الْكَلِمَاتِ، نَحْوُ:',
  'جِيمْ مِيمْ قَافْ', 'ضَرَبَ زَيْدٌ',
  "Huruf-huruf yang dieja atau dihitung satu per satu dibaca sukun, sehingga dua sukun bertemu dan diampuni.")
q(8, 'الْأَصْلُ فِي تَحْرِيكِ أَحَدِ السَّاكِنَيْنِ لِلتَّخَلُّصِ:',
  'الْكَسْرُ وَهُوَ الْأَكْثَرُ', 'الضَّمُّ',
  "Asalnya kasrah (yang paling banyak). Dhammah wajib menurut sebagian ulama pada dua tempat: amr mudha'af yang bersambung ha ghaib («رُدُّهُ»), dan mim jamak yang bersambung dhamir berdhammah («عَلَيْكُمُ الصِّيَامُ»).")
q(8, 'يَجِبُ فَتْحُ نُونِ «مِنْ» الْجَارَّةِ إِذَا دَخَلَتْ عَلَى مَا فِيهِ «أَلْ»، نَحْوُ:',
  'مِنَ اللهِ وَمِنَ الْكِتَابِ', 'مِنِ ابْنِكَ',
  "Dengan «ال» wajib fathah: «مِنَ اللهِ». Tanpa «ال» kasrah lebih banyak: «مِنِ ابْنِكَ».")
q(8, 'مِيمُ الْجَمْعِ إِذَا وَلِيَهَا سَاكِنٌ وَلَمْ يَكُنْ قَبْلَهَا ضَمِيرٌ مَكْسُورٌ أَوْ يَاءٌ سَاكِنَةٌ تُضَمُّ، نَحْوُ:',
  'عَلَيْكُمُ الصِّيَامُ', 'عَلَيْكُمِ الصِّيَامُ',
  "Mim jamak yang didahului dhamir mukhathab tanpa kasrah dan ya diberi dhammah mengikuti asalnya («عَلَيْكُمُو»): «عَلَيْكُمُ الصِّيَامُ». Dhammah di sini dipilih karena mengembalikan waw jamak yang dibuang.")
q(8, 'يَجِبُ فَتْحُ تَاءِ التَّأْنِيثِ إِذَا وَلِيَهَا أَلِفُ الِاثْنَيْنِ، نَحْوُ:',
  'قَالَتَا', 'قَالَتِ اخْرُجْ',
  "«قَالَتَا لَا نَسْقِي» wajib fathah. Pada «قَالَتِ اخْرُجْ» umumnya kasrah (Ibnu Katsir membaca dhammah).")

# ============ 9. الإمالة وأحكامها وتطبيقات عليها ============
q(9, 'تُسَمَّى الْإِمَالَةُ أَيْضًا:',
  'الْكَسْرَ وَالْبَطْحَ وَالْإِضْجَاعَ', 'الْقَلْبَ وَالْإِبْدَالَ وَالْإِعْلَالَ',
  "Imalah secara bahasa: memiringkan sesuatu dari arahnya; secara istilah: membawa fathah ke arah kasrah, dan alif ke arah ya.")
q(9, 'أَصْحَابُ الْإِمَالَةِ هُمْ:',
  'بَنُو تَمِيمٍ وَأَسَدٌ وَقَيْسٌ وَعَامَّةُ نَجْدٍ', 'أَهْلُ الْحِجَازِ',
  "Orang Hijaz hanya sedikit sekali memakai imalah.")
q(9, 'كَمْ عَدَدُ أَسْبَابِ الْإِمَالَةِ؟',
  'سَبْعَةٌ', 'خَمْسَةٌ',
  "Tujuh sebab, dari alif pengganti ya hingga keserasian antar dua kata.")
q(9, 'مِنْ أَسْبَابِ الْإِمَالَةِ كَوْنُ الْأَلِفِ مُبْدَلَةً مِنْ يَاءٍ مُتَطَرِّفَةٍ نَحْوُ:',
  'الْفَتَى وَاشْتَرَى', 'بَابٍ',
  "Alif pada «بَابٌ» tidak berada di ujung kata, sehingga tidak memenuhi syarat; «فَتَاةٌ» dianggap di ujung (ta' ta'nits dianggap terpisah).")
q(9, 'سَبَبُ إِمَالَةِ أَلِفِ «بَاعَ» وَ«كَادَ» وَ«مَاتَ»:',
  'أَنَّهَا مُبْدَلَةٌ مِنْ عَيْنِ فِعْلٍ يَؤُولُ عِنْدَ إِسْنَادِهِ لِلتَّاءِ إِلَى «فِلْتُ» بِالْكَسْرِ', 'أَنَّهَا مُبْدَلَةٌ مِنْ وَاوٍ مَضْمُومَةٍ',
  "Dikatakan «بِعْتُ», «كِدْتُ», «مِتُّ» (pada logat yang mengkasrahkan mim). Tidak begitu pada «طَالَ» («طُلْتُ»).")
q(9, 'يَمْنَعُ الْإِمَالَةَ:',
  'حُرُوفُ الِاسْتِعْلَاءِ السَّبْعَةُ وَالرَّاءُ غَيْرُ الْمَكْسُورَةِ', 'حُرُوفُ الْإِذْلَاقِ وَحُرُوفُ الصَّفِيرِ',
  "Penghalangnya dua: ra yang tidak berkasrah dan huruf isti'la (خ غ ص ض ط ظ ق), baik di depan maupun di belakang alif dengan syarat tertentu.")
q(9, 'الْإِمَالَةُ تُمْنَعُ بِالرَّاءِ فِي:',
  'رَاشِدٍ وَهَذَا الْجَدَارُ', 'الْأَبْرَارِ',
  "Pada «الْأَبْرَارِ» (ada ra lain yang berkasrah di sampingnya) larangan ra pertama hilang, maka tetap boleh diimalahkan.")
q(9, 'تُمَالُ الْفَتْحَةُ قَبْلَ هَاءِ التَّأْنِيثِ فِي الْوَقْفِ، نَحْوُ:',
  'رَحْمَةٌ وَنِعْمَةٌ', 'إِلَى وَعَلَى',
  "Ha ta'nits diserupakan dengan alifnya. Huruf dan yang menyerupai huruf («إِلَّا», «لَا», «عَلَى», «إِلَى») tidak diimalahkan karena tidak mengalami tasharruf.")

# ============ 10. مسائل التمرين ============
q(10, 'التَّمْرِينُ مَصْدَرُ «مَرَنَ»، وَمَعْنَاهُ هُنَا:',
  'تَعْوِيدُ الطَّالِبِ تَطْبِيقَ الْمَسَائِلِ عَلَى الْقَوَاعِدِ الصَّرْفِيَّةِ', 'حِفْظُ الْقَوَاعِدِ الصَّرْفِيَّةِ',
  "Asalnya «مَرَنَ عَلَى الشَّيْءِ»: membiasakan diri dan terus menerus melakukannya.")
q(10, 'مَعْنَى «ابْنِ مِنْ كَذَا لَفْظًا بِزِنَةِ كَذَا» عَلَى الْأَصَحِّ:',
  'صُغْ مِنْ لَفْظِ «ضَرَبَ» مَثَلًا مَا هُوَ بِزِنَةِ «جَعْفَرٍ»، وَأَعْمِلْ فِي الْفَرْعِ مَا يَقْتَضِيهِ الْقِيَاسُ', 'ضَعْ «ضَرَبَ» فِي الْمِيزَانِ الصَّرْفِيِّ فَقَطْ',
  "Maksudnya membentuk kata dari akar tertentu mengikuti wazan tertentu, sambil menerapkan qalb, hadzf, atau idgham yang dituntut pada wazan baru itu.")
q(10, 'إِذَا كَانَ فِي الْأَصْلِ حَرْفٌ زَائِدٌ فَلَا خِلَافَ فِي:',
  'أَنْ يُزَادَ مِثْلُهُ فِي الْفَرْعِ إِلَّا إِذَا كَانَ عِوَضًا عَنْ حَرْفٍ كَهَمْزَةِ «اسْمٍ»', 'أَنْ يُحْذَفَ فِي الْفَرْعِ',
  "Huruf tambahan pada asal juga ditambahkan pada cabang, kecuali bila ia pengganti huruf asli seperti hamzah washl pada «اسْمٌ» (diperselisihkan).")
q(10, 'إِذَا وُجِدَ فِي الْأَصْلِ سَبَبُ إِعْلَالٍ لَمْ يُوجَدْ فِي الْفَرْعِ فَإِنَّهُ:',
  'لَا يُعَلُّ فِي الْفَرْعِ، كَمَا يُقَالُ عَلَى وَزْنِ «أَوَائِلَ» مِنَ الْقَتْلِ: «أَقَاتِلُ»', 'يُعَلُّ فِي الْفَرْعِ كَمَا أُعِلَّ فِي الْأَصْلِ',
  "Sebab yang tidak ada pada cabang tidak membuat cabang berubah; maka wazan «أَوَائِلَ» dari «قَتَلَ» menjadi «أَقَاتِلُ».")
q(10, 'عِنْدَ سِيبَوَيْهِ يَجُوزُ الصَّوْغُ عَلَى وَزْنٍ ثَبَتَ فِي كَلَامِ الْعَرَبِ وَإِنْ لَمْ يَنْطِقُوا بِهِ فِي الْفَرْعِ، فَيُقَالُ مِنْ «ضَرَبَ» عَلَى «شَرَنْبَثٍ»:',
  'ضَرَنْبَبٌ', 'ضَارِبٌ',
  "Sebab tujuannya hanya latihan, tidak perlu pembuktian bahwa orang Arab pernah mengucapkannya.")
q(10, 'لَا يُصَاغُ عَلَى زِنَةِ «جَالِينُوسَ» وَ«مِيكَائِيلَ» لِأَنَّهُمَا:',
  'لَمْ يَثْبُتَا فِي كَلَامِ الْعَرَبِ (أَعْجَمِيَّانِ)', 'مَبْنِيَّانِ لِلْمَجْهُولِ',
  "Hanya wazan yang tetap dalam kosakata Arab yang bisa dipakai; wazan non-Arab tidak.")
q(10, 'عِنْدَ الصَّوْغِ مِنْ «بَاعَ» وَ«قَالَ» عَلَى زِنَةِ «عَنْسَلٍ» يُقَالُ «بَنْيَعٌ» وَ«قَنْوَلٌ» بِلَا إِدْغَامٍ لِأَنَّ الْإِدْغَامَ:',
  'يُوقِعُ فِي لَبْسٍ بِمُضَعَّفَيْ «قَالَ» وَ«بَاعَ»', 'يَجِبُ لِتَقَارُبِ الْمَخْرَجِ',
  "Jika diidghamkan menjadi «قَوْلٌ» dan «بَيْعٌ» (pola lain) dan akan tertukar dengan mudha'af; syarat idgham mutaqaribain adalah tidak menimbulkan kekaburan.")

# ============ 11. الوقف وأهم أحكامه وتطبيقات عليه ============
q(11, 'التَّغْيِيرَاتُ الشَّائِعَةُ فِي الْوَقْفِ سَبْعَةُ أَنْوَاعٍ، هِيَ:',
  'نَقْلٌ وَحَذْفٌ وَإِسْكَانٌ وَتَضْعِيفٌ وَرَوْمٌ وَإِشْمَامٌ وَبَدَلٌ', 'قَلْبٌ وَإِسْكَانٌ وَحَذْفٌ فَقَطْ',
  "Dinazhamkan oleh sebagian ulama: «نَقْلٌ وَحَذْفٌ وَإِسْكَانٌ وَيَتْبَعُهَا التَّضْعِيفُ وَالرَّوْمُ وَالْإِشْمَامُ وَالْبَدَلُ».")
q(11, 'الْوَقْفُ عَلَى «رَأَيْتُ زَيْدًا» يَكُونُ:',
  'بِإِبْدَالِ التَّنْوِينِ أَلِفًا', 'بِحَذْفِ التَّنْوِينِ وَإِسْكَانِ الدَّالِ',
  "Tanwin setelah fathah diganti alif saat waqaf: «رَأَيْتُ زَيْدَا». Nun taukid khafifah dan nun «إِذَنْ» juga diganti alif.")
q(11, 'الْوَقْفُ عَلَى «هَذَا زَيْدٌ» وَ«مَرَرْتُ بِزَيْدٍ» يَكُونُ:',
  'بِحَذْفِ التَّنْوِينِ وَإِسْكَانِ الْآخِرِ', 'بِإِبْدَالِ التَّنْوِينِ أَلِفًا',
  "Setelah selain fathah, tanwin dibuang dan huruf akhir disukunkan (menurut Rabi'ah, bahkan setelah fathah).")
q(11, 'الْأَزْدُ يَقِفُونَ عَلَى الْمُنَوَّنِ الْمَضْمُومِ وَالْمَكْسُورِ بِـ:',
  'قَلْبِ التَّنْوِينِ وَاوًا بَعْدَ الضَّمِّ وَيَاءً بَعْدَ الْكَسْرِ: «زَيْدُو» وَ«بِزَيْدِي»', 'قَلْبِهِ أَلِفًا مُطْلَقًا',
  "Logat kabilah Azd: «جَاءَ زَيْدُو» dan «مَرَرْتُ بِزَيْدِي».")
q(11, 'أَيُّ الْوَقْفَيْنِ يَخْتَصُّ بِالْحَرْفِ الْمَضْمُومِ وَلَا يُدْرِكُهُ إِلَّا الْبَصِيرُ؟',
  'الْإِشْمَامُ، وَهُوَ ضَمُّ الشَّفَتَيْنِ لِلْإِشَارَةِ إِلَى الْحَرَكَةِ بِدُونِ صَوْتٍ', 'الرَّوْمُ، وَهُوَ إِخْفَاءُ الصَّوْتِ بِالْحَرَكَةِ',
  "Isymam khusus yang berdhammah dan hanya terlihat oleh orang yang melihat. Raum adalah menyamarkan suara harakat sehingga terdengar samar.")
q(11, 'الْوَقْفُ بِالتَّضْعِيفِ، نَحْوُ «هَذَا خَالِدّ»، لُغَةُ:',
  'سَعْدِيَّةٌ، وَشَرْطُهُ أَلَّا يَكُونَ الْمَوْقُوفُ عَلَيْهِ هَمْزَةً أَوْ يَاءً أَوْ وَاوًا أَوْ أَلِفًا', 'حِجَازِيَّةٌ يَجِبُ فِيهَا فِي كُلِّ كَلِمَةٍ',
  "Tadh'if (menggandakan huruf akhir) adalah logat Sa'diyyah, dengan beberapa syarat: bukan hamzah («رِشَاءٌ»), ya («الرَّاعِي»), waw («يَغْزُو»), alif («يَخْشَى»), dan tidak setelah sukun («زَيْدٌ», «بَكْرٌ»).")
q(11, 'تَجِبُ هَاءُ السَّكْتِ فِي الْوَقْفِ عَلَى الْفِعْلِ الَّذِي بَقِيَ عَلَى حَرْفٍ وَاحِدٍ نَحْوُ:',
  'قِهْ وَعِهْ', 'لَمْ يَغْزُهْ',
  "Jika fi'il tinggal satu huruf, ha sakt wajib («قِهْ», «عِهْ»); jika fi'il mu'tal lam dibuang akhirnya, hukumnya boleh («لَمْ يَغْزُهْ», «لَمْ تَرْمِهْ»).")
q(11, 'عِنْدَ الْوَقْفِ عَلَى الْمَنْقُوصِ الْمُنَوَّنِ غَيْرِ الْمَنْصُوبِ يَتَرَجَّحُ:',
  'حَذْفُ الْيَاءِ كَـ«هَذَا قَاضْ» وَ«مَرَرْتُ بِقَاضْ»', 'إِثْبَاتُ الْيَاءِ كَـ«هَذَا قَاضِي»',
  "Pada manqus bertanwin yang tidak manshub, membuang ya lebih kuat; pada yang ber-alif lam («الْقَاضِي», «الْمُتَعَالِي») menetapkan ya lebih kuat. Pada manshub bertanwin ya ditetapkan: «مُنَادِيًا».")

EXPECT = {1: 8, 2: 8, 3: 8, 4: 20, 5: 8, 6: 5, 7: 11, 8: 9, 9: 8, 10: 7, 11: 8}

REPL = [
    ('<title>Latihan Syarh Ibnu Aqil (Nahwu 5) — Bab 1–10</title>',
     "<title>Latihan Syadza Al-'Urf (Sharf 4) — Bab 1–11 (Maudhu'at)</title>"),
    ('اخْتِبَارُ شَرْحِ ابْنِ عَقِيلٍ', 'اخْتِبَارُ شَذَا الْعَرْفِ فِي فَنِّ الصَّرْفِ'),
    ("Latihan pilihan ganda &middot; Al-Idhafah sampai Af'al at-Tafdhil (Bab 1–10) &middot; Tingkat 5",
     "Kitab Syadza Al-'Urf &middot; Latihan pilihan ganda &middot; Seluruh maudhu'at (Bab 1–11) &middot; Sharf Semester 5"),
    ('اخْتِبَارِ شَرْحِ ابْنِ عَقِيلٍ', 'اخْتِبَارِ شَذَا الْعَرْفِ'),
    ("'syarhibnuaqil.pengaturan'", "'syadzaalurf.v2.pengaturan'"),
]

if __name__ == '__main__':
    build(Q, BAB, OUT, 20261208, REPL, EXPECT, check='--check' in sys.argv)
