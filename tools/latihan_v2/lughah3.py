# -*- coding: utf-8 -*-
"""Bangun 'Ilmu Lughah 3 (Latihan Bab 1-11).html' di Semester 5 (Versi 2).
Cakupan: seluruh maudhu'at الموضوعات (11 topik) berdasarkan materi 'علم اللغة 3' (hlm. 1-37).
Jalankan: python3 tools/latihan_v2/lughah3.py [--check]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import V2, build

OUT = os.path.join(V2, 'علم اللغة (3)', 'Ilmu Lughah 3 (Latihan Bab 1-11).html')

BAB = {
    1: "Ilmu Ashwat: Prinsip dan Cakupannya",
    2: "Pelajaran Fonetik: Asal-usul dan Perkembangannya",
    3: "Fisika Bunyi (Ilmu Ashwat Fisik)",
    4: "Alat Ucap (Jihaz an-Nuthq)",
    5: "Fonologi (Ilmu Ashwat Mujarradah)",
    6: "Pembagian Bunyi menurut Makhraj",
    7: "Sifat-Sifat Bunyi",
    8: "Suku Kata (Al-Maqatha' ash-Shautiyyah)",
    9: "At-Tasykil ash-Shauti: Jenis dan Pola Suku Kata",
    10: "Performa Vokal (Al-Ada' ash-Shauti)",
    11: "Murajaah dan Penerapan",
}

Q = []
def q(b, t, ok, no, e): Q.append((b, t, ok, no, e))

# ============ 1. علم الأصوات: مبادئه ومجالاته ============
q(1, 'مَا مَوْضُوعُ عِلْمِ الْأَصْوَاتِ؟',
  'الْأَصْوَاتُ اللُّغَوِيَّةُ مِنْ حَيْثُ مَخَارِجُهَا وَصِفَاتُهَا وَكَيْفِيَّةُ صُدُورِهَا',
  'الْجُمَلُ مِنْ حَيْثُ إِعْرَابُهَا وَتَرْكِيبُهَا',
  "Ilmu ashwat mengkaji bunyi bahasa dari segi makhraj, sifat, dan cara keluarnya.")
q(1, 'مَا الِاسْمُ الْآخَرُ لِعِلْمِ الْأَصْوَاتِ؟',
  'الصَّوْتِيَّاتُ', 'عِلْمُ الدَّلَالَةِ',
  "Disebut juga ash-shautiyyat (fonetik). Ia salah satu cabang ilmu bahasa ('ilmul lughah).")
q(1, 'مِمَّ يَتَكَوَّنُ جِهَازُ النُّطْقِ أَسَاسًا؟',
  'مِنَ الرِّئَتَيْنِ وَالْقَصَبَةِ الْهَوَائِيَّةِ وَالْحَلْقِ وَالْحَنْجَرَةِ وَالْحِبَالِ الصَّوْتِيَّةِ وَاللِّسَانِ وَالشَّفَتَيْنِ',
  'مِنَ الْأُذُنِ وَطَبْلَتِهَا وَالْعَصَبِ السَّمْعِيِّ',
  "Alat ucap: paru-paru, trakea, tenggorokan, laring, pita suara, uvula, lidah, langit-langit, bibir, serta rongga mulut dan hidung. Telinga adalah alat dengar, bukan alat ucap.")
q(1, 'مَاذَا يَدْرُسُ عُلَمَاءُ الْأَصْوَاتِ؟',
  'مَخَارِجَ الْأَصْوَاتِ وَصِفَاتِهَا', 'الْأَوْزَانَ وَالْقَوَافِيَ',
  "Ahli ashwat mengkaji dua hal: makhraj bunyi (letaknya pada alat ucap, misalnya lats'awi, asnani, syafawi) dan sifat bunyi (misalnya mahmus, majhur, rikhwu, syadid).")
q(1, 'كَمْ خُطْوَةً تَمُرُّ بِهَا عَمَلِيَّةُ الْكَلَامِ حَتَّى يَتِمَّ التَّوَاصُلُ بَيْنَ الْمُتَكَلِّمِ وَالسَّامِعِ؟',
  'خَمْسَ خُطُوَاتٍ', 'ثَلَاثَ خُطُوَاتٍ',
  "Lima langkah berurutan: (1) proses mental pembicara, (2) produksi bunyi oleh alat ucap, (3) gelombang di udara, (4) proses organik alat dengar, (5) proses mental pendengar.")
q(1, 'أَيُّ جَانِبَيْنِ أَهْمَلَهُمَا مُعْظَمُ عُلَمَاءِ الْأَصْوَاتِ مِنَ الْخُطُوَاتِ الْخَمْسِ؟',
  'الْأَوَّلُ وَالْخَامِسُ، لِأَنَّهُمَا نَفْسِيَّانِ عَقْلِيَّانِ مُعَقَّدَانِ',
  'الثَّانِي وَالثَّالِثُ، لِأَنَّهُمَا مَادِّيَّانِ',
  "Langkah pertama dan kelima bersifat kejiwaan dan akal, rumit, serta tidak termasuk peristiwa bahasa yang benar-benar terucap, sehingga umumnya diabaikan.")
q(1, 'أَيُّ جَوَانِبِ أَصْوَاتِ الْكَلَامِ يُسَمَّى الْجَانِبَ الْأَكُوسْتِيكِيَّ أَوِ الْفِيزِيَائِيَّ؟',
  'جَانِبُ الِانْتِقَالِ وَالِانْتِشَارِ فِي الْهَوَاءِ', 'جَانِبُ اسْتِقْبَالِ الصَّوْتِ',
  "Tiga aspek bunyi: (1) aspek produksi/artikulatoris (fisiologis), (2) aspek perpindahan di udara (akustik/fisik), (3) aspek penerimaan (auditoris).")
q(1, 'عِلْمُ الْأَصْوَاتِ النُّطْقِيُّ يَبْحَثُ فِي:',
  'عَمَلِيَّةِ إِنْتَاجِ الْأَصْوَاتِ وَمَكَانِ نُطْقِهَا وَطَرِيقَةِ إِصْدَارِهَا',
  'جِهَازِ السَّمْعِ وَطَرِيقَةِ اسْتِقْبَالِ الْأَصْوَاتِ',
  "Ilmu ashwat nuthqi (fisiologis/fungsional) membahas produksi bunyi. Pembahasan alat dengar adalah wilayah ilmu ashwat sam'i.")
q(1, 'عِلْمُ الْأَصْوَاتِ الْخَاصُّ يَبْحَثُ فِي:',
  'أَصْوَاتِ لُغَةٍ مُعَيَّنَةٍ دُونَ سِوَاهَا كَالْعَرَبِيَّةِ',
  'الْأَصْوَاتِ اللُّغَوِيَّةِ عَامَّةً دُونَ رَبْطِهَا بِلُغَةٍ فِعْلِيَّةٍ',
  "Yang khusus meneliti bunyi satu bahasa tertentu (misalnya Arab); yang umum meneliti bunyi bahasa secara umum tanpa terikat pada bahasa tertentu.")
q(1, 'عِلْمُ الْأَصْوَاتِ الْقِطْعِيَّةِ يَبْحَثُ فِي:',
  'الصَّوَائِتِ وَالصَّوَامِتِ فَقَطْ', 'النَّبْرِ وَالْفَوَاصِلِ وَالنَّغَمَاتِ',
  "Ilmu ashwat qith'iyyah hanya mengkaji vokal dan konsonan; sedangkan nabr, jeda, dan intonasi masuk ilmu ashwat fauqa al-qith'iyyah (suprasegmental).")

# ============ 2. الدرس الصوتي: نشأته وتطوره ============
q(2, 'اللُّغَةُ قَدِيمَةٌ، أَمَّا عِلْمُ اللُّغَةِ فَهُوَ:',
  'عِلْمٌ حَدِيثٌ', 'أَقْدَمُ مِنَ اللُّغَةِ نَفْسِهَا',
  "Manusia memakai bahasa ribuan tahun tanpa mengkajinya secara ilmiah; maka bahasa itu kuno, tetapi ilmu bahasa tergolong ilmu yang baru.")
q(2, 'لِمَاذَا أَوْلَى الْعُلَمَاءُ الْعَرَبُ الدِّرَاسَةَ الصَّوْتِيَّةَ اهْتِمَامًا كَبِيرًا؟',
  'لِارْتِبَاطِهَا بِتَجْوِيدِ الْقُرْآنِ الْكَرِيمِ', 'لِارْتِبَاطِهَا بِعِلْمِ الْفِيزْيَاءِ الْحَدِيثِ',
  "Kajian bunyi terkait erat dengan tajwid Al-Qur'an, sehingga lahirlah ilmu tajwid yang menjaga pengucapan bunyi Arab.")
q(2, 'مَنِ الَّذِي وَضَعَ نَقْطَ الْإِعْرَابِ بَعْدَ ظُهُورِ اللَّحْنِ فِي قِرَاءَةِ الْقُرْآنِ؟',
  'أَبُو الْأَسْوَدِ الدُّؤَلِيُّ', 'الْخَلِيلُ بْنُ أَحْمَدَ',
  "Abul Aswad ad-Du'ali (w. 67 H) meletakkan titik i'rab setelah seorang Arab badui salah membaca «وَرَسُولِهِ» dengan kasrah.")
q(2, 'كَانَ لَحْنُ الْأَعْرَابِيِّ فِي «وَرَسُولِهِ» (بِكَسْرِ اللَّامِ) لَحْنًا:',
  'صَوْتِيًّا مَسَّ حَرَكَةَ اللَّامِ فَنَشَأَ عَنْهُ خَطَأٌ فِي الدَّلَالَةِ', 'فِي حَرْفٍ مِنْ حُرُوفِ الْكَلِمَةِ',
  "Kesalahannya pada harakat lam (yang juga merupakan bunyi), sehingga makna berubah. Inilah pendorong lahirnya titik i'rab.")
q(2, 'عَلَى أَيِّ أَسَاسٍ سَمَّى أَبُو الْأَسْوَدِ الْحَرَكَاتِ فَتْحَةً وَضَمَّةً وَكَسْرَةً؟',
  'عَلَى شَكْلِ الشَّفَتَيْنِ وَوَضْعِهِمَا عِنْدَ النُّطْقِ', 'عَلَى مَوْضِعِ اللِّسَانِ مِنَ الْحَنَكِ',
  "Penamaan itu berdasar bentuk dan posisi bibir saat mengucapkan harakat, dasar organik-fisiologis yang dipakai ilmu bunyi modern.")
q(2, 'مَنْ أَقْدَمُ مَنْ تَحَدَّثَ عَنِ الصَّوْتِيَّاتِ مِنَ الْعَرَبِ؟',
  'أَصْحَابُ الْمَعَاجِمِ', 'الْأُدَبَاءُ وَالنُّقَّادُ',
  "Para penyusun kamus adalah yang paling awal membicarakan ilmu bunyi, lalu disusul ahli nahwu, balaghah, i'jaz Al-Qur'an, serta ahli tajwid dan qira'at.")
q(2, 'مُعْجَمُ «الْعَيْنِ»، وَهُوَ أَوَّلُ مُعْجَمٍ فِي الْعَرَبِيَّةِ، يُنْسَبُ إِلَى:',
  'الْخَلِيلِ بْنِ أَحْمَدَ الْفَرَاهِيدِيِّ (ت ١٧٥)', 'سِيبَوَيْهِ (ت ١٨٠)',
  "Kamus Al-'Ain dinisbahkan kepada Al-Khalil bin Ahmad al-Farahidi (w. 175 H).")
q(2, 'عَلَى أَيِّ أَسَاسٍ رَتَّبَ الْخَلِيلُ مُعْجَمَهُ؟',
  'عَلَى أَسَاسٍ صَوْتِيٍّ بِحَسَبِ مَخَارِجِ الْحُرُوفِ', 'عَلَى التَّرْتِيبِ الْهِجَائِيِّ الْمَعْرُوفِ',
  "Ia menyusun huruf menurut makhrajnya, dimulai dari ع ح هـ lalu خ غ ق ك ... hingga ب م و ا ي ء.")
q(2, 'مَنْ لَخَّصَ فِي آخِرِ «الْكِتَابِ» آرَاءَ أُسْتَاذِهِ الْخَلِيلِ الصَّوْتِيَّةَ؟',
  'سِيبَوَيْهِ', 'ابْنُ جِنِّي',
  "Sibawaih meringkas pendapat gurunya (Al-Khalil) tentang makhraj dan sifat bunyi di bagian akhir kitabnya, «Al-Kitab».")
q(2, 'مَنْ أَوَّلُ مَنْ أَفْرَدَ الْمَبَاحِثَ الصَّوْتِيَّةَ بِمُؤَلَّفٍ مُسْتَقِلٍّ؟',
  'ابْنُ جِنِّي فِي «سِرِّ صِنَاعَةِ الْإِعْرَابِ»', 'الْمُبَرِّدُ فِي «الْمُقْتَضَبِ»',
  "Ibnu Jinni (w. 392 H) pertama menulis kajian bunyi secara mandiri dan pertama memakai istilah «ilmul ashwat».")
q(2, 'عَالَجَ الْجَاحِظُ فِي «الْبَيَانِ وَالتَّبْيِينِ» عِلْمِيًّا:',
  'الْأَصْوَاتَ الَّتِي تَدْخُلُهَا اللُّثْغَةُ', 'حُرُوفَ الْقَلْقَلَةِ',
  "Al-Jahizh membahas secara ilmiah bunyi yang terkena cadel (luts'ah), sifat-sifat penyakit itu, dan sebagian terapinya.")
q(2, 'مِنْ أَهَمِّ الْكُتُبِ الْحَدِيثَةِ فِي عِلْمِ الْأَصْوَاتِ كِتَابُ «الْأَصْوَاتُ اللُّغَوِيَّةُ» لِـ:',
  'إِبْرَاهِيمَ أَنِيسٍ', 'تَمَّام حَسَّانَ',
  "«Al-Ashwat al-Lughawiyyah» karya Ibrahim Anis. Tammam Hassan menulis «Manahij al-Bahts fil Lughah» dan «Al-Lughah bainal Mi'yariyyah wal Washfiyyah».")

# ============ 3. فيزيائية الأصوات ============
q(3, 'يَحْتَاجُ الصَّوْتُ إِلَى ثَلَاثَةِ عَنَاصِرَ، هِيَ:',
  'مَصْدَرٌ مُهْتَزٌّ وَوَسَطٌ نَاقِلٌ وَمُسْتَقْبِلٌ', 'مُرْسِلٌ وَرِسَالَةٌ وَقَنَاةٌ',
  "Bunyi memerlukan sumber yang bergetar, medium perantara, dan penerima.")
q(3, 'هَلْ يَنْتَقِلُ الصَّوْتُ فِي الْفَرَاغِ؟',
  'لَا، لِأَنَّهُ يَحْتَاجُ إِلَى وَسَطٍ مَادِّيٍّ يَهْتَزُّ', 'نَعَمْ، وَبِسُرْعَةٍ أَكْبَرَ مِنْ سُرْعَتِهِ فِي الْهَوَاءِ',
  "Bunyi merambat lewat getaran materi, sehingga tidak dapat merambat di ruang hampa.")
q(3, 'تَنْتَقِلُ الْهَزَّاتُ الصَّوْتِيَّةُ فِي الْأَوْسَاطِ:',
  'الصُّلْبَةِ وَالسَّائِلَةِ وَالْغَازِيَّةِ', 'الْغَازِيَّةِ فَقَطْ',
  "Getaran bunyi merambat melalui zat padat (kawat), cair (air), dan gas (udara); udara adalah medium yang paling sering.")
q(3, 'طُولُ الْمَوْجَةِ هُوَ:',
  'الْمَسَافَةُ بَيْنَ نُقْطَةٍ عَلَى أَحَدِ أَطْوَارِ الْمَوْجَةِ وَنُقْطَةٍ مُكَافِئَةٍ لَهَا عَلَى الطَّوْرِ التَّالِي',
  'عَدَدُ مَرَّاتِ تَكَرُّرِ الْمَوْجَةِ فِي الثَّانِيَةِ',
  "Panjang gelombang adalah jarak antara satu titik dan titik yang sepadan pada fase berikutnya. Jumlah pengulangan per detik adalah frekuensi.")
q(3, 'التَّرَدُّدُ الْمَوْجِيُّ هُوَ:',
  'عَدَدُ مَرَّاتِ تَكَرُّرِ الْمَوْجَةِ خِلَالَ ثَانِيَةٍ وَاحِدَةٍ', 'مَا يُمَثِّلُ قُوَّةَ إِشَارَةِ الْمَوْجَةِ',
  "Frekuensi gelombang adalah jumlah pengulangan gelombang dalam satu detik; semakin cepat getaran sumber, semakin besar frekuensinya. Kekuatan sinyal adalah tinggi (amplitudo) gelombang.")
q(3, 'تَكُونُ سُرْعَةُ الصَّوْتِ أَعْلَى مَا يُمْكِنُ فِي:',
  'الْمَوَادِّ الصَّلْبَةِ', 'الْمَوَادِّ الْغَازِيَّةِ',
  "Kecepatan bunyi paling tinggi di zat padat, lebih rendah di zat cair, dan jauh lebih rendah di gas.")
q(3, 'تَتَنَاسَبُ شِدَّةُ الصَّوْتِ عَكْسِيًّا مَعَ:',
  'مُرَبَّعِ بُعْدِ النُّقْطَةِ عَنْ مَصْدَرِ الصَّوْتِ', 'تَرَدُّدِ الْمَصْدَرِ',
  "Intensitas bunyi berbanding terbalik dengan kuadrat jarak dari sumber, dan berbanding lurus dengan frekuensi sumber serta kuadrat amplitudonya.")
q(3, 'لَا تَسْتَطِيعُ الْأُذُنُ سَمَاعَ الْأَصْوَاتِ الَّتِي تَرَدُّدُهَا:',
  'أَقَلُّ مِنْ ٢٠ هِرْتْزٍ أَوْ أَكْثَرُ مِنْ ٢٠٠٠٠ هِرْتْزٍ', 'أَقَلُّ مِنْ ١٠٠٠ هِرْتْزٍ',
  "Telinga tidak dapat mendengar bunyi berfrekuensi di bawah 20 Hz atau di atas 20.000 Hz; di bawah 1000 Hz sensitivitas telinga hanya menurun.")
q(3, 'يَكُونُ صَوْتُ الْمَرْأَةِ أَعْلَى دَرَجَةً مِنْ صَوْتِ الرَّجُلِ لِأَنَّ:',
  'تَرَدُّدَ صَوْتِهَا أَعْلَى', 'تَرَدُّدَ صَوْتِهَا أَقَلُّ',
  "Tinggi rendahnya nada (darajah/thabaqah) bergantung pada frekuensi; nada tinggi frekuensinya lebih besar daripada nada berat.")
q(3, 'الْأَصْوَاتُ الْمُوسِيقِيَّةُ هِيَ الَّتِي:',
  'تَحْتَوِي عَلَى ذَبْذَبَاتٍ مُنْتَظِمَةٍ كَالصَّوَائِتِ وَاللَّامِ وَالنُّونِ وَالْمِيمِ', 'لَا تَحْتَوِي عَلَى ذَبْذَبَاتٍ مُنْتَظِمَةٍ',
  "Bunyi musikal bergetar teratur (vokal, lam, nun, mim). Bunyi tanpa getaran teratur disebut bunyi bising (dhawdha'iyyah).")
q(3, 'الْأَصْوَاتُ الضَّوْضَائِيَّةُ مِثْلُ:',
  'الصَّوَامِتِ الْمَهْمُوسَةِ كَالتَّاءِ وَالسِّينِ وَالْفَاءِ', 'الصَّوَائِتِ الْقَصِيرَةِ وَالطَّوِيلَةِ',
  "Bunyi bising adalah yang tanpa getaran teratur, yaitu konsonan mahmusah: ت ث ح خ ش س ص ط ف ق ك هـ.")

# ============ 4. جهاز النطق ============
q(4, 'لِمَاذَا تُعَدُّ الرِّئَتَانِ عُضْوَيْنِ أَسَاسِيَّيْنِ فِي النُّطْقِ؟',
  'لِأَنَّهُ بِدُونِهِمَا لَا تَنَفُّسَ وَلَا صَوْتَ وَلَا كَلَامَ', 'لِأَنَّهُمَا مَخْرَجٌ لِأَكْثَرِ الْحُرُوفِ',
  "Tanpa paru-paru tidak ada pernapasan, dan tanpa pernapasan tidak ada bunyi maupun ucapan.")
q(4, 'أَيُّ الْهَوَاءَيْنِ هُوَ الَّذِي يَنْشَأُ مِنْهُ الصَّوْتُ؟',
  'هَوَاءُ الزَّفِيرِ', 'هَوَاءُ الشَّهِيقِ',
  "Syahiq memasukkan udara ke tubuh, sedangkan zafir mengeluarkannya; udara zafir itulah bahan lahirnya bunyi.")
q(4, 'تَنْقَسِمُ الْقَصَبَةُ الْهَوَائِيَّةُ مِنْ أَسْفَلِهَا إِلَى:',
  'شُعْبَتَيْنِ هَوَائِيَّتَيْنِ تَرْتَبِطُ كُلٌّ مِنْهُمَا بِرِئَةٍ', 'ثَلَاثِ شُعَبٍ هَوَائِيَّةٍ',
  "Trakea bercabang di bagian bawah menjadi dua bronkus, masing-masing terhubung ke satu paru-paru.")
q(4, 'مَا وَظِيفَةُ لِسَانِ الْمِزْمَارِ (الْغَلْصَمَةِ)؟',
  'حِمَايَةُ الْحَنْجَرَةِ وَطَرِيقِ التَّنَفُّسِ أَثْنَاءَ بَلْعِ الطَّعَامِ', 'إِنْتَاجُ الْأَصْوَاتِ الْمَجْهُورَةِ',
  "Epiglotis menutupi laring saat menelan agar manusia tidak tersedak; ia tidak berperan dalam produksi bunyi.")
q(4, 'تُعَدُّ الْحَنْجَرَةُ أَدَاةً أَسَاسِيَّةً فِي إِنْتَاجِ الْأَصْوَاتِ لِأَنَّهَا تَشْتَمِلُ عَلَى:',
  'الْوَتَرَيْنِ (الْحَبْلَيْنِ) الصَّوْتِيَّيْنِ', 'اللَّهَاةِ وَالْحَنَكِ اللَّيِّنِ',
  "Laring memuat dua pita suara yang berperan pokok dalam menghasilkan bunyi majhur.")
q(4, 'مَا اسْمُ الْفَرَاغِ بَيْنَ الْوَتَرَيْنِ الصَّوْتِيَّيْنِ؟',
  'فَتْحَةُ الْمِزْمَارِ', 'الْخَيْشُومُ',
  "Celah di antara kedua pita suara disebut fathatul mizmar (glotis).")
q(4, 'إِذَا انْفَرَجَ الْوَتَرَانِ الصَّوْتِيَّانِ وَظَلَّا صَامِتَيْنِ نَتَجَ:',
  'الصَّوْتُ الْمَهْمُوسُ', 'الصَّوْتُ الْمَجْهُورُ',
  "Posisi renggang dan diam menghasilkan bunyi mahmus; posisi ini sama seperti saat bernapas biasa. Bila saling mendekat dan bergetar teratur, lahirlah jahr.")
q(4, 'إِذَا اقْتَرَبَ الْوَتَرَانِ فَتَذَبْذَبَا بِانْتِظَامٍ وَسُرْعَةٍ نَتَجَ:',
  'الْجَهْرُ', 'الْهَمْزُ',
  "Getaran teratur pita suara membentuk nada yang disebut jahr, dan bunyinya majhur.")
q(4, 'تَنْتُجُ الْهَمْزَةُ حِينَ:',
  'يَنْطَبِقُ الْوَتَرَانِ انْطِبَاقًا تَامًّا لِفَتْرَةٍ قَصِيرَةٍ', 'يَنْفَرِجُ الْوَتَرَانِ انْفِرَاجًا وَاضِحًا',
  "Hamzah lahir saat kedua pita suara menutup rapat sesaat sehingga udara terputus; karena itu dinamai hamzatul qath'.")
q(4, 'يَتَكَوَّنُ اللِّسَانُ مِنْ أَرْبَعَةِ أَقْسَامٍ، هِيَ:',
  'أَقْصَاهُ وَوَسَطُهُ وَطَرَفُهُ وَحَافَّتَاهُ', 'أَقْصَاهُ وَأَدْنَاهُ وَوَسَطُهُ',
  "Empat bagian lidah: aqsha (pangkal), wasath (tengah), tharaf (ujung), dan dua tepi (hafatan, kanan dan kiri).")
q(4, 'يَنْقَسِمُ الْحَنَكُ الْأَعْلَى إِلَى ثَلَاثَةِ أَقْسَامٍ هِيَ:',
  'مُقَدَّمُ الْحَنَكِ وَالْحَنَكُ الْعَظْمِيُّ (الصُّلْبُ) وَالْحَنَكُ اللَّحْمِيُّ (اللَّيِّنُ)', 'الْحَنَكُ الصُّلْبُ وَاللَّهَاةُ وَاللِّثَةُ',
  "Langit-langit terbagi tiga: bagian depan (di belakang gigi atas), langit-langit keras (tulang), dan langit-langit lunak (daging) yang berakhir pada uvula.")
q(4, 'إِذَا ارْتَفَعَ الْحَنَكُ اللَّحْمِيُّ وَاللَّهَاةُ إِلَى أَقْصَى مَا يُمْكِنُ:',
  'مُنِعَ الْهَوَاءُ مِنَ الْمُرُورِ عَبْرَ الْأَنْفِ فَيَخْرُجُ مِنَ الْفَمِ', 'خَرَجَ الْهَوَاءُ مِنَ الْأَنْفِ وَالْفَمِ مَعًا',
  "Pada posisi ini udara hanya lewat mulut; itulah posisi hampir semua bunyi Arab kecuali ن dan م, yang keluar lewat hidung dan mulut bersamaan.")

q(4, 'عَدَدُ الْأَسْنَانِ عِنْدَ أَكْثَرِ الْبَالِغِينَ:',
  'اثْنَانِ وَثَلَاثُونَ سِنًّا، نِصْفُهَا فِي الْفَكِّ الْعُلْوِيِّ وَنِصْفُهَا فِي السُّفْلِيِّ', 'ثَمَانٍ وَعِشْرُونَ سِنًّا',
  "Orang dewasa umumnya punya 32 gigi (16 atas, 16 bawah): tsanaya, ruba'iyyat, anyab, dhawahik, adhras, dan nawajidz. Gigi berperan pada makhraj dhad dan makhraj lidah sesudahnya, serta fa.")

# ============ 5. علم الأصوات المجردة ============
q(5, 'يَدْرُسُ عِلْمُ الْأَصْوَاتِ الْمُجَرَّدَةِ (الْفُونُولُوجْيَا) الْأَصْوَاتَ مِنْ حَيْثُ:',
  'وَظِيفَتُهَا فِي اللُّغَةِ وَتَمْيِيزُهَا لِلْمَعَانِي', 'كَيْفِيَّةُ نُطْقِهَا فِيزِيَائِيًّا',
  "Fonologi mengkaji bunyi sebagai unsur abstrak dalam sistem bahasa dan fungsinya membedakan makna, bukan cara pengucapan fisiknya.")
q(5, 'عِلْمُ الصَّوْتِيَّاتِ (الْفُونِتِيكَا) عِلْمٌ:',
  'تَجْرِيبِيٌّ يَدْرُسُ الْأَصْوَاتَ كَظَوَاهِرَ مَادِّيَّةٍ', 'يَدْرُسُ الْأَصْوَاتَ فِي سِيَاقِ نِظَامِ اللُّغَةِ',
  "Fonetik bersifat eksperimental: bunyi dikaji sebagai gejala materi dari sisi fisik, organik (ucap), atau auditoris. Yang kedua adalah fonologi.")
q(5, 'الْفُونِيمُ هُوَ:',
  'أَصْغَرُ وَحْدَةٍ صَوْتِيَّةٍ قَادِرَةٍ عَلَى تَغْيِيرِ الْمَعْنَى', 'أَصْغَرُ وَحْدَةٍ لُغَوِيَّةٍ ذَاتِ مَعْنًى',
  "Fonem adalah satuan bunyi terkecil yang membedakan makna dalam suatu bahasa, misalnya /ب/ dan /ت/.")
q(5, 'الْأَلُوفُونُ:',
  'اخْتِلَافٌ فِي نُطْقِ الْفُونِيمِ لَا يُغَيِّرُ الْمَعْنَى كَتَفْخِيمِ الرَّاءِ وَتَرْقِيقِهَا', 'صَوْتٌ يُغَيِّرُ الْمَعْنَى عِنْدَ اسْتِبْدَالِهِ',
  "Alofon adalah variasi ucapan satu fonem yang tidak mengubah makna, seperti ra tebal dan ra tipis.")
q(5, 'يَدُلُّ الْفَرْقُ بَيْنَ «بَيْتٍ» وَ«تَيْتٍ» عَلَى أَنَّ /ب/ وَ/ت/:',
  'فُونِيمَانِ مُمَيِّزَانِ فِي الْعَرَبِيَّةِ', 'أَلُوفُونَانِ لِفُونِيمٍ وَاحِدٍ',
  "Mengganti ب dengan ت mengubah makna kata, jadi keduanya dua fonem pembeda.")
q(5, 'النَّبْرُ وَالتَّنْغِيمُ مِنَ الْجَوَانِبِ:',
  'فَوْقَ الْمَقْطَعِيَّةِ الَّتِي تُؤَثِّرُ فِي الْمَعْنَى', 'الْقِطْعِيَّةِ الَّتِي تُمَثِّلُ الصَّوَامِتَ',
  "Nabr dan tanghim adalah unsur suprasegmental yang memengaruhi makna, misalnya gaya bertanya atau kagum.")

# ============ 6. تقسيم الأصوات بحسب المخارج ============
q(6, 'كَمْ عَدَدُ أَصْوَاتِ اللُّغَةِ الْعَرَبِيَّةِ؟',
  'أَرْبَعَةٌ وَثَلَاثُونَ: ثَمَانِيَةٌ وَعِشْرُونَ صَامِتًا وَسِتَّةُ صَوَائِتَ', 'ثَمَانِيَةٌ وَعِشْرُونَ صَوْتًا فَقَطْ',
  "34 bunyi: 28 konsonan (shamit) dan 6 vokal (shait: fathah, dhammah, kasrah masing-masing pendek dan panjang).")
q(6, 'كَيْفَ يُعْرَفُ مَخْرَجُ الْحَرْفِ؟',
  'بِالنُّطْقِ بِهِ سَاكِنًا أَوْ مُشَدَّدًا بَعْدَ هَمْزَةٍ ثُمَّ يُصْغَى لِمَوْضِعِ انْقِطَاعِ صَوْتِهِ', 'بِالنُّطْقِ بِهِ مُتَحَرِّكًا فِي أَوَّلِ الْكَلَامِ',
  "Contoh: السين diucapkan «إِسْ» dan القاف «إِقْ»; tempat suara berhenti itulah makhrajnya.")
q(6, 'مَنِ الْقَائِلُونَ بِأَنَّ مَخَارِجَ الْحُرُوفِ سَبْعَةَ عَشَرَ؟',
  'الْخَلِيلُ وَمَكِّيٌّ وَتَبِعَهُمَا ابْنُ الْجَزَرِيِّ', 'الْفَرَّاءُ وَالْجَرْمِيُّ وَقُطْرُبٌ وَابْنُ كَيْسَانَ',
  "17 makhraj menurut Al-Khalil, Makki, dan Ibnul Jazari (yang dipakai dalam mata kuliah ini). Empat belas makhraj menurut Al-Farra', Al-Jarmi, Quthrub, dan Ibnu Kaisan.")
q(6, 'كَيْفَ صَارَتِ الْمَخَارِجُ سِتَّةَ عَشَرَ عِنْدَ سِيبَوَيْهِ؟',
  'أَسْقَطَ الْجَوْفَ وَأَلْحَقَ حُرُوفَهُ بِأَقْصَى الْحَلْقِ وَوَسَطِ اللِّسَانِ وَالشَّفَتَيْنِ', 'أَسْقَطَ الْخَيْشُومَ وَدَمَجَ اللَّامَ وَالنُّونَ وَالرَّاءَ',
  "Sibawaih dan Asy-Syathibi meniadakan makhraj jauf: alif mad dimasukkan ke pangkal tekak, ya mad ke tengah lidah, dan waw mad ke bibir.")
q(6, 'مَا الْحَرْفَانِ الْخَارِجَانِ مِنْ أَقْصَى الْحَلْقِ؟',
  'الْهَمْزَةُ وَالْهَاءُ', 'الْغَيْنُ وَالْخَاءُ',
  "Pangkal tekak: hamzah dan ha; tengah: 'ain dan ha; ujung tekak: ghain dan kha.")
q(6, 'الْجِيمُ وَالشِّينُ وَالْيَاءُ تَخْرُجُ مِنْ:',
  'وَسَطِ اللِّسَانِ', 'أَقْصَى اللِّسَانِ',
  "Tengah lidah: jim, syin, ya. Pangkal lidah: qaf (lebih dalam) dan kaf.")
q(6, 'مِنْ أَيْنَ تَخْرُجُ الضَّادُ؟',
  'مِنْ حَافَّةِ اللِّسَانِ مَعَ مَا يُحَاذِيهَا مِنَ الْأَضْرَاسِ الْعُلْيَا', 'مِنْ طَرَفِ اللِّسَانِ مَعَ أُصُولِ الثَّنَايَا الْعُلْيَا',
  "Dhad keluar dari tepi lidah bersama geraham atas; yang kedua adalah makhraj tha, ta, dan dal.")
q(6, 'الذَّالُ وَالثَّاءُ وَالظَّاءُ تَخْرُجُ مِنْ:',
  'طَرَفِ اللِّسَانِ وَأَطْرَافِ الثَّنَايَا الْعُلْيَا', 'طَرَفِ اللِّسَانِ وَفَوْقَ الثَّنَايَا السُّفْلَى',
  "Yang kedua adalah makhraj sin, shad, dan zay (huruf shafir).")
q(6, 'كَمْ صَوْتًا يَخْرُجُ مِنَ اللِّسَانِ؟',
  'ثَمَانِيَةَ عَشَرَ صَوْتًا', 'سِتَّةَ عَشَرَ صَوْتًا',
  "Dari lidah keluar 18 bunyi, di antaranya ت ث ج د ذ ر ز س ش ص ض ط ظ ق ك ل ن ي.")
q(6, 'مَاذَا يَخْرُجُ مِنَ الْجَوْفِ؟',
  'حُرُوفُ الْمَدِّ الثَّلَاثَةُ (الْحَرَكَاتُ الطَّوِيلَةُ)', 'الْغُنَّةُ',
  "Jauf adalah satu makhraj untuk tiga huruf mad. Ghunnah keluar dari khaisyum (rongga hidung) dan menyertai mim dan nun.")

# ============ 7. صفات الأصوات ============
q(7, 'كَمْ عَدَدُ صِفَاتِ الْحُرُوفِ عِنْدَ الْمُجَوِّدِينَ عَلَى الْقَوْلِ الْمُخْتَارِ؟',
  'سَبْعَ عَشْرَةَ صِفَةً', 'أَرْبَعَ عَشْرَةَ صِفَةً',
  "Ada 17 sifat: sebagian punya lawan (jahr-hams, syiddah-tawassuth-rakhawah, isti'la-istifal, infitah-ithbaq, ishmat-idzlaq) dan 7 sifat tanpa lawan.")
q(7, 'مَا الْجَهْرُ؟',
  'مَنْعُ جَرَيَانِ النَّفَسِ عِنْدَ النُّطْقِ بِالْحَرْفِ لِقُوَّةِ الِاعْتِمَادِ عَلَيْهِ فِي الْمَخْرَجِ', 'جَرَيَانُ النَّفَسِ مَعَ الْحَرْفِ لِضَعْفِ الِاعْتِمَادِ عَلَيْهِ',
  "Jahr menahan aliran napas karena kuat bertumpu di makhraj (sifat kuat). Lawannya hams (aliran napas karena lemah bertumpu).")
q(7, 'مَا الْكَلِمَةُ الْجَامِعَةُ لِحُرُوفِ الْهَمْسِ الْعَشَرَةِ؟',
  '«فَحَثَّهُ شَخْصٌ سَكَتَ»', '«أَجِدْ قَطٍّ بَكَتْ»',
  "Huruf hams: ف ح ث هـ ش خ ص س ك ت. Sisanya huruf jahr. Kalimat kedua adalah penghimpun huruf syiddah.")
q(7, 'مَا الْكَلِمَةُ الْجَامِعَةُ لِحُرُوفِ الشِّدَّةِ الثَّمَانِيَةِ؟',
  '«أَجِدْ قَطٍّ بَكَتْ»', '«لِنْ عُمَرَ»',
  "Huruf syiddah: ء ج د ق ط ب ك ت. «Lin 'Umar» menghimpun huruf tawassuth.")
q(7, 'حُرُوفُ التَّوَسُّطِ خَمْسَةٌ يَجْمَعُهَا:',
  '«لِنْ عُمَرَ»', '«قُطْبُ جَدٍّ»',
  "Huruf tawassuth: ل ن ع م ر. «Qutbu jaddin» adalah penghimpun huruf qalqalah.")
q(7, 'كَمْ عَدَدُ حُرُوفِ الِاسْتِعْلَاءِ وَأَيُّهَا أَقْوَى؟',
  'سَبْعَةٌ وَأَقْوَاهَا الظَّاءُ', 'أَرْبَعَةٌ وَأَقْوَاهَا الصَّادُ',
  "Huruf isti'la tujuh: خ ص ض غ ط ق ظ, terkuat adalah zha. Empat huruf yang terkuat dalam tafkhim adalah huruf ithbaq.")
q(7, 'حُرُوفُ الْإِطْبَاقِ هِيَ:',
  'الصَّادُ وَالضَّادُ وَالطَّاءُ وَالظَّاءُ', 'الْخَاءُ وَالْغَيْنُ وَالْقَافُ',
  "Ithbaq adalah pertemuan lidah dan langit-langit atas; hurufnya ص ض ط ظ, dan huruf-huruf ini yang paling kuat tafkhimnya.")
q(7, 'حُرُوفُ الْإِذْلَاقِ سِتَّةٌ يَجْمَعُهَا:',
  '«فَرَّ مِنْ لُبٍّ»', '«فَحَثَّهُ شَخْصٌ سَكَتَ»',
  "Huruf idzlaq: ف ر م ن ل ب (ringan diucapkan dari ujung lidah dan bibir); selain itu huruf ishmat.")
q(7, 'حُرُوفُ الصَّفِيرِ هِيَ:',
  'الصَّادُ وَالزَّايُ وَالسِّينُ', 'الشِّينُ وَالصَّادُ وَالسِّينُ',
  "Disebut shafir karena terdengar suara tambahan seperti siulan burung; yang terkuat adalah shad (karena ada isti'la dan ithbaq).")
q(7, 'حُرُوفُ الْقَلْقَلَةِ يَجْمَعُهَا «قُطْبُ جَدٍّ»، وَأَعْلَى مَرَاتِبِهَا فِي:',
  'الطَّاءِ', 'الدَّالِ',
  "Qalqalah (goncangan makhraj saat sukun) paling tinggi pada tha, sedang pada jim, dan paling rendah pada huruf lainnya.")
q(7, 'مَا الصِّفَةُ الْخَاصَّةُ بِحَرْفِ الرَّاءِ، وَهِيَ ارْتِعَادُ رَأْسِ اللِّسَانِ؟',
  'التَّكْرِيرُ', 'الِانْحِرَافُ',
  "Takrir hanya untuk ra. Inhiraf dimiliki lam dan ra; tafasysyi khusus syin; istithalah khusus dhad.")

# ============ 8. المقاطع الصوتية ============
q(8, 'الْمَقْطَعُ فِي الِاصْطِلَاحِ:',
  'أَصْغَرُ وَحْدَةٍ فِي تَرْكِيبِ الْكَلِمَةِ', 'أَكْبَرُ وَحْدَةٍ فِي تَرْكِيبِ الْجُمْلَةِ',
  "Suku kata (maqtha') adalah satuan terkecil dalam susunan kata; lebih besar dari huruf dan harakat.")
q(8, 'الْحَرْفُ الْمُشَكَّلُ بِحَرَكَةٍ يُعَدُّ:',
  'مَقْطَعًا صَوْتِيًّا وَاحِدًا', 'مَقْطَعَيْنِ',
  "Huruf yang berharakat membentuk satu suku kata, misalnya ذَهَبَ: ذَ / هَ / بَ.")
q(8, 'كَيْفَ تُقَطَّعُ كَلِمَةُ «كِتَابًا»؟',
  'كِ / تَا / بَنْ', 'كِتَا / بًا',
  "Huruf bertanwin dihitung satu suku kata dengan nun sukun asal tanwin: ki / taa / ban.")
q(8, 'كَيْفَ تُقَطَّعُ كَلِمَةُ «آكُلُ»؟',
  'آ / كُ / لُ', 'آكْ / كُلْ',
  "Huruf mad bersama huruf sebelumnya menjadi satu suku kata: aa / ku / lu.")
q(8, 'كَيْفَ تُقَطَّعُ كَلِمَةُ «رَدَّ»؟',
  'رَدْ / دَ', 'رَ / دْدَ',
  "Tasydid dianggap pengulangan huruf: huruf sukun pertama menyatu dengan huruf sebelumnya (rad), sisanya dengan harakat (da).")
q(8, 'كَيْفَ تُقَطَّعُ كَلِمَةُ «الْبَيْتُ»؟',
  'الـ / بَيْ / تُ', 'الْبَ / يْتُ',
  "Lam qamariyah yang sukun menyatu dengan hamzah washl di depannya: al / bay / tu.")
q(8, 'كَيْفَ تُقَطَّعُ كَلِمَةُ «الصَّبَاحُ»؟',
  'أَصْ / صَ / بَا / حُ', 'الـ / صَّ / بَا / حُ',
  "Lam syamsiyah tidak diucapkan; huruf bertasydid terurai menjadi sukun yang menyatu dengan hamzah washl, lalu yang berharakat: ash / sha / baa / hu.")

# ============ 9. التشكيل الصوتي (أنواع المقاطع وأنماطها) ============
q(9, 'يُرْمَزُ لِلْمَقْطَعِ الْقَصِيرِ فِي الْعَرَبِيَّةِ بِـ:',
  'ص ح (صَامِتٌ وَحَرَكَةٌ)', 'ص ح ص',
  "Suku kata pendek tersusun dari konsonan (ص) dan harakat/vokal (ح), misalnya «أَ».")
q(9, 'الْمَقْطَعُ الْمُتَوَسِّطُ الْمُغْلَقُ، مِثْلُ «قَدْ»، تَعْبِيرُهُ:',
  'ص ح ص', 'ص ح ح',
  "Suku kata sedang tertutup berakhir konsonan: K-V-K.")
q(9, 'الْمَقْطَعُ الْمُتَوَسِّطُ الْمَفْتُوحُ، مِثْلُ «مَا»، تَعْبِيرُهُ:',
  'ص ح ح', 'ص ح ص',
  "Suku kata sedang terbuka berakhir vokal panjang: K-V-V.")
q(9, 'مَا تَعْبِيرُ الْمَقْطَعِ الطَّوِيلِ فِي كَلِمَةِ «خَوْفٌ»؟',
  'ص ح ص ص', 'ص ح ح ص',
  "Khaufun berakhir dua konsonan: K-V-K-K. Adapun «مِينَ» pada «الْعَالَمِينَ» adalah K-V-V-K.")
q(9, 'الْمَقْطَعُ الطَّوِيلُ فِي الْعَرَبِيَّةِ:',
  'قَلِيلٌ وَتَهْرُبُ مِنْهُ اللُّغَةُ بِأَسَالِيبَ لُغَوِيَّةٍ مُتَنَوِّعَةٍ', 'هُوَ أَكْثَرُ الْمَقَاطِعِ شُيُوعًا',
  "Suku kata panjang jarang dalam bahasa Arab; bahasa Arab menghindarinya dengan berbagai cara kebahasaan. Dalam pemenggalan, harakat (dhabth) adalah dasar, dan penulisan mengikuti yang diucapkan seperti kitabah 'arudhiyyah.")

# ============ 10. الأداء الصوتي (الملامح النطقية) ============
q(10, 'الْأَدَاءُ الصَّوْتِيُّ هُوَ:',
  'فَنُّ اسْتِخْدَامِ الصَّوْتِ لِلتَّعْبِيرِ عَنِ الْمَعَانِي وَإِيصَالِ الْمَشَاعِرِ', 'مُجَرَّدُ امْتِلَاكِ صَوْتٍ جَمِيلٍ',
  "Ia seni memakai suara untuk mengungkap makna dan menyampaikan perasaan; bukan sekadar suara merdu, tetapi keterampilan yang menuntut pemahaman teks.")
q(10, 'مِنْ مَجَالَاتِ الْأَدَاءِ الصَّوْتِيِّ:',
  'الدُّوبْلَاجُ وَالْكُتُبُ السَّمْعِيَّةُ وَالْإِعْلَانَاتُ وَالْبَلَاغَاتُ', 'تَحْقِيقُ الْمَخْطُوطَاتِ وَالْفَهْرَسَةُ',
  "Bidangnya meliputi film dokumenter, buku audio, pengumuman publik, dunia korporasi, iklan, dubbing, terjemahan lisan, tokoh animasi, telepon, dan internet.")
q(10, 'يُشَكِّلُ الْهُدُوءُ مِنَ الِاحْتِرَافِيَّةِ الصَّوْتِيَّةِ نِسْبَةَ:',
  '٥٠٪', '٢٠٪',
  "Ketenangan (al-hudu') menyumbang 50% profesionalitas suara; unsur lain: percaya diri, kompetensi, nyaman di depan mikrofon, bahasa tubuh, dan kata keluar tanpa dipaksakan.")
q(10, 'النَّبْرُ هُوَ:',
  'نُطْقُ مَقْطَعٍ مِنْ مَقَاطِعِ الْكَلِمَةِ بِصُورَةٍ أَوْضَحَ مِنَ الْمَقَاطِعِ الْمُجَاوِرَةِ', 'رَفْعُ دَرَجَةِ الصَّوْتِ وَخَفْضُهَا لِلتَّفْرِيقِ بَيْنَ الِاسْتِفْهَامِ وَالتَّعَجُّبِ',
  "Nabr menonjolkan satu suku kata dibanding yang berdekatan. Naik-turunnya nada untuk membedakan makna kalimat adalah tanghim.")
q(10, 'فِي كَلِمَةِ «نَاصِرٍ» عَلَى وَزْنِ «فَاعِلٍ» يَقَعُ النَّبْرُ عَلَى:',
  'النُّونِ', 'الصَّادِ',
  "Pada «nashir» nabr jatuh pada nun; pada «manshur» (mafʻul) jatuh pada shad; pada «mustanshir» (mustaf'il) jatuh pada ta.")
q(10, 'التَّعْزِيزُ هُوَ إِبْرَازُ كَلِمَاتٍ بِعَيْنِهَا، وَيَعْنِي:',
  'رَفْعَ دَرَجَتِهَا لَا رَفْعَ مُسْتَوَى صَوْتِهَا', 'رَفْعَ مُسْتَوَى صَوْتِهَا لَا دَرَجَتِهَا',
  "Ta'ziz menegaskan kata tertentu dengan menaikkan nadanya (darajah), bukan sekadar mengeraskan volumenya.")
q(10, 'التَّنْغِيمُ هُوَ:',
  'الِاخْتِلَافُ فِي رَفْعِ دَرَجَةِ الصَّوْتِ وَانْخِفَاضِهَا لِلتَّفْرِيقِ بَيْنَ التَّوْكِيدِ وَالِاسْتِفْهَامِ وَالتَّعَجُّبِ', 'التَّبَايُنُ فِي سُرْعَةِ الْمُؤَدِّي فِي لَحْظَةٍ مُعَيَّنَةٍ',
  "Tanghim = naik-turun nada. Variasi kecepatan pelaku suara disebut tazmin.")
q(10, 'الْفَرْقُ بَيْنَ الْوَقْفَةِ وَالسَّكْتَةِ:',
  'الْوَقْفَةُ تَمَامُ الْكَلَامِ وَالسَّكْتَةُ أَخَفُّ مِنْهَا', 'السَّكْتَةُ تَمَامُ الْكَلَامِ وَالْوَقْفَةُ أَخَفُّ مِنْهَا',
  "Waqfah menandai selesainya ucapan; saktah lebih ringan dan boleh dipakai atau ditinggalkan (dipakai lebih baik). Istirahah (mengambil napas) tidak punya kaidah baku.")

# ============ 11. مراجعات وتطبيقات ============
q(11, 'تَطْبِيقٌ: مِنْ أَيْنَ يَخْرُجُ صَوْتُ الْفَاءِ؟',
  'مِنْ بَاطِنِ الشَّفَةِ السُّفْلَى مَعَ رُؤُوسِ الثَّنَايَا الْعُلْيَا', 'مِنْ بَيْنِ الشَّفَتَيْنِ',
  "Fa keluar dari bibir bawah bersama ujung gigi seri atas, sedangkan ب م و dari antara dua bibir.")
q(11, 'تَطْبِيقٌ: أَيُّ الْحَرْفَيْنِ مِنْ حُرُوفِ الِاسْتِعْلَاءِ وَالْقَلْقَلَةِ مَعًا؟',
  'الْقَافُ وَالطَّاءُ', 'الْجِيمُ وَالدَّالُ',
  "Isti'la: خ ص ض غ ط ق ظ; qalqalah: ق ط ب ج د. Yang ada di keduanya hanya qaf dan tha.")
q(11, 'تَطْبِيقٌ: كَمْ مَقْطَعًا فِي كَلِمَةِ «قَدِمَ»، وَكَيْفَ تُقَطَّعُ؟',
  'ثَلَاثَةٌ: قَ / دِ / مَ', 'مَقْطَعَانِ: قَدْ / مَ',
  "Tiap huruf berharakat satu suku kata: qa / di / ma (tiga suku kata pendek).")
q(11, 'تَطْبِيقٌ: مَا تَعْبِيرُ الْمَقْطَعِ «مِينَ» فِي كَلِمَةِ «الْعَالَمِينَ» (مِين)؟',
  'ص ح ح ص', 'ص ح ص ص',
  "Berakhir pada huruf sukun setelah vokal panjang: K-V-V-K.")
q(11, 'تَطْبِيقٌ: أَيُّ فَرْعٍ يَسْتَخْدِمُ جِهَازَ رَسْمِ الْأَطْيَافِ وَالْحَنَكَ الِاصْطِنَاعِيَّ؟',
  'عِلْمُ الْأَصْوَاتِ الْآلِيُّ (الْمَعْمَلِيُّ أَوِ التَّجْرِيبِيُّ)', 'عِلْمُ الْأَصْوَاتِ التَّارِيخِيُّ',
  "Ilmu ashwat aliy memakai metode eksperimen dan alat elektronik seperti spektrograf serta langit-langit buatan.")
q(11, 'تَطْبِيقٌ: أَلَّفَ ابْنُ سِينَا رِسَالَةً فِي:',
  '«أَسْبَابِ حُدُوثِ الْحُرُوفِ»', '«سِرِّ صِنَاعَةِ الْإِعْرَابِ»',
  "Ibnu Sina menulis «Asbab Hudus al-Huruf» (enam pasal) tentang sebab lahirnya bunyi, makhraj, dan anatomi laring serta lidah; «Sirru Shina'ah al-I'rab» karya Ibnu Jinni.")
q(11, 'تَطْبِيقٌ: كِتَابُ «عِلْمُ الْأَصْوَاتِ» الَّذِي طُبِعَ أَكْثَرَ مِنْ سِتَّةَ عَشَرَ مَرَّةً لِـ:',
  'كَمَال بِشْرٍ', 'إِبْرَاهِيمَ أَنِيسٍ',
  "Kamal Bisyr menulis «Ilmul Ashwat»; buku ini menjadi rujukan utama mahasiswa dan dicetak lebih dari enam belas kali.")

EXPECT = {1: 10, 2: 12, 3: 11, 4: 13, 5: 6, 6: 10, 7: 11, 8: 7, 9: 5, 10: 8, 11: 7}

REPL = [
    ('<title>Latihan Syarh Ibnu Aqil (Nahwu 5) — Bab 1–10</title>',
     "<title>Latihan Ilmu Lughah 3 — Bab 1–11 (Maudhu'at)</title>"),
    ('اخْتِبَارُ شَرْحِ ابْنِ عَقِيلٍ', 'اخْتِبَارُ عِلْمِ اللُّغَةِ (٣)'),
    ("Latihan pilihan ganda &middot; Al-Idhafah sampai Af'al at-Tafdhil (Bab 1–10) &middot; Tingkat 5",
     "Latihan pilihan ganda &middot; Seluruh maudhu'at (Bab 1–11) &middot; Tingkat 5"),
    ('اخْتِبَارِ شَرْحِ ابْنِ عَقِيلٍ', 'اخْتِبَارِ عِلْمِ اللُّغَةِ'),
    ("'syarhibnuaqil.pengaturan'", "'ilmulughah3.v2.pengaturan'"),
]

if __name__ == '__main__':
    build(Q, BAB, OUT, 20261207, REPL, EXPECT, check='--check' in sys.argv)
