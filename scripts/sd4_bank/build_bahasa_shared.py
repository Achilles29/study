from package import source,take,export,ROOT,authored
base='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-indonesia/'
sourcefiles=['01-menemukan-ide-pokok-teks-narasi','02-membaca-dan-menulis-teks-deskripsi','04-menulis-petunjuk-atau-prosedur','06-menyusun-cerita-pengalaman-runtut','07-menyampaikan-pendapat-dengan-alasan','08-merevisi-ejaan-dan-urutan-paragraf']
sets={n:source(base+n)for n in sourcefiles}
export('bahasa-indonesia',2,sets[sourcefiles[1]],['Deskripsi benda, ruang, serta ciri yang dapat diamati; ketepatan kata, batas informasi dan pemilihan ciri pembeda.','100 butir Fase B terkurasi dipakai bersama. Pilihan ganda menilai pemahaman deskripsi; keterampilan menghasilkan tulisan tetap perlu tugas terbuka.'])
export('bahasa-indonesia',3,sets[sourcefiles[2]],['Langkah prosedur, kata urutan, ketergantungan tahap, izin dan batas keselamatan, ketepatan kondisi selesai.','100 butir Fase B yang telah dikurasi; isi soal dan gambar mengikuti versi aktif.'])
export('bahasa-indonesia',4,take(sets[sourcefiles[0]],[15,15,20])+take(sets[sourcefiles[3]],[15,15,20]),['Narasi dan cerita pengalaman: peristiwa utama, hubungan tindakan dengan tujuan tokoh, urutan sebab-akibat, ringkasan, perubahan sikap dan alur.','Masing-masing 50 butir dipilih dari dua paket narasi Fase B; asal dan ID setiap butir tercatat.'])
export('bahasa-indonesia',7,sets[sourcefiles[4]],['Pendapat, alasan relevan, perbedaan usul dan bukti, mendengarkan tanggapan, persetujuan bersyarat dan kesimpulan diskusi.','100 butir Fase B terkurasi; penampilan lisan nyata tetap memerlukan pengamatan praktik.'])
