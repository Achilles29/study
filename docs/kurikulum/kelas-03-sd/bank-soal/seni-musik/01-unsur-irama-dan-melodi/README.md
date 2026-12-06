# Unsur irama dan melodi — Seni Musik kelas 3 SD

1. Semester 1; materi 01 dari peta kurikulum Project Pintar.
2. [impor.csv](impor.csv) berisi 100 soal dengan empat pilihan: 30 mudah, 30 sedang, dan 40 sulit. Semua memuat kunci serta pembahasan. Tingkat `advanced` digunakan untuk tag sulit.
3. [naskah.txt](naskah.txt) adalah naskah sumber per butir sebelum penempatan pilihan diacak; kolom ketiga berisi jawaban benar. [RESEARCH.md](RESEARCH.md) mencatat sumber resmi dan batas materi.
4. Kurasi dilakukan tiga putaran: kesesuaian konsep/semester; penyelesaian ulang serta model hitungan; kemudian opsi, ambiguitas, pengulangan, dan kecocokan pembahasan. Model terbatas untuk 26 soal dapat diperiksa dengan [verify.py](verify.py).
5. Dua draf soal sulit diperbaiki saat kurasi: syarat pola empat nada yang semula mustahil, serta pertemuan dua pola yang kuncinya keliru. Versi CSV final sudah memuat syarat yang dapat dipenuhi dan hasil pertemuan pada ketukan 9.
6. Paket belum diimpor oleh penulis; `review.json` menyimpan checksum versi yang telah dikurasi. Pemeriksaan database dan keputusan impor ditangani pengelola tugas utama.


<!-- language-review-20261204-257 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 35 soal direvisi dan 65 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 6 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-257.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
