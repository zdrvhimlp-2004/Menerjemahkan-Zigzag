# -*- coding: utf-8 -*-
"""Latihan MUFRADAT dalam risalah: Risalah Jiddiyyah dan Risalah Hazliyyah (Ibnu Zaidun).
Sumber: «النصوص الأدبية 4 (1 - 34)» hlm. 22-34 (bagian «الشرح والمفردات»). Jalankan: python3 tools/latihan_v2/nushush_mufradat.py [--check]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import V2, build

OUT = os.path.join(V2, 'النصوص الأدبية (4)', 'Nushush Adabiyyah 4 (Latihan Mufradat Risalah).html')

BAB = {
    1: "Mufradat Risalah Jiddiyyah",
    2: "Mufradat Risalah Hazliyyah",
}

J = 'الرِّسَالَةِ الْجِدِّيَّةِ'
H = 'الرِّسَالَةِ الْهَزْلِيَّةِ'

Q = []
def m(b, word, sent, ok, no, e):
    r = J if b == 1 else H
    Q.append((b, 'مَا مَعْنَى «%s» فِي قَوْلِهِ: «%s» فِي %s؟' % (word, sent, r), ok, no, e))

# ================= 1. الرسالة الجدية =================
s = 'يَا مَوْلَايَ وَسَيِّدِي، الَّذِي وِدَادِي لَهُ'
m(1, 'مَوْلَايَ وَسَيِّدِي', s, 'أَلْفَاظُ تَعْظِيمٍ وَاحْتِرَامٍ', 'أَلْفَاظُ تَحْقِيرٍ وَذَمٍّ',
  "'Maulaya wa sayyidi' = ungkapan penghormatan; pembuka risalah ini penuh adab dan penghormatan.")
m(1, 'وِدَادِي', s, 'مَحَبَّتِي وَإِخْلَاصِي', 'خُصُومَتِي وَعَدَاوَتِي',
  "Widadi = kasih sayang dan ketulusanku.")
s = 'مَنْ أَبْقَاهُ اللَّهُ تَعَالَى مَاضِيَ حَدِّ الْعَزْمِ، وَارِيَ زَنْدِ الْأَمَلِ، ثَابِتَ عَهْدِ النِّعْمَةِ'
m(1, 'أَبْقَاهُ اللَّهُ', s, 'أَطَالَ اللَّهُ بَقَاءَهُ وَحَفِظَهُ', 'أَهْلَكَهُ اللَّهُ',
  "Abqahullah = semoga Allah memanjangkan usianya dan menjaganya; rumus doa untuk raja dan wazir.")
m(1, 'مَاضِيَ', s, 'نَافِذٌ قَوِيٌّ لَا يَعْرِفُ التَّرَدُّدَ', 'مُتَرَدِّدٌ ضَعِيفٌ',
  "Madhi = tajam, kuat, tidak ragu-ragu.")
m(1, 'حَدِّ', s, 'الْجُزْءُ الْقَاطِعُ مِنَ السَّيْفِ', 'مَقْبِضُ السَّيْفِ',
  "Hadd = sisi tajam pedang; 'hadd al-'azm' menyerupakan tekad dengan pedang.")
m(1, 'وَارِيَ', s, 'الْمُوقِدُ أَوِ الْمُشْعِلُ', 'الْمُطْفِئُ',
  "Wari = yang menyalakan.")
m(1, 'زَنْدِ', s, 'الْحَجَرُ أَوِ الْعُودُ الَّذِي تَقْدَحُ بِهِ الْعَرَبُ النَّارَ', 'الْقَوْسُ الَّذِي يُرْمَى بِهِ',
  "Zand = batu/kayu untuk menyalakan api; 'wara az-zand' = apinya keluar.")
m(1, 'ثَابِتَ', s, 'دَائِمٌ لَا يَتَغَيَّرُ', 'زَائِلٌ مُتَقَلِّبٌ',
  "Tsabit = tetap, tidak berubah.")
m(1, 'عَهْدِ النِّعْمَةِ', s, 'زَمَنُ الْإِحْسَانِ وَالْفَضْلِ أَوِ الْوَفَاءُ بِمَا اعْتَادَهُ النَّاسُ مِنْكَ مِنَ الْخَيْرِ', 'مُعَاهَدَةٌ حَرْبِيَّةٌ',
  "'Ahd an-ni'mah = masa kebaikan dan karunia, atau kesetiaan pada kebiasaan baikmu.")
s = 'أَظْمَأْتَنِي إِلَى بُرُودِ إِسْعَافِكَ'
m(1, 'أَظْمَأْتَنِي', s, 'جَعَلْتَنِي عَطْشَانَ', 'أَرْوَيْتَنِي', "Azh-ma'tani = engkau membuatku haus.")
m(1, 'بُرُودِ إِسْعَافِكَ', s, 'بُرُودَةُ عَطَائِكَ وَإِغَاثَتِكَ؛ كِنَايَةٌ عَنِ الرَّاحَةِ الَّتِي يُحَقِّقُهَا الْإِحْسَانُ', 'حَرَارَةُ غَضَبِكَ',
  "Buruud is'afik = sejuknya pemberian dan pertolonganmu; ibarat air dingin yang ia dambakan.")
s = 'وَنَفَضْتَ بِي كَفَّ حِيَاطَتِكَ، وَغَضَضْتَ عَنِّي طَرْفَ حِمَايَتِكَ'
m(1, 'نَفَضْتَ بِي كَفَّ حِيَاطَتِكَ', s, 'رَفَعْتَ عَنِّي رِعَايَتَكَ وَحِمَايَتَكَ', 'ضَاعَفْتَ عَلَيَّ رِعَايَتَكَ',
  "Nafadhta bi kaffa hiyathatik = engkau mencabut penjagaan dan perlindunganmu dariku.")
m(1, 'غَضَضْتَ عَنِّي طَرْفَ حِمَايَتِكَ', s, 'أَعْرَضْتَ عَنْ حِمَايَتِي', 'أَحْسَنْتَ حِمَايَتِي',
  "Ghadhadhta 'anni tharfa himayatik = engkau berpaling dari melindungiku; ini teguran halus.")
s = 'بَعْدَ أَنْ نَظَرَ الْأَعْمَى إِلَى تَأْمِيلِي لَكَ، وَسَمِعَ الْأَصَمُّ ثَنَائِي عَلَيْكَ، وَأَحَسَّ الْجَمَادُ بِاسْتِنَادِي إِلَيْكَ'
m(1, 'تَأْمِيلِي', s, 'رَجَائِي وَأَمَلِي', 'خَوْفِي وَقَلَقِي', "Ta'mili = harapanku.")
m(1, 'ثَنَائِي', s, 'مَدْحِي', 'ذَمِّي', "Tsana'i = pujianku.")
m(1, 'اسْتِنَادِي', s, 'اعْتِمَادِي', 'ابْتِعَادِي', "Istinadi = sandaranku/pengandalanku.")
s = 'فَلَا غَرْوَ قَدْ يَغَصُّ بِالْمَاءِ شَارِبُهُ، وَيَقْتُلُ الدَّوَاءُ الْمُسْتَشْفِيَ بِهِ، وَيُؤْتَى الْحَذِرُ مِنْ مَأْمَنِهِ'
m(1, 'لَا غَرْوَ', s, 'لَا عَجَبَ', 'لَا فَرْقَ', "La gharwa = tidak mengherankan.")
m(1, 'يَغَصُّ بِالْمَاءِ', s, 'يَخْتَنِقُ بِهِ مَعَ أَنَّهُ سَبَبُ الْحَيَاةِ', 'يَرْتَوِي بِهِ تَمَامًا', "Yaghashshu bil-ma' = tersedak air, padahal air sumber kehidupan.")
m(1, 'الْمُسْتَشْفِي بِهِ', s, 'طَالِبُ الشِّفَاءِ بِالدَّوَاءِ', 'بَائِعُ الدَّوَاءِ', "Al-mustasyfi bihi = orang yang mencari kesembuhan dengan obat itu.")
m(1, 'يُؤْتَى الْحَذِرُ مِنْ مَأْمَنِهِ', s, 'قَدْ يَأْتِي الْخَطَرُ مِنَ الْمَكَانِ الَّذِي يُظَنُّ فِيهِ الْأَمَانُ', 'لَا يُصِيبُ الْحَذِرَ أَيُّ خَطَرٍ',
  "Orang yang waspada pun bisa celaka dari tempat yang ia kira aman.")
s = 'وَالْحَيْنُ قَدْ يَسْبِقُ جَهْدَ الْحَرِيصِ'
m(1, 'الْحَيْنُ', s, 'الْمَوْتُ', 'الْحَيَاةُ', "Al-hain = kematian.")
s = 'وَإِنِّي لَأَتَجَلَّدُ، وَأُرِي الشَّامِتِينَ أَنِّي لِرَيْبِ الدَّهْرِ لَا أَتَضَعْضَعُ'
m(1, 'أَتَجَلَّدُ', s, 'أَتَصَبَّرُ وَأَتَمَاسَكُ', 'أَسْتَسْلِمُ وَأَبْكِي', "Atajallad = aku bersikap sabar dan tegar.")
m(1, 'لَا أَتَضَعْضَعُ', s, 'لَا أَضْعُفُ وَلَا أَنْهَارُ', 'لَا أَتَكَلَّمُ', "La atadha'dha' = tidak lemah dan tidak runtuh.")
s = 'هَلْ أَنَا إِلَّا يَدٌ أَدْمَاهَا سِوَارُهَا، وَجَبِينٌ عَضَّ بِهِ إِكْلِيلُهُ'
m(1, 'أَدْمَاهَا', s, 'أَسَالَ دَمَهَا', 'دَاوَاهَا', "Adma-ha = membuatnya berdarah (melukai).")
m(1, 'إِكْلِيلُهُ', s, 'تَاجُهُ', 'قَيْدُهُ', "Iklilihi = mahkotanya; lambang kehormatan yang bisa menyakitkan kepala.")
s = 'وَمَشْرَفِيٌّ أَلْصَقَهُ بِالْأَرْضِ صَاقِلُهُ، وَسَمْهَرِيٌّ عَرَّضَهُ عَلَى النَّارِ مُثَقِّفُهُ'
m(1, 'مَشْرَفِيٌّ', s, 'السَّيْفُ الْمَصْنُوعُ مِنَ الْحَدِيدِ', 'الرُّمْحُ الصُّلْبُ', "Masyrafi = pedang besi; kebalikannya samhari = tombak keras.")
m(1, 'صَاقِلُهُ', s, 'الَّذِي يَصْقُلُ السَّيْفَ وَيَشْحَذُهُ', 'الَّذِي يَكْسِرُ السَّيْفَ', "Shaqiluhu = tukang pengasah/penghalus pedang.")
m(1, 'سَمْهَرِيٌّ', s, 'الرُّمْحُ الصُّلْبُ', 'السَّيْفُ الْقَصِيرُ', "Samhari = tombak yang keras.")
m(1, 'مُثَقِّفُهُ', s, 'الَّذِي يُقَوِّمُ الرُّمْحَ وَيُعَدِّلُهُ', 'الَّذِي يَصْنَعُ السَّيْفَ', "Mutsaqqifuhu = orang yang meluruskan tombak.")
m(1, 'النَّبْوَةُ', 'وَهَذِهِ النَّبْوَةُ غَمْرَةٌ ثُمَّ تَنْجَلِي', 'الْجَفَاءُ أَوِ النُّفُورُ', 'الْمَحَبَّةُ وَالْقُرْبُ', "An-nabwah = sikap dingin/menjauh.")
m(1, 'تَنْجَلِي', 'وَهَذِهِ النَّبْوَةُ غَمْرَةٌ ثُمَّ تَنْجَلِي', 'تَظْهَرُ وَتَزُولُ', 'تَشْتَدُّ وَتَدُومُ', "Tanjali = tersingkap dan hilang.")
m(1, 'تُقْشَعُ', 'وَهَذِهِ النَّكْبَةُ سَحَابَةُ صَيْفٍ عَنْ قَرِيبٍ تُقْشَعُ', 'تَنْقَشِعُ وَتَزُولُ', 'تَثْبُتُ وَتَسْتَمِرُّ', "Tuqsya' = tersingkap/lenyap seperti awan musim panas.")
m(1, 'غَنَاؤُهُ', 'أَوْ تَأَخَّرَ غَيْرَ ضَنِينٍ غَنَاؤُهُ', 'عَطَاؤُهُ وَإِحْسَانُهُ', 'غِنَاؤُهُ بِالشِّعْرِ', "Ghana'uhu di sini = pemberian dan kebaikannya (bukan nyanyian).")
m(1, 'أَحْفَلُهَا', 'وَأَثْقَلُ السَّحَائِبِ مَشْيًا أَحْفَلُهَا', 'أَغْزَرُهَا مَطَرًا', 'أَخَفُّهَا مَطَرًا', "Awan yang paling berat berjalan pelan namun paling deras hujannya.")
m(1, 'الْحَيَا', 'وَأَنْفَعُ الْحَيَا مَا صَادَفَ جَدْبًا', 'الْمَطَرُ', 'الْحَيَاةُ', "Al-haya = hujan.")
m(1, 'جَدْبًا', 'وَأَنْفَعُ الْحَيَا مَا صَادَفَ جَدْبًا', 'قَحْطًا', 'خِصْبًا', "Jadb = paceklik/kekeringan; hujan paling bermanfaat bila turun saat kekeringan.")
m(1, 'غَلِيلًا', 'وَأَلَذُّ الشَّرَابِ مَا أَصَابَ غَلِيلًا', 'عَطَشًا شَدِيدًا', 'جُوعًا شَدِيدًا', "Ghalil = haus yang sangat.")
m(1, 'أُلُوفٌ', 'فَإِنْ يَكُنِ الْفِعْلُ الَّذِي سَاءَ وَاحِدًا فَأَفْعَالُهُ اللَّاتِي سَرَرْنَ أُلُوفُ', 'آلَافٌ كَثِيرَةٌ', 'عَدَدٌ قَلِيلٌ', "Uluf = ribuan; banyak kebaikan melawan satu keburukan.")

# ================= 2. الرسالة الهزلية =================
s = 'أَمَّا بَعْدُ، أَيُّهَا الْمُصَابُ بِعَقْلِهِ، الْمُوَرَّطُ بِجَهْلِهِ، الْبَيِّنُ سَقَطُهُ، الْفَاحِشُ غَلَطُهُ'
m(2, 'الْمُصَابُ بِعَقْلِهِ', s, 'الَّذِي أُصِيبَ عَقْلُهُ بِخَلَلٍ أَيِ الْأَحْمَقُ', 'الَّذِي يَمْلِكُ عَقْلًا رَاجِحًا', "Al-mushab bi-'aqlih = orang yang akalnya cacat, yakni dungu.")
m(2, 'الْمُوَرَّطُ بِجَهْلِهِ', s, 'الَّذِي أَوْقَعَهُ جَهْلُهُ فِي الْمَهَالِكِ وَالْمَوَاقِفِ الْمُحْرِجَةِ', 'الَّذِي نَجَا بِعِلْمِهِ', "Al-muwarrath = dijerumuskan; kebodohannya menjerumuskannya ke situasi memalukan.")
m(2, 'الْبَيِّنُ', s, 'الظَّاهِرُ', 'الْخَفِيُّ', "Al-bayyin = yang jelas.")
m(2, 'سَقَطُهُ', s, 'خَطَؤُهُ وَزَلَّتُهُ', 'فَضْلُهُ وَمَجْدُهُ', "Saqathuhu = kekeliruan dan ketergelincirannya.")
m(2, 'الْفَاحِشُ', s, 'الشَّدِيدُ الْقُبْحِ', 'الْخَفِيفُ الْيَسِيرُ', "Al-fahisy = sangat buruk.")
m(2, 'غَلَطُهُ', s, 'خَطَؤُهُ', 'صَوَابُهُ', "Ghalathuhu = kesalahannya.")
s = 'الْعَاثِرُ فِي ذَيْلِ اغْتِرَارِهِ الْأَعْمَى عَنْ شَمْسِ نَهَارِهِ'
m(2, 'الْعَاثِرُ', s, 'الْمُتَعَثِّرُ', 'الْمُسْرِعُ', "Al-'atsir = yang tersandung.")
m(2, 'ذَيْلِ اغْتِرَارِهِ', s, 'نِهَايَةُ غُرُورِهِ', 'بِدَايَةُ تَوَاضُعِهِ', "Dzaylu ightirarihi = ujung kesombongannya.")
m(2, 'الْأَعْمَى عَنْ شَمْسِ نَهَارِهِ', s, 'الَّذِي لَا يَرَى الْحَقِيقَةَ الْوَاضِحَةَ', 'الَّذِي يُبْصِرُ كُلَّ شَيْءٍ', "Buta terhadap matahari di siang hari = tidak melihat kenyataan yang jelas.")
s = 'السَّاقِطُ سُقُوطَ الذُّبَابِ عَلَى الشَّرَابِ الْمُتَهَافِتُ تَهَافُتَ الْفَرَاشِ فِي الشِّهَابِ'
m(2, 'الْمُتَهَافِتُ', s, 'الْمُتَسَاقِطُ بِشِدَّةٍ', 'الْمُتَمَهِّلُ', "Al-mutahafit = yang berjatuhan dengan sangat.")
m(2, 'تَهَافُتَ الْفَرَاشِ فِي الشِّهَابِ', s, 'انْدِفَاعُ الْفَرَاشِ إِلَى النَّارِ حَتَّى يَهْلِكَ', 'ابْتِعَادُ الْفَرَاشِ عَنِ النَّارِ', "Kupu-kupu menubruk api hingga binasa.")
s = 'فَإِنَّ الْعُجْبَ أَكْبَرُ، وَمَعْرِفَةُ الْمَرْءِ نَفْسَهُ أَصْوَبُ'
m(2, 'الْعُجْبَ', s, 'الْكِبْرُ وَالْإِعْجَابُ بِالنَّفْسِ', 'التَّوَاضُعُ', "'Ujb = bangga diri/sombong.")
m(2, 'أَصْوَبُ', s, 'أَقْرَبُ إِلَى الصَّوَابِ', 'أَبْعَدُ عَنِ الصَّوَابِ', "Ashwab = lebih mendekati kebenaran.")
s = 'وَإِنَّكَ رَاسَلْتَنِي مُسْتَهْدِيًا مِنْ صِلَتِي مَا صَفِرَتْ مِنْهُ أَيْدِي أَمْثَالِكَ'
m(2, 'رَاسَلْتَنِي', s, 'بَعَثْتَ إِلَيَّ رِسَالَةً', 'زُرْتَنِي بِنَفْسِكَ', "Rasaltani = engkau mengirimiku surat.")
m(2, 'مُسْتَهْدِيًا', s, 'طَالِبًا الْهِدَايَةَ أَوْ طَالِبًا الْإِحْسَانَ', 'مَانِعًا الْإِحْسَانَ', "Mustahdiyan = meminta petunjuk atau meminta kebaikan.")
m(2, 'صِلَتِي', s, 'عَطَائِي وَإِحْسَانِي', 'خُصُومَتِي', "Shilati = pemberian dan kebaikanku.")
m(2, 'صَفِرَتْ مِنْهُ أَيْدِي أَمْثَالِكَ', s, 'خَلَتْ مِنْهُ أَيْدِي أَمْثَالِكَ أَيْ لَمْ يَنَالُوهُ', 'امْتَلَأَتْ بِهِ أَيْدِي أَمْثَالِكَ', "Shafirat = kosong; orang sepertimu tidak mendapatkannya.")
s = 'مُتَصَدِّيًا مِنْ خُلَّتِي مَا قُرِعَتْ دُونَهُ أُنُوفُ أَشْكَالِكَ'
m(2, 'مُتَصَدِّيًا', s, 'طَالِبًا وَمُتَوَجِّهًا', 'هَارِبًا وَمُعْرِضًا', "Mutashaddiyan = menghadap/mengincar.")
m(2, 'خُلَّتِي', s, 'مَوَدَّتِي وَصَدَاقَتِي', 'عَدَاوَتِي', "Khullati = persahabatan dan kasih sayangku.")
m(2, 'قُرِعَتْ دُونَهُ أُنُوفُ أَشْكَالِكَ', s, 'ذَلَّ أَمْثَالُكَ فِي طَلَبِهَا وَلَمْ يَنَالُوهَا', 'نَالَهَا أَمْثَالُكَ بِيُسْرٍ', "Ungkapan penghinaan: orang sepertimu dihinakan dalam mengejarnya dan gagal.")
s = 'مُرْسِلًا خَلِيلَتَكَ مُرْتَادَةً، مُسْتَعْمِلًا عَشِيقَتَكَ قَوَّادَةً'
m(2, 'مُرْتَادَةً', s, 'طَالِبَةً وَبَاحِثَةً', 'نَائِمَةً غَافِلَةً', "Murtadah = pencari/utusan.")
m(2, 'قَوَّادَةً', s, 'وَسِيطَةً بَيْنَ الْعُشَّاقِ', 'قَائِدَةً لِلْجَيْشِ', "Qawwadah = perantara antara pasangan kekasih; ini ungkapan satir yang pedas.")
s = 'كَاذِبًا نَفْسَكَ أَنَّكَ سَتَنْزِلُ عَنْهَا إِلَيَّ، وَتَخْلُفُ بَعْدَهَا عَلَيَّ'
m(2, 'كَاذِبًا نَفْسَكَ', s, 'مُخَادِعًا نَفْسَكَ', 'صَادِقًا مَعَ نَفْسِكَ', "Kadziban nafsaka = membohongi dirimu sendiri.")
m(2, 'سَتَنْزِلُ عَنْهَا إِلَيَّ', s, 'سَتَتْرُكُهَا وَتَتَّجِهُ إِلَيَّ', 'سَتَتَمَسَّكُ بِهَا', "Satanzilu 'anha ilayya = engkau akan meninggalkannya dan menuju kepadaku.")
m(2, 'تَخْلُفُ بَعْدَهَا عَلَيَّ', s, 'تَجْعَلُنِي بَدِيلًا عَنْهَا', 'تَتْرُكُنِي وَحِيدًا', "Takhlufu ba'daha 'alayya = menjadikan aku pengganti dirinya.")
s = 'وَلَسْتَ بِأَوَّلِ ذِي هِمَّةٍ دَعَتْهُ لِمَا لَيْسَ بِالنَّائِلِ'
m(2, 'دَعَتْهُ لِمَا لَيْسَ بِالنَّائِلِ', s, 'طَمِحَ إِلَى شَيْءٍ لَا يَسْتَطِيعُ الْوُصُولَ إِلَيْهِ', 'حَصَلَ عَلَى كُلِّ مَا أَرَادَ', "Ia mengajak ambisinya mengejar sesuatu yang tak terjangkau.")
s = 'وَلَا شَكَّ أَنَّهَا قَلَتْكَ إِذْ لَمْ تَضَنَّ بِكَ، وَمَلَّتْكَ إِذْ لَمْ تَغَرْ عَلَيْكَ'
m(2, 'لَمْ تَضَنَّ بِكَ', s, 'لَمْ تَبْخَلْ عَلَيْكَ', 'لَمْ تَشْتَقْ إِلَيْكَ', "Lam tadhinna bik = ia tidak kikir terhadapmu (rela melepasmu).")
m(2, 'لَمْ تَغَرْ عَلَيْكَ', s, 'لَمْ تَعُدْ تَغَارُ عَلَيْكَ لِكَرَاهِيَتِهَا إِيَّاكَ', 'غَارَتْ عَلَيْكَ كَثِيرًا', "Ia tidak lagi cemburu padamu karena sudah membencimu.")
s = 'فَإِنَّهَا أَعْذَرَتْ فِي السِّفَارَةِ لَكَ، وَمَا قَصَّرَتْ فِي النِّيَابَةِ عَنْكَ'
m(2, 'أَعْذَرَتْ فِي السِّفَارَةِ لَكَ', s, 'أَدَّتْ دَوْرَ الْوَسَاطَةِ عَلَى أَكْمَلِ وَجْهٍ', 'امْتَنَعَتْ عَنِ الْوَسَاطَةِ', "A'dzarat fis-sifarah = ia menunaikan tugas perantaraan sebaik-baiknya (dimaksudkan sebagai sindiran).")
m(2, 'مَا قَصَّرَتْ فِي النِّيَابَةِ عَنْكَ', s, 'لَمْ تُقَصِّرْ فِي الدِّفَاعِ عَنْكَ أَوْ نَقْلِ طَلَبِكَ', 'تَهَاوَنَتْ فِي أَمْرِكَ', "Ia tidak lalai membela dan menyampaikan permintaanmu — dengan nada mengejek.")

SEED = 20261221
REPL = [
    ('<title>Latihan Syarh Ibnu Aqil (Nahwu 5) — Bab 1–10</title>',
     "<title>Latihan Mufradat Risalah — An-Nushush Al-Adabiyyah 4</title>"),
    ('اخْتِبَارُ شَرْحِ ابْنِ عَقِيلٍ', 'اخْتِبَارُ مُفْرَدَاتِ الرَّسَائِلِ'),
    ("Latihan pilihan ganda &middot; Al-Idhafah sampai Af'al at-Tafdhil (Bab 1–10) &middot; Tingkat 5",
     "Latihan makna mufradat &middot; Risalah Jiddiyyah dan Hazliyyah (Ibnu Zaidun) &middot; Semester 5"),
    ('اخْتِبَارِ شَرْحِ ابْنِ عَقِيلٍ', 'اخْتِبَارِ مُفْرَدَاتِ الرَّسَائِلِ'),
    ("'syarhibnuaqil.pengaturan'", "'nushushadabiyyah4.mufradat.pengaturan'"),
]

if __name__ == '__main__':
    build(Q, BAB, OUT, SEED, REPL, {1: 38, 2: 30}, check='--check' in sys.argv)
