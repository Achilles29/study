# Bentuk tiga dimensi — kelas 2 SD

1. **Posisi: ** Seni Rupa, Fase A, semester 2, materi 5.
2. **Isi: ** 100 soal dengan 30 mudah, 30 sedang, 40 sulit. Tiap soal empat pilihan, satu jawaban benar, dan pembahasan. Beberapa memakai tiga diagram asli.
3. **Pemeriksaan manusia: ** [Soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [sumber penulisan](naskah.txt), [riset dan batas materi](RESEARCH.md).
4. **Impor: ** [CSV](impor.csv), [checksum](impor.csv.sha256), [review](review.json), dan [audit](audit.json). Kelas `sd_2`, mapel `seni-rupa`, tingkat `advanced` untuk sulit dan `basic` untuk lainnya. Impor/aktivasi dilakukan terpusat.
5. **Gambar: ** [folder gambar](gambar/) berisi SVG sumber dan PNG. Penanda gambar tepat sesuai basename; manifest SHA PNG mentah ada pada review dan audit.
6. **Kurasi aktual: ** satu pembacaan lengkap 100 set, seluruh 400 opsi, kunci, dan pembahasan dari CSV yang diacak. Pemeriksaan terarah meliputi semua sulit, kondisi yang memengaruhi jawaban, hubungan ruang, dan gambar. Sepuluh set berubah dibaca ulang lengkap, tanpa menambah putaran penuh.
7. **Model: ** [verify.py](verify.py) memeriksa 16 kasus terbatas, antara lain pemindahan minimum, pola lipatan, komponen rakitan, bidang kubus, cakupan uji, susunan alas, dan putaran kubus. Validasi struktur grade 2 juga lulus. Model tidak menggantikan pembacaan bahasa.
8. **Batas: ** peragaan dan praktik berkarya tetap penting. Soal sulit belum dikalibrasi secara empiris. Paket ini tidak mengklaim validasi otomatis menjamin kesempurnaan atau hasil fisik yang sama pada semua bahan.


<!-- language-review-20261204-157 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 43 soal direvisi dan 57 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 15 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-157.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
