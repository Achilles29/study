# Notasi sederhana — Seni Musik kelas 3 SD

1. Semester 1, materi 02; tersedia 100 soal: 30 mudah, 30 sedang, 40 sulit. Semua memiliki empat pilihan, kunci, dan pembahasan dalam [impor.csv](impor.csv).
2. [naskah.txt](naskah.txt) menyimpan naskah tiap butir dengan jawaban benar pada kolom ketiga sebelum pengacakan opsi. [RESEARCH.md](RESEARCH.md) mencatat sumber dan legenda durasi.
3. Tiga putaran kurasi mencakup ruang lingkup Fase B, penyelesaian serta kunci, lalu ambiguitas/pengulangan dan tingkat penalaran. [verify.py](verify.py) memeriksa model simbol dan kombinasi pilihan secara independen pada 37 pertanyaan.
4. Kurasi memperbaiki tiga draf bermasalah: perbandingan awal bunyi yang semula sama, serta dua soal susunan yang semula mempunyai beberapa pilihan benar. Versi final menambahkan syarat yang dapat dipenuhi dan mengecek semua opsi dengan model.
5. Soal sulit yang hanya membedakan simbol tahan dan pengulangan diperkuat menjadi perbandingan beberapa tahap dan diagnosis dua catatan salah. Paket belum diimpor oleh penulis; checksum yang telah dikurasi ada dalam `review.json`.


<!-- language-review-20261204-258 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 69 soal direvisi dan 31 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 8 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-258.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
