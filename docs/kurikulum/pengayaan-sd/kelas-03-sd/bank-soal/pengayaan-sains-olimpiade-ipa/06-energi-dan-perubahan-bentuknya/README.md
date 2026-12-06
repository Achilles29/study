# Energi dan perubahan bentuknya — kelas 3 SD

1. Pengayaan IPA, semester 2, materi 6 pada kurikulum lokal. Melengkapi IPAS Fase B melalui sumber serta perubahan energi menjadi panas, cahaya, bunyi, dan gerak.
2. Terdapat 100 soal baru: 30 mudah, 30 sedang, 40 sulit; masing-masing empat pilihan dan pembahasan. Tag aplikasi `sd_3`, `basic` untuk 60 mudah/sedang, `advanced` untuk 40 sulit.
3. Baca [soal dan pembahasan](soal-dan-pembahasan.md), lalu [impor.csv](impor.csv) untuk impor. [naskah.txt](naskah.txt) menyimpan sumber yang ditulis per butir; [riset](RESEARCH.md) menjelaskan rujukan dan batas materi.
4. Diagram SVG/PNG baru ada pada [gambar](gambar/), dipakai nomor 18 dan 80. Diagram menunjukkan keadaan awal dua tahap; nomor 80 membandingkannya dengan penggantian tahap kedua yang dijelaskan pada soal.
5. Angka dan satuan model disediakan untuk penalaran, bukan tetapan semua perangkat nyata. Panas yang kurang berguna bagi tujuan gerak tetap energi yang berpindah. Baterai menyimpan energi terbatas; panel dan kabel tidak diperlakukan sebagai sumber tanpa batas.
6. Penulis menyelesaikan tiga putaran kurasi dengan cakupan nyata pada [review.json](review.json), termasuk perbaikan serta pembacaan ulang butir yang berubah. Ada 37 model terbatas pada [verifikasi_model.py](verifikasi_model.py), dengan hasil [model-hasil.json](model-hasil.json); model tidak menggantikan penilaian semantik atau uji empiris tingkat sulit.
7. Pemeriksaan dapat diulang dengan `python3 verifikasi_model.py`. Alat `bangun_paket.py` menserialisasi naskah dan menghubungkan media lokal. Sesudah publikasi, jangan membangun ulang paket tanpa koordinasi karena checksum sumber harus sama dengan data yang diperiksa.
8. SHA-256 CSV: `85288371a020b3b1449ebfdadf5f5d02f2598158584ee685e0657f8c14a40c30`.
9. Status penulis: siap tinjauan silang dan impor oleh pengelola utama. Penulis belum mengimpor ke database.


<!-- language-review-20261204-302 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 38 soal direvisi dan 62 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 3 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-302.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
