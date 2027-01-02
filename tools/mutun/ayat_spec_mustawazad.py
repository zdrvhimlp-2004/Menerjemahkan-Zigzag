# kunci = halaman PDF; tiap kutipan: (surah, ayat_awal, ayat_akhir, kata_awal, kata_akhir[, buka, tutup])
# kata kosong = dari awal / sampai akhir
def a(s, n, w0='', w1=''): return (s, n, n, w0, w1)
S = {
 7: [a(58,11,'يرفع','درجات')],
 54: [a(87,1,'','سبح')],
 81: [a(2,286,'ربنا ولا تحملنا','لنا به')],
 82: [a(36,1)],
 123: [a(2,198,'فإذا أفضتم','عرفات')],
}
