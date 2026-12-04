from package import source,take,export
core='docs/kurikulum/kelas-03-sd/bank-soal/ipas/'
science='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/'
social='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sosial-olimpiade-ips/'
export('ipas',1,source(core+'01-keterampilan-mengamati-dan-bertanya'),['Mengamati, merumuskan pertanyaan, memilih alat dan satuan, mencatat data, membandingkan, menguji penjelasan dan membatasi simpulan.','100 butir Fase B terkurasi yang sesuai akhir fase dipakai bersama melalui cakupan kelas.'])
export('ipas',3,take(source(science+'03-siklus-hidup-dan-variasi'),[15,15,20])+take(source(science+'08-makhluk-hidup-dan-kelestarian-lokal'),[15,15,20]),['50 butir siklus hidup dan variasi serta 50 butir pelestarian makhluk hidup dan habitat.','Pemetaan meliputi urutan siklus, kesesuaian bukti pengamatan, kebutuhan makhluk hidup dan perencanaan pelestarian.'])
forces=source(science+'07-gaya-gerak-dan-pancaindra');score=lambda x:sum(term in x['existing']['prompt'].lower()for term in['gaya','dorong','tarik','gesek','magnet','gerak'])
export('ipas',4,take(forces,[15,15,20],prefer=score)+take(source(science+'06-energi-dan-perubahan-bentuknya'),[15,15,20]),['50 butir gaya dan gerak serta 50 butir energi dan perubahannya.','Prioritas pemilihan gaya mencakup dorongan/tarikan, arah, gesekan, magnet dan kendali pembanding percobaan.'])
export('ipas',5,source(science+'05-bahan-dan-perubahan-wujud'),['Sifat bahan, padat/cair/gas, perubahan wujud, kondisi pemanasan/pendinginan, pemilihan bahan dan batas kesimpulan percobaan.','100 butir Fase B terkurasi; petunjuk keselamatan dan kondisi percobaan dipertahankan.'])
export('ipas',7,source(social+'07-keberagaman-budaya-di-sekitar'),['Praktik budaya, pewarisan keterampilan, perbedaan keluarga, sumber informasi, variasi praktik dan pelestarian yang menghormati pemiliknya.','100 butir Fase B terkurasi. Soal tidak menyimpulkan seluruh daerah dari satu contoh keluarga.'])
