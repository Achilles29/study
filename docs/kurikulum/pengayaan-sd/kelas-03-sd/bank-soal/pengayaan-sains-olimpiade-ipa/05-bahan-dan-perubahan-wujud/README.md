# Bahan dan perubahan wujud — kelas 3 SD

1. Mapel: Pengayaan Sains/Olimpiade IPA. Semester 2, materi 5 pada kurikulum lokal; melengkapi IPAS Fase B.
2. Paket memuat 100 soal baru dengan empat pilihan dan pembahasan: 30 mudah, 30 sedang, 40 sulit. Tag aplikasi: `sd_3`, `basic` untuk 60 mudah/sedang dan `advanced` untuk 40 sulit.
3. Baca [soal dan pembahasan](soal-dan-pembahasan.md). [impor.csv](impor.csv) adalah file impor; [naskah.txt](naskah.txt) menyimpan sumber tulisan per butir. Diagram PNG dan SVG asli berada di [gambar](gambar/).
4. Diagram dipakai pada nomor 18, 37, dan 80. Bacaan P: 12/10/8 gram, Q: 10/7/4 gram pada menit 0/2/4. Pada 37 angka dianggap tepat; pada 80 kasus berbeda secara tegas memberi koreksi tetap alat P sebesar dua gram.
5. Soal sulit memadukan bukti, batas sistem, rentang kemungkinan, pembanding, dan perencanaan. Aturan alat serta angka model tersedia dalam soal; bukan petunjuk percobaan panas mandiri atau klaim waktu/laju semua bahan nyata.
6. Penulis melakukan tiga putaran kurasi dengan cakupan nyata tercatat di [review.json](review.json), memperbaiki temuan, membaca ulang revisi, serta memeriksa ulang gambar. Sebanyak 37 model terbatas mendukung verifikasi angka/keadaan; bukan pengganti penilaian semantik. Lihat [riset dan batasnya](RESEARCH.md).
7. Jalankan `python3 verifikasi_model.py` untuk pemeriksaan model. `bangun_paket.py` hanya menserialisasi butir yang ditulis satu per satu. Setelah paket diterbitkan, sumber dan gambar harus dibekukan agar sesuai CSV yang diperiksa.
8. SHA-256 CSV: `b8f101d5dd51535f6bafba4da42e1b6176a8ab7d3c28fa72b20345ab14d3ea1a`.
9. Status penulis: siap untuk tinjauan silang dan impor oleh pengelola utama. Penulis belum mengimpor paket ini ke database.


<!-- language-review-20261204-301 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 36 soal direvisi dan 64 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 2 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-301.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
