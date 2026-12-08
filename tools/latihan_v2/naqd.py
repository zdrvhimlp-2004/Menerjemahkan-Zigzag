# -*- coding: utf-8 -*-
"""Bangun latihan Naqd Adabi (2) di Semester 5 (Versi 2). Sumber: «النقد الأدبي 2 (1 - 26)».
Cakupan: seluruh maudhu'at (ittijahat naqd, qadhaya naqd, muraja'ah). Jalankan: python3 tools/latihan_v2/naqd.py [--check]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import V2, build

OUT = os.path.join(V2, 'النقد الأدبي (2)', 'Muqarrar An Naqd Al Adabi 2 (Latihan Bab 1-9).html')

BAB = {
    1: "Mafhum an-Naqd (Pengertian, Tahapan, Syarat Kritikus)",
    2: "Pendukung Syair Lama: Al-Asma'i dan Al-Amidi",
    3: "Pendukung Syair Muhdatsin: Abu Bakr ash-Shuli",
    4: "Ittijah Taufiqi: Al-Jahizh, Ibnu Qutaibah, Al-Qadhi Al-Jurjani",
    5: "Naqd yang Dipengaruhi Mantiq: Qudamah bin Ja'far",
    6: "Qadhiyyah Lafzh dan Ma'na serta Maqayis Naqd",
    7: "Amud asy-Syi'r",
    8: "As-Sariqat al-Adabiyyah (Plagiarisme Sastra)",
    9: "Muraja'ah dan Penerapan",
}

Q = []
def q(b, t, ok, no, e): Q.append((b, t, ok, no, e))

# ===== 1. مفهوم النقد =====
q(1, 'النَّقْدُ فِي اللُّغَةِ:',
  'تَمْيِيزُ الدَّرَاهِمِ وَإِخْرَاجُ الزَّائِفِ مِنْهَا', 'جَمْعُ الْأَشْعَارِ وَتَدْوِينُهَا',
  "Secara bahasa naqd berarti memisahkan dirham dan mengeluarkan yang palsu, juga bermakna memeriksa sesuatu dan menyingkap cacatnya.")
q(1, 'النَّقْدُ الْأَدَبِيُّ فِي الِاصْطِلَاحِ هُوَ:',
  'تَمْحِيصُ الْعَمَلِ الْأَدَبِيِّ وَتَقْدِيرُهُ لِبَيَانِ مَوَاطِنِ الْجَوْدَةِ وَالرَّدَاءَةِ وَالْحُكْمِ عَلَيْهِ', 'حِفْظُ النُّصُوصِ الْأَدَبِيَّةِ وَرِوَايَتُهَا فَقَطْ',
  "Naqd adalah menelaah karya sastra secara utuh, menentukan nilainya, lalu menghukuminya dengan standar tertentu dan menggolongkannya bersama yang sepadan.")
q(1, 'الْمُشْتَرَكُ بَيْنَ نَقْدِ الْأُدَبَاءِ وَالْفُقَهَاءِ وَالْأُصُولِيِّينَ وَالْمُحَدِّثِينَ هُوَ:',
  'النَّظَرُ فِي الْأَثَرِ وَتَحْلِيلُهُ ثُمَّ الْحُكْمُ عَلَيْهِ وَتَقْوِيمُهُ', 'اتِّفَاقُهُمْ عَلَى أُسْلُوبٍ وَاحِدٍ فِي الْأَحْكَامِ',
  "Metode dan hukumnya berbeda-beda sesuai bidang, tetapi sama-sama menelaah, menganalisis, lalu menilai.")
q(1, 'النَّقْدُ الْبَنَّاءُ هُوَ الَّذِي:',
  'يَسْعَى فِيهِ النَّاقِدُ إِلَى تَقْوِيمِ الْخَطَأِ عَلَى أُسُسٍ عِلْمِيَّةٍ بَعِيدًا عَنِ التَّعَصُّبِ', 'يُقْصَدُ بِهِ النَّيْلُ مِنَ الْآخَرِينَ وَتَشْوِيهُ سُمْعَتِهِمْ',
  "Pilihan kedua adalah ciri naqd hadam (destruktif).")
q(1, 'مِنْ سِمَاتِ النَّاقِدِ فِي النَّقْدِ الْهَدَّامِ:',
  'يَرَى رَأْيَهُ الْحَقِيقَةَ الْمُطْلَقَةَ غَيْرَ الْقَابِلَةِ لِلنَّقْضِ', 'يَرَى أَنَّ رَأْيَهُ قَدْ يُؤْخَذُ بِهِ أَوْ يُرْفَضُ',
  "Kritikus konstruktif menerima kemungkinan pendapatnya ditolak; kritikus destruktif menganggap pendapatnya mutlak.")
q(1, 'مَرَاحِلُ الْعَمَلِيَّةِ النَّقْدِيَّةِ ثَلَاثٌ، هِيَ:',
  'التَّفْسِيرُ ثُمَّ التَّحْلِيلُ ثُمَّ التَّقْوِيمُ', 'الْجَمْعُ ثُمَّ الرِّوَايَةُ ثُمَّ الْحِفْظُ',
  "Tafsir (menjelaskan isi), tahlil (mengurai gaya), taqwim (memberi putusan berhasil atau gagal).")
q(1, 'الْمَرْحَلَةُ الْأَخِيرَةُ فِي الْعَمَلِيَّةِ النَّقْدِيَّةِ وَهِيَ الْحُكْمُ عَلَى الْعَمَلِ بِنَجَاحِهِ أَوْ فَشَلِهِ:',
  'مَرْحَلَةُ التَّقْوِيمِ', 'مَرْحَلَةُ التَّفْسِيرِ',
  "Taqwim adalah tahap penilaian akhir.")
q(1, 'أَيٌّ مِنْ شُرُوطِ النَّاقِدِ الْمَذْكُورَةِ؟',
  'الْمَوْهِبَةُ النَّقْدِيَّةُ وَالْأَهْلِيَّةُ الْعِلْمِيَّةُ وَالْعَدَالَةُ وَالْتِزَامُ الْأَدَبِ', 'السُّرْعَةُ فِي إِصْدَارِ الْأَحْكَامِ',
  "Syarat kritikus: bakat kritik, kelayakan ilmiah, adil dan objektif, serta menjaga adab (kritik ditujukan pada gagasan, bukan menyakiti orang).")
q(1, 'أَيُّ هَذِهِ الْكُتُبِ مِنَ الْمَرَاجِعِ الرَّئِيسَةِ لِلْمُقَرَّرِ؟',
  'الْمُوَازَنَةُ لِلْآمِدِيِّ وَالْوَسَاطَةُ لِلْقَاضِي الْجُرْجَانِيِّ', 'مُغْنِي اللَّبِيبِ وَأَلْفِيَّةُ ابْنِ مَالِكٍ',
  "Rujukan utama antara lain Asy-Syi'r wasy-Syu'ara', Naqd asy-Syi'r, Al-Muwazanah, Al-Wasathah, Al-'Umdah, dan Al-Matsal as-Sa'ir.")

# ===== 2. الأصمعي والآمدي =====
q(2, 'الْأَصْمَعِيُّ هُوَ:',
  'عَبْدُ الْمَلِكِ بْنُ قُرَيْبٍ (١٢٣ - ٢١٦ هـ)', 'عَمْرُو بْنُ بَحْرٍ (١٥٩ - ٢٥٥ هـ)',
  "Al-Ashma'i bernama Abdul Malik bin Qurayb; yang kedua adalah Al-Jahizh.")
q(2, 'كَانَ الْأَصْمَعِيُّ يُنَاصِرُ:',
  'الشِّعْرَ الْقَدِيمَ الْجَاهِلِيَّ وَالْإِسْلَامِيَّ لِجَزَالَتِهِ وَفَصَاحَتِهِ', 'الشُّعَرَاءَ الْمُحْدَثِينَ لِجِدَّتِهِمْ',
  "Ia mendukung syair lama dan menolak syair muhdatsin yang menyimpang dari tradisi badui Arab.")
q(2, 'أَيُّ الصِّفَتَيْنِ كَانَ الْأَصْمَعِيُّ يُقَدِّرُهَا فِي الشِّعْرِ؟',
  'الْجَزَالَةُ وَنَقَاءُ اللُّغَةِ وَوُضُوحُ الْمَعَانِي', 'الْغُمُوضُ وَالتَّعْقِيدُ',
  "Ia menolak kekaburan dan menekankan kejelasan makna.")
q(2, 'رَفَضَ الْأَصْمَعِيُّ شِعْرَ بَشَّارِ بْنِ بُرْدٍ فِي بَيْتِ «جَفَتْ خِلْقَتِي...» بِسَبَبِ:',
  'خَطَأٍ لُغَوِيٍّ فِي جَمْعِ «خِلْقَةٍ» عَلَى «خُلُقٍ»', 'قِلَّةِ الْبَدِيعِ فِيهِ',
  "Ia menilai itu kesalahan bahasa yang tidak dilakukan penyair fasih generasi awal.")
q(2, 'قَالَ الْأَصْمَعِيُّ عَنْ أَبِي نُوَاسٍ: «صَاحِبُ دِيبَاجَةٍ... وَلَكِنْ لَيْسَ لَهُ مَادَّةٌ»، وَيَقْصِدُ بِالْمَادَّةِ:',
  'غَرِيبَ اللُّغَةِ وَالسُّنَنَ الْبَدَوِيَّةَ', 'الْبَدِيعَ وَالتَّصْوِيرَ',
  "Menurutnya syair Abu Nuwas bersifat hadhari (kota) yang lembut dan tidak sekuat kefasihan klasik; maka ia tidak dianggap tokoh fuhul.")
q(2, 'الْآمِدِيُّ (٣٧٥ - ٤٢٥ هـ) أَبْرَزُ كُتُبِهِ:',
  'الْمُوَازَنَةُ بَيْنَ أَبِي تَمَّامٍ وَالْبُحْتُرِيِّ', 'الْوَسَاطَةُ بَيْنَ الْمُتَنَبِّي وَخُصُومِهِ',
  "«Al-Wasathah» adalah karya Al-Qadhi Al-Jurjani.")
q(2, 'انْتَصَرَ الْآمِدِيُّ فِي «الْمُوَازَنَةِ» لِـ:',
  'الْبُحْتُرِيِّ مُمَثِّلِ مَذْهَبِ الْقُدَمَاءِ فِي الطَّبْعِ', 'أَبِي تَمَّامٍ مُمَثِّلِ مَذْهَبِ الصَّنْعَةِ',
  "Al-Buhturi dinilai tetap pada tabi'at dan 'amud asy-syi'r, sedangkan Abu Tammam dituding memaksakan dan samar.")
q(2, 'عَابَ الْآمِدِيُّ بَيْتَ أَبِي تَمَّامٍ «لَا تَسْقِنِي مَاءَ الْمَلَامِ...» لِأَنَّهُ:',
  'اسْتَعَارَ «الْمَاءَ» لِلْمَلَامِ تَكَلُّفًا وَخُرُوجًا عَنْ وُضُوحِ التَّشْبِيهِ', 'يَحْتَوِي عَلَى لَحْنٍ نَحْوِيٍّ',
  "Menurut Al-Amidi, celaan tidak punya \"air\" yang bisa diminumkan; ini takalluf yang buruk.")
q(2, 'عَيَّارُ الْآمِدِيِّ فِي الْمُوَازَنَةِ هُوَ:',
  'عَمُودُ الشِّعْرِ: الْوُضُوحُ وَاللَّفْظُ الشَّرِيفُ وَالتَّشْبِيهُ الْمُصِيبُ', 'عَمُودُ الْخَطَابَةِ وَحْدَهُ',
  "Ia menerapkan tolok ukur 'amud asy-syi'r: jelas, lafal mulia, dan tasybih yang tepat.")
q(2, 'نَقَدَ الْآمِدِيُّ أَبَا تَمَّامٍ بِأَنَّهُ يَمِيلُ إِلَى:',
  'التَّكَلُّفِ وَالْغُمُوضِ', 'السَّهْلِ الْمُمْتَنِعِ',
  "Abu Tammam digambarkan dengan takalluf dan kekaburan (mewakili aliran muhdatsin), sedangkan Al-Buhturi dengan tabi'at (mewakili qudama).")
q(2, 'يُقَارِنُ الْمُقَرَّرُ بَيْنَ الْأَصْمَعِيِّ وَالْآمِدِيِّ فَيَجِدُ أَنَّ الْأَصْمَعِيَّ:',
  'رَكَّزَ عَلَى الْوَزْنِ وَالْقَافِيَةِ وَاللُّغَةِ النَّقِيَّةِ وَسَاهَمَ فِي جَمْعِ التُّرَاثِ', 'رَكَّزَ عَلَى الْمُقَارَنَةِ بَيْنَ الشُّعَرَاءِ عَبْرَ الْعُصُورِ',
  "Pilihan kedua adalah ciri Al-Amidi yang mendalami analisis gaya dan membandingkan penyair antar zaman.")
q(2, 'مَعْنَى «النَّقْدِ الْمَنْهَجِيِّ»:',
  'نَقْدٌ يَقُومُ عَلَى مَنْهَجٍ وَأُسُسٍ نَظَرِيَّةٍ أَوْ تَطْبِيقِيَّةٍ يَتَنَاوَلُ مَدَارِسَ أَوْ شُعَرَاءَ أَوْ خُصُومَاتٍ', 'نَقْدٌ عَشْوَائِيٌّ يَعْتَمِدُ عَلَى الذَّوْقِ وَحْدَهُ',
  "Pada abad ke-4 H naqd berkembang karena ulama menulis tentang sastra dan menggabungkan naqd dengan bayan dan balaghah.")
q(2, 'أَيُّ الْبَيْتَيْنِ اسْتَشْهَدَ بِهِ الْآمِدِيُّ لِطَبْعِ الْبُحْتُرِيِّ؟',
  'قَوْلُهُ «أَمَا وَأَبِيكَ لَمْ أَسْلُ الْإِخَاءَ...»، لِأَنَّهُ مَطْبُوعٌ سَهْلُ الْمَأْخَذِ مَتِينُ السَّبْكِ', 'قَوْلُهُ «لَا تَسْقِنِي مَاءَ الْمَلَامِ...»',
  "Bait kedua adalah milik Abu Tammam yang dicela Al-Amidi.")

# ===== 3. الصولي (المحدثين) =====
q(3, 'أَبُو بَكْرٍ الصُّولِيُّ مِنْ نُقَّادِ:',
  'الِاتِّجَاهِ الْمُنَاصِرِ لِلشُّعَرَاءِ الْمُحْدَثِينَ', 'الِاتِّجَاهِ الْمُنَاصِرِ لِلشِّعْرِ الْقَدِيمِ',
  "As-Suli berada pada barisan pendukung syair muhdatsin, bertolak belakang dengan Al-Asma'i dan Al-Amidi.")
q(3, 'مِنْ مَرَاجِعِ الْمُقَرَّرِ فِي هَذَا الِاتِّجَاهِ كِتَابُ الصُّولِيِّ:',
  'أَخْبَارُ أَبِي تَمَّامٍ', 'الشِّعْرُ وَالشُّعَرَاءُ',
  "«Akhbar Abi Tammam» disebut dalam daftar rujukan; «Asy-Syi'r wasy-Syu'ara'» karya Ibnu Qutaibah.")
q(3, 'الشَّاعِرُ الَّذِي دَافَعَ عَنْهُ الصُّولِيُّ فِي مُقَابِلِ الْآمِدِيِّ:',
  'أَبُو تَمَّامٍ', 'الْبُحْتُرِيُّ',
  "As-Suli membela Abu Tammam; Al-Amidi cenderung kepada Al-Buhturi.")
q(3, 'يَخْتَلِفُ الصُّولِيُّ عَنِ الْأَصْمَعِيِّ فِي أَنَّهُ:',
  'لَا يُنْكِرُ التَّجْدِيدَ فِي الشِّعْرِ وَيُدَافِعُ عَنِ الْمُحْدَثِينَ', 'يَقِيسُ الْأَدَبَ بِالسُّنَنِ الْبَدَوِيَّةِ وَحْدَهَا',
  "Pendukung muhdatsin menerima pembaruan bentuk dan makna; pendukung syair lama memakai tradisi badui sebagai ukuran.")
q(3, 'أَيُّ الشُّعَرَاءِ يُعَدُّ فِي الِاتِّجَاهِ الْمُحْدَثِ مِنْ هَؤُلَاءِ؟',
  'أَبُو تَمَّامٍ وَبَشَّارُ بْنُ بُرْدٍ وَأَبُو نُوَاسٍ', 'امْرُؤُ الْقَيْسِ وَزُهَيْرٌ وَالنَّابِغَةُ',
  "Mereka dikritik pendukung syair lama; sedangkan yang kedua adalah penyair Jahiliyah yang dijadikan teladan.")

# ===== 4. الاتجاه التوفيقي =====
q(4, 'الِاتِّجَاهُ التَّوْفِيقِيُّ فِي النَّقْدِ هُوَ:',
  'نَهْجٌ يَجْمَعُ بَيْنَ الْقَدِيمِ وَالْحَدِيثِ وَيَسْعَى إِلَى التَّوَازُنِ بَيْنَهُمَا', 'نَهْجٌ يَنْتَصِرُ لِلْقَدِيمِ وَحْدَهُ',
  "Ittijah taufiqi menyeimbangkan unsur tradisional dan pembaruan.")
q(4, 'أَشْهَرُ نُقَّادِ الِاتِّجَاهِ التَّوْفِيقِيِّ:',
  'الْجَاحِظُ وَابْنُ قُتَيْبَةَ وَالْقَاضِي الْجُرْجَانِيُّ', 'الْأَصْمَعِيُّ وَالْآمِدِيُّ وَقُدَامَةُ',
  "Tiga tokoh taufiqi: Al-Jahizh, Ibnu Qutaibah, dan Al-Qadhi Al-Jurjani.")
q(4, 'الْجَاحِظُ هُوَ:',
  'أَبُو عُثْمَانَ عَمْرُو بْنُ بَحْرٍ (١٥٩ - ٢٥٥ هـ)', 'أَبُو مُحَمَّدٍ عَبْدُ اللهِ بْنُ مُسْلِمٍ (٢١٣ - ٢٧٦ هـ)',
  "Yang kedua adalah Ibnu Qutaibah.")
q(4, 'اشْتُهِرَ الْجَاحِظُ بِكِتَابَيْهِ:',
  'الْبَيَانُ وَالتَّبْيِينُ وَالْحَيَوَانُ', 'نَقْدُ الشِّعْرِ وَالْمُوَازَنَةُ',
  "Dua kitab Al-Jahizh: Al-Bayan wat-Tabyin dan Al-Hayawan.")
q(4, 'تُوَازِنُ رُؤْيَةُ الْجَاحِظِ بَيْنَ:',
  'تَقْدِيرِ الْأَدَبِ الْقَدِيمِ وَتَشْجِيعِ الِابْتِكَارِ وَالتَّمَيُّزِ', 'إِهْمَالِ الْقَدِيمِ وَالتَّعَلُّقِ بِالْجَدِيدِ',
  "Ia menilai sastra yang baik memadukan keaslian dan inovasi.")
q(4, 'ابْنُ قُتَيْبَةَ هُوَ مُؤَلِّفُ:',
  'الشِّعْرِ وَالشُّعَرَاءِ وَتَأْوِيلِ مُشْكِلِ الْقُرْآنِ', 'دَلَائِلِ الْإِعْجَازِ وَأَسْرَارِ الْبَلَاغَةِ',
  "Dua kitab terakhir adalah karya Abdul Qahir Al-Jurjani.")
q(4, 'مِنْ سِمَاتِ نَقْدِ ابْنِ قُتَيْبَةَ:',
  'الْمُقَارَنَةُ بَيْنَ الشُّعَرَاءِ الْقُدَمَاءِ وَالْمُحْدَثِينَ عَلَى حَدٍّ سَوَاءٍ مَعَ الْعِنَايَةِ بِالْأَصَالَةِ وَالتَّجْدِيدِ', 'الِانْحِيَازُ لِلْمُحْدَثِينَ وَحْدَهُمْ',
  "Ia menilai penyair lama dan baru dengan kriteria yang setara.")
q(4, 'الْقَاضِي الْجُرْجَانِيُّ (٣٩٣ - ٤٧١ هـ) اشْتُهِرَ بِكِتَابِ:',
  'الْوَسَاطَةِ بَيْنَ الْمُتَنَبِّي وَخُصُومِهِ', 'الْمُوَازَنَةِ بَيْنَ أَبِي تَمَّامٍ وَالْبُحْتُرِيِّ',
  "Al-Wasathah menengahi Al-Mutanabbi dan para pengkritiknya.")
q(4, 'مَوْقِفُ الْقَاضِي الْجُرْجَانِيِّ فِي النَّقْدِ هُوَ:',
  'تَحْلِيلٌ بَلَاغِيٌّ وَتَوَازُنٌ بَيْنَ مَعَايِيرِ الْقَدِيمِ وَالِابْتِكَارِ', 'الِانْتِصَارُ لِلْقَدِيمِ وَحْدَهُ',
  "Ia menggabungkan standar lama dengan inovasi dalam penilaian sastra.")
q(4, 'يَذْهَبُ ابْنُ قُتَيْبَةَ فِي النَّقْدِ إِلَى:',
  'تَفْسِيرِ الشِّعْرِ وَتَحْلِيلِهِ وَدَمْجِ الْأُطُرِ الْقَدِيمَةِ بِالْأَفْكَارِ الْجَدِيدَةِ', 'إِبْطَالِ الشِّعْرِ الْقَدِيمِ',
  "Pendekatannya taufiqi: menafsirkan, menganalisis, dan memadukan kerangka lama dengan gagasan baru.")
q(4, 'الْمُقَارَنَةُ الصَّحِيحَةُ بَيْنَ الثَّلَاثَةِ:',
  'الْجَاحِظُ يَجْمَعُ بَيْنَ الْبَلَاغَةِ الْقَدِيمَةِ وَالِابْتِكَارِ وَابْنُ قُتَيْبَةَ يُوَازِنُ بَيْنَ الْقَدِيمِ وَالْحَدِيثِ وَالْجُرْجَانِيُّ يُقَدِّمُ تَحْلِيلًا بَلَاغِيًّا', 'الْجَاحِظُ يَهْتَمُّ بِالْمَنْطِقِ فَقَطْ وَالْجُرْجَانِيُّ بِالنَّحْوِ فَقَطْ',
  "Ringkasan perbandingan di bagian akhir bab taufiqi.")
q(4, 'سُمِّيَ هَذَا الِاتِّجَاهُ «تَوْفِيقِيًّا» لِأَنَّهُ:',
  'يُوَفِّقُ بَيْنَ الْأَصَالَةِ وَالتَّجْدِيدِ', 'يُوَفِّقُ بَيْنَ الشِّعْرِ وَالنَّثْرِ',
  "Taufiq berarti mempertemukan dua kutub: tradisi dan inovasi.")
q(4, 'الْجَاحِظُ مِنْ أَعْظَمِ أُدَبَاءِ الْعَصْرِ:',
  'الْعَبَّاسِيِّ', 'الْأُمَوِيِّ',
  "Al-Jahizh hidup pada abad ke-2 sampai ke-3 H pada masa Abbasiyah.")

# ===== 5. قدامة بن جعفر =====
q(5, 'النَّقْدُ الْمُتَأَثِّرُ بِالْمَنْطِقِ:',
  'يَعْتَمِدُ عَلَى الْمَبَادِئِ الْمَنْطِقِيَّةِ وَالْعَقْلَانِيَّةِ فِي تَحْلِيلِ الْأَدَبِ وَتَقْيِيمِهِ', 'يَعْتَمِدُ عَلَى الذَّوْقِ وَحْدَهُ دُونَ ضَوَابِطَ',
  "Tujuannya objektivitas dan ketelitian analisis sastra.")
q(5, 'يُمَثِّلُ النَّقْدَ الْمُتَأَثِّرَ بِالْمَنْطِقِ:',
  'قُدَامَةُ بْنُ جَعْفَرٍ (ت ٣٣٧ هـ)', 'الْأَصْمَعِيُّ (ت ٢١٦ هـ)',
  "Qudamah bin Ja'far dikenal terpengaruh filsafat dan mantiq.")
q(5, 'كِتَابُ قُدَامَةَ الْمَشْهُورُ:',
  'نَقْدُ الشِّعْرِ', 'الْعُمْدَةُ',
  "«Al-'Umdah» karya Ibnu Rasyiq Al-Qairawani.")
q(5, 'مِنْ مَبَادِئِ قُدَامَةَ فِي النَّقْدِ:',
  'الْوُضُوحُ وَالدِّقَّةُ وَالتَّوَازُنُ بَيْنَ الشَّكْلِ وَالْمَضْمُونِ', 'الْغُمُوضُ وَالتَّعْقِيدُ',
  "Ia menolak syair yang samar dan menuntut makna yang mudah dipahami.")
q(5, 'الشَّكْلُ عِنْدَ قُدَامَةَ يَشْمَلُ:',
  'الْوَزْنَ وَالْقَافِيَةَ، وَالْمَضْمُونُ يَشْمَلُ الْمَعَانِيَ وَالْأَفْكَارَ', 'الْمَعَانِيَ وَالْأَفْكَارَ',
  "Mutu sastra menurutnya tercapai saat bentuk (wazan, qafiyah) dan isi (makna, gagasan) seimbang.")
q(5, 'انْتَقَدَ قُدَامَةُ الشِّعْرَ الَّذِي:',
  'يَحْتَوِي عَلَى غُمُوضٍ أَوْ لَبْسٍ', 'يَتَّسِمُ بِالْوُضُوحِ',
  "Karena karya harus dapat dipahami dan ditafsirkan dengan mudah.")
q(5, 'سَبَبُ تَسْمِيَةِ اتِّجَاهِهِ بِالْمُتَأَثِّرِ بِالْمَنْطِقِ:',
  'اسْتِخْدَامُهُ أَدَوَاتِ التَّفْكِيرِ الْمَنْطِقِيِّ لِفَهْمِ النُّصُوصِ وَتَقْيِيمِهَا', 'اشْتِغَالُهُ بِالْفِقْهِ',
  "Ia menganalisis teks secara sistematis dengan perangkat logika.")
q(5, 'قُدَامَةُ بْنُ جَعْفَرٍ كَانَ:',
  'نَاقِدًا أَدَبِيًّا وَفَقِيهًا مِنَ الْعَصْرِ الْعَبَّاسِيِّ', 'شَاعِرًا جَاهِلِيًّا',
  "Ia dikenal sebagai kritikus dan ahli fiqih dari era Abbasiyah.")

# ===== 6. اللفظ والمعنى + مقاييس =====
q(6, 'مَذْهَبُ الْجَاحِظِ فِي قَضِيَّةِ اللَّفْظِ وَالْمَعْنَى:',
  'الْأَفْضَلِيَّةُ لِلَّفْظِ وَالشَّكْلِ لِأَنَّ الْمَعَانِيَ مَطْرُوحَةٌ فِي الطَّرِيقِ', 'الْأَفْضَلِيَّةُ لِلْمَعْنَى عَلَى اللَّفْظِ',
  "Al-Jahizh: makna tersedia di jalanan, yang menentukan adalah wazan, pemilihan lafal, kemudahan lafal, dan kejernihan susunan.")
q(6, 'قَالَ الْجَاحِظُ: «الشِّعْرُ صِنَاعَةٌ وَضَرْبٌ مِنَ النَّسْجِ...»، وَهُوَ يَرَى أَنَّ الْمُعَوَّلَ عَلَى:',
  'إِقَامَةِ الْوَزْنِ وَتَخَيُّرِ اللَّفْظِ وَسُهُولَةِ الْمَخْرَجِ وَجَوْدَةِ السَّبْكِ', 'غَرَابَةِ الْمَعْنَى وَحْدَهَا',
  "Karena makna dimiliki semua orang: Arab, 'ajam, badui, dan penduduk kota.")
q(6, 'مِنْ أَسْبَابِ مَذْهَبِ الْجَاحِظِ أَنَّ عَصْرَهُ شَهِدَ:',
  'بَوَادِرَ حَمْلَةٍ عَلَى السَّرِقَةِ فِي الْمَعَانِي', 'انْقِطَاعَ حَرَكَةِ النَّقْدِ',
  "Ia diduga menanggapi gelombang tuduhan pencurian makna dengan menegaskan bahwa makna adalah milik bersama.")
q(6, 'عِنْدَ ابْنِ قُتَيْبَةَ الشِّعْرُ أَرْبَعَةُ أَضْرُبٍ، مِنْهَا:',
  'لَفْظٌ جَيِّدٌ وَمَعْنًى جَيِّدٌ، وَلَفْظٌ جَيِّدٌ وَمَعْنًى رَدِيءٌ، وَعَكْسُهُمَا', 'ثَلَاثَةُ أَضْرُبٍ فَقَطْ',
  "Kombinasi dari dua unsur (lafal dan makna) dan dua nilai (baik dan buruk) menghasilkan empat jenis.")
q(6, 'مَذْهَبُ ابْنِ قُتَيْبَةَ فِي اللَّفْظِ وَالْمَعْنَى:',
  'مَذْهَبُ التَّسْوِيَةِ؛ فَالْجَوْدَةُ فِي كِلَيْهِمَا مَعًا هِيَ الْمُفَضَّلَةُ', 'مَذْهَبُ تَقْدِيمِ اللَّفْظِ',
  "Ia memandang keduanya sebagai dua rukun yang sama pentingnya.")
q(6, 'يُخَالِفُ ابْنُ قُتَيْبَةَ الْجَاحِظَ فِي:',
  'أَنَّ الْمَعَانِيَ نَفْسَهَا تَتَفَاوَتُ وَلَيْسَتْ مَطْرُوحَةً فِي الطَّرِيقِ', 'أَنَّ الْمَعَانِيَ مُشْتَرَكَةٌ بَيْنَ النَّاسِ',
  "Dari contoh Ibnu Qutaibah tampak bahwa makna bisa baik atau buruk.")
q(6, 'قَالَ عَبْدُ الْقَاهِرِ الْجُرْجَانِيُّ إِنَّ إِعْجَازَ الْقُرْآنِ فِي:',
  'النَّظْمِ لَا فِي اللَّفْظِ الْمُفْرَدِ', 'الْحَرَكَاتِ وَالسَّكَنَاتِ',
  "Karena lafal tunggal sudah ada sebelum Al-Qur'an turun.")
q(6, 'نَظَرِيَّةُ النَّظْمِ عِنْدَ عَبْدِ الْقَاهِرِ:',
  'إِنْكَارٌ لِثُنَائِيَّةِ اللَّفْظِ وَالْمَعْنَى وَعَوْدَةٌ إِلَى الْوَحْدَةِ', 'تَأْكِيدٌ لِثُنَائِيَّةِ اللَّفْظِ وَالْمَعْنَى',
  "Ia menolak dikotomi lafal-makna dan memandang kalimat sebagai kesatuan.")
q(6, 'الْمَعْنَى عِنْدَ عَبْدِ الْقَاهِرِ بِخِلَافِ الْجَاحِظِ يُرَادُ بِهِ:',
  'الدَّلَالَةُ الْكُلِّيَّةُ الْمُسْتَمَدَّةُ مِنَ الْوَحْدَةِ لَا الْمَادَّةُ الْأَوَّلِيَّةُ', 'الْحَقَائِقُ الْخَارِجِيَّةُ',
  "Makna menurut Al-Jahizh adalah bahan mentah yang tersedia di luar; menurut Abdul Qahir adalah dalalah menyeluruh dari kesatuan susunan.")
q(6, 'قَضِيَّةُ اللَّفْظِ وَالْمَعْنَى لَمْ تَتَطَوَّرْ إِلَى:',
  'الشَّكْلِ وَالْمَضْمُونِ، وَصَرَفَتِ النَّقْدَ عَنْ وَحْدَةِ الْأَثَرِ الْفَنِّيِّ', 'مَفْهُومِ النَّظْمِ',
  "Dalam materi dikatakan bahwa isu ini tidak menyentuh karya sebagai keseluruhan.")
# مقاييس نقد المعنى
q(6, 'مِنْ مَقَايِيسِ نَقْدِ الْمَعْنَى:',
  'الصِّحَّةُ وَالْخَطَأُ وَالِابْتِكَارُ وَالطَّرَافَةُ وَإِتْمَامُ الْمَعْنَى', 'الْحَرَكَاتُ وَالسَّكَنَاتُ فَقَطْ',
  "Ada 13 standar penilaian makna, antara lain kebenaran, inovasi, keunikan, kelengkapan, agama dan akhlak, tolok ukur psikologis, kontradiksi, kejujuran, mustahil, kejelasan, muhassinat, variasi tema, dan panjang napas.")
q(6, 'الطَّرَافَةُ فِي نَقْدِ الْمَعْنَى هِيَ:',
  'الْغَرِيبُ النَّادِرُ الَّذِي يُسْتَجَادُ فِي بَابِهِ', 'الْمَعْنَى الشَّائِعُ الْمُتَدَاوَلُ',
  "Thurafah berarti sesuatu yang asing dan langka, menjadi unik dalam temanya.")
q(6, 'إِتْمَامُ الْمَعْنَى هُوَ:',
  'أَنْ يَذْكُرَ الشَّاعِرُ الْمَعْنَى فَلَا يَتْرُكَ شَيْئًا تَتِمُّ بِهِ صِحَّتُهُ', 'أَنْ يُطِيلَ الْقَصِيدَةَ',
  "Makna disampaikan lengkap tanpa kekurangan yang menyempurnakannya.")
q(6, 'الْإِحَالَةُ فِي الْمَعْنَى هِيَ أَنْ:',
  'يُثْبِتَ الشَّاعِرُ مَعْنًى يَسْتَحِيلُ وُقُوعُهُ', 'يُكَرِّرَ الشَّاعِرُ مَعْنًى مَأْلُوفًا',
  "Istihalah adalah menetapkan makna yang mustahil terjadi.")
q(6, 'مِنْ مَقَايِيسِ نَقْدِ الْأُسْلُوبِ:',
  'دِرَاسَةُ الْمُفْرَدَاتِ وَالنَّحْوُ وَالسُّهُولَةُ وَالْوُضُوحُ وَالْإِيجَازُ وَالْإِطْنَابُ', 'الصِّدْقُ وَالْكَذِبُ',
  "Standar gaya ada sepuluh: kosa kata, nahwu, kemudahan dan kelancaran, kejelasan, kekuatan gaya, muhassinat, keserasian lafal-makna, takalluf, kesatuan jalinan, dan ijaz-ithnab.")
q(6, 'الْبَيْتُ «وَقَبْرُ حَرْبٍ بِمَكَانٍ قَفْرٍ...» مِثَالٌ عَلَى:',
  'ثِقَلِ الْحُرُوفِ الْمُتَتَابِعَةِ عَلَى النُّطْقِ (عَدَمِ السُّهُولَةِ)', 'قُوَّةِ الْخَيَالِ',
  "Dipakai untuk contoh tidak adanya kemudahan dan kelancaran pengucapan.")
q(6, 'وَحْدَةُ النَّسْجِ مِنْ مَقَايِيسِ الْأُسْلُوبِ وَمَعْنَاهَا:',
  'تَقَارُبُ الْأُسْلُوبِ وَعَدَمُ التَّأَرْجُحِ بَيْنَ الْغَرِيبِ وَالسَّهْلِ وَالسُّوقِيِّ', 'تَكْرَارُ الْقَافِيَةِ',
  "Kesatuan jalinan berarti gaya yang seragam, tidak berayun antara lafal asing, mudah, dan pasaran.")
q(6, 'مِنْ مَقَايِيسِ نَقْدِ الْعَاطِفَةِ:',
  'الرَّغْبَةُ وَالرَّهْبَةُ وَالطَّرَبُ وَالْغَضَبُ', 'الْمَجَازُ الْمُرْسَلُ وَالْكِنَايَةُ',
  "Pilihan kedua adalah bagian dari standar penilaian khayal.")
q(6, 'قِيلَ: «زُهَيْرٌ إِذَا رَغِبَ وَالنَّابِغَةُ إِذَا رَهِبَ وَالْأَعْشَى إِذَا طَرِبَ وَعَنْتَرَةُ إِذَا كَلِبَ»، وَزَادَ قَوْمٌ:',
  'جَرِيرٌ إِذَا غَضِبَ', 'الْمُتَنَبِّي إِذَا افْتَخَرَ',
  "Kutipan Al-Asma'i dari Abu Tharafah tentang empat penyair berdasarkan emosinya; sebagian menambahkan Jarir.")
q(6, 'مَقَايِيسُ نَقْدِ الْخَيَالِ تَشْمَلُ:',
  'الْمَجَازَ الْمُرْسَلَ وَالتَّشْبِيهَ وَالِاسْتِعَارَةَ وَالْكِنَايَةَ', 'الْوَزْنَ وَالْقَافِيَةَ',
  "Empat bab khayal: majaz mursal, tasybih, isti'arah berbasis tasybih, dan kinayah.")
q(6, 'مِقْيَاسُ «الدِّينِ وَالْخُلُقِ» فِي نَقْدِ الْمَعْنَى:',
  'فِيهِ خِلَافٌ: بَعْضُهُمْ يُقَيِّدُ الشِّعْرَ بِهِ وَبَعْضُهُمْ يَفْصِلُ بَيْنَهُمَا', 'مُتَّفَقٌ عَلَيْهِ بَيْنَ النُّقَّادِ',
  "Materi menyebut ada perbedaan pendapat tentang keterkaitan syair dengan agama dan akhlak.")

# ===== 7. عمود الشعر =====
q(7, 'الْعَمُودُ فِي اللُّغَةِ:',
  'الْخَشَبَةُ الْقَائِمَةُ فِي وَسَطِ الْخِبَاءِ وَجَمْعُهُ أَعْمِدَةٌ وَعُمُدٌ', 'قَصِيدَةٌ طَوِيلَةٌ',
  "Tiang yang berdiri di tengah kemah; 'umud al-amr adalah penopang urusan.")
q(7, 'عَمُودُ الشِّعْرِ فِي الِاصْطِلَاحِ:',
  'طَرِيقَةُ الْعَرَبِ فِي نَظْمِ الشِّعْرِ وَسُنَنُهُمُ الْمُتَّبَعَةُ لَا مَا أَحْدَثَهُ الْمُوَلَّدُونَ', 'وَزْنٌ خَاصٌّ مِنْ أَوْزَانِ الْعَرُوضِ',
  "'Amud asy-syi'r adalah kaidah klasik syair Arab; yang mengikuti dikatakan berpegang padanya, yang menyimpang dikatakan keluar darinya.")
q(7, 'أَوَّلُ مَنْ ذَكَرَ مُصْطَلَحَ «عَمُودِ الشِّعْرِ» فِي النَّقْدِ:',
  'الْآمِدِيُّ فِي كِتَابِ الْمُوَازَنَةِ', 'قُدَامَةُ فِي نَقْدِ الشِّعْرِ',
  "Tidak ada kritikus sebelum Al-Amidi yang memakai istilah ini dengan lafal itu menurut penelusuran materi.")
q(7, 'ذَكَرَ الْآمِدِيُّ مُصْطَلَحَ عَمُودِ الشِّعْرِ فِي الْمُوَازَنَةِ:',
  'ثَلَاثَ مَرَّاتٍ تَصْرِيحًا', 'مَرَّةً وَاحِدَةً',
  "Tiga kali secara eksplisit, dengan makna kekuatan syair yang menjadi tonggaknya.")
q(7, 'الْآمِدِيُّ نَسَبَ الْتِزَامَ عَمُودِ الشِّعْرِ إِلَى:',
  'الْبُحْتُرِيِّ، وَرَأَى أَنَّ أَبَا تَمَّامٍ خَرَجَ عَلَيْهِ', 'أَبِي تَمَّامٍ، وَرَأَى أَنَّ الْبُحْتُرِيَّ خَرَجَ عَلَيْهِ',
  "Dikatakan Al-Buhturi \"lebih mantap dalam 'amud asy-syi'r\" daripada Abu Tammam.")
q(7, 'قَدْ يَكُونُ الْآمِدِيُّ اسْتَفَادَ الْمُصْطَلَحَ مِنْ:',
  'عِبَارَاتِ الْجَاحِظِ مِثْلِ «عَمُودِ الْخَطَابَةِ» وَ«الْعَمُودِ الَّذِي إِلَيْهِ يَقْصِدُ»', 'كِتَابِ الْعُمْدَةِ لِابْنِ رَشِيقٍ',
  "Materi mengutip bahwa istilah serupa muncul dalam Al-Bayan wat-Tabyin (\"ra'sul-khithabah ath-thab' wa 'amuduha ad-durbah\").")
q(7, 'يَرَى الْآمِدِيُّ فِي الصَّنْعَةِ ضِمْنَ عَمُودِ الشِّعْرِ:',
  'تُقْبَلُ إِذَا لَمْ تَبْلُغِ الْإِفْرَاطَ وَالتَّكَلُّفَ الْمَذْمُومَ', 'تُرْفَضُ مُطْلَقًا',
  "Al-Buhturi tetap berpegang pada 'amud meski banyak isti'arah, jinas, dan thibaq.")
q(7, 'الشِّعْرُ عِنْدَ أَهْلِ الْعِلْمِ كَمَا نَقَلَ الْآمِدِيُّ:',
  'حُسْنُ التَّأَتِّي وَقُرْبُ الْمَأْخَذِ وَاخْتِيَارُ الْكَلَامِ وَوَضْعُ الْأَلْفَاظِ فِي مَوْضِعِهَا', 'غُمُوضُ الْمَعَانِي وَبُعْدُ الِاسْتِعَارَاتِ',
  "Itulah ciri syair menurut Al-Amidi dan jalan Al-Buhturi.")
q(7, 'مِنْ صِفَاتِ أَبِي تَمَّامٍ السَّلْبِيَّةِ عِنْدَ الْآمِدِيِّ الَّتِي حَدَّدَ بِهَا عَمُودَ الشِّعْرِ:',
  'التَّعْقِيدُ وَالْأَلْفَاظُ الْمُسْتَكْرَهَةُ وَالْكَلَامُ الْوَحْشِيُّ وَإِبْعَادُ الِاسْتِعَارَةِ', 'السُّهُولَةُ وَالْوُضُوحُ',
  "Jika sifat-sifat ini dibalik, ia menjadi sifat Al-Buhturi.")
q(7, 'تَحَدَّثَ عَنْ عَمُودِ الشِّعْرِ بَعْدَ الْآمِدِيِّ:',
  'الْمَرْزُوقِيُّ وَالْجُرْجَانِيُّ دُونَ اتِّهَامِ أَبِي تَمَّامٍ', 'الْأَصْمَعِيُّ',
  "Keduanya membahas 'amud asy-syi'r tetapi tidak menuduh Abu Tammam keluar darinya.")

# ===== 8. السرقات =====
q(8, 'السَّرِقَةُ الْأَدَبِيَّةُ هِيَ:',
  'نِسْبَةُ الْأَفْكَارِ وَالنُّصُوصِ إِلَى غَيْرِ صَاحِبِهَا عَنْ تَعَمُّدٍ', 'تَشَابُهُ الْأَفْكَارِ دُونَ قَصْدٍ',
  "Ini bentuk intihal (plagiarisme) yang disengaja.")
q(8, 'السَّرِقَةُ الْأَدَبِيَّةُ ظَاهِرَةٌ:',
  'قَدِيمَةٌ عُرِفَتْ فِي الشِّعْرِ الْعَرَبِيِّ الْقَدِيمِ', 'حَدِيثَةُ النَّشْأَةِ',
  "Aliran naqd lama sangat ketat mengusut pencurian, sedangkan aliran modern lebih longgar.")
q(8, 'مَدْرَسَةُ النَّقْدِ الْقَدِيمَةِ فِي السَّرِقَاتِ كَانَتْ:',
  'مُتَشَدِّدَةً فِي التَّمْحِيصِ حَتَّى شَمِلَتِ اللَّفْظَةَ وَالْمَعْنَى', 'مُتَسَاهِلَةً',
  "Pendekatan modern lebih longgar terhadap kemiripan, kutipan, dan perubahan lafal.")
q(8, 'الْمُشْتَرَكَاتُ فِي قَوَاعِدِ تَمْيِيزِ السَّرِقَةِ هِيَ:',
  'مَا يَشْتَرِكُ فِيهِ عَامَّةُ النَّاسِ مِنْ مَشَاعِرَ وَأَحْوَالٍ كَالْحُزْنِ وَالْفَرَحِ', 'نَسْخُ بَيْتٍ كَامِلٍ',
  "Menggunakan emosi yang umum tidak termasuk pencurian.")
q(8, 'الْمَرْئِيَّاتُ هِيَ:',
  'مَنَاظِرُ طَبِيعِيَّةٌ يَرَاهَا النَّاسُ كَغُرُوبِ الشَّمْسِ وَشُرُوقِهَا', 'الْمَشَاعِرُ الْخَفِيَّةُ',
  "Pemandangan umum boleh dilukiskan oleh banyak penulis tanpa dianggap mencuri.")
q(8, 'اتِّحَادُ الْمَوْضُوعِ يَعْنِي أَنَّ:',
  'الْمَدْحَ وَالْهِجَاءَ وَالرِّثَاءَ وَالْفَخْرَ مَوَاضِيعُ عَامَّةٌ يَشْتَرِكُ فِيهَا الشُّعَرَاءُ', 'كُلَّ شَاعِرٍ يَنْفَرِدُ بِمَوْضُوعٍ',
  "Tema umum tidak dianggap dicuri.")
q(8, 'الْإِحْسَانُ فِي بَابِ السَّرِقَاتِ هُوَ:',
  'أَنْ يُحْسِنَ الشَّاعِرُ صِيَاغَةَ مَعْنًى رَدِيءٍ اسْتَخْدَمَهُ شَاعِرٌ قَبْلَهُ', 'أَنْ يُنْكِرَ الشَّاعِرُ الْمَعْنَى',
  "Memperbaiki rumusan makna yang buruk dari penyair sebelumnya tidak dianggap mencuri.")
q(8, 'النَّقْضُ هُوَ:',
  'أَنْ يَأْتِيَ الشَّاعِرُ بِمَعْنًى يُنَاقِضُ قَوْلَ شَاعِرٍ آخَرَ', 'أَنْ يُضِيفَ الشَّاعِرُ بُعْدًا جَمَالِيًّا',
  "Naqdh: menyajikan makna yang bertentangan dengan ucapan penyair lain.")
q(8, 'التَّوْلِيدُ هُوَ:',
  'إِنْشَاءُ مَعَانٍ جَدِيدَةٍ مِنْ مُفْرَدَاتٍ وَتَرَاكِيبَ سَابِقَةٍ', 'نَقْلُ الْقَصِيدَةِ بِلَفْظِهَا',
  "Tawlid: membentuk makna baru dari kosa kata dan susunan lama.")
q(8, 'تَوَارُدُ الْخَوَاطِرِ هُوَ أَنْ:',
  'يَصِفَ شَاعِرَانِ مَنْظَرًا أَوْ شُعُورًا فَيَتَشَابَهَ وَصْفُهُمَا دُونَ عِلْمٍ أَوْ تَعَمُّدٍ', 'يَتَّفِقَ شَاعِرَانِ عَلَى نَصٍّ وَاحِدٍ',
  "Persamaan ide secara kebetulan tanpa kesengajaan.")
q(8, 'الِاسْتِبْطَانُ يَنْشَأُ مِنْ:',
  'كَثْرَةِ مُطَالَعَةِ الشَّاعِرِ فَيَنْسَى أَصْلَ الْمَصَادِرِ الَّتِي كَوَّنَتْ رُؤْيَتَهُ', 'نَقْلِ الشَّاعِرِ لِبَيْتٍ مِنْ غَيْرِهِ',
  "Bacaan yang banyak tersimpan di alam bawah sadar lalu muncul spontan.")
q(8, 'التَّضْمِينُ وَالِاسْتِعَانَةُ يُشْتَرَطُ فِيهِ:',
  'أَنْ يُشِيرَ الشَّاعِرُ إِلَى أَنَّ الْبَيْتَ مَأْخُوذٌ مِنْ غَيْرِهِ بِتَمْهِيدٍ لَهُ', 'إِخْفَاءُ مَصْدَرِ الْبَيْتِ',
  "Bait pengantar berfungsi sebagai pengakuan tertulis bahwa bait berikutnya dikutip.")

# ===== 9. مراجعات وتطبيقات =====
q(9, 'النَّاقِدَانِ اللَّذَانِ لَا يَرْضَيَانِ بِغَيْرِ الْأَشْعَارِ الْقَدِيمَةِ مِعْيَارًا لِلْجَوْدَةِ:',
  'الْأَصْمَعِيُّ وَالْآمِدِيُّ', 'الْجَاحِظُ وَابْنُ قُتَيْبَةَ',
  "Keduanya mengagungkan syair lama sebagai tolok ukur.")
q(9, 'النَّاقِدُ الَّذِي نَظَرَ إِلَى اللَّفْظِ فَقَدَّمَهُ عَلَى الْمَعْنَى:',
  'الْجَاحِظُ', 'عَبْدُ الْقَاهِرِ الْجُرْجَانِيُّ',
  "Abdul Qahir menolak dikotomi dan menekankan nazhm.")
q(9, 'إِذَا قِيلَ «لَا يَصِحُّ الْإِعْجَازُ بِالْأَلْفَاظِ الْمُفْرَدَةِ» فَقَائِلُهُ:',
  'عَبْدُ الْقَاهِرِ الْجُرْجَانِيُّ', 'الْأَصْمَعِيُّ',
  "Karena kata tunggal sudah dikenal sebelum turun Al-Qur'an.")
q(9, 'قَضِيَّةٌ تَتَعَلَّقُ بِبَيْتٍ يُقْصَدُ بِهِ تَمْهِيدٌ لِبَيْتٍ مُقْتَبَسٍ:',
  'التَّضْمِينُ', 'التَّوْلِيدُ',
  "Tadhmin disertai pengantar yang menandakan kutipan.")
q(9, 'الْقَضِيَّةُ النَّقْدِيَّةُ الَّتِي يَرْتَبِطُ بِهَا الْخِلَافُ بَيْنَ الْآمِدِيِّ وَأَنْصَارِ أَبِي تَمَّامٍ:',
  'عَمُودُ الشِّعْرِ', 'السَّرِقَاتُ',
  "Al-Amidi memakai 'amud asy-syi'r sebagai alat menilai kedua penyair.")
q(9, 'أَيُّ النُّقَّادِ مِنَ الْمُوَفِّقِينَ بَيْنَ الْقَدِيمِ وَالْحَدِيثِ:',
  'ابْنُ قُتَيْبَةَ', 'قُدَامَةُ',
  "Qudamah mewakili kritik yang dipengaruhi mantiq.")
q(9, 'أَيُّ الْعِبَارَتَيْنِ صَحِيحَةٌ؟',
  'الْأَصْمَعِيُّ شَدَّدَ عَلَى جَزَالَةِ اللُّغَةِ وَقُدَامَةُ شَدَّدَ عَلَى الْوُضُوحِ الْمَنْطِقِيِّ', 'الْأَصْمَعِيُّ شَدَّدَ عَلَى الْمَنْطِقِ وَقُدَامَةُ عَلَى الْجَزَالَةِ',
  "Pilihan kedua membalik ciri keduanya.")
q(9, 'إِذَا انْتَقَدَ نَاقِدٌ بَيْتًا لِأَنَّ فِيهِ لَحْنًا فَهُوَ يَطْبِقُ مِقْيَاسَ:',
  'نَقْدِ الْأُسْلُوبِ (النَّحْوِ)', 'نَقْدِ الْعَاطِفَةِ',
  "Pelanggaran kaidah nahwu termasuk standar penilaian gaya.")
q(9, 'إِذَا أَثْبَتَ الشَّاعِرُ مَعْنًى يَسْتَحِيلُ وُقُوعُهُ فَالنَّاقِدُ يُحَاسِبُهُ بِمِقْيَاسِ:',
  'الْإِحَالَةِ', 'الطَّرَافَةِ',
  "Istihalah: menetapkan makna yang mustahil terjadi.")

EXPECT = {1: 9, 2: 13, 3: 5, 4: 13, 5: 8, 6: 21, 7: 10, 8: 12, 9: 9}

REPL = [
    ('<title>Latihan Syarh Ibnu Aqil (Nahwu 5) — Bab 1–10</title>',
     "<title>Latihan An-Naqd al-Adabi 2 — Bab 1–9 (Maudhu'at)</title>"),
    ('اخْتِبَارُ شَرْحِ ابْنِ عَقِيلٍ', 'اخْتِبَارُ النَّقْدِ الْأَدَبِيِّ (٢)'),
    ("Latihan pilihan ganda &middot; Al-Idhafah sampai Af'al at-Tafdhil (Bab 1–10) &middot; Tingkat 5",
     "Latihan pilihan ganda &middot; Seluruh maudhu'at (Bab 1–9) &middot; An-Naqd al-Adabi Semester 5"),
    ('اخْتِبَارِ شَرْحِ ابْنِ عَقِيلٍ', 'اخْتِبَارِ النَّقْدِ الْأَدَبِيِّ'),
    ("'syarhibnuaqil.pengaturan'", "'naqdadabi2.v2.pengaturan'"),
]

if __name__ == '__main__':
    build(Q, BAB, OUT, 20261209, REPL, EXPECT, check='--check' in sys.argv)
