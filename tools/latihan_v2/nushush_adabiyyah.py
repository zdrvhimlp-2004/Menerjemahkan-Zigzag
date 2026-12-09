# -*- coding: utf-8 -*-
"""Bangun 'Nushush Adabiyyah 4 (Latihan Bab 1-7).html' di Semester 5 (Versi 2), folder النصوص الأدبية (4).
Sumber: «النصوص الأدبية 4 (1 - 34)» (maudhu' 1-5) dan makalah «البحث عن النثر في العصر الوسيط» (bagian maqamah).
Teks Al-Maqamah Al-Madhiriyyah tidak ada di berkas yang tersedia, jadi bab 6 hanya memuat dasar-dasar maqamah.
Jalankan: python3 tools/latihan_v2/nushush_adabiyyah.py [--check]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import V2, build

OUT = os.path.join(V2, 'النصوص الأدبية (4)', 'Nushush Adabiyyah 4 (Latihan Bab 1-7).html')

BAB = {
    1: "Mumayyizat An-Nashsh Al-Andalusi",
    2: "Tahlil An-Nushush: Naqd Tarikhi, Uslubi, Insya'i",
    3: "Ibnu Khafajah dan Qashidah Ba'iyyah (Washf Al-Jabal)",
    4: "Risalah Jiddiyyah Ibnu Zaidun",
    5: "Risalah Hazliyyah Ibnu Zaidun",
    6: "Al-Maqamah (Dasar-dasar)",
    7: "Muraja'ah 'Ammah",
}

Q = []
def q(b, t, ok, no, e): Q.append((b, t, ok, no, e))

# ============ 1. مميزات النص الأندلسي ============
q(1, 'أَيْنَ تَقَعُ الْأَنْدَلُسُ؟', 'فِي الطَّرَفِ الْجَنُوبِيِّ لِلْقَارَّةِ الْأُورُوبِّيَّةِ', 'فِي الطَّرَفِ الشَّمَالِيِّ لِلْقَارَّةِ الْإِفْرِيقِيَّةِ',
  "Andalusia terletak di ujung selatan benua Eropa; nama 'Al-Andalus' diberikan oleh orang Arab setelah mereka menaklukkannya.")
q(1, 'مَنْ أَطْلَقَ لَفْظَةَ «الْأَنْدَلُسِ» عَلَى تِلْكَ الْبِلَادِ؟', 'الْعَرَبُ بَعْدَ فَتْحِهِمْ لَهَا', 'الرُّومَانُ قَبْلَ الْإِسْلَامِ',
  "Nama Al-Andalus diberikan oleh bangsa Arab setelah penaklukan.")
q(1, 'أَكْثَرُ مَا يُمَيِّزُ الْأَدَبَ فِي الْعَصْرِ الْأَنْدَلُسِيِّ:', 'ظُهُورُ الْمُوَشَّحَاتِ وَتَعَدُّدُ الْأَغْرَاضِ الشِّعْرِيَّةِ وَظُهُورُ الزَّجَلِ', 'اقْتِصَارُ الشُّعَرَاءِ عَلَى غَرَضٍ وَاحِدٍ هُوَ الْمَدْحُ',
  "Ciri paling menonjol: munculnya muwasysyahat, beragamnya tujuan syair, dan lahirnya zajal.")
q(1, 'الَّذِي أَطْلَقَ عَلَيْهِ الْمُؤَرِّخُونَ «الْعَصْرَ الذَّهَبِيَّ» فِي الْأَنْدَلُسِ هُوَ:', 'الِاسْتِقْرَارُ وَالرَّفَاهِيَةُ', 'كَثْرَةُ الْحُرُوبِ وَالْفِتَنِ',
  "Para sejarawan menyebut masa stabilitas dan kemakmuran itu sebagai Zaman Keemasan; ia salah satu faktor kemajuan sastra.")
q(1, 'مِنْ عَوَامِلِ ازْدِهَارِ الْأَدَبِ فِي الْأَنْدَلُسِ:', 'تَشْجِيعُ الْحُكَّامِ لِلْعُلَمَاءِ وَالْأُدَبَاءِ وَحُبُّهُمْ لِلْمَعْرِفَةِ', 'مَنْعُ التَّرْجَمَةِ وَالِانْغِلَاقُ عَلَى الثَّقَافَاتِ الْأُخْرَى',
  "Di antara faktornya: para penguasa mencintai ilmu dan mendorong ulama; kebebasan berpikir dan keterbukaan lewat terjemahan juga membantu.")
q(1, 'كَيْفَ كَانَ مَوْقِفُ الْأَنْدَلُسِيِّينَ مِنَ الْعُلُومِ وَالثَّقَافَاتِ الْأُخْرَى؟', 'انْفَتَحُوا عَلَيْهَا عَنْ طَرِيقِ التَّرْجَمَةِ', 'رَفَضُوهَا كُلَّهَا',
  "Disebut adanya kebebasan berpikir dan keterbukaan terhadap ilmu serta budaya lain melalui terjemahan.")
q(1, 'لِمَاذَا تَتَبَّعَ الشُّعَرَاءُ الْأَنْدَلُسِيُّونَ آثَارَ الشَّرْقِ فِي بِدَايَةِ الشِّعْرِ الْأَنْدَلُسِيِّ؟', 'لِمَكَانَةِ الشَّرْقِ فِي نُفُوسِهِمْ؛ فَهُوَ مَنْبَعُ الْحَضَارَةِ وَمَكَانُ نُزُولِ الْوَحْيِ', 'لِأَنَّهُمْ لَمْ يَعْرِفُوا غَيْرَهُ لِعَدَمِ وُجُودِ شُعَرَاءَ فِي الْأَنْدَلُسِ',
  "Timur punya kedudukan besar di hati mereka: sumber peradaban dan tempat turunnya wahyu.")
q(1, 'بِمَاذَا اهْتَمَّ الشُّعَرَاءُ فِي الْأَنْدَلُسِ بِوَجْهٍ خَاصٍّ؟', 'الصَّنْعَةُ اللَّفْظِيَّةُ', 'إِهْمَالُ الْوَزْنِ وَالْقَافِيَةِ',
  "Mereka sangat memperhatikan ash-shan'ah al-lafzhiyyah; di awal kemunculannya mereka juga sangat terikat pada kesatuan wazan dan qafiyah.")
q(1, 'بَعْدَ انْتِشَارِ الْغِنَاءِ فِي الْأَنْدَلُسِ، اتَّجَهَ الشُّعَرَاءُ إِلَى:', 'التَّجْدِيدِ فِي مَجَالِ الْأَوْزَانِ', 'التَّقَيُّدِ بِوَزْنٍ وَاحِدٍ لَا يُغَيَّرُ',
  "Setelah nyanyian merebak, para penyair membuat hal-hal baru dalam bidang wazan.")
q(1, 'الشِّعْرُ الْأَنْدَلُسِيُّ تَأَثَّرَ خُصُوصًا بِالشِّعْرِ:', 'الْعَبَّاسِيِّ', 'الْجَاهِلِيِّ',
  "Syair Andalusia dipengaruhi syair Islam, terutama Abbasiyah, sampai para penyairnya dijuluki 'penyair Masyriq'.")
q(1, 'مِنْ سِمَاتِ الشِّعْرِ الْأَنْدَلُسِيِّ:', 'الْإِيقَاعُ الْمُوسِيقِيُّ الْوَاضِحُ بِسَبَبِ انْتِشَارِ الْغِنَاءِ', 'الْأَلْفَاظُ الْغَرِيبَةُ الْمُبْهَمَةُ',
  "Karena nyanyian merebak di majelis-majelis, syair Andalusia beririsma musikal jelas, lafaznya lembut, dan ungkapannya mudah.")
q(1, 'نِظَامُ شِعْرِ الطَّبِيعَةِ عِنْدَ الْأَنْدَلُسِيِّينَ:', 'نِظَامُ الْمَقْطُوعَاتِ', 'نِظَامُ الْقَصِيدَةِ الطَّوِيلَةِ',
  "Syair alam mereka berbentuk maqthu'at (potongan pendek), bukan nizham qashidah.")
q(1, 'مِنْ أَهَمِّ أَغْرَاضِ الشِّعْرِ الْأَنْدَلُسِيِّ:', 'الْمَدْحُ وَالْغَزَلُ وَالرِّثَاءُ', 'الْهِجَاءُ فَقَطْ',
  "Tujuan penting: pujian (madh) kepada raja, ghazal yang berpadu dengan alam, dan ratapan (ritsa') terutama saat Andalusia runtuh.")
q(1, 'الشَّاعِرُ الْوَحِيدُ الَّذِي اسْتَخْدَمَ أَلْفَاظًا غَرِيبَةً مُتَأَثِّرًا بِالْمُتَنَبِّي:', 'ابْنُ هَانِئٍ الْأَنْدَلُسِيُّ', 'ابْنُ خَفَاجَةَ',
  "Ibnu Hani' Al-Andalusi satu-satunya yang memakai lafaz gharib karena terpengaruh Al-Mutanabbi.")
q(1, 'أَيٌّ مِنْ مُمَيِّزَاتِ الشِّعْرِ الْأَنْدَلُسِيِّ؟', 'الْبُعْدُ عَنِ الْمُبَالَغَةِ وَالْمُغَالَاةِ وَاسْتِخْدَامُ الْبُحُورِ الْقَصِيرَةِ الْخَفِيفَةِ', 'الْمُبَالَغَةُ وَالْمُغَالَاةُ وَالْبُحُورُ الطَّوِيلَةُ الثَّقِيلَةُ',
  "Mumayyizat: tidak berlebihan, memakai bahr pendek dan ringan agar sesuai dengan kehidupan dan merebaknya nyanyian.")

# ============ 2. تحليل النصوص وفق المناهج النقدية ============
q(2, 'مَتَى يَبْدَأُ النَّقْدُ وَظِيفَتَهُ؟', 'بَعْدَ الْفَرَاغِ مِنْ إِنْشَاءِ الْأَدَبِ', 'قَبْلَ وُجُودِ الْأَدَبِ',
  "Kritik mulai bekerja setelah sastra tercipta; ia mengandaikan sastra sudah ada lalu memahami, menafsirkan, menganalisis, dan menilainya.")
q(2, 'مِنَ النَّاحِيَةِ التَّارِيخِيَّةِ:', 'الْأَدَبُ أَسْبَقُ إِلَى الْوُجُودِ مِنَ النَّقْدِ', 'النَّقْدُ أَسْبَقُ إِلَى الْوُجُودِ مِنَ الْأَدَبِ',
  "Penyair pertama mendahului kritikus pertama.")
q(2, 'الْأَدَبُ مِنْ حَيْثُ الذَّاتِيَّةُ وَالْمَوْضُوعِيَّةُ:', 'ذَاتِيٌّ؛ لِأَنَّهُ تَعْبِيرٌ عَمَّا يُحِسُّهُ الْأَدِيبُ', 'مَوْضُوعِيٌّ خَالِصٌ لَا دَخْلَ لِلذَّاتِ فِيهِ',
  "Sastra bersifat subjektif; kritik bersifat subjektif sekaligus objektif.")
q(2, 'لِمَاذَا يُعَدُّ النَّقْدُ ذَاتِيًّا مَوْضُوعِيًّا؟', 'ذَاتِيٌّ لِتَأَثُّرِهِ بِثَقَافَةِ النَّاقِدِ وَذَوْقِهِ، مَوْضُوعِيٌّ لِتَقَيُّدِهِ بِنَظَرِيَّاتٍ وَأُصُولٍ عِلْمِيَّةٍ', 'ذَاتِيٌّ لِأَنَّهُ يَعْتَمِدُ عَلَى الْأُصُولِ، مَوْضُوعِيٌّ لِأَنَّهُ يَتَأَثَّرُ بِالذَّوْقِ',
  "Subjektif karena terpengaruh budaya, selera, dan sudut pandang kritikus; objektif karena terikat teori dan kaidah ilmiah.")
q(2, 'النَّقْدُ هُوَ:', 'تَمْحِيصُ الْعَمَلِ الْأَدَبِيِّ وَتَقْدِيرُهُ لِكَشْفِ مَوَاطِنِ الْجَوْدَةِ وَالرَّدَاءَةِ وَالْحُكْمِ عَلَيْهِ', 'كِتَابَةُ الْعَمَلِ الْأَدَبِيِّ لِأَوَّلِ مَرَّةٍ',
  "Kritik adalah menelaah karya sastra secara utuh setelah selesai ditulis, mengungkap sisi baik dan buruknya, menilai, lalu mengelompokkannya dengan karya sejenis.")
q(2, 'أَوَّلُ خُطْوَةٍ فِي تَحْلِيلِ النَّصِّ الْأَدَبِيِّ:', 'التَّعْرِيفُ بِصَاحِبِ النَّصِّ', 'الْحُكْمُ عَلَى النَّصِّ مُبَاشَرَةً',
  "Langkah pertama: mengenal penulis teks (nama lengkap, kelahiran, pendidikan, jabatan, karya, wafat); lalu fokus pada gagasan sastra teks.")
q(2, 'النَّقْدُ التَّارِيخِيُّ يُرَكِّزُ عَلَى:', 'دِرَاسَةِ الْأَدَبِ فِي ضَوْءِ السِّيَاقِ التَّارِيخِيِّ الَّذِي نَشَأَ فِيهِ', 'بِنَاءِ النَّصِّ مِنَ الدَّاخِلِ فَقَطْ',
  "Kritik historis mengkaji sastra lewat konteks sejarah tempat karya lahir; ciri: konteks waktu, analisis pengaruh, pengaruh timbal balik.")
q(2, 'النَّقْدُ الْأُسْلُوبِيُّ يُرَكِّزُ عَلَى:', 'أُسْلُوبِ الْكِتَابَةِ وَاللُّغَةِ الْمُسْتَخْدَمَةِ فِي النَّصِّ', 'الظُّرُوفِ السِّيَاسِيَّةِ الَّتِي أَحَاطَتْ بِالْكَاتِبِ',
  "Kritik stilistik: analisis bahasa (pilihan kata, struktur, isti'arah, tasybih), perbandingan gaya penulis, dan penilaian gaya.")
q(2, 'النَّقْدُ الْإِنْشَائِيُّ يُرَكِّزُ عَلَى:', 'بِنَاءِ النَّصِّ مِنَ الدَّاخِلِ كَالْحَبْكَةِ وَالشَّخْصِيَّةِ وَالتِّقْنِيَّاتِ السَّرْدِيَّةِ', 'مُقَارَنَةِ أَسَالِيبِ الْكُتَّابِ الْمُخْتَلِفِينَ',
  "Kritik insya'i menganalisis struktur internal teks (alur, tokoh, teknik naratif) tanpa melihat konteks sejarah atau gaya.")
q(2, 'الْمَنْهَجُ الَّذِي يَبْحَثُ فِي تَأَثُّرِ النَّصِّ بِالْأَحْدَاثِ السِّيَاسِيَّةِ وَالِاجْتِمَاعِيَّةِ:', 'التَّارِيخِيُّ', 'الْإِنْشَائِيُّ',
  "Pengaruh peristiwa sosial-politik terhadap teks adalah perhatian kritik historis.")
q(2, 'الْمَنْهَجُ الَّذِي يُقَارِنُ بَيْنَ أَسَالِيبِ الْكُتَّابِ لِفَهْمِ التَّمَيُّزِ الْأَدَبِيِّ:', 'الْأُسْلُوبِيُّ', 'التَّارِيخِيُّ',
  "Perbandingan gaya antarpenulis termasuk ciri kritik stilistik.")

# ============ 3. ابن خفاجة والقصيدة البائية ============
q(3, 'اسْمُ الشَّاعِرِ الْكَامِلُ:', 'أَبُو إِسْحَاقَ إِبْرَاهِيمُ بْنُ أَبِي الْفَتْحِ بْنِ خَفَاجَةَ الْهَوَّارِيُّ', 'أَبُو بَكْرٍ مُحَمَّدُ بْنُ زَيْدُونَ بْنِ صَالِحٍ',
  "Ibnu Khafajah: Abu Ishaq Ibrahim bin Abi al-Fath bin Abdillah bin Khafajah Al-Hawwari. Nama pada pilihan lain adalah Ibnu Zaidun.")
q(3, 'وُلِدَ ابْنُ خَفَاجَةَ فِي عَامِ:', '٤٥٠هـ (١٠٥٨م)', '٤٦٣هـ (١٠٧١م)',
  "Ibnu Khafajah lahir 450 H (1058 M); 463 H adalah tahun wafat Ibnu Zaidun.")
q(3, 'وُلِدَ ابْنُ خَفَاجَةَ فِي جَزِيرَةِ:', 'شَقَرَ', 'قُرْطُبَةَ',
  "Ia lahir di pulau Syuqar di bagian timur Andalusia; Cordoba adalah kota kelahiran Ibnu Zaidun.")
q(3, 'أَثَّرَتْ فِي تَكْوِينِ شَخْصِيَّةِ ابْنِ خَفَاجَةَ الشِّعْرِيَّةِ:', 'طَبِيعَةُ جَزِيرَتِهِ الرَّائِعَةُ', 'الْحُرُوبُ الدَّائِمَةُ فِي مَوْطِنِهِ',
  "Alam pulau kelahirannya yang indah sangat berpengaruh membentuk kepribadian puitisnya.")
q(3, 'بِمَاذَا بَدَأَ ابْنُ خَفَاجَةَ حَيَاتَهُ؟', 'مُحِبًّا لِلطَّرَبِ وَاللَّهْوِ وَالْمَلَذَّاتِ', 'مُنْقَطِعًا لِلْعِبَادَةِ وَالزُّهْدِ',
  "Ia memulai hidup dengan menyukai hiburan dan kesenangan (keluarga kaya); ibadah baru ia tekuni belakangan.")
q(3, 'مَاذَا حَدَثَ لِابْنِ خَفَاجَةَ حِينَ بَلَغَ السِّتِّينَ مِنْ عُمُرِهِ؟', 'اسْتَفَاقَ مِنْ غَفْلَتِهِ وَابْتَعَدَ عَنِ الْمَلَذَّاتِ وَعَكَفَ عَلَى الْعِبَادَةِ', 'ازْدَادَ إِقْبَالًا عَلَى اللَّهْوِ',
  "Pada usia enam puluh ia sadar dunia fana, menjauhi kesenangan, meneladani Ibnu Udzainah, dan menekuni ibadah serta syair.")
q(3, 'الشَّاعِرُ الَّذِي اقْتَدَى بِهِ ابْنُ خَفَاجَةَ بَعْدَ تَوْبَتِهِ:', 'ابْنُ أُذَيْنَةَ', 'الْمُتَنَبِّي',
  "Setelah sadar, ia mengikuti jalan penyair Ibnu Udzainah.")
q(3, 'تُوُفِّيَ ابْنُ خَفَاجَةَ فِي عَامِ ٥٣٣هـ عَنْ عُمُرٍ يُنَاهِزُ:', 'اثْنَيْنِ وَثَمَانِينَ عَامًا', 'سِتِّينَ عَامًا',
  "Wafat 26 Syawwal 533 H pada usia sekitar 82 tahun.")
q(3, 'مِنَ الْعُلُومِ الَّتِي أَخَذَهَا ابْنُ خَفَاجَةَ عَنْ شُيُوخِهِ:', 'اللُّغَةُ وَالنَّحْوُ وَالْفِقْهُ', 'الطِّبُّ وَالْفَلَكُ',
  "Ia belajar bahasa, nahwu, dan fikih, menghafal Al-Qur'an dan hadits, serta mempelajari prosa dan syair.")
q(3, 'مِنَ الشُّعَرَاءِ الَّذِينَ تَأَثَّرَ بِهِمُ ابْنُ خَفَاجَةَ:', 'الْمُتَنَبِّي وَالشَّرِيفُ الرَّضِيُّ وَمِهْيَارٌ الدَّيْلَمِيُّ', 'امْرُؤُ الْقَيْسِ وَعَنْتَرَةُ',
  "Disebut: Al-Mutanabbi, Abdul Muhsin Ash-Shuri, Asy-Syarif Ar-Radhi, dan Mihyar Ad-Dailami.")
q(3, 'مِنْ خَصَائِصِ شِعْرِ ابْنِ خَفَاجَةَ:', 'تَعَدُّدُ الْأَغْرَاضِ وَالتَّأَمُّلُ', 'التَّكَسُّبُ بِالْمَدِيحِ',
  "Tujuannya beragam; pujiannya tidak untuk mencari penghasilan (ghairu takassubi) dan syairnya bercorak perenungan.")
q(3, 'كَيْفَ كَانَ شِعْرُ ابْنِ خَفَاجَةَ فِي شَبَابِهِ؟', 'مَقْطُوعَاتٍ بَعِيدَةً عَنِ الْقَصَائِدِ الطِّوَالِ', 'قَصَائِدَ طَوِيلَةً جَزْلَةً',
  "Saat muda syairnya berbentuk maqthu'at; setelah tua cenderung panjang dan lafaznya jazl (kokoh).")
q(3, 'مِنْ أَشْهَرِ قَصَائِدِ ابْنِ خَفَاجَةَ:', 'قَصِيدَةُ «وَصْفِ الْجَبَلِ»', 'نُونِيَّةُ «أَضْحَى التَّنَائِي»',
  "Qasidah Washf Al-Jabal paling terkenal; nuniyyah 'Adh-ha at-tanaa-i' milik Ibnu Zaidun.")
q(3, 'مَا الْغَرَضُ الشِّعْرِيُّ الْغَالِبُ عَلَى قَصِيدَةِ ابْنِ خَفَاجَةَ؟', 'وَصْفُ الْجَبَلِ', 'الْهِجَاءُ',
  "Washf (deskripsi) gunung, disertai emosi jujur dari pengalaman batin penyair.")
q(3, 'الْفِكْرَةُ الْعَامَّةُ لِلْقَصِيدَةِ:', 'تَخَيَّلَ الشَّاعِرُ جَبَلًا يُحَدِّثُهُ عَنْ فَنَاءِ النَّاسِ وَبَقَاءِ الطَّبِيعَةِ لِيَخْلُصَ إِلَى أَنَّ الْحَيَاةَ زَائِلَةٌ', 'مَدَحَ الشَّاعِرُ مَلِكًا وَطَلَبَ عَطَاءَهُ',
  "Sang penyair membayangkan gunung berbicara tentang silih bergantinya manusia; kesimpulannya hidup ini fana dan orang berakal mengambil ibrah.")
q(3, 'أَبْرَزُ السِّمَاتِ الْبَلَاغِيَّةِ فِي الْقَصِيدَةِ:', 'التَّشْخِيصُ', 'التَّوْرِيَةُ',
  "Tasykhish: memberi nyawa pada benda mati, menjasmanikannya, dan menyapanya seperti makhluk hidup.")
q(3, 'التَّشْخِيصُ هُوَ:', 'إِقَامَةُ الْحَيَاةِ عَلَى الْجَمَادَاتِ وَمُخَاطَبَتُهَا كَأَنَّهَا كَائِنٌ حَيٌّ', 'تَشْبِيهُ شَيْءٍ بِشَيْءٍ آخَرَ بِأَدَاةٍ',
  "Tasykhish (personifikasi) adalah menghidupkan benda mati dan menyapanya sebagai makhluk hidup.")
q(3, 'صَوَّرَ ابْنُ خَفَاجَةَ الْجَبَلَ فِي الْبَيْتِ «وَقُورٌ عَلَى ظَهْرِ الْفَلَاةِ...» بِصُورَةِ:', 'شَيْخٍ وَقُورٍ مُفَكِّرٍ فِي الْعَوَاقِبِ', 'فَارِسٍ يَهْجُمُ عَلَى أَعْدَائِهِ',
  "Gunung digambarkan seperti syaikh yang tenang dan diam, memikirkan masa depan kabilahnya sepanjang malam.")
q(3, 'مَعْنَى «أَرْعَنَ» فِي مَطْلَعِ الْقَصِيدَةِ:', 'شَدِيدُ الْوُعُورَةِ شَامِخٌ مُرْتَفِعٌ', 'مُنْخَفِضٌ سَهْلٌ',
  "Ar'an: sangat terjal jalannya, menjulang tinggi.")
q(3, 'مَعْنَى «الذُّؤَابَةِ» فِي «طَمَّاحِ الذُّؤَابَةِ»:', 'أَعْلَى الرَّأْسِ', 'أَسْفَلُ الْوَادِي',
  "Dzu'abah: bagian teratas kepala; 'thammah adz-dzu'abah' = berpuncak tinggi.")
q(3, 'مَعْنَى «الشُّهُبِ» فِي «وَيَزْحَمُ لَيْلًا شُهْبَهُ بِالْمَنَاكِبِ»:', 'النُّجُومُ', 'الْغُيُومُ',
  "Syuhub = bintang-bintang; gunung 'mendesak' bintang dengan bahunya di malam hari.")
q(3, 'مَعْنَى «الْفَلَاةِ»:', 'الصَّحْرَاءُ الْوَاسِعَةُ', 'الْبَحْرُ الْعَمِيقُ',
  "Falah = padang pasir yang luas.")
q(3, 'مَعْنَى «أَصَخْتُ إِلَيْهِ»:', 'أَسْمَعُ بِكُلِّ حَوَاسِّي', 'نَظَرْتُ إِلَيْهِ مِنْ بَعِيدٍ',
  "Ashakhtu ilaihi = aku mendengarkan dengan sepenuh indra.")
q(3, 'مَعْنَى «السُّرَى»:', 'السَّيْرُ لَيْلًا', 'الرَّاحَةُ نَهَارًا',
  "As-sura = berjalan di malam hari.")
q(3, 'مَعْنَى «أَوَّاهٍ تَبَتَّلَ»:', 'كَثِيرُ التَّضَرُّعِ وَمُنْقَطِعٌ إِلَى الْعِبَادَةِ', 'قَاسِي الْقَلْبِ بَعِيدٌ عَنِ اللَّهِ',
  "Awwah = banyak merintih/menyesal; mutabattil = yang memutus diri untuk beribadah.")
q(3, 'مَعْنَى «نُكْبِ الرِّيَاحِ»:', 'الرِّيَاحُ الشَّدِيدَةُ', 'الرِّيَاحُ اللَّطِيفَةُ',
  "Nukb ar-riyah = angin kencang.")
q(3, 'الْمَقْصُودُ بِـ«خُضْرِ الْبِحَارِ» فِي الْبَيْتِ:', 'الْمَوْجُ', 'الْأَشْجَارُ',
  "Khudhr al-bihar = ombak; 'gharabi' = puncak-puncak gunung; 'ma'athifi' = lereng dan sisi-sisinya.")
q(3, 'مَعْنَى «الرَّدَى»:', 'الْمَوْتُ', 'الْفَرَحُ',
  "Ar-rada = kematian; 'an-nawa' = jarak/perpisahan; 'an-nawa'ib' = musibah.")
q(3, 'الْمُرَادُ بِـ«وُرْقِي» فِي «وَلَا نَوْحُ وُرْقِي غَيْرَ صَرْخَةِ نَادِبِ»:', 'الْحَمَامُ', 'الْأَغْصَانُ',
  "Wurqi = merpati; 'nauh' = tangisan merpati; 'an-nadib' = orang yang meratapi mayit; 'al-aik' = pepohonan lebat yang berkelindan.")
q(3, 'مَعْنَى «السُّلْوَانِ» وَ«غَيَّضَ»:', 'السُّلْوَانُ النِّسْيَانُ، وَغَيَّضَ جَفَّ', 'السُّلْوَانُ الْحُزْنُ، وَغَيَّضَ فَاضَ',
  "As-sulwan = lupa (terhibur), ghayyadha = mengeringkan.")
q(3, 'مَاذَا يَعْنِي قَوْلُ الْجَبَلِ «فَحَتَّى مَتَى أَبْقَى وَيَظْعَنُ صَاحِبٌ»؟', 'يَتَسَاءَلُ عَنْ مُدَّةِ بَقَائِهِ وَهُوَ يُوَدِّعُ الْأَصْحَابَ الرَّاحِلِينَ', 'يَطْلُبُ الْمَزِيدَ مِنَ الْأَصْحَابِ',
  "Gunung bertanya sampai kapan ia akan tetap tinggal sementara satu demi satu sahabatnya pergi (yazh'an = pergi, a-ib = yang kembali).")
q(3, 'بِمَاذَا دَعَا الْجَبَلُ رَبَّهُ فِي قَوْلِهِ «فَرُحْمَاكَ يَا مَوْلَايَ»؟', 'طَلَبَ الرَّحْمَةَ بِأَنْ لَا يَبْقَى مَوْجُودًا', 'طَلَبَ الْخُلُودَ وَالْبَقَاءَ',
  "Gunung memohon rahmat Allah agar tidak terus ada, karena sedih atas masa lalu.")
q(3, 'مَاذَا قَالَ الشَّاعِرُ لِلْجَبَلِ فِي خِتَامِ الْقَصِيدَةِ؟', 'سَلَامٌ، فَأَنَا مِنْ ذَاهِبٍ وَأَنْتَ مُقِيمٌ تَرْوِي لِمَنْ بَعْدِي تَجَارِبَكَ', 'سَأَبْقَى مَعَكَ إِلَى الْأَبَدِ',
  "Penyair berpamitan: ia pergi dari dunia, sedangkan gunung tetap tinggal dan menceritakan pengalamannya kepada generasi sesudahnya.")
q(3, 'الْمُقَارَنَةُ الَّتِي أَنْهَاهَا الشَّاعِرُ بَيْنَهُ وَبَيْنَ الْجَبَلِ:', 'الْجَبَلُ يَتَمَنَّى الْمَوْتَ وَهُوَ يَتَمَنَّى الْبَقَاءَ، وَلَا خَلَاصَ لِلْأُمْنِيَّتَيْنِ', 'كِلَاهُمَا يَتَمَنَّى الْبَقَاءَ',
  "Gunung ingin wafat, penyair ingin kekal dan takut mati; keduanya tak mungkin tercapai.")

# ============ 4. الرسالة الجدية ============
q(4, 'اسْمُ ابْنِ زَيْدُونَ الْكَامِلُ:', 'أَبُو بَكْرٍ مُحَمَّدُ بْنُ زَيْدُونَ بْنِ صَالِحٍ', 'أَبُو إِسْحَاقَ إِبْرَاهِيمُ بْنُ خَفَاجَةَ',
  "Ibnu Zaidun: Abu Bakr Muhammad bin Zaidun bin Shalih.")
q(4, 'وُلِدَ ابْنُ زَيْدُونَ فِي:', 'قُرْطُبَةَ عَامَ ١٠٠٣م', 'إِشْبِيلِيَةَ عَامَ ١٠٧١م',
  "Lahir di Cordoba tahun 1003 M, wafat 1071 M (463 H).")
q(4, 'اشْتُهِرَ ابْنُ زَيْدُونَ بِشِعْرِهِ:', 'الْعَاطِفِيِّ الرَّقِيقِ وَمَوَاضِيعِ الْحُبِّ وَالْحَنِينِ', 'الْحَمَاسِيِّ وَوَصْفِ الْمَعَارِكِ',
  "Terkenal dengan syair emosional yang lembut tentang cinta dan rindu.")
q(4, 'الْمَرْأَةُ الَّتِي اشْتُهِرَتْ قِصَّةُ حُبِّهِ مَعَهَا:', 'وَلَّادَةُ بِنْتُ الْمُسْتَكْفِي', 'الْخَنْسَاءُ',
  "Walladah binti Al-Mustakfi, putri khalifah Umawi di Andalusia, juga seorang penyair.")
q(4, 'مِنْ أَشْهَرِ قَصَائِدِهِ فِي حُبِّ وَلَّادَةَ:', '«أَضْحَى التَّنَائِي بَدِيلًا مِنْ تَدَانِينَا»', '«وَأَرْعَنَ طَمَّاحِ الذُّؤَابَةِ بَاذِخٍ»',
  "Nuniyyah 'Adh-ha at-tanaa-i badilan min tadaaninaa' dianggap salah satu ghazal terindah; sedangkan pilihan lain milik Ibnu Khafajah.")
q(4, 'كَيْفَ تُوُفِّيَ ابْنُ زَيْدُونَ؟', 'بَعْدَ تَنَاوُلِهِ مَادَّةً سَامَّةً وَهُوَ فِي إِشْبِيلِيَةَ لِإِنْهَاءِ خِلَافَاتٍ أَرْسَلَهُ إِلَيْهَا الْمُعْتَمِدُ', 'قُتِلَ فِي مَعْرَكَةٍ',
  "Wafat 463 H setelah menelan zat beracun di Sevilla (diutus Al-Mu'tamid untuk mendamaikan perselisihan), dimakamkan di Cordoba.")
q(4, 'لِمَاذَا لُقِّبَتِ الرِّسَالَةُ بِـ«الْجِدِّيَّةِ»؟', 'لِأَنَّهُ قَالَهَا عَنْ نَفْسِهِ يَسْتَعْطِفُ بِهَا أَبَا الْوَلِيدِ ابْنَ جَهْوَرٍ', 'لِأَنَّهَا قِيلَتْ عَلَى لِسَانِ شَخْصِيَّةٍ هَزْلِيَّةٍ',
  "Dinamai 'jiddiyyah' karena ia menulisnya atas nama dirinya sendiri untuk menarik simpati Abu Al-Walid bin Jahwar.")
q(4, 'الَّذِي كُتِبَتْ إِلَيْهِ الرِّسَالَةُ الْجِدِّيَّةُ:', 'أَبُو الْوَلِيدِ ابْنُ جَهْوَرٍ', 'ابْنُ عَبَّادٍ صَاحِبُ إِشْبِيلِيَةَ',
  "Risalah ditujukan kepada Abu Al-Walid bin Jahwar; Ibnu Abbad justru penguasa yang menerima Ibnu Zaidun setelah ia kabur.")
q(4, 'لِمَاذَا لُقِّبَ الْمُلُوكُ بِـ«مُلُوكِ الطَّوَائِفِ»؟', 'لِأَنَّ كُلَّ طَائِفَةٍ مِنْهُمْ غَلَبَتْ عَلَى مَدِينَةٍ', 'لِأَنَّهُمْ حَكَمُوا الْأَنْدَلُسَ كُلَّهَا مَعًا',
  "Bani Jahwar di Cordoba, Bani Abbad di Sevilla, Bani Dzin-Nun di Toledo, dst.; maka disebut mulukuth-thawa'if.")
q(4, 'الْمَدِينَةُ الَّتِي كَانَ يَحْكُمُهَا بَنُو جَهْوَرٍ:', 'قُرْطُبَةُ', 'إِشْبِيلِيَةُ',
  "Bani Jahwar di Cordoba (bekas ibu kota Bani Umayyah); Bani Abbad di Sevilla.")
q(4, 'مَاذَا فَعَلَ ابْنُ جَهْوَرٍ بِابْنِ زَيْدُونَ؟', 'نَقِمَ عَلَيْهِ وَحَبَسَهُ وَأَطَالَ حَبْسَهُ', 'عَيَّنَهُ وَزِيرًا فَوْرًا',
  "Ibnu Jahwar murka lalu memenjarakannya lama; rayuan lewat syair dan surat tidak berhasil.")
q(4, 'مَاذَا فَعَلَ ابْنُ زَيْدُونَ بَعْدَ أَنْ لَمْ تَنْجَحْ رَسَائِلُهُ؟', 'هَرَبَ مِنَ الْحَبْسِ وَاتَّصَلَ بِابْنِ عَبَّادٍ فِي إِشْبِيلِيَةَ فَوَلَّاهُ وِزَارَتَهُ', 'بَقِيَ فِي الْحَبْسِ حَتَّى مَاتَ',
  "Ia kabur, mengabdi kepada Ibnu Abbad di Sevilla yang menyambut hangat dan mengangkatnya menjadi wazir sampai wafat.")
q(4, 'كَانَ ابْنُ زَيْدُونَ عِنْدَ ابْنِ جَهْوَرٍ قَبْلَ السِّجْنِ:', 'مُقَرَّبًا مِنْهُ وَسَفِيرًا إِلَى مُلُوكِ الْأَنْدَلُسِ', 'عَدُوًّا لَدُودًا لَهُ',
  "Ia orang dekat dan duta (safir) Ibnu Jahwar dalam surat-menyurat kepada raja-raja lain.")
q(4, 'مَعْنَى «مَاضِي حَدِّ الْعَزْمِ»:', 'عَزْمُهُ نَافِذٌ قَوِيٌّ لَا تَرَدُّدَ فِيهِ؛ شَبَّهَ الْعَزْمَ بِالسَّيْفِ', 'عَزْمُهُ ضَعِيفٌ مُتَرَدِّدٌ',
  "Hadd = sisi tajam pedang; azm diserupakan pedang yang tajam dan menembus.")
q(4, 'مَعْنَى «وَارِي زَنْدِ الْأَمَلِ»:', 'الْأَمَلُ نَارٌ مُشْتَعِلَةٌ يُورِيهَا الزَّنْدُ', 'الْأَمَلُ مَاءٌ جَارٍ',
  "Wari = penyala; zand = batu/kayu penyulut api; harapan diserupakan api yang menyala.")
q(4, 'التَّصْوِيرُ فِي «أَظْمَأْتَنِي إِلَى بُرُودِ إِسْعَافِكَ»:', 'شَبَّهَ إِحْسَانَ الْمَمْدُوحِ بِالْمَاءِ الْبَارِدِ وَصَوَّرَ نَفْسَهُ عَطْشَانَ إِلَيْهِ', 'شَبَّهَ الْمَمْدُوحَ بِالنَّارِ الْحَارِقَةِ',
  "Kebaikan sang pemimpin diibaratkan air dingin, dan penulis merasa haus kepadanya.")
q(4, 'نَوْعُ الْخِطَابِ فِي «نَفَضْتَ بِي كَفَّ حِيَاطَتِكَ وَغَضَضْتَ عَنِّي طَرْفَ حِمَايَتِكَ»:', 'عِتَابٌ رَقِيقٌ لَا اتِّهَامٌ مُبَاشِرٌ', 'هِجَاءٌ صَرِيحٌ',
  "Itu teguran halus: engkau mencabut perlindungan dan memalingkan pandangan, bukan tuduhan langsung.")
q(4, 'الْغَرَضُ الْبَلَاغِيُّ فِي «نَظَرَ الْأَعْمَى إِلَى تَأْمِيلِي لَكَ وَسَمِعَ الْأَصَمُّ ثَنَائِي عَلَيْكَ»:', 'الْمُبَالَغَةُ؛ لِبَيَانِ شُهْرَةِ إِخْلَاصِهِ', 'التَّقْلِيلُ مِنْ شَأْنِ الْمَمْدُوحِ',
  "Hiperbola untuk menunjukkan ketulusannya begitu masyhur hingga buta pun 'melihat' dan tuli 'mendengar'.")
q(4, 'مَعْنَى «لَا غَرْوَ»:', 'لَا عَجَبَ', 'لَا خَوْفَ',
  "La gharwa = tidak mengherankan.")
q(4, 'الْهَدَفُ مِنَ الْأَمْثَالِ «يَغَصُّ بِالْمَاءِ شَارِبُهُ، وَيَقْتُلُ الدَّوَاءُ الْمُسْتَشْفِيَ بِهِ»:', 'تَبْرِيرُ أَنْ تَأْتِيَ الْمُصِيبَةُ مِمَّنْ يُرْجَى مِنْهُ الْخَيْرُ', 'الدَّعْوَةُ إِلَى تَرْكِ الْعِلَاجِ',
  "Ia berhujah bahwa musibah bisa datang dari tempat yang diharapkan baik: orang bisa tersedak air, obat bisa membunuh.")
q(4, 'الشَّاهِدُ «كُلُّ الْمَصَائِبِ قَدْ تَمُرُّ عَلَى الْفَتَى وَتَهُونُ غَيْرَ شَمَاتَةِ الْحُسَّادِ» يُبَيِّنُ أَنَّ:', 'أَشَدَّ مَا يُؤْلِمُهُ شَمَاتَةُ الْأَعْدَاءِ بِمِحْنَتِهِ', 'الْمَصَائِبَ لَا تَهُونُ أَبَدًا',
  "Semua musibah bisa diatasi kecuali kegembiraan musuh atas penderitaannya; itu lebih menyakitkan baginya.")
q(4, 'مَعْنَى «أَتَجَلَّدُ وَلَا أَتَضَعْضَعُ»:', 'أَتَصَبَّرُ وَأَتَمَاسَكُ وَلَا أَضْعُفُ', 'أَبْكِي وَأَنْهَارُ',
  "Atajallad = bersabar/tegar; la atadha'dha' = tidak lemah atau runtuh, agar para pencela tidak bersuka.")
q(4, 'التَّشْبِيهَاتُ الْأَرْبَعَةُ «يَدٌ أَدْمَاهَا سِوَارُهَا ... سَمْهَرِيٌّ عَرَّضَهُ عَلَى النَّارِ مُثَقِّفُهُ» تَدُلُّ عَلَى أَنَّ:', 'مَا يَبْدُو أَذًى قَدْ يَكُونُ إِصْلَاحًا وَالشِّدَّةَ وَسِيلَةٌ إِلَى الْكَمَالِ', 'الْأَذَى لَا يَأْتِي إِلَّا مِنَ الْأَعْدَاءِ',
  "Empat contoh: gelang melukai tangan, mahkota menggigit dahi, pedang digosokkan ke tanah oleh tukang asah, tombak dipanaskan oleh pelurus; semuanya tampak menyakitkan tetapi demi kesempurnaan.")
q(4, 'مَعْنَى «الْمَشْرَفِيِّ» وَ«السَّمْهَرِيِّ»:', 'الْمَشْرَفِيُّ السَّيْفُ، وَالسَّمْهَرِيُّ الرُّمْحُ الصُّلْبُ', 'الْمَشْرَفِيُّ الرُّمْحُ، وَالسَّمْهَرِيُّ السَّيْفُ',
  "Masyrafi = pedang besi; samhari = tombak keras; shaqil = pengasah pedang; mutsaqqif = pelurus tombak.")
q(4, 'تَشْبِيهُ الْمِحْنَةِ بِـ«سَحَابَةِ صَيْفٍ عَنْ قَرِيبٍ تُقْشَعُ» يُفِيدُ:', 'أَنَّ الْأَزْمَةَ مُؤَقَّتَةٌ وَسَتَزُولُ سَرِيعًا', 'أَنَّ الْأَزْمَةَ سَتَدُومُ طَوِيلًا',
  "Awan musim panas cepat datang dan cepat hilang; krisis itu sementara.")
q(4, 'الْمَقْصُودُ بِـ«فَأَبْطَأُ الدِّلَاءِ فَيْضًا أَمْلَؤُهَا»:', 'التَّأَخُّرُ قَدْ يَدُلُّ عَلَى كَثْرَةِ الْخَيْرِ', 'الدَّلْوُ الْفَارِغُ أَسْرَعُ صُعُودًا فَهُوَ أَفْضَلُ',
  "Timba yang penuh naik lebih lambat; keterlambatan bisa pertanda kebaikan yang banyak. Begitu pula awan paling berat berjalan pelan tapi paling deras.")
q(4, 'مَعْنَى «أَنْفَعُ الْحَيَا مَا صَادَفَ جَدْبًا»:', 'أَفْضَلُ الْمَطَرِ مَا جَاءَ وَقْتَ الْحَاجَةِ', 'الْمَطَرُ لَا يَنْفَعُ فِي الْقَحْطِ',
  "Al-haya = hujan; jadb = paceklik. Hujan terbaik datang saat dibutuhkan.")
q(4, 'الْخِتَامُ «فَإِنْ يَكُنِ الْفِعْلُ الَّذِي سَاءَ وَاحِدًا فَأَفْعَالُهُ اللَّاتِي سَرَرْنَ أُلُوفُ» فِيهِ:', 'مُوَازَنَةٌ تُغَلِّبُ جَانِبَ الْفَضْلِ عَلَى الْعَتْبِ', 'تَهْدِيدٌ صَرِيحٌ لِلْمَمْدُوحِ',
  "Satu keburukan ditimbang dengan ribuan kebaikan; ia menonjolkan jasa dan pemaafan, memperlihatkan keluhuran akhlak dan kesetiaan.")
q(4, 'قَوْلُهُ «لَهُ الْحَمْدُ عَلَى اغْتِنَامِهِ وَلَا عَتْبَ عَلَيْهِ فِي إِغْفَالِهِ» يَدُلُّ عَلَى:', 'سُمُوِّ خُلُقِهِ وَوَفَائِهِ', 'غَضَبِهِ مِنَ الْمَمْدُوحِ',
  "Ia tetap memuji kebaikan sang penguasa dan tidak mencela kelalaian sesaat.")
q(4, 'مِنْ سِمَاتِ النَّثْرِ الْفَنِّيِّ الْأَنْدَلُسِيِّ كَمَا يَظْهَرُ فِي الرِّسَالَةِ:', 'كَثْرَةُ التَّصْوِيرِ الْبَيَانِيِّ الَّذِي يُجَسِّدُ الْمَعَانِيَ الْمُجَرَّدَةَ', 'الْخُلُوُّ مِنَ الصُّوَرِ وَالْأَخْيِلَةِ',
  "Pencitraan menjadikan makna abstrak seperti benda yang terlihat sehingga kalimat lebih kuat dan indah.")

# ============ 5. الرسالة الهزلية ============
q(5, 'مَتَى ظَهَرَتْ مَلَكَةُ الشِّعْرِ عِنْدَ ابْنِ زَيْدُونَ؟', 'فِي سِنِّ الْعِشْرِينَ بِمَرْثِيَّةٍ عَلَى قَبْرِ الْقَاضِي ابْنِ ذَكْوَانَ', 'بَعْدَ الْأَرْبَعِينَ بِقَصِيدَةِ مَدْحٍ',
  "Bakat syairnya tampak usia dua puluh lewat ratapan di makam Qadhi Ibnu Dzakwan.")
q(5, 'وَلَّادَةُ هِيَ:', 'بِنْتُ الْمُسْتَكْفِي بِاللَّهِ الْخَلِيفَةِ الْأُمَوِيِّ', 'جَارِيَةٌ لِابْنِ عَبْدُوسٍ',
  "Walladah putri Khalifah Al-Mustakfi billah (Umawi); setelah ayahnya wafat ia bergabung ke dunia penyair dan sastrawan.")
q(5, 'مَنْ هُوَ ابْنُ عَبْدُوسٍ فِي قِصَّةِ ابْنِ زَيْدُونَ؟', 'مُنَافِسٌ ظَفِرَ بِوَلَّادَةَ بِمَالِهِ وَصَارَ خَصْمًا لِابْنِ زَيْدُونَ', 'شَيْخُ ابْنِ زَيْدُونَ فِي الْأَدَبِ',
  "Ibnu Abdus saingan yang memikat Walladah dengan hartanya; Ibnu Zaidun lalu menghinanya dan Walladah pun berbalik benci.")
q(5, 'مَاذَا فَعَلَ ابْنُ عَبْدُوسٍ بِابْنِ زَيْدُونَ؟', 'دَبَّرَ لَهُ مَكِيدَةً وَاتَّهَمَهُ بِتَبْدِيدِ أَمْوَالٍ مُؤْتَمَنٍ عَلَيْهَا فَسُجِنَ', 'سَاعَدَهُ فِي الْحُصُولِ عَلَى وَلَّادَةَ',
  "Ibnu Abdus menuduhnya menghabiskan harta amanah, lalu ia dipenjara.")
q(5, 'كَتَبَ ابْنُ زَيْدُونَ نُونِيَّتَهُ الْمَشْهُورَةَ وَهُوَ:', 'فِي السِّجْنِ لَمْ يَنْسَ وَلَّادَةَ', 'فِي مَنْصِبِ الْوِزَارَةِ',
  "Dalam penjara ia tidak melupakan Walladah dan menulis nuniyyah-nya.")
q(5, 'عَلَى لِسَانِ مَنْ جَاءَتِ الرِّسَالَةُ الْهَزْلِيَّةُ؟', 'عَلَى لِسَانِ شَخْصِيَّةٍ هَزْلِيَّةٍ؛ لِيَتَهَكَّمَ مِنْ خُصُومِهِ وَلَا سِيَّمَا ابْنُ عَبْدُوسٍ', 'عَلَى لِسَانِ وَلَّادَةَ',
  "Ditulis atas lisan tokoh jenaka untuk menyindir lawan-lawannya, khususnya wazir Ibnu Abdus.")
q(5, 'أَبْرَزُ سِمَاتِ أُسْلُوبِ الرِّسَالَةِ الْهَزْلِيَّةِ:', 'كَثْرَةُ الْمُحَسِّنَاتِ الْبَدِيعِيَّةِ وَالِاسْتِعَارَاتِ وَالتَّلْمِيحَاتِ', 'الْبَسَاطَةُ الْخَالِيَةُ مِنَ الْمُحَسِّنَاتِ',
  "Gaya fasih, kaya muhassinat badi'iyyah, isti'arah, dan talmihat.")
q(5, 'عَلَى أَيِّ شَيْءٍ تَقُومُ قُوَّةُ الْمَقْطَعِ الْمَدْرُوسِ مِنَ الرِّسَالَةِ الْهَزْلِيَّةِ؟', 'الْمُفَارَقَةُ؛ يَنْتَقِلُ مِنَ الذَّمِّ الصَّرِيحِ إِلَى نَقْلِ مَدِيحٍ مُبَالَغٍ فِيهِ يُرَادُ بِهِ السُّخْرِيَةُ', 'الْمَدْحُ الصَّادِقُ فَقَطْ',
  "Kekuatannya terletak pada mufaraqah (ironi): dari celaan terang-terangan ke pujian berlebihan yang dimaksudkan sebagai ejekan.")
q(5, 'كَيْفَ يَبْدَأُ ابْنُ زَيْدُونَ الرِّسَالَةَ الْهَزْلِيَّةَ؟', 'بِنِدَاءٍ سَاخِرٍ يَصِفُ فِيهِ خَصْمَهُ بِفُقْدَانِ الْعَقْلِ وَالْجَهْلِ', 'بِالدُّعَاءِ لَهُ بِطُولِ الْعُمُرِ',
  "Dibuka dengan seruan sinis: 'wahai yang terkena kerusakan akalnya, yang dijerumuskan kebodohannya...'.")
q(5, 'مَعْنَى «الْمُصَابُ بِعَقْلِهِ»:', 'الَّذِي أُصِيبَ عَقْلُهُ بِخَلَلٍ أَيِ الْأَحْمَقُ', 'الْعَاقِلُ الْحَكِيمُ',
  "Al-mushab bi-'aqlihi = orang yang akalnya cacat, yakni dungu.")
q(5, 'مَعْنَى «الْعَاثِرُ فِي ذَيْلِ اغْتِرَارِهِ الْأَعْمَى عَنْ شَمْسِ نَهَارِهِ»:', 'يَتَعَثَّرُ بِسَبَبِ غُرُورِهِ وَلَا يَرَى الْحَقِيقَةَ الْوَاضِحَةَ', 'يَسِيرُ بِثَبَاتٍ وَيَرَى الْحَقَائِقَ',
  "Ia tersandung oleh kesombongannya dan buta dari kenyataan jelas seperti matahari di siang hari.")
q(5, 'الْمَثَلَانِ فِي «السَّاقِطُ سُقُوطَ الذُّبَابِ عَلَى الشَّرَابِ الْمُتَهَافِتُ تَهَافُتَ الْفَرَاشِ فِي الشِّهَابِ» يَدُلَّانِ عَلَى:', 'انْدِفَاعِهِ إِلَى مَا يَضُرُّهُ دُونَ عَقْلٍ وَلَا رَوِيَّةٍ', 'حِكْمَتِهِ فِي اخْتِيَارِ أَفْعَالِهِ',
  "Lalat jatuh ke minuman, kupu-kupu menubruk api; ia menerjang hal yang membahayakannya tanpa berpikir.")
q(5, 'الْمُرَادُ بِـ«الْعُجْبِ» فِي «فَإِنَّ الْعُجْبَ أَكْبَرُ، وَمَعْرِفَةُ الْمَرْءِ نَفْسَهُ أَصْوَبُ»:', 'الْكِبْرُ وَالْإِعْجَابُ بِالنَّفْسِ', 'الْعَجَبُ مِنْ شَيْءٍ جَدِيدٍ',
  "'Ujb = kesombongan dan kagum pada diri; yang lebih benar adalah mengenal kadar diri.")
q(5, 'قَوْلُهُ «صَفِرَتْ مِنْهُ أَيْدِي أَمْثَالِكَ» أَيْ:', 'خَلَتْ مِنْهُ أَيْدِي أَمْثَالِكَ؛ أَيْ لَمْ يَنَالُوهُ', 'امْتَلَأَتْ بِهِ أَيْدِي أَمْثَالِكَ',
  "Shafirat = kosong; orang-orang sepertimu tak pernah memperolehnya.")
q(5, 'مَعْنَى «قُرِعَتْ دُونَهُ أُنُوفُ أَشْكَالِكَ»:', 'ذَلَّ أَمْثَالُكَ فِي طَلَبِهَا وَلَمْ يَنَالُوهَا', 'نَالَهَا أَشْكَالُكَ بِسُهُولَةٍ',
  "Ungkapan penghinaan: orang-orang sepertimu dihinakan dalam mengejarnya tanpa berhasil.")
q(5, 'الْمُرَادُ بِـ«مُرْسِلًا خَلِيلَتَكَ مُرْتَادَةً، مُسْتَعْمِلًا عَشِيقَتَكَ قَوَّادَةً»:', 'سُخْرِيَةٌ لِأَنَّهُ أَرْسَلَ حَبِيبَتَهُ وَسِيطَةً', 'ثَنَاءٌ عَلَى وَسَاطَةِ حَبِيبَتِهِ',
  "Ia mengejek karena lawannya mengirim kekasihnya sebagai perantara; murtadah = pencari/pengutus, qawwadah = perantara.")
q(5, 'قَوْلُهُ «كَاذِبًا نَفْسَكَ أَنَّكَ سَتَنْزِلُ عَنْهَا إِلَيَّ» يَعْنِي:', 'تُوهِمُ نَفْسَكَ أَنِّي سَأَقْبَلُكَ بَدِيلًا عَنْهَا، وَهَذَا أَمَلٌ بَاطِلٌ', 'تَعِدُنِي بِأَنْ تَتْرُكَ الْحَبِيبَةَ لِي',
  "Kamu menipu dirimu sendiri; ini angan-angan kosong.")
q(5, 'فِي «فَإِنَّهَا أَعْذَرَتْ فِي السِّفَارَةِ لَكَ وَمَا قَصَّرَتْ فِي النِّيَابَةِ عَنْكَ» الْمَقْصُودُ:', 'التَّهَكُّمُ لَا الْمَدْحُ', 'الْمَدْحُ الصَّادِقُ لِلْوَسِيطَةِ',
  "Secara lahir memuji kesungguhan sang perantara, tetapi maksudnya ejekan.")
q(5, 'قَوْلُهُ «زَاعِمَةً أَنَّ الْمُرُوءَةَ لَفْظٌ أَنْتَ مَعْنَاهُ» يَنْقُلُهُ ابْنُ زَيْدُونَ:', 'عَلَى سَبِيلِ الِاسْتِهْزَاءِ لَا التَّصْدِيقِ', 'عَلَى سَبِيلِ التَّصْدِيقِ وَالثَّنَاءِ',
  "Ia mengutip pujian berlebihan sang kekasih sebagai bahan olok-olok, bukan membenarkannya.")

# ============ 6. المقامة ============
q(6, 'تَعْتَمِدُ الْمَقَامَةُ فِي أُصُولِهَا الْفَنِّيَّةِ عِنْدَ بَدِيعِ الزَّمَانِ وَالْحَرِيرِيِّ عَلَى:', 'رَاوٍ يَسْرُدُ الْوَقَائِعَ وَبَطَلٍ يَنْسِجُ الْأَحْدَاثَ', 'شَاعِرٍ وَاحِدٍ فَقَطْ دُونَ شَخْصِيَّاتٍ',
  "Maqamah klasik (Badi' az-Zaman Al-Hamadzani dan Al-Hariri) bertumpu pada perawi yang menuturkan kejadian dan tokoh utama yang merangkai peristiwa.")
q(6, 'مِنْ مَوْضُوعَاتِ الْمَقَامَاتِ الْأُولَى الَّتِي تَرَكَهَا أُدَبَاءُ عَصْرِ الدُّوَلِ الْمُتَتَابِعَةِ:', 'الْكُدْيَةُ وَالتَّسَوُّلُ وَابْتِدَاعُ طُرُقِ الْحِيلَةِ وَالْخِدَاعِ', 'الْمُنَاظَرَةُ بَيْنَ الْأَشْيَاءِ',
  "Mereka meninggalkan tema kudyah (mengemis) dan tipu-daya; maqamah menjadi bebas, mencakup debat antar benda, satire, dan ghazal.")
q(6, 'الْتَزَمَتِ الْمَقَامَاتُ فِي عَصْرِ الدُّوَلِ الْمُتَتَابِعَةِ بِـ:', 'الصَّنْعَةِ اللَّفْظِيَّةِ وَالسَّجْعِ وَالْجِنَاسِ وَالطِّبَاقِ', 'الْكَلَامِ الْمُرْسَلِ الْخَالِي مِنَ الْبَدِيعِ',
  "Meski keluar dari sebagian kaidah, maqamah masa itu tetap berpegang pada kerajinan lafaz dan berbagai muhassinat badi'iyyah.")
q(6, 'مَنْ أَبْرَزُ مَنْ كَتَبَ الْمَقَامَاتِ فِي الْعَهْدِ الْأَيُّوبِيِّ؟', 'رُكْنُ الدِّينِ مُحَمَّدٌ الْوَهْرَانِيُّ', 'السُّيُوطِيُّ',
  "Pada masa Ayyubiyah: Al-Qadhi Al-Fadhil dan Ruknuddin Muhammad Al-Wahrani yang paling menonjol; As-Suyuthi muncul di masa Utsmaniyah.")
q(6, 'الْمَقَامَةُ الْمَضِيرِيَّةُ تُنْسَبُ إِلَى:', 'بَدِيعِ الزَّمَانِ الْهَمَذَانِيِّ', 'الْحَرِيرِيِّ',
  "Al-Maqamah Al-Madhiriyyah adalah karya Badi' az-Zaman Al-Hamadzani, perintis seni maqamah; di dalamnya terdapat gambaran (washf) dan satire.")

# ============ 7. مراجعة عامة ============
q(7, 'الْمَنْهَجُ الَّذِي يُنَاسِبُ دِرَاسَةَ الرِّسَالَةِ الْهَزْلِيَّةِ مِنْ جِهَةِ الِاسْتِعَارَاتِ وَالتَّشْبِيهَاتِ وَاخْتِيَارِ الْكَلِمَاتِ:', 'الْمَنْهَجُ الْأُسْلُوبِيُّ', 'الْمَنْهَجُ الْإِنْشَائِيُّ',
  "Pilihan diksi, tasybih, dan isti'arah adalah bahan analisis gaya (stilistik).")
q(7, 'مَعَ مَنْ تَحَدَّثَ الشَّاعِرُ فِي قَصِيدَةِ ابْنِ خَفَاجَةَ، وَمَعَ مَنْ خَاطَبَ ابْنُ زَيْدُونَ فِي الرِّسَالَةِ الْجِدِّيَّةِ؟', 'مَعَ الْجَبَلِ، وَمَعَ أَبِي الْوَلِيدِ ابْنِ جَهْوَرٍ', 'مَعَ الْجَبَلِ، وَمَعَ ابْنِ عَبْدُوسٍ',
  "Ibnu Khafajah berdialog dengan gunung; Ibnu Zaidun menulis kepada Ibnu Jahwar. Ibnu Abdus adalah sasaran risalah humoris.")
q(7, 'الْفَرْقُ بَيْنَ الرِّسَالَتَيْنِ لِابْنِ زَيْدُونَ:', 'الْجِدِّيَّةُ اسْتِعْطَافٌ بِاسْمِهِ وَالْهَزْلِيَّةُ سُخْرِيَةٌ عَلَى لِسَانِ شَخْصِيَّةٍ هَزْلِيَّةٍ', 'الْجِدِّيَّةُ سُخْرِيَةٌ وَالْهَزْلِيَّةُ اسْتِعْطَافٌ',
  "Jiddiyyah: memohon belas kasih Ibnu Jahwar; hazliyyah: mengejek Ibnu Abdus.")
q(7, 'الْقَصِيدَةُ الَّتِي كَتَبَهَا ابْنُ زَيْدُونَ فِي سِجْنِهِ لَمَّا كَادَ لَهُ ابْنُ عَبْدُوسٍ:', 'نُونِيَّةُ «أَضْحَى التَّنَائِي»', 'بَائِيَّةُ وَصْفِ الْجَبَلِ',
  "Nuniyyah adalah karya Ibnu Zaidun; ba'iyyah gunung milik Ibnu Khafajah.")
q(7, 'مِنْ سِمَاتِ الشِّعْرِ الْأَنْدَلُسِيِّ الَّتِي تَجَلَّتْ فِي قَصِيدَةِ ابْنِ خَفَاجَةَ:', 'اسْتِخْدَامُ التَّصْوِيرِ وَالتَّشْخِيصِ وَالتَّأَمُّلُ فِي الطَّبِيعَةِ', 'الْأَلْفَاظُ الْغَرِيبَةُ الْمُبْهَمَةُ',
  "Pencitraan, personifikasi, dan perenungan alam; lafaz gharib bukan ciri syair Andalusia.")
q(7, 'الْعِبْرَةُ الَّتِي خَلَصَ إِلَيْهَا ابْنُ خَفَاجَةَ مِنْ حَدِيثِ الْجَبَلِ:', 'الْحَيَاةُ زَائِلَةٌ وَالْعَاقِلُ يَعْتَبِرُ بِتَجَارِبِ الزَّمَنِ', 'الْخُلُودُ مُمْكِنٌ لِمَنْ يُحْسِنُ الْعَمَلَ',
  "Kesimpulan: hidup itu fana dan orang berakal mengambil pelajaran dari pengalaman zaman.")
q(7, 'الْعَلَاقَةُ بَيْنَ ابْنِ زَيْدُونَ وَابْنِ عَبَّادٍ:', 'اسْتَقْبَلَهُ بِالْإِكْرَامِ وَوَلَّاهُ وِزَارَتَهُ بَعْدَ هُرُوبِهِ', 'سَجَنَهُ وَاتَّهَمَهُ بِتَبْدِيدِ الْأَمْوَالِ',
  "Ibnu Abbad (Sevilla) menyambutnya dan menjadikannya wazir; yang memenjarakannya adalah Ibnu Jahwar, dan Ibnu Abdus menuduhnya menghabiskan harta.")
q(7, 'أَيُّ مَا يَلِي لَا يُعَدُّ مِنْ عَوَامِلِ ازْدِهَارِ الْأَدَبِ الْأَنْدَلُسِيِّ؟', 'مَنْعُ الْحُرِّيَّةِ الْفِكْرِيَّةِ', 'امْتِزَاجُ الْأَجْنَاسِ وَانْدِمَاجُهَا',
  "Yang disebut justru: stabilitas, percampuran bangsa, kebebasan berpikir, dan dukungan penguasa.")

EXPECT = {1: 15, 2: 11, 3: 34, 4: 30, 5: 19, 6: 5, 7: 8}

REPL = [
    ('<title>Latihan Syarh Ibnu Aqil (Nahwu 5) — Bab 1–10</title>',
     "<title>Latihan An-Nushush Al-Adabiyyah 4 — Bab 1–7</title>"),
    ('اخْتِبَارُ شَرْحِ ابْنِ عَقِيلٍ', 'اخْتِبَارُ النُّصُوصِ الْأَدَبِيَّةِ'),
    ("Latihan pilihan ganda &middot; Al-Idhafah sampai Af'al at-Tafdhil (Bab 1–10) &middot; Tingkat 5",
     "Latihan pilihan ganda &middot; An-Nushush Al-Adabiyyah (4) &middot; Mumayyizat Andalus sampai Al-Maqamah (Bab 1–7) &middot; Semester 5"),
    ('اخْتِبَارِ شَرْحِ ابْنِ عَقِيلٍ', 'اخْتِبَارِ النُّصُوصِ الْأَدَبِيَّةِ'),
    ("'syarhibnuaqil.pengaturan'", "'nushushadabiyyah4.pengaturan'"),
]

if __name__ == '__main__':
    build(Q, BAB, OUT, 20261211, REPL, EXPECT, check='--check' in sys.argv)
