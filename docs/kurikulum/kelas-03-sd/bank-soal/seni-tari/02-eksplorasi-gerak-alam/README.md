# Bank soal — Eksplorasi gerak alam

1. **Kelas dan penempatan:** kelas 3 SD, Seni Tari, semester 1, materi 2.
2. **Isi:** 100 soal pilihan ganda dan pembahasan; 30 mudah, 30 sedang, 40 sulit. Tingkat impor `basic` untuk mudah/sedang dan `advanced` untuk sulit.
3. **Berkas pemeriksaan:** `naskah.txt` menyimpan susunan penulisan; `impor.csv` berisi opsi teracak dan kunci impor. `RESEARCH.md` menjelaskan sumber, cakupan, dan batas pengayaan. `review.json`, `audit.json`, dan `verify.py` menyimpan jejak kurasi serta pemeriksaan terbatas.
4. **Gambar:** `gambar/61-dua-posisi-ranting.png` , `gambar/77-kartu-ranting.png`, dan `gambar/79-waktu-tetes.png`, beserta SVG sumbernya. Kolom gambar CSV memakai basename PNG, dengan marker pada soal. Ketiga gambar telah dilihat.
5. **Kurasi:** tiga putaran mencakup kesesuaian fase/semester, pembacaan 100 soal–kunci–bahasan, serta pembacaan opsi sulit setelah pengacakan, ambiguitas, tugas berulang, dan gambar. Sejumlah draf sulit diganti dengan pelacakan aspek/versi, pola sambungan, batas ruang, dan pemisahan skala serta laju.
6. **Validasi:** struktur 100 baris serta 30/30/40 lulus; kunci A–D masing-masing 25; 35 model independen terbatas lulus. Validasi tidak membuktikan semua soal sulit setara olimpiade atau menggantikan tinjauan pengajar dan uji peserta didik.
7. **Status:** siap untuk tinjauan silang dan impor terpusat. Penulis tidak menjalankan impor database.
8. **SHA-256 CSV:** `79e1576cc6822722b07af4b61fa9691e63cb422e8b093bc3d61f20bad07b6cbd`.


<!-- language-review-20261204-274 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 51 soal direvisi dan 49 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 5 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-274.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
