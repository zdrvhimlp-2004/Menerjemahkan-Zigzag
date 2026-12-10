# -*- coding: utf-8 -*-
"""Bangun 'Kitab Al Mursyid Al Wafi Fil Arudh (Latihan Bab 1-10)(Hlm 6-131).html' di Semester 5 (Versi 2).
Cakupan: maudhu'at العروض (1) -- مقدمة (تعريفه، نشأته، الحاجة إليه)، تطبيقات على الكتابة العروضية،
الزحافات والعلل، ثم البحور المفردة التفعيلة (الوافر، الكامل، الهزج، الرجز، الرمل، المتقارب، المتدارك)
berdasarkan «المرشد الوافي في العروض والقوافي» (Dr. Muhammad bin Hasan bin Utsman), hlm. 6-131.
Jalankan: python3 tools/latihan_v2/arudh.py [--check]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import V2, build

OUT = os.path.join(V2, 'العروض (1)', 'Kitab Al Mursyid Al Wafi Fil Arudh (Latihan Bab 1-10)(Hlm 6-131).html')

BAB = {
    1: "Muqaddimah: Ta'rif, Nasy'ah, dan Kebutuhan terhadap 'Arudh",
    2: "Penulisan 'Arudhiyyah, Sabab-Watad-Fashilah, dan Taqthi'",
    3: "Zihafat dan 'Ilal",
    4: "Bahr al-Wafir",
    5: "Bahr al-Kamil",
    6: "Bahr al-Hazaj",
    7: "Bahr ar-Rajaz",
    8: "Bahr ar-Ramal",
    9: "Bahr al-Mutaqarib",
    10: "Bahr al-Mutadarik",
}

Q = []
def q(b, t, ok, no, e): Q.append((b, t, ok, no, e))

# ============ 1. مقدمة عن العروض: تعريفه، نشأته، الحاجة إليه ============
q(1, 'الْعَرُوضُ فِي اللُّغَةِ بِمَعْنَى:',
  'النَّاحِيَةِ', 'الْمِيزَانِ',
  "Secara bahasa 'arudh berarti sisi/arah (an-nahiyah), seperti ucapan «أَنْتَ مَعِي فِي عَرُوضٍ لَا تُلَائِمُنِي», yaitu di sisi yang tidak cocok bagiku.")
q(1, 'عِلْمُ الْعَرُوضِ فِي الِاصْطِلَاحِ:',
  'عِلْمٌ يُعْرَفُ بِهِ صَحِيحُ الشِّعْرِ مِنْ فَاسِدِهِ وَمَا يَعْتَرِيهِ مِنْ زِحَافَاتٍ وَعِلَلٍ', 'عِلْمٌ يُعْرَفُ بِهِ أَحْوَالُ أَوَاخِرِ الْكَلِمِ إِعْرَابًا وَبِنَاءً',
  "Definisi dalam kitab: ilmu untuk mengetahui syair yang benar wazannya dari yang rusak, serta zihaf dan 'illah yang menimpanya. Opsi lain adalah definisi ilmu nahwu.")
q(1, 'وَاضِعُ عِلْمِ الْعَرُوضِ هُوَ:',
  'الْخَلِيلُ بْنُ أَحْمَدَ الْفَرَاهِيدِيُّ', 'الْأَخْفَشُ الْأَوْسَطُ',
  "Pencetusnya adalah al-Khalil bin Ahmad al-Farahidi, guru Sibawaih yang tinggal di gubuk (khushsh) di Bashrah. Al-Akhfasy hanya dikaitkan dengan penambahan bahr al-Mutadarik.")
q(1, 'تُوُفِّيَ الْخَلِيلُ بْنُ أَحْمَدَ سَنَةَ:',
  '١٧٤ هـ', '٢١٥ هـ',
  "Al-Khalil wafat tahun 174 H pada usia 74 tahun. Tahun 215 H adalah wafatnya al-Akhfasy al-Ausath.")
q(1, 'حَصَرَ الْخَلِيلُ أَنْغَامَ الشِّعْرِ فِي خَمْسِ دَوَائِرَ، وَخَرَجَ بِـ:',
  'خَمْسَةَ عَشَرَ بَحْرًا', 'سِتَّةَ عَشَرَ بَحْرًا',
  "Al-Khalil menetapkan lima belas bahr. Bahr keenam belas (al-Mutadarik) ditambahkan oleh muridnya al-Akhfasy al-Ausath.")
q(1, 'أَقْرَبُ الْأَقْوَالِ فِي سَبَبِ تَسْمِيَتِهِ عَرُوضًا عِنْدَ الدَّمَامِينِيِّ:',
  'أَنَّ الشِّعْرَ يُعْرَضُ عَلَيْهِ فَمَا وَافَقَهُ صَحَّ وَمَا خَالَفَهُ فَسَدَ', 'أَنَّهُ صَعْبٌ عَلَى دَارِسِهِ فِي أَوَّلِ عَهْدِهِ بِهِ',
  "Ada lima alasan penamaan; ad-Damamini menilai yang paling dekat adalah bahwa syair «di-'ardh-kan» (disodorkan) kepada ilmu ini: yang cocok dinilai benar, yang menyelisihi dinilai rusak.")
q(1, 'قِصَّةُ أَنَّ الْخَلِيلَ سَمِعَ دَقْدَقَةَ مَطَارِقِ الصَّفَّارِينَ فَقَطَّعَ الشِّعْرَ يَرُدُّهَا الْمُؤَلِّفُ بِأَنَّ الْخَلِيلَ:',
  'كَانَ ذَا دِرَايَةٍ بِالنَّغَمِ وَالْإِيقَاعِ حَتَّى أَلَّفَ فِيهِمَا كِتَابَيْنِ', 'لَمْ يَكُنْ لَهُ عِلْمٌ بِالْأَنْغَامِ',
  "Penulis menilai riwayat itu tidak kuat, sebab al-Khalil sudah menguasai nagham dan iqa' dan menulis dua kitab tentangnya, jadi tidak perlu bunyi palu pandai besi untuk menemukan taqthi'.")
q(1, 'مِنْ فَوَائِدِ عِلْمِ الْعَرُوضِ:',
  'تَمْيِيزُ الشِّعْرِ مِنْ غَيْرِهِ كَالسَّجْعِ وَأَمْنُ اخْتِلَاطِ الْبُحُورِ', 'مَعْرِفَةُ إِعْرَابِ الشِّعْرِ وَأَوَاخِرِ كَلِمَاتِهِ',
  "Faedahnya: mengenal syair yang sahih dari yang rusak, terhindar dari tercampurnya bahr-bahr bagi penyair muwallad, dan membedakan syair dari selainnya seperti saj'.")
q(1, 'قَوْلُهُ تَعَالَى: ﴿لَنْ تَنَالُوا الْبِرَّ حَتَّى تُنْفِقُوا مِمَّا تُحِبُّونَ﴾ وَزْنُهُ اتِّفَاقًا مَجْزُوءُ الرَّمَلِ الْمُسَبَّغِ، فَهُوَ:',
  'لَيْسَ شِعْرًا لِعَدَمِ الْقَصْدِ', 'شِعْرٌ لِأَنَّهُ كَلَامٌ مَوْزُونٌ',
  "Syair adalah «كَلَامٌ مَوْزُونٌ قَصْدًا». Kata «قَصْدًا» mengeluarkan ucapan yang wazannya kebetulan sama, seperti ayat ini dan sabda Nabi ﷺ «هَلْ أَنْتِ إِلَّا إِصْبَعٌ دَمِيتِ»; Al-Qur'an mustahil bersifat syair (QS. Yasin: 69).")
q(1, 'قَالَ الْمُؤَلِّفُ فِي الرَّدِّ عَلَى مَنْ زَعَمَ أَنَّ الْعَرُوضَ لَا جَدْوَى لَهُ:',
  'مَا الْعَرُوضُ لِلشِّعْرِ إِلَّا كَالنَّحْوِ لِلْكَلَامِ', 'مَا الْعَرُوضُ لِلشِّعْرِ إِلَّا كَالطِّبِّ لِلْأَجْسَامِ',
  "Perumpamaan dalam kitab: 'arudh bagi syair ibarat nahwu bagi ucapan. Melampaui batas nahwu disebut lahn; melampaui wazan Arab dianggap menyimpang dari wazan mereka.")
q(1, 'ذَمَّ الْجَاحِظُ عِلْمَ الْعَرُوضِ ثُمَّ:',
  'مَدَحَهُ لِيُظْهِرَ قُدْرَتَهُ عَلَى جَمْعِ الْمَدْحِ وَالذَّمِّ فِي شَيْءٍ وَاحِدٍ', 'لَمْ يَذْكُرْهُ بَعْدَ ذَلِكَ',
  "Menurut kitab, al-Jahizh mencela 'arudh («عِلْمٌ مُوَلَّدٌ وَأَدَبٌ مُسْتَبْرَدٌ») lalu memujinya sebagai «عِلْمُ الشِّعْرِ وَمِعْيَارُهُ» untuk menunjukkan kemampuannya menggabungkan pujian dan celaan.")
q(1, 'حُكْمُ الِاقْتِبَاسِ مِنْ كَلَامِ اللَّهِ تَعَالَى فِي الشِّعْرِ:',
  'يَجُوزُ إِنْ لَمْ يَشْتَمِلْ عَلَى سُوءِ أَدَبٍ وَإِلَّا فَحَرَامٌ', 'يَحْرُمُ مُطْلَقًا',
  "Iqtibas Al-Qur'an dan hadits boleh bila tidak mengandung adab yang buruk; bila ada, haram (contoh yang dicela: bait Abu Nuwas yang menyelipkan «لَنْ تَنَالُوا الْبِرَّ...»).")
q(1, 'مِنَ الْبُحُورِ الَّتِي يَصِحُّ فِي ضَرْبٍ مِنْهَا إِطْلَاقُ الْمُقَيَّدِ مَعَ سَلَامَةِ الْوَزْنِ:',
  'الْكَامِلُ وَالرَّمَلُ وَالْمُتَقَارِبُ', 'الطَّوِيلُ وَالْبَسِيطُ وَالْوَافِرُ',
  "Dari 63 dharb menurut al-Khalil, hanya tiga dharb yang boleh dimutlakkan (misalnya «وَلَا الْكَبِيرَا»), masing-masing di Kamil, Ramal, dan Mutaqarib. Selain itu, mengubah muqayyad menjadi mutlak (atau sebaliknya) merusak wazan.")
q(1, 'عَدَدُ أَضْرُبِ الشِّعْرِ الْعَرَبِيِّ عِنْدَ الْخَلِيلِ:',
  'ثَلَاثَةٌ وَسِتُّونَ', 'ثَلَاثَةٌ وَخَمْسُونَ',
  "Kitab menyebut syair Arab memiliki 63 dharb menurut al-Khalil.")

# ============ 2. تطبيقات على الكتابة العروضية ============
q(2, 'قَاعِدَتَا الْكِتَابَةِ الْعَرُوضِيَّةِ هُمَا:',
  'كُلُّ مَا يُلْفَظُ يُكْتَبُ، وَكُلُّ مَا لَا يُنْطَقُ لَا يُكْتَبُ', 'كُلُّ مَا يُكْتَبُ يُلْفَظُ، وَكُلُّ مَا لَا يُكْتَبُ لَا يُنْطَقُ',
  "Penulisan 'arudhiyyah adalah menulis syair sebagaimana dilafalkan: apa yang diucapkan ditulis walau tidak tertulis, dan apa yang tidak diucapkan tidak ditulis walau tertulis.")
q(2, 'الْحَرْفُ الْمُشَدَّدُ يُكْتَبُ عَرُوضِيًّا:',
  'حَرْفَيْنِ: الْأَوَّلُ سَاكِنٌ وَالثَّانِي مُتَحَرِّكٌ، مِثْلُ «شَدَّ» ← «شَدْدَ»', 'حَرْفًا وَاحِدًا مُتَحَرِّكًا',
  "Huruf bertasydid dihitung dua huruf: yang pertama sukun, yang kedua berharakat.")
q(2, 'التَّنْوِينُ يُكْتَبُ عَرُوضِيًّا:',
  'نُونًا سَاكِنَةً، مِثْلُ «جَبَلٌ» ← «جَبَلُنْ»', 'حَرْفَ مَدٍّ مِنْ جِنْسِ الْحَرَكَةِ',
  "Tanwin ditulis nun sukun karena diucapkan, misalnya «جَبَلُنْ».")
q(2, 'تُكْتَبُ «آمَنَ» فِي الْكِتَابَةِ الْعَرُوضِيَّةِ:',
  'أَأْمَنَ', 'أَمَنَ',
  "Mad ditulis hamzah lalu alif: «آمَنَ» menjadi «أَأْمَنَ».")
q(2, 'الْأَلِفُ الَّتِي تُنْطَقُ وَلَا تُكْتَبُ فِي «هَذَا» وَ«هَؤُلَاءِ» وَ«الرَّحْمَنِ»:',
  'تُثْبَتُ فِي الْكِتَابَةِ الْعَرُوضِيَّةِ فَتُكْتَبُ هَاذَا وَهَاؤُلَاءِ وَأَرْرَحْمَانُ', 'تُحْذَفُ فِي الْكِتَابَةِ الْعَرُوضِيَّةِ',
  "Alif yang diucapkan tetapi tidak ditulis dalam ejaan biasa ditulis dalam kitabah 'arudhiyyah; alif lam syamsiyyah pun diucapkan dengan huruf yang di-idghamkan («أَرْرَحْمَانُ»).")
q(2, 'إِذَا أُشْبِعَتْ هَاءُ الضَّمِيرِ فِي «بِهِ» تُكْتَبُ:',
  'بِهِي', 'بِهِو',
  "Ha dhamir ghaib yang diisyba' ditulis dengan huruf yang sejenis harakat sebelumnya: «لَهُ» menjadi «لَهُو», «بِهِ» menjadi «بِهِي».")
q(2, 'هَاءُ «أُعَلِّمُهُ الرِّمَايَةَ» لَا تُشْبَعُ لِأَنَّ:',
  'بَعْدَهَا سَاكِنًا', 'قَبْلَهَا حَرْفًا مُشَدَّدًا',
  "Ha dhamir tidak diisyba' apabila setelahnya ada huruf sukun (di sini lam ta'rif pada «الرِّمَايَةَ»).")
q(2, 'حُرُوفُ الْإِطْلَاقِ الْمُتَوَلِّدَةُ مِنْ حَرَكَةِ آخِرِ الصَّدْرِ وَالْعَجُزِ هِيَ:',
  'الْفَتْحَةُ أَلِفٌ، وَالضَّمَّةُ وَاوٌ، وَالْكَسْرَةُ يَاءٌ', 'الْفَتْحَةُ وَاوٌ، وَالضَّمَّةُ أَلِفٌ، وَالْكَسْرَةُ يَاءٌ',
  "Contoh: «أَتَاكَا» (alif), «الشَّبَابُو» (waw), «الزُّجَاجِي» (ya).")
q(2, 'تُكْتَبُ «فَانْطَلَقَ» عَرُوضِيًّا:',
  'فَنْطَلَقَ', 'فَانْطَلَقَ',
  "Hamzah washl yang tidak diucapkan dihapus: «فَانْطَلَقَ» menjadi «فَنْطَلَقَ». Pada «أَلْ» qamariyyah cukup alif-nya yang dihapus: «طَلَعَلْ قَمَرُ».")
q(2, 'تُكْتَبُ «فِي الْبَحْرِ مَشَى الْفَتَى» عَرُوضِيًّا:',
  'فَلْبَحْرِ مَشَلْ فَتَى', 'فِيلْ بَحْرِ مَشَى لْفَتَى',
  "Alif, waw, atau ya sukun di akhir kata dihapus bila diikuti huruf sukun, sehingga «فِي» dan «مَشَى» tidak ditulis huruf madnya.")
q(2, 'فِي التَّقْطِيعِ يُرْمَزُ لِلْمُتَحَرِّكِ بِـ(|) وَلِلسَّاكِنِ بِـ:',
  '(o)', '(||)',
  "Setelah penulisan 'arudhiyyah, harakat diberi tanda garis miring (|) dan sukun diberi (o); lalu tafa'il yang sesuai diletakkan di bawahnya (ini disebut taf'il al-bait).")
q(2, 'السَّبَبُ الْخَفِيفُ:',
  'حَرَكَةٌ فَسُكُونٌ، مِثْلُ «هَلْ» وَ«بَلْ»', 'حَرَكَتَانِ، مِثْلُ «لِمَ» وَ«بِكَ»',
  "Sabab khafif = mutaharrik + sakin (/o). Sabab tsaqil = dua mutaharrik (//), seperti «لَكَ» dan «لِمَ».")
q(2, 'الْوَتِدُ الْمَفْرُوقُ:',
  'مُتَحَرِّكَانِ بَيْنَهُمَا سَاكِنٌ (/o/)، مِثْلُ «قَالَ» وَ«بَاعَ»', 'مُتَحَرِّكَانِ فَسَاكِنٌ (//o)، مِثْلُ «نَعَمْ» وَ«غَزَا»',
  "Watad majmu' = //o (نَعَمْ). Watad mafruq = /o/ karena huruf sukun memisahkan dua mutaharrik (قَالَ).")
q(2, 'الْفَاصِلَةُ الصُّغْرَى:',
  'ثَلَاثُ حَرَكَاتٍ بَعْدَهَا سَاكِنٌ، مِثْلُ «جَبَلٌ»', 'أَرْبَعُ حَرَكَاتٍ بَعْدَهَا سَاكِنٌ، مِثْلُ «نَصَرَهُمْ»',
  "Fashilah sughra = ///o, sedangkan fashilah kubra = ////o. Dalam syair tidak boleh ada lebih dari empat harakat berturut-turut.")
q(2, 'أَحْرُفُ التَّقْطِيعِ الْعَشَرَةُ يَجْمَعُهَا:',
  'لَمَعَتْ سُيُوفُنَا', 'سَأَلْتُمُونِيهَا',
  "Huruf taqthi' adalah فاء، عين، لام ditambah tujuh huruf tambahan (ا ي و س ت ن م) yang terhimpun dalam «لَمَعَتْ سُيُوفُنَا».")
q(2, 'التَّفَاعِيلُ الْعَشَرَةُ: الْخُمَاسِيَّةُ مِنْهَا:',
  'فَعُولُنْ وَفَاعِلُنْ', 'فَاعِلَاتُنْ وَمُسْتَفْعِلُنْ',
  "Sepuluh tafa'il: dua khumasiyyah (فعولن، فاعلن) dan delapan subu'iyyah.")
q(2, 'التَّفَاعِيلُ الْأُصُولُ (مَا بَدَأَ بِوَتِدٍ) هِيَ:',
  'فَعُولُنْ وَمَفَاعِيلُنْ وَمُفَاعَلَتُنْ وَفَاعِ لَاتُنْ', 'فَاعِلُنْ وَمُسْتَفْعِلُنْ وَفَاعِلَاتُنْ وَمُتَفَاعِلُنْ',
  "Empat ushul diawali watad; enam furu' diawali sabab (فاعلن، مستفعلن، فاعلاتن، متفاعلن، مفعولات، مستفع لن).")
q(2, 'تَقْطِيعُ شَطْرِ «إِلَهِي لَئِنْ أَقْصَيْتَنِي أَوْ طَرَدْتَنِي» (مِنَ الطَّوِيلِ):',
  'فَعُولُنْ مَفَاعِيلُنْ فَعُولُنْ مَفَاعِلُنْ', 'مُفَاعَلَتُنْ مُفَاعَلَتُنْ فَعُولُنْ',
  "Contoh taqthi' dalam kitab: setelah ditulis «إِلَاهِي لَئِنْ أَقْصَيْتَنِي أَوْ طَرَدْتَنِي» wazannya فعولن مفاعيلن فعولن مفاعلن (bahr Thawil).")
q(2, 'الضَّرْبُ هُوَ:',
  'التَّفْعِيلَةُ الْأَخِيرَةُ مِنَ الْعَجُزِ وَهُوَ مُذَكَّرٌ', 'التَّفْعِيلَةُ الْأَخِيرَةُ مِنَ الصَّدْرِ وَهُوَ مُؤَنَّثٌ',
  "Tafilah terakhir dari shadr = 'arudh (muannats); tafilah terakhir dari 'ajuz = dharb (mudzakkar); selain keduanya disebut hasywu.")
q(2, 'الْبَيْتُ الْمَجْزُوءُ:',
  'مَا حُذِفَتْ تَفْعِيلَةُ عَرُوضِهِ وَضَرْبِهِ', 'مَا حُذِفَ نِصْفُهُ وَبَقِيَ نِصْفُهُ',
  "Majzu' = dibuang satu tafilah dari akhir shadr dan satu dari akhir 'ajuz. Yang dibuang separuh disebut masythur.")
q(2, 'الْبَيْتُ الْمَنْهُوكُ:',
  'مَا حُذِفَ ثُلُثَاهُ وَبَقِيَ ثُلُثُهُ', 'مَا حُذِفَ ثُلُثُهُ وَبَقِيَ ثُلُثَاهُ',
  "Manhuk: dua pertiga dibuang, tersisa dua tafilah (contoh: «يَا غَافِلًا مَا أَغْفَلَكْ» = مستفعلن مستفعلن).")
q(2, 'الْبَيْتُ الْمُدَوَّرُ:',
  'مَا اشْتَرَكَ شَطْرَاهُ فِي كَلِمَةٍ', 'مَا اتَّفَقَ شَطْرَاهُ فِي الْقَافِيَةِ',
  "Mudawwar: kedua syathr berbagi satu kata, seperti «زُلْفَى إِلَى اللَّ / هِ ...».")

# ============ 3. الزحافات والعلل ============
q(3, 'الزِّحَافُ فِي الِاصْطِلَاحِ تَغْيِيرٌ يَطْرَأُ عَلَى:',
  'ثَوَانِي الْأَسْبَابِ دُونَ الْأَوْتَادِ', 'الْأَسْبَابِ وَالْأَوْتَادِ مَعًا',
  "Zihaf hanya menimpa huruf kedua dari sabab, tidak pada watad.")
q(3, 'الزِّحَافُ غَيْرُ لَازِمٍ، بِمَعْنَى:',
  'أَنَّ دُخُولَهُ فِي بَيْتٍ لَا يَسْتَلْزِمُ دُخُولَهُ فِي بَقِيَّةِ الْأَبْيَاتِ', 'أَنَّهُ يَلْزَمُ كُلَّ أَبْيَاتِ الْقَصِيدَةِ',
  "Zihaf tidak lazim (umumnya). Itulah sebabnya ia berbeda dengan 'illah.")
q(3, 'عَدَدُ أَنْوَاعِ الزِّحَافِ الْمُفْرَدِ وَالْمُزْدَوِجِ عَلَى التَّرْتِيبِ:',
  'ثَمَانِيَةٌ وَأَرْبَعَةٌ', 'أَرْبَعَةٌ وَثَمَانِيَةٌ',
  "Zihaf mufrad ada 8 (khabn, idhmar, waqsh, thayy, qabdh, 'aql, 'ashb, kaff); zihaf muzdawij/murakkab ada 4 (khabl, khazl, syakl, naqsh).")
q(3, 'الْخَبْنُ هُوَ:',
  'حَذْفُ الثَّانِي السَّاكِنِ، مِثْلُ مُسْتَفْعِلُنْ ← مُتَفْعِلُنْ', 'حَذْفُ الرَّابِعِ السَّاكِنِ، مِثْلُ مُسْتَفْعِلُنْ ← مُسْتَعِلُنْ',
  "Khabn = menghapus huruf kedua yang sukun. Menghapus huruf keempat yang sukun adalah thayy.")
q(3, 'تَسْكِينُ الثَّانِي الْمُتَحَرِّكِ مِنْ «مُتَفَاعِلُنْ» لِتَصِيرَ «مُتْفَاعِلُنْ» يُسَمَّى:',
  'الْإِضْمَارَ', 'الْعَصْبَ',
  "Idhmar = taskin huruf kedua yang berharakat. 'Ashb adalah taskin huruf kelima (pada مُفَاعَلَتُنْ).")
q(3, 'حَذْفُ الثَّانِي الْمُتَحَرِّكِ مِنْ «مُتَفَاعِلُنْ» لِتَصِيرَ «مُفَاعِلُنْ» يُسَمَّى:',
  'الْوَقْصَ', 'الْعَقْلَ',
  "Waqsh = menghapus huruf kedua yang berharakat. 'Aql = menghapus huruf kelima yang berharakat (مُفَاعَلَتُنْ ← مُفَاعَتُنْ).")
q(3, 'الْقَبْضُ هُوَ:',
  'حَذْفُ الْخَامِسِ السَّاكِنِ، مِثْلُ مَفَاعِيلُنْ ← مَفَاعِلُنْ', 'حَذْفُ السَّابِعِ السَّاكِنِ، مِثْلُ مَفَاعِيلُنْ ← مَفَاعِيلُ',
  "Qabdh = menghapus huruf kelima sukun; menghapus huruf ketujuh sukun adalah kaff.")
q(3, 'تَصِيرُ «مُفَاعَلَتُنْ» بِالْعَقْلِ:',
  'مُفَاعَتُنْ', 'مُفَاعَلْتُنْ',
  "'Aql = menghapus huruf kelima yang berharakat (lam), jadi «مُفَاعَتُنْ». Bila hanya disukunkan menjadi «مُفَاعَلْتُنْ» (itulah 'ashb).")
q(3, 'تَصِيرُ «فَاعِلَاتُنْ» بِالْكَفِّ:',
  'فَاعِلَاتُ', 'فَعِلَاتُنْ',
  "Kaff menghapus nun (huruf ketujuh sukun): «فَاعِلَاتُ». «فَعِلَاتُنْ» adalah hasil khabn.")
q(3, 'الْخَبْلُ مِنَ الزِّحَافِ الْمُزْدَوِجِ وَهُوَ اجْتِمَاعُ:',
  'الْخَبْنِ وَالطَّيِّ', 'الْإِضْمَارِ وَالطَّيِّ',
  "Khabl = khabn + thayy (مُسْتَفْعِلُنْ ← مُتَعِلُنْ). Khazl = idhmar + thayy.")
q(3, 'الْخَزْلُ هُوَ اجْتِمَاعُ الْإِضْمَارِ مَعَ:',
  'الطَّيِّ، مِثْلُ مُتَفَاعِلُنْ ← مُتْفَعِلُنْ', 'الْكَفِّ، مِثْلُ فَاعِلَاتُنْ ← فَاعِلَاتُ',
  "Khazl = idhmar + thayy sehingga «مُتَفَاعِلُنْ» menjadi «مُتْفَعِلُنْ».")
q(3, 'الشَّكْلُ هُوَ اجْتِمَاعُ الْخَبْنِ مَعَ:',
  'الْكَفِّ، مِثْلُ فَاعِلَاتُنْ ← فَعِلَاتُ', 'الْعَصْبِ، مِثْلُ مُفَاعَلَتُنْ ← مُفَاعَلْتُ',
  "Syakl = khabn + kaff. Adapun 'ashb + kaff dinamai naqsh.")
q(3, 'النَّقْصُ (مِنَ الزِّحَافِ الْمُزْدَوِجِ) هُوَ اجْتِمَاعُ:',
  'الْعَصْبِ وَالْكَفِّ فَتَصِيرُ «مُفَاعَلَتُنْ» «مُفَاعَلْتُ»', 'الْخَبْنِ وَالْكَفِّ فَتَصِيرُ «فَاعِلَاتُنْ» «فَعِلَاتُ»',
  "Naqsh = 'ashb + kaff (mufa'alatun menjadi mufa'altu).")
q(3, 'سُمِّيَتِ الْعِلَّةُ بِذَلِكَ لِأَنَّهَا:',
  'إِذَا دَخَلَتِ التَّفْعِيلَةَ أَمْرَضَتْهَا وَأَضْعَفَتْهَا فَصَارَتْ كَالرَّجُلِ الْعَلِيلِ', 'تُسْرِعُ بِالنُّطْقِ بِالتَّفْعِيلَةِ',
  "'Illah secara bahasa = penyakit. Adapun «الزِّحَافُ» secara bahasa berarti isra' (bergegas).")
q(3, 'الْعِلَّةُ تَدْخُلُ:',
  'الْأَسْبَابَ وَالْأَوْتَادَ فِي الْعَرُوضِ وَالضَّرْبِ فَقَطْ', 'ثَوَانِيَ الْأَسْبَابِ فِي الْحَشْوِ وَالْعَرُوضِ وَالضَّرْبِ',
  "'Illah menimpa sabab dan watad, dan hanya di 'arudh dan dharb; sedangkan zihaf masuk hasywu, 'arudh, dan dharb.")
q(3, 'عِلَلُ الزِّيَادَةِ ثَلَاثٌ هِيَ:',
  'التَّرْفِيلُ وَالتَّذْيِيلُ وَالتَّسْبِيغُ', 'الْحَذْفُ وَالْقَطْفُ وَالْبَتْرُ',
  "'Illah ziyadah: tarfil, tadzyil, tasbigh. Hadzf, qath', batr, dan lainnya adalah 'illah naqsh (pengurangan).")
q(3, 'التَّرْفِيلُ هُوَ:',
  'زِيَادَةُ سَبَبٍ خَفِيفٍ عَلَى مَا آخِرُهُ وَتِدٌ مَجْمُوعٌ', 'زِيَادَةُ سَاكِنٍ عَلَى مَا آخِرُهُ سَبَبٌ خَفِيفٌ',
  "Tarfil: menambah sabab khafif pada tafilah yang berakhir watad majmu' (مُتَفَاعِلُنْ ← مُتَفَاعِلَاتُنْ). Menambah sakin pada yang berakhir sabab khafif adalah tasbigh.")
q(3, 'التَّذْيِيلُ هُوَ:',
  'زِيَادَةُ سَاكِنٍ عَلَى مَا آخِرُهُ وَتِدٌ مَجْمُوعٌ، مِثْلُ فَاعِلُنْ ← فَاعِلَانْ', 'زِيَادَةُ سَبَبٍ خَفِيفٍ عَلَى مَا آخِرُهُ وَتِدٌ مَجْمُوعٌ',
  "Tadzyil: menambah satu huruf sukun pada tafilah yang berakhir watad majmu' (مُتَفَاعِلُنْ ← مُتَفَاعِلَانْ).")
q(3, 'التَّسْبِيغُ هُوَ:',
  'زِيَادَةُ سَاكِنٍ عَلَى مَا آخِرُهُ سَبَبٌ خَفِيفٌ، مِثْلُ فَاعِلَاتُنْ ← فَاعِلَاتَانْ', 'زِيَادَةُ سَبَبٍ خَفِيفٍ عَلَى مَا آخِرُهُ وَتِدٌ مَجْمُوعٌ',
  "Tasbigh: menambah huruf sukun pada tafilah yang berakhir sabab khafif; terjadi pada dharb majzu' Ramal.")
q(3, 'الْحَذْفُ (كَعِلَّةِ نَقْصٍ) هُوَ:',
  'إِسْقَاطُ سَبَبٍ خَفِيفٍ مِنْ آخِرِ التَّفْعِيلَةِ، مِثْلُ فَعُولُنْ ← فَعُو', 'إِسْقَاطُ وَتِدٍ مَجْمُوعٍ مِنْ آخِرِهَا',
  "Hadzf = menggugurkan sabab khafif di akhir tafilah. Menggugurkan watad majmu' di akhir disebut hadzadz.")
q(3, 'الْحَذَذُ هُوَ:',
  'حَذْفُ الْوَتِدِ الْمَجْمُوعِ مِنْ آخِرِ التَّفْعِيلَةِ، مِثْلُ مُتَفَاعِلُنْ ← مُتَفَا', 'حَذْفُ الْوَتِدِ الْمَفْرُوقِ مِنْ آخِرِهَا',
  "Hadzadz: menghapus watad majmu' dari akhir (مُتَفَاعِلُنْ ← مُتَفَا, dinaqal ke فَعِلُنْ). Menghapus watad mafruq dinamai shalm.")
q(3, 'الْقَصْرُ هُوَ:',
  'حَذْفُ سَاكِنِ السَّبَبِ الْخَفِيفِ وَإِسْكَانُ مَا قَبْلَهُ، مِثْلُ فَعُولُنْ ← فَعُولْ', 'حَذْفُ سَاكِنِ الْوَتِدِ الْمَجْمُوعِ وَإِسْكَانُ مَا قَبْلَهُ',
  "Qashr terjadi pada sabab khafif; qath' terjadi pada watad majmu'. Karena itu qath' tidak terjadi pada sabab, dan qashr tidak terjadi pada watad.")
q(3, 'الْقَطْعُ هُوَ:',
  'حَذْفُ سَاكِنِ الْوَتِدِ الْمَجْمُوعِ وَإِسْكَانُ مَا قَبْلَهُ، مِثْلُ فَاعِلُنْ ← فَاعِلْ', 'حَذْفُ سَاكِنِ السَّبَبِ الْخَفِيفِ وَإِسْكَانُ مَا قَبْلَهُ',
  "Qath': menghapus sakin watad majmu' dan menyukunkan huruf sebelumnya (فَاعِلُنْ ← فَاعِلْ, dinaqal ke فَعْلُنْ).")
q(3, 'الْعِلَلُ الْجَارِيَةُ مَجْرَى الزِّحَافِ أَرْبَعٌ هِيَ:',
  'التَّشْعِيثُ وَالْحَذْفُ (فِي عَرُوضِ الْمُتَقَارِبِ التَّامِّ) وَالْخَرْمُ وَالْخَزْمُ', 'الْقَطْفُ وَالْحَذَذُ وَالصَّلْمُ وَالْكَشْفُ',
  "'Illah jariyah majra az-zihaf tidak lazim: tasy'its, hadzf (pada 'arudh Mutaqarib tam), kharm, dan khazm.")
q(3, 'التَّشْعِيثُ هُوَ:',
  'حَذْفُ أَوَّلِ الْوَتِدِ الْمَجْمُوعِ مِنْ «فَاعِلَاتُنْ» فَتَصِيرُ «فَالَاتُنْ» وَتُنْقَلُ إِلَى «مَفْعُولُنْ»', 'حَذْفُ آخِرِ الْوَتِدِ الْمَجْمُوعِ مِنْ «فَاعِلَاتُنْ»',
  "Tasy'its menggugurkan huruf pertama watad majmu' pada «فَاعِلَاتُنْ», yaitu huruf 'ain, sehingga menjadi «فَالَاتُنْ» (dinaqal ke مَفْعُولُنْ).")
q(3, 'الْخَرْمُ هُوَ:',
  'إِسْقَاطُ أَوَّلِ الْوَتِدِ الْمَجْمُوعِ فِي صَدْرِ الشَّطْرِ الْأَوَّلِ', 'إِسْقَاطُ آخِرِ الْوَتِدِ فِي ضَرْبِ الْبَيْتِ',
  "Kharm menggugurkan huruf pertama dari watad majmu' di awal syathr pertama; namanya berbeda menurut tafilahnya (tsalm, tsarm, kharm, syatr, kharb, 'aqsh, qashm, jamam).")
q(3, 'الْخَزْمُ هُوَ:',
  'زِيَادَةُ حَرْفٍ إِلَى أَرْبَعَةِ أَحْرُفٍ فِي أَوَّلِ الصَّدْرِ غَالِبًا', 'حَذْفُ حَرْفٍ إِلَى أَرْبَعَةِ أَحْرُفٍ مِنْ أَوَّلِ الصَّدْرِ',
  "Khazm adalah penambahan 1 sampai 4 huruf di awal syair yang kalau dibuang wazan tetap lurus (contoh: «[أ] قَذًى بِعَيْنَيْكِ»). Kebalikannya, yang membuang, adalah kharm.")
q(3, 'مِنْ فُرُوقِ الزِّحَافِ وَالْعِلَّةِ:',
  'الزِّحَافُ يَدْخُلُ الْحَشْوَ وَالْعَرُوضَ وَالضَّرْبَ وَالْعِلَّةُ تَدْخُلُ الْعَرُوضَ وَالضَّرْبَ فَقَطْ', 'الزِّحَافُ يَخْتَصُّ بِالضَّرْبِ وَالْعِلَّةُ تَدْخُلُ الْحَشْوَ',
  "Empat perbedaan dalam kitab: zihaf khusus sabab, 'illah masuk sabab dan watad; zihaf masuk hasywu, 'arudh, dharb, 'illah hanya 'arudh dan dharb; zihaf umumnya tidak lazim, 'illah umumnya lazim; ada yang qabih/wajib/hasan di keduanya.")
q(3, 'مِنَ الزِّحَافِ الْحَسَنِ، وَمِنَ الْقَبِيحِ عَلَى التَّرْتِيبِ:',
  'الْخَبْنُ، وَالزِّحَافُ الْمُزْدَوِجُ', 'الزِّحَافُ الْمُزْدَوِجُ، وَالْخَبْنُ',
  "Dalam kitab: zihaf ada yang qabih seperti muzdawij, yang wajib seperti qabdh (pada 'arudh Thawil), dan yang hasan seperti khabn.")

# ============ 4. بحر الوافر ============
q(4, 'وَزْنُ الْوَافِرِ فِي دَائِرَتِهِ:',
  'مُفَاعَلَتُنْ سِتَّ مَرَّاتٍ', 'مُتَفَاعِلُنْ سِتَّ مَرَّاتٍ',
  "Dasar bahr Wafir: مفاعلتن ×6. Wazan yang lazim dipakai: مفاعلتن مفاعلتن فعولن (dua kali).")
q(4, 'سُمِّيَ الْوَافِرُ وَافِرًا لِـ:',
  'كَثْرَةِ الْحَرَكَاتِ فِي تَفْعِيلَاتِهِ وَوَفْرَتِهَا', 'كَثْرَةِ السَّوَاكِنِ فِي تَفْعِيلَاتِهِ',
  "Tidak ada tafilah yang harakatnya lebih banyak dari «مُفَاعَلَتُنْ» (5 harakat), karena itu dinamai Wafir (melimpah).")
q(4, 'ضَابِطُ الْوَافِرِ (مِفْتَاحُهُ):',
  'بُحُورُ الشِّعْرِ وَافِرُهَا جَمِيلُ', 'فِي أَبْحُرِ الْأَرْجَازِ بَحْرٌ يَسْهُلُ',
  "«بُحُورُ الشِّعْرِ وَافِرُهَا جَمِيلُ = مُفَاعَلَتُنْ مُفَاعَلَتُنْ فَعُولُنْ». Opsi kedua adalah kunci bahr Rajaz.")
q(4, 'لِلْوَافِرِ:',
  'عَرُوضَانِ وَثَلَاثَةُ أَضْرُبٍ', 'ثَلَاثُ أَعَارِيضَ وَتِسْعَةُ أَضْرُبٍ',
  "Wafir: dua 'arudh (maqthufah, majzu'ah shahihah) dan tiga dharb. Tiga 'arudh dan sembilan dharb adalah milik Kamil.")
q(4, 'لَا يُسْتَعْمَلُ الْوَافِرُ تَامًّا، وَإِنَّمَا يَأْتِي:',
  'مَقْطُوفًا أَوْ مَجْزُوءًا', 'مَجْزُوءًا مَنْهُوكًا',
  "Wafir tidak datang tam secara asal; 'arudh pertama maqthufah (dengan dharb maqthuf) dan 'arudh kedua majzu'ah shahihah.")
q(4, 'الْقَطْفُ فِي الْوَافِرِ هُوَ:',
  'اجْتِمَاعُ الْعَصْبِ مَعَ الْحَذْفِ فَتَصِيرُ «مُفَاعَلَتُنْ» ← «مُفَاعَلْ» وَتُنْقَلُ إِلَى «فَعُولُنْ»', 'اجْتِمَاعُ الْعَصْبِ مَعَ الْكَفِّ فَتَصِيرُ «مُفَاعَلْتُ»',
  "Qathf = 'ashb + hadzf. Sedangkan 'ashb + kaff dinamai naqsh (zihaf muzdawij).")
q(4, 'ضَرْبَا الْعَرُوضِ الْمَجْزُوءَةِ الصَّحِيحَةِ فِي الْوَافِرِ:',
  'صَحِيحٌ وَمَعْصُوبٌ', 'صَحِيحٌ وَمَقْطُوفٌ',
  "Pada Wafir majzu' 'arudh shahihah, dharb-nya shahih atau ma'shub (مُفَاعَلْتُنْ ← dinaqal ke مَفَاعِيلُنْ).")
q(4, 'تَقْطِيعُ «إِذَا ذَهَبَ الْعِتَابُ فَلَيْسَ وُدٌّ» (الشَّطْرُ الْأَوَّلُ):',
  'مُفَاعَلَتُنْ مُفَاعَلَتُنْ فَعُولُنْ', 'مُتَفَاعِلُنْ مُتَفَاعِلُنْ مُتَفَاعِلُنْ',
  "Bait ini dalam kitab dicontohkan sebagai Wafir dengan 'arudh dan dharb maqthuf (مُفَاعَلْ ← فَعُولُنْ).")
q(4, 'الْبَيْتُ «هِيَ الدُّنْيَا إِذَا كَمُلَتْ / وَتَمَّ سُرُورُهَا خَذَلَتْ» مِنْ:',
  'مَجْزُوءِ الْوَافِرِ بِعَرُوضٍ وَضَرْبٍ صَحِيحَيْنِ', 'مَجْزُوءِ الْكَامِلِ',
  "Kitab menyebutnya contoh 'arudh majzu'ah shahihah dengan dharb shahih: مفاعلتن مفاعلتن // مفاعلتن مفاعلتن.")
q(4, 'الْبَيْتُ «أُعَاتِبُهَا وَآمُرُهَا / فَتُغْضِبُنِي وَتَعْصِينِي» ضَرْبُهُ:',
  'مَعْصُوبٌ «مُفَاعَلْتُنْ» وَتُنْقَلُ إِلَى «مَفَاعِيلُنْ»', 'مَقْطُوفٌ «مُفَاعَلْ»',
  "Contoh kitab untuk 'arudh majzu'ah shahihah dengan dharb ma'shub: «وَتَعْصِينِي» setara مفاعيلن.")
q(4, 'الْخَرْمُ فِي «مُفَاعَلَتُنْ» الْمَعْصُوبَةِ فِي الْوَافِرِ يُسَمَّى:',
  'قَصْمًا', 'عَقْصًا',
  "Pada Wafir: kharm pada mufa'alatun al-manqushah = 'aqsh, pada al-ma'shubah = qashm, pada al-ma'qulah = jamam.")
q(4, 'هَذَا الْبَحْرُ فِي الشِّعْرِ الْعَرَبِيِّ:',
  'كَثِيرُ الْوُقُوعِ قَدِيمًا وَحَدِيثًا', 'قَلِيلٌ نَادِرٌ',
  "Kitab menegaskan Wafir sangat sering dipakai dalam syair Arab klasik dan modern.")

# ============ 5. بحر الكامل ============
q(5, 'وَزْنُ الْكَامِلِ فِي دَائِرَتِهِ:',
  'مُتَفَاعِلُنْ سِتَّ مَرَّاتٍ', 'مُسْتَفْعِلُنْ سِتَّ مَرَّاتٍ',
  "Dasar bahr Kamil: متفاعلن ×6.")
q(5, 'سُمِّيَ الْكَامِلُ كَامِلًا لِكَمَالِهِ فِي الْحَرَكَاتِ؛ إِذْ يَشْتَمِلُ بَيْتُهُ التَّامُّ عَلَى:',
  'ثَلَاثِينَ حَرَكَةً', 'أَرْبَعِينَ حَرَكَةً',
  "Tiap «مُتَفَاعِلُنْ» punya lima harakat; enam tafilah berarti 30 harakat, tidak ada bahr lain yang demikian. Wafir sebenarnya sama, tetapi tidak pernah datang tam.")
q(5, 'مِفْتَاحُ الْكَامِلِ:',
  'جَمَعَ الْجَمَالَ مِنَ الْبُحُورِ الْكَامِلُ', 'رَمَلُ الْأَبْحُرِ تَرْوِيهِ الثِّقَاتُ',
  "Kunci Kamil: «جَمَعَ الْجَمَالَ مِنَ الْبُحُورِ الْكَامِلُ».")
q(5, 'لِلْكَامِلِ:',
  'ثَلَاثُ أَعَارِيضَ وَتِسْعَةُ أَضْرُبٍ', 'عَرُوضَانِ وَثَلَاثَةُ أَضْرُبٍ',
  "Kamil: 3 'arudh dan 9 dharb. Dua 'arudh dan tiga dharb adalah milik Wafir.")
q(5, 'أَضْرُبُ الْعَرُوضِ الْأُولَى (التَّامَّةِ الصَّحِيحَةِ) فِي الْكَامِلِ:',
  'صَحِيحٌ وَمَقْطُوعٌ وَأَحَذُّ مُضْمَرٌ', 'صَحِيحٌ وَمُرَفَّلٌ وَمُذَالٌ',
  "'Arudh pertama tammah shahihah: dharb shahih, maqthu', dan ahadz mudhmar. Murafal dan mudzayyal milik 'arudh ketiga (majzu'ah).")
q(5, 'الْعَرُوضُ الثَّانِيَةُ فِي الْكَامِلِ:',
  'تَامَّةٌ حَذَّاءُ لَهَا ضَرْبَانِ: أَحَذُّ وَأَحَذُّ مُضْمَرٌ', 'مَجْزُوءَةٌ صَحِيحَةٌ لَهَا أَرْبَعَةُ أَضْرُبٍ',
  "'Arudh kedua tammah hadza' (mutafa) dengan dharb ahadz dan ahadz mudhmar; 'arudh ketiga majzu'ah shahihah dengan empat dharb.")
q(5, 'أَضْرُبُ الْعَرُوضِ الثَّالِثَةِ الْمَجْزُوءَةِ الصَّحِيحَةِ فِي الْكَامِلِ:',
  'مُرَفَّلٌ وَمُذَيَّلٌ وَصَحِيحٌ وَمَقْطُوعٌ', 'صَحِيحٌ وَمُسَبَّغٌ وَمَحْذُوفٌ',
  "Empat dharb 'arudh ketiga: murafal (مُتَفَاعِلَاتُنْ), mudzayyal (مُتَفَاعِلَانْ), shahih (مُتَفَاعِلُنْ), dan maqthu' (مُتَفَاعِلْ).")
q(5, 'الضَّرْبُ الْمُرَفَّلُ فِي مَجْزُوءِ الْكَامِلِ تَفْعِيلَتُهُ:',
  'مُتَفَاعِلَاتُنْ', 'مُتَفَاعِلَانْ',
  "Murafal = ada tarfil (tambah sabab khafif): «مُتَفَاعِلَاتُنْ». «مُتَفَاعِلَانْ» adalah mudzayyal (tadzyil).")
q(5, 'الضَّرْبُ الْأَحَذُّ فِي الْكَامِلِ:',
  '«مُتَفَا» بِحَذْفِ الْوَتِدِ الْمَجْمُوعِ وَتُنْقَلُ إِلَى «فَعِلُنْ»', '«مُتَفَاعِلْ» بِحَذْفِ سَاكِنِ الْوَتِدِ',
  "Ahadz = terkena hadzadz (watad majmu' dihapus): «مُتَفَا». Bila disertai idhmar menjadi «مُتْفَا» (ahadz mudhmar) yang dinaqal ke «فَعْلُنْ».")
q(5, 'تَقْطِيعُ بَيْتِ «وَإِذَا صَحَوْتُ فَمَا أُقَصِّرُ عَنْ نَدًى / وَكَمَا عَلِمْتِ شَمَائِلِي وَتَكَرُّمِي»:',
  'مُتَفَاعِلُنْ سِتَّ مَرَّاتٍ، وَهُوَ بَيْتٌ تَامٌّ صَحِيحُ الْعَرُوضِ وَالضَّرْبِ', 'مُسْتَفْعِلُنْ سِتَّ مَرَّاتٍ مِنَ الرَّجَزِ',
  "Contoh kitab untuk bait tam dari Kamil dengan 'arudh dan dharb shahih.")
q(5, 'الْبَيْتُ «قُمْ لِلْمُعَلِّمِ وَفِّهِ التَّبْجِيلَا / كَادَ الْمُعَلِّمُ أَنْ يَكُونَ رَسُولَا» مِنْ بَحْرِ:',
  'الْكَامِلِ', 'الْوَافِرِ',
  "Kitab mencantumkannya dalam contoh-contoh bahr Kamil (متفاعلن ×3 tiap syathr).")
q(5, 'الْكَامِلُ بَحْرٌ:',
  'يَصْلُحُ لِكُلِّ أَنْوَاعِ الشِّعْرِ وَهُوَ أَقْرَبُ إِلَى الشِّدَّةِ مِنْهُ إِلَى الرِّقَّةِ', 'رَقِيقٌ لَا يَصْلُحُ إِلَّا لِلْغَزَلِ',
  "Menurut kitab, Kamil cocok untuk semua jenis syair dan lebih dekat pada kekuatan daripada kelembutan.")

# ============ 6. بحر الهزج ============
q(6, 'وَزْنُ الْهَزَجِ فِي دَائِرَتِهِ:',
  'مَفَاعِيلُنْ سِتَّ مَرَّاتٍ', 'مُفَاعَلَتُنْ سِتَّ مَرَّاتٍ',
  "Dasar bahr Hazaj: مفاعيلن ×6, tetapi pemakaiannya hanya majzu' (empat tafilah).")
q(6, 'سُمِّيَ الْهَزَجُ بِذَلِكَ لِأَنَّ الْعَرَبَ:',
  'تَهْزِجُ بِهِ أَيْ تُغَنِّي', 'تَرْتَجِزُ بِهِ فِي الْحُرُوبِ',
  "Hazaj adalah salah satu corak nyanyian; orang Arab menyanyi dengan bahr ini.")
q(6, 'لَا يُسْتَعْمَلُ الْهَزَجُ إِلَّا:',
  'مَجْزُوءًا وَشَذَّ مَجِيئُهُ تَامًّا', 'تَامًّا وَشَذَّ مَجِيئُهُ مَجْزُوءًا',
  "Hazaj hanya dipakai majzu'; kemunculannya tam dianggap ganjil seperti «تَرَفَّقْ أَيُّهَا الْحَادِي بِعُشَّاقِي».")
q(6, 'مِفْتَاحُ الْهَزَجِ:',
  'عَلَى الْأَهْزَاجِ تَسْهِيلُ', 'فَقَارِبْ وَوَاصِلْ فَمَا لِي عَدُولُ',
  "«عَلَى الْأَهْزَاجِ تَسْهِيلُ = مَفَاعِيلُنْ مَفَاعِيلُنْ». Opsi kedua adalah kunci Mutaqarib.")
q(6, 'لِلْهَزَجِ:',
  'عَرُوضٌ وَاحِدَةٌ مَجْزُوءَةٌ صَحِيحَةٌ وَضَرْبَانِ: صَحِيحٌ وَمَحْذُوفٌ', 'عَرُوضَانِ وَثَلَاثَةُ أَضْرُبٍ',
  "Hazaj: satu 'arudh majzu'ah shahihah dan dua dharb, shahih (مَفَاعِيلُنْ) dan mahdzuf (مَفَاعِي ← فَعُولُنْ).")
q(6, 'الضَّرْبُ الَّذِي اخْتَلَفَ الْعَرُوضِيُّونَ فِي اسْتِعْمَالِهِ فِي الْهَزَجِ:',
  'الْمَقْصُورُ «مَفَاعِيلْ»', 'الْمَحْذُوفُ «مَفَاعِي»',
  "Sebagian ahli menyebut dharb maqshur «مَفَاعِيلْ» pada Hazaj (contoh «وَمَا لَيْثُ عَرِينٍ ذُو أَظَافِيرِ»), tetapi diperselisihkan. Dharb mahdzuf «مَفَاعِي» sudah baku.")
q(6, 'أَيُّ الزِّحَافَيْنِ حَسَنٌ كَثِيرُ الْوُقُوعِ فِي الْهَزَجِ، وَأَيُّهُمَا يَعَافُهُ الذَّوْقُ؟',
  'الْكَفُّ حَسَنٌ، وَالْقَبْضُ يَعَافُهُ الذَّوْقُ', 'الْقَبْضُ حَسَنٌ، وَالْكَفُّ يَعَافُهُ الذَّوْقُ',
  "Dalam Hazaj, kaff (مَفَاعِيلُ) hasan dan sering; qabdh (مَفَاعِلُنْ) dibolehkan tetapi tidak disukai selera.")
q(6, 'الْخَرْمُ فِي «مَفَاعِيلُنْ» السَّالِمَةِ فِي أَوَّلِ الْبَيْتِ يَجْعَلُهَا:',
  '«فَاعِيلُنْ» وَتُنْقَلُ إِلَى «مَفْعُولُنْ»', '«فَاعِلُنْ»',
  "Kharm pada mafa'ilun salimah menghapus mim: «فَاعِيلُنْ» (dinaqal ke مَفْعُولُنْ). «فَاعِلُنْ» adalah syatr (kharm pada yang maqbudhah).")
q(6, 'الْخَرْمُ فِي «مَفَاعِيلُنْ» الْمَكْفُوفَةِ يُسَمَّى خَرْبًا، وَفِي الْمَقْبُوضَةِ يُسَمَّى:',
  'شَتْرًا', 'ثَلْمًا',
  "Syatr = kharm pada mafa'ilun yang maqbudhah («فَاعِلُنْ»). Tsalm terjadi pada «فَعُولُنْ» (Thawil/Mutaqarib).")
q(6, 'الْخَرْمُ وَالشَّتْرُ وَالْخَرْبُ:',
  'عِلَّةٌ ثَقِيلَةٌ يَتَحَاشَاهَا الشُّعَرَاءُ تَجْرِي مَجْرَى الزِّحَافِ فِي عَدَمِ اللُّزُومِ', 'زِحَافٌ حَسَنٌ يُكْثِرُ مِنْهُ الشُّعَرَاءُ',
  "Ketiganya macam kharm: 'illah yang berat, dihindari penyair, namun mengikuti zihaf dalam hal tidak lazim.")
q(6, 'الْبَيْتُ «غَرَامِي فِيكَ مَعْرُوفُ / وَصَبْرِي عَنْكَ مَكْفُوفُ» مِنْ:',
  'مَجْزُوءِ الْهَزَجِ', 'مَجْزُوءِ الرَّمَلِ',
  "Dikutip kitab sebagai contoh wazan Hazaj: مفاعيلن مفاعيلن tiap syathr.")
q(6, 'إِذَا الْتَبَسَ مَجْزُوءُ الْوَافِرِ الْمَعْصُوبُ بِالْهَزَجِ فَالْأَوْلَى حَمْلُهُ عَلَى:',
  'الْهَزَجِ لِأَنَّ هَذَا الْوَزْنَ أَصْلٌ فِيهِ', 'الْوَافِرِ لِأَنَّهُ أَكْثَرُ حَرَكَاتٍ',
  "Jika 'ashb pada majzu' Wafir (مفاعلتن ← مفاعيلن) tampak sama dengan Hazaj, dihukumi Hazaj karena wazan itu asli di sana; kecuali bila dalam qasidah ada tafilah «مُفَاعَلَتُنْ» maka ia Wafir majzu'.")
q(6, 'أَكْثَرُ مَا يَصْلُحُ لَهُ الْهَزَجُ:',
  'الْغِنَاءُ وَسَرْدُ الْحِكَايَاتِ وَالْقِصَصِ', 'وَصْفُ الْمَعَارِكِ وَالْحَمَاسَةُ',
  "Kitab menyebut Hazaj paling cocok untuk nyanyian dan penceritaan kisah.")

# ============ 7. بحر الرجز ============
q(7, 'وَزْنُ الرَّجَزِ فِي دَائِرَتِهِ:',
  'مُسْتَفْعِلُنْ سِتَّ مَرَّاتٍ', 'مُتَفَاعِلُنْ سِتَّ مَرَّاتٍ',
  "Dasar bahr Rajaz: مستفعلن ×6. Perbedaannya dengan Kamil: huruf kedua sukun pada «مُسْتَفْعِلُنْ» dan berharakat pada «مُتَفَاعِلُنْ».")
q(7, 'قِيلَ سُمِّيَ رَجَزًا لِاضْطِرَابِهِ، وَهُوَ مَأْخُوذٌ مِنْ:',
  'النَّاقَةِ الَّتِي يَرْتَعِشُ فَخِذَاهَا', 'الْفَرَسِ الَّتِي تَعْدُو بِسُرْعَةٍ',
  "Salah satu alasan: rajaz berarti gemetar, seperti unta yang kedua pahanya gemetar karena bahr ini sering terkena zihaf, 'illah, syathr, nahk, dan juz'.")
q(7, 'مِفْتَاحُ الرَّجَزِ:',
  'فِي أَبْحُرِ الْأَرْجَازِ بَحْرٌ يَسْهُلُ', 'بُحُورُ الشِّعْرِ وَافِرُهَا جَمِيلُ',
  "«فِي أَبْحُرِ الْأَرْجَازِ بَحْرٌ يَسْهُلُ = مُسْتَفْعِلُنْ مُسْتَفْعِلُنْ مُسْتَفْعِلُنْ».")
q(7, 'لِلرَّجَزِ التَّامِّ:',
  'عَرُوضٌ صَحِيحَةٌ وَضَرْبَانِ: صَحِيحٌ وَمَقْطُوعٌ', 'عَرُوضَانِ وَثَلَاثَةُ أَضْرُبٍ',
  "Rajaz tam: 'arudh shahihah dengan dharb shahih atau maqthu' (مُسْتَفْعِلْ).")
q(7, 'الرَّجَزُ الْمَجْزُوءُ:',
  'عَرُوضُهُ وَضَرْبُهُ صَحِيحَانِ، مِثْلُ «حَسْبِي بِعِلْمِي إِنْ نَفَعْ / مَا الذُّلُّ إِلَّا فِي الطَّمَعْ»', 'عَرُوضُهُ مَقْطُوعَةٌ وَضَرْبُهُ صَحِيحٌ',
  "Majzu' Rajaz: 'arudh dan dharb shahih: مستفعلن مستفعلن // مستفعلن مستفعلن.")
q(7, 'الْبَيْتُ «الشِّعْرُ صَعْبٌ وَطَوِيلٌ سُلَّمُهْ» مِنَ الرَّجَزِ:',
  'الْمَشْطُورِ', 'الْمَنْهُوكِ',
  "Tiga tafilah (setengah dari tam yang enam) = masythur, sedangkan manhuk hanya dua tafilah.")
q(7, 'الْبَيْتُ «يَا غَافِلًا مَا أَغْفَلَكْ» مِنَ الرَّجَزِ:',
  'الْمَنْهُوكِ', 'الْمَشْطُورِ',
  "Dua tafilah (مستفعلن مستفعلن) = manhuk; tafilah kedua menjadi 'arudh sekaligus dharb.")
q(7, 'الْبَيْتُ الْمَشْطُورُ يَكُونُ فِي بَحْرَيْنِ فَقَطْ هُمَا:',
  'الرَّجَزُ وَالسَّرِيعُ', 'الرَّجَزُ وَالرَّمَلُ',
  "Menurut kitab, masythur hanya terjadi pada Rajaz dan Sari'.")
q(7, 'الزِّحَافَاتُ الْجَائِزَةُ فِي الرَّجَزِ:',
  'الْخَبْنُ وَالطَّيُّ وَالْخَبْلُ', 'الْقَبْضُ وَالْكَفُّ وَالشَّكْلُ',
  "Rajaz menerima khabn (huruf ke-2), thayy (huruf ke-4), dan khabl (gabungan keduanya) di hasywu, 'arudh, dan dharb. Qabdh, kaff, dan syakl tidak cocok dengan «مُسْتَفْعِلُنْ» (huruf ke-5 dan ke-7-nya milik watad).")
q(7, 'الضَّرْبُ الْمَقْطُوعُ «مُسْتَفْعِلْ» لَا يَجُوزُ فِيهِ إِلَّا:',
  'الْخَبْنُ وَيُسَمَّى حِينَئِذٍ مَكْبُولًا', 'الطَّيُّ وَيُسَمَّى حِينَئِذٍ مَطْوِيًّا',
  "Dharb maqthu' Rajaz hanya menerima khabn dan namanya makbul (مَكْبُولٌ).")
q(7, 'الرَّجَزُ الْمُزْدَوِجُ هُوَ:',
  'مَا اسْتَغْنَى فِيهِ الشَّاعِرُ بِوَحْدَةِ الْقَافِيَةِ بَيْنَ شَطْرَيْ كُلِّ بَيْتٍ وَأَنْكَرَهُ الْخَلِيلُ', 'مَا اتَّحَدَتْ فِيهِ قَافِيَةُ الْقَصِيدَةِ كُلِّهَا وَأَقَرَّهُ الْخَلِيلُ',
  "Mazduwij: kesamaan qafiyah hanya antara dua syathr dalam satu bait, tanpa kesatuan qafiyah di seluruh qasidah (contoh Abul 'Atahiyah). Al-Khalil mengingkarinya.")
q(7, 'الْفَرْقُ بَيْنَ «مُسْتَفْعِلُنْ» وَ«مُتَفَاعِلُنْ»:',
  'سُكُونُ الْحَرْفِ الثَّانِي فِي الْأُولَى وَتَحَرُّكُهُ فِي الثَّانِيَةِ', 'تَحَرُّكُ الْحَرْفِ الثَّانِي فِي الْأُولَى وَسُكُونُهُ فِي الثَّانِيَةِ',
  "Karena itu bila tafa'il Kamil terkena idhmar, Rajaz dan Kamil tampak serupa.")
q(7, 'بَيْتُ عَنْتَرَةَ «إِنِّي امْرُؤٌ مِنْ خَيْرِ عَبْسٍ مَنْصِبِي» يُحْكَمُ عَلَيْهِ بِأَنَّهُ مِنْ:',
  'الْكَامِلِ الْمُضْمَرِ لِوُرُودِ «مُتَفَاعِلُنْ» عَلَى أَصْلِهَا فِي بَاقِي الْقَصِيدَةِ', 'الرَّجَزِ لِأَنَّ كُلَّ تَفَاعِيلِهِ «مُسْتَفْعِلُنْ»',
  "Sekalipun semua tafilahnya bisa dibaca «مُسْتَفْعِلُنْ», di bagian lain qasidah muncul «مُتَفَاعِلُنْ» utuh, jadi ia Kamil mudhmar.")
q(7, 'يَشْتَبِهُ مَجْزُوءُ الْوَافِرِ الْمَعْقُولُ بِمَجْزُوءِ الرَّجَزِ الْمَخْبُونِ، وَيُحْكَمُ بِأَنَّهُ مِنَ الرَّجَزِ لِأَنَّ:',
  'حَذْفَ السَّاكِنِ أَخَفُّ مِنْ حَذْفِ الْمُتَحَرِّكِ وَالْحَمْلُ عَلَى الْأَخَفِّ أَوْلَى', 'الرَّجَزَ أَكْثَرُ حَرَكَاتٍ مِنَ الْوَافِرِ',
  "Pada Rajaz yang dihapus huruf sukun (khabn), pada Wafir yang dihapus huruf berharakat ('aql). Karena menghapus sukun lebih ringan, dihukumi Rajaz.")

# ============ 8. بحر الرمل ============
q(8, 'وَزْنُ الرَّمَلِ فِي دَائِرَتِهِ:',
  'فَاعِلَاتُنْ سِتَّ مَرَّاتٍ', 'فَاعِلُنْ ثَمَانِيَ مَرَّاتٍ',
  "Dasar Ramal: فاعلاتن ×6.")
q(8, 'سُمِّيَ الرَّمَلُ رَمَلًا لِـ:',
  'سُرْعَةِ النُّطْقِ بِهِ لِتَتَابُعِ «فَاعِلَاتُنْ» وَالرَّمَلُ لُغَةً: الْهَرْوَلَةُ', 'بُطْءِ النُّطْقِ بِهِ لِطُولِ تَفَاعِيلِهِ',
  "Ramal secara bahasa berarti harwalah (berlari kecil): di atas berjalan dan di bawah berlari.")
q(8, 'مِفْتَاحُ الرَّمَلِ:',
  'رَمَلُ الْأَبْحُرِ تَرْوِيهِ الثِّقَاتُ', 'جَمَعَ الْجَمَالَ مِنَ الْبُحُورِ الْكَامِلُ',
  "«رَمَلُ الْأَبْحُرِ تَرْوِيهِ الثِّقَاتُ = فَاعِلَاتُنْ فَاعِلَاتُنْ فَاعِلَاتُنْ».")
q(8, 'الرَّمَلُ التَّامُّ عَرُوضُهُ:',
  'مَحْذُوفَةٌ «فَاعِلُنْ» وَلَهُ ثَلَاثَةُ أَضْرُبٍ: صَحِيحٌ وَمَقْصُورٌ وَمَحْذُوفٌ', 'صَحِيحَةٌ وَلَهُ ضَرْبَانِ: صَحِيحٌ وَمَقْطُوعٌ',
  "Ramal tam: 'arudh mahdzufah (فاعلاتن ← فاعلن) dengan tiga dharb.")
q(8, 'مَجْزُوءُ الرَّمَلِ عَرُوضُهُ صَحِيحَةٌ وَأَضْرُبُهُ:',
  'مُسَبَّغٌ وَصَحِيحٌ وَمَحْذُوفٌ', 'مَقْصُورٌ وَصَحِيحٌ وَأَبْتَرُ',
  "Majzu' Ramal: 'arudh shahihah, dharb musabbagh (فَاعِلَاتَانْ), shahih, dan mahdzuf (فَاعِلُنْ).")
q(8, 'الضَّرْبُ الْمُسَبَّغُ فِي مَجْزُوءِ الرَّمَلِ تَفْعِيلَتُهُ:',
  'فَاعِلَاتَانْ', 'فَاعِلَاتْ',
  "Musabbagh = ada tasbigh (tambah sukun di akhir sabab khafif): فاعلاتن ← فاعلاتان. «فَاعِلَاتْ» adalah maqshur.")
q(8, 'الزِّحَافَاتُ الْجَائِزَةُ فِي الرَّمَلِ:',
  'الْخَبْنُ وَالْكَفُّ وَالشَّكْلُ', 'الْقَبْضُ وَالْعَقْلُ وَالْعَصْبُ',
  "Ramal menerima khabn (sering), kaff, dan syakl (qabih). Qabdh, 'aql, 'ashb tidak sesuai dengan «فَاعِلَاتُنْ».")
q(8, 'الشَّكْلُ فِي الرَّمَلِ زِحَافٌ:',
  'قَبِيحٌ تَصِيرُ بِهِ «فَاعِلَاتُنْ» «فَعِلَاتُ»', 'حَسَنٌ تَصِيرُ بِهِ «فَاعِلَاتُنْ» «فَاعِلُنْ»',
  "Syakl = khabn + kaff: «فَعِلَاتُ», dinilai qabih. Khabn sendiri sering dan baik (فَعِلَاتُنْ).")
q(8, 'يَمْتَازُ الرَّمَلُ بِـ:',
  'الرِّقَّةِ فَأَكْثَرَ مِنْ نَظْمِهِ شُعَرَاءُ الْغَزَلِ وَهُوَ قَلِيلٌ فِي الشِّعْرِ الْجَاهِلِيِّ', 'الشِّدَّةِ فَأَكْثَرَ مِنْهُ شُعَرَاءُ الْحَمَاسَةِ وَهُوَ كَثِيرٌ فِي الْجَاهِلِيِّ',
  "Ramal lembut sehingga banyak dipakai penyair ghazal dan sedikit dalam syair Jahili.")
q(8, 'الْبَيْتُ «طَلَعَ الْبَدْرُ عَلَيْنَا / مِنْ ثَنِيَّاتِ الْوَدَاعِ» مِنْ:',
  'مَجْزُوءِ الرَّمَلِ الْمَخْبُونِ', 'مَجْزُوءِ الْكَامِلِ',
  "Dua tafilah tiap syathr, masing-masing «فَعِلَاتُنْ» (fa'ilatun yang terkhabn).")
q(8, 'الْبَيْتُ «قَالَتِ الْخَنْسَاءُ لَمَّا جِئْتُهَا / شَابَ بَعْدِي رَأْسُ هَذَا وَاشْتَهَبْ» مِنْ:',
  'الرَّمَلِ التَّامِّ، وَعَرُوضُهُ وَضَرْبُهُ مَحْذُوفَانِ', 'مَجْزُوءِ الرَّمَلِ',
  "Tiga tafilah tiap syathr: فاعلاتن فاعلاتن فاعلن, jadi Ramal tam, dengan 'arudh dan dharb mahdzuf.")
q(8, 'ضَرْبُ الْبَيْتِ «يَا بَنِي الصَّيْدَاءِ رُدُّوا فَرَسِي / إِنَّمَا يُفْعَلُ هَذَا بِالذَّلِيلِ»:',
  'مَقْصُورٌ «فَاعِلَاتْ»', 'مُسَبَّغٌ «فَاعِلَاتَانْ»',
  "Bait yang disebut kitab sebagai contoh dharb maqshur; bila qafiyah dimutlakkan menjadi «بِالذَّلِيلَا» wazannya tetap lurus.")

# ============ 9. بحر المتقارب ============
q(9, 'وَزْنُ الْمُتَقَارِبِ فِي دَائِرَتِهِ:',
  'فَعُولُنْ ثَمَانِيَ مَرَّاتٍ', 'فَاعِلُنْ ثَمَانِيَ مَرَّاتٍ',
  "Dasar Mutaqarib: فعولن ×8.")
q(9, 'سُمِّيَ الْمُتَقَارِبَ لِقُرْبِ أَسْبَابِهِ مِنْ أَوْتَادِهِ، فَبَيْنَ كُلِّ وَتِدَيْنِ:',
  'سَبَبٌ خَفِيفٌ وَاحِدٌ', 'سَبَبَانِ خَفِيفَانِ',
  "Sebab «فَعُولُنْ» = watad majmu' + satu sabab khafif, sehingga jarak antar-watad dekat.")
q(9, 'مِفْتَاحُ الْمُتَقَارِبِ:',
  'فَقَارِبْ وَوَاصِلْ فَمَا لِي عَدُولُ', 'حَرَكَاتُ الْمُحْدَثِ تَنْتَقِلُ',
  "«فَقَارِبْ وَوَاصِلْ فَمَا لِي عَدُولُ = فعولن ×4». Opsi kedua adalah kunci Mutadarik.")
q(9, 'لِلْمُتَقَارِبِ التَّامِّ عَرُوضٌ صَحِيحَةٌ وَأَضْرُبُهُ:',
  'صَحِيحٌ وَمَقْصُورٌ وَمَحْذُوفٌ وَأَبْتَرُ', 'صَحِيحٌ وَمُسَبَّغٌ وَمَحْذُوفٌ وَأَبْتَرُ',
  "Empat dharb Mutaqarib tam: shahih (فعولن), maqshur (فعولْ), mahdzuf (فعو), dan abtar (فع).")
q(9, 'مَجْزُوءُ الْمُتَقَارِبِ لَهُ:',
  'عَرُوضٌ مَحْذُوفَةٌ وَضَرْبَانِ: مَحْذُوفٌ وَمَبْتُورٌ', 'عَرُوضٌ صَحِيحَةٌ وَضَرْبَانِ: صَحِيحٌ وَمَقْصُورٌ',
  "Majzu' Mutaqarib: 'arudh mahdzufah (فعو) dengan dharb mahdzuf atau mabtur (فع).")
q(9, 'الْبَتْرُ فِي الْمُتَقَارِبِ هُوَ اجْتِمَاعُ:',
  'الْحَذْفِ مَعَ الْقَطْعِ فَتَصِيرُ «فَعُولُنْ» «فَعْ»', 'الْحَذْفِ مَعَ الْقَصْرِ فَتَصِيرُ «فَعُولُنْ» «فَعُو»',
  "Batr = hadzf + qath': «فَعُولُنْ» menjadi «فَعْ».")
q(9, 'الْقَصْرُ فِي ضَرْبِ الْمُتَقَارِبِ يَجْعَلُ «فَعُولُنْ»:',
  'فَعُولْ', 'فَعُو',
  "Qashr = menghapus sakin sabab khafif dan menyukunkan huruf sebelumnya: «فَعُولْ». «فَعُو» adalah hadzf (sabab dibuang).")
q(9, 'الْحَذْفُ فِي عَرُوضِ الْمُتَقَارِبِ التَّامِّ:',
  'كَثِيرٌ وَهُوَ عِلَّةٌ جَارِيَةٌ مَجْرَى الزِّحَافِ فَلَا يَلْزَمُ', 'لَازِمٌ فِي كُلِّ الْقَصِيدَةِ',
  "Hadzf pada 'arudh Mutaqarib tam sering, tetapi di sini tergolong 'illah jariyah majra az-zihaf, tidak lazim.")
q(9, 'الزِّحَافُ الْمُسْتَحْسَنُ فِي حَشْوِ الْمُتَقَارِبِ:',
  'الْقَبْضُ فَتَصِيرُ «فَعُولُنْ» «فَعُولُ»', 'الْخَبْنُ فَتَصِيرُ «فَعُولُنْ» «فَعُلُنْ»',
  "Mutaqarib menerima qabdh pada hasywu (menghapus huruf kelima yang sukun, yaitu nun): «فَعُولُنْ» menjadi «فَعُولُ». Khabn tidak mungkin, sebab huruf kedua «فَعُولُنْ» berharakat.")
q(9, 'الْخَرْمُ فِي «فَعُولُنْ» السَّالِمَةِ أَوَّلَ الْبَيْتِ يُسَمَّى ثَلْمًا فَتَصِيرُ، وَفِي الْمَقْبُوضَةِ ثَرْمًا فَتَصِيرُ:',
  'عُولُنْ ثُمَّ عُولُ', 'عُولُ ثُمَّ عُولُنْ',
  "Tsalm = kharm pada «فَعُولُنْ» salimah menjadi «عُولُنْ»; tsarm = kharm pada «فَعُولُ» maqbudhah menjadi «عُولُ».")
q(9, 'الْبَيْتُ «تَلَقَّ الْأُمُورَ بِصَبْرٍ جَمِيلٍ / وَصَدْرٍ رَحِيبٍ وَخَلِّ الْحَرَجْ» ضَرْبُهُ:',
  'مَحْذُوفٌ «فَعُو»', 'مَبْتُورٌ «فَعْ»',
  "Contoh kitab untuk 'arudh shahihah dengan dharb mahdzuf: «حَرَجْ» setara «فَعُو».")
q(9, 'الْبَيْتُ «خَلِيلَيَّ عُوجَا عَلَى رَسْمِ دَارٍ / خَلَتْ مِنْ سُلَيْمَى وَمِنْ مَيَّهْ» ضَرْبُهُ:',
  'أَبْتَرُ «فَعْ»', 'مَحْذُوفٌ «فَعُو»',
  "Contoh dharb abtar (fa'ulun fa'ulun fa'ulun fa'). Perhatikan «مَيَّهْ» hanya satu sabab khafif.")
q(9, 'يَصْلُحُ الْمُتَقَارِبُ لِـ:',
  'السَّرْدِ وَالتَّعْبِيرِ عَنِ الْعَوَاطِفِ الْجَيَّاشَةِ', 'الْغِنَاءِ وَالْمُوَشَّحَاتِ فَقَطْ',
  "Menurut kitab, Mutaqarib cocok untuk narasi sekaligus ungkapan emosi yang bergejolak.")

# ============ 10. بحر المتدارك ============
q(10, 'وَزْنُ الْمُتَدَارَكِ:',
  'فَاعِلُنْ ثَمَانِيَ مَرَّاتٍ', 'فَعُولُنْ ثَمَانِيَ مَرَّاتٍ',
  "Mutadarik: فاعلن ×8; bahr ini keluar dari Mutaqarib dengan mendahulukan sabab atas watad.")
q(10, 'سُمِّيَ الْمُتَدَارَكَ لِأَنَّ:',
  'الْأَخْفَشَ الْأَوْسَطَ تَدَارَكَ بِهِ عَلَى الْخَلِيلِ الَّذِي أَهْمَلَهُ', 'الْخَلِيلَ تَدَارَكَ بِهِ عَلَى الْأَخْفَشِ',
  "Dinamai Mutadarik karena al-Akhfasy al-Ausath menyusulkannya setelah al-Khalil mengabaikannya. Disebut juga Mutadarik (kasrah) karena menyusul Mutaqarib.")
q(10, 'سُمِّيَ الْمُتَدَارَكُ مُتَّسِقًا لِأَنَّ:',
  'كُلًّا مِنْ أَجْزَائِهِ عَلَى خَمْسَةِ أَحْرُفٍ', 'أَجْزَاءَهُ كُلَّهَا عَلَى سَبْعَةِ أَحْرُفٍ',
  "Nama lainnya: al-Muttasiq (setiap tafilah lima huruf), asy-Syaqiq (saudara Mutaqarib), al-Khabab, dan al-Muhdats.")
q(10, 'إِذَا خُبِنَتْ تَفَاعِيلُ الْمُتَدَارَكِ كُلُّهَا «فَعِلُنْ» سُمِّيَ:',
  'الْخَبَبَ', 'الْمُحْدَثَ',
  "Khabab menyerupai suara kuku kuda yang berlari kencang atau pukulan lonceng; contoh: «كُرَةٌ طُرِحَتْ بِصَوَالِجَةٍ».")
q(10, 'مِفْتَاحُ الْمُتَدَارَكِ:',
  'حَرَكَاتُ الْمُحْدَثِ تَنْتَقِلُ', 'فِي أَبْحُرِ الْأَرْجَازِ بَحْرٌ يَسْهُلُ',
  "«حَرَكَاتُ الْمُحْدَثِ تَنْتَقِلُ = فَعِلُنْ فَعِلُنْ فَعِلُنْ فَعِلُنْ».")
q(10, 'قِيلَ أَهْمَلَ الْخَلِيلُ الْمُتَدَارَكَ لِأَنَّهُ لَمْ يَبْلُغْهُ، وَقِيلَ لِأَنَّهُ خَالَفَ أُصُولَهُ بِدُخُولِ:',
  'التَّشْعِيثِ وَالْقَطْعِ فِي حَشْوِهِ', 'الْخَرْمِ وَالْخَزْمِ فِي حَشْوِهِ',
  "Tasy'its dan qath' khusus untuk 'arudh dan dharb, tetapi pada Mutadarik masuk ke hasywu, dan ini menyalahi kaidah al-Khalil.")
q(10, 'أَوَّلُ مَنْ ذَكَرَ قِصَّةَ اسْتِدْرَاكِ الْأَخْفَشِ عَلَى الْخَلِيلِ كَمَا فِي الْكِتَابِ:',
  'ابْنُ وَاصِلٍ الْحَمَوِيُّ فِي «الدُّرِّ النَّضِيدِ»', 'ابْنُ عَبْدِ رَبِّهِ فِي «الْعِقْدِ الْفَرِيدِ»',
  "Ibnu 'Abdi Rabbih, ash-Shahib bin 'Abbad, dan Ibnu Jinni hanya menyebut lima belas bahr. Cerita itu pertama muncul pada Ibnu Washil al-Hamawi (w. 697 H).")
q(10, 'الدُّكْتُورُ مُحَمَّدٌ عَبْدُ الْمَجِيدِ الطَّوِيلُ يَرَى أَنَّ الْأَخْفَشَ:',
  'لَمْ يَتَدَارَكِ الْمُتَدَارَكَ إِذْ لَا ذِكْرَ لِذَلِكَ فِي كِتَابِ الْعَرُوضِ لِلْأَخْفَشِ', 'تَدَارَكَهُ فِعْلًا بِدَلِيلِ كِتَابِهِ فِي الْعَرُوضِ',
  "Dua alasan beliau: kitab 'Arudh karya al-Akhfasy tidak menyinggungnya, dan selama beberapa abad setelah al-Khalil tidak ada yang menyebut cerita itu.")
q(10, 'الْمُتَدَارَكُ التَّامُّ:',
  'عَرُوضُهُ صَحِيحَةٌ وَضَرْبُهُ صَحِيحٌ', 'عَرُوضُهُ مَحْذُوفَةٌ وَضَرْبُهُ مَقْطُوعٌ',
  "Mutadarik tam: 'arudh shahihah dan dharb shahih (contoh «جَاءَنَا عَامِرٌ سَالِمًا صَالِحًا»).")
q(10, 'أَضْرُبُ الْمُتَدَارَكِ الْمَجْزُوءِ (عَرُوضُهُ صَحِيحَةٌ):',
  'صَحِيحٌ وَمَخْبُونٌ مُرَفَّلٌ وَمُذَيَّلٌ', 'صَحِيحٌ وَمَحْذُوفٌ وَمَبْتُورٌ',
  "Tiga dharb Mutadarik majzu': shahih, makhbun murafal, dan mudzayyal.")
q(10, 'الضَّرْبُ الْمَخْبُونُ الْمُرَفَّلُ فِي الْمُتَدَارَكِ تَفْعِيلَتُهُ:',
  'فَعِلَاتُنْ', 'فَاعِلَاتُنْ',
  "Fa'ilun + tarfil (tambah sabab khafif) + khabn = «فَعِلَاتُنْ». «فَاعِلَاتُنْ» tidak terkhabn.")
q(10, 'الضَّرْبُ الْمُذَيَّلُ فِي الْمُتَدَارَكِ تَفْعِيلَتُهُ:',
  'فَاعِلَانْ', 'فَعِلُنْ',
  "Tadzyil = tambah sukun pada akhir watad majmu': «فَاعِلُنْ» ← «فَاعِلَانْ» (contoh «أَمْ زَبُورٌ مَحَتْهَا الدُّهُورْ»).")
q(10, 'الْقَطْعُ فِي حَشْوِ الْمُتَدَارَكِ تَصِيرُ بِهِ «فَاعِلُنْ»:',
  '«فَاعِلْ» وَتُنْقَلُ إِلَى «فَعْلُنْ»', '«فَعِلُنْ»',
  "Qath' menghapus sukun watad majmu' dan menyukunkan huruf sebelumnya; walau secara aturan khusus 'arudh dan dharb, pada Mutadarik boleh masuk hasywu (itulah yang membuat al-Khalil meninggalkannya).")
q(10, 'هَذَا الْبَحْرُ فِي الشِّعْرِ الْعَرَبِيِّ:',
  'قَلِيلٌ نَادِرٌ فِي الْقَدِيمِ شَائِعٌ فِي الْحَدِيثِ وَيَصْلُحُ لِلْغِنَاءِ وَالْمُوَشَّحَاتِ', 'شَائِعٌ فِي الْجَاهِلِيِّ قَلِيلٌ فِي الْحَدِيثِ',
  "Mutadarik hampir tidak ada pada syair lama, tetapi sering dipakai pada era modern, cocok untuk nyanyian dan muwasysyahat.")
q(10, 'الْبَيْتُ «كُرَةٌ طُرِحَتْ بِصَوَالِجَةٍ / فَتَلَقَّفَهَا رَجُلٌ رَجُلُ» مِنْ:',
  'الْمُتَدَارَكِ الْمَخْبُونِ (الْخَبَبِ)', 'الْمُتَقَارِبِ الْمَقْبُوضِ',
  "Semua tafilah berwazan «فَعِلُنْ» (empat per syathr), yaitu Mutadarik yang seluruhnya makhbun = khabab.")

EXPECT = None  # dihitung otomatis; lihat cetakan --check

REPL = [
    ('<title>Latihan Syarh Ibnu Aqil (Nahwu 5) — Bab 1–10</title>',
     "<title>Latihan Al-Mursyid al-Wafi fil-'Arudh (Semester 5) — Bab 1–10 (Maudhu'at)</title>"),
    ('اخْتِبَارُ شَرْحِ ابْنِ عَقِيلٍ', 'اخْتِبَارُ الْمُرْشِدِ الْوَافِي فِي الْعَرُوضِ'),
    ("Latihan pilihan ganda &middot; Al-Idhafah sampai Af'al at-Tafdhil (Bab 1–10) &middot; Tingkat 5",
     "Kitab Al-Mursyid al-Wafi fil-'Arudh wal-Qawafi &middot; Latihan pilihan ganda &middot; Seluruh maudhu'at (Bab 1–10) &middot; 'Arudh Semester 5"),
    ('اخْتِبَارِ شَرْحِ ابْنِ عَقِيلٍ', 'اخْتِبَارِ الْمُرْشِدِ الْوَافِي'),
    ("'syarhibnuaqil.pengaturan'", "'arudh.mursyidwafi.v2.pengaturan'"),
]

if __name__ == '__main__':
    build(Q, BAB, OUT, 20261229, REPL, EXPECT, check='--check' in sys.argv)
