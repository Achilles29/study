# Proses revisi — Seni Rupa kelas 3 SD

1. Materi 07 semester 2. [impor.csv](impor.csv) berisi 100 soal: 30 mudah, 30 sedang, dan 40 sulit, dengan empat pilihan, satu kunci, dan pembahasan. Mapel `seni-rupa`, kelas `sd_3`; tingkat `advanced` untuk sulit, `basic` untuk lainnya.
2. [naskah.txt](naskah.txt) menyimpan soal yang ditulis per butir. Jawaban benar terdapat pada kolom ketiga sebelum pengacakan. Skrip ekspor hanya menyusun CSV dan mengacak letak opsi.
3. [RESEARCH.md](RESEARCH.md) menjelaskan sumber pemerintah serta batas pengayaan. Fokus materi ialah pengamatan hasil, tujuan yang dipertahankan, percobaan, dokumentasi, pilihan tindakan, dan revisi terarah.
4. [gambar/](gambar/) memuat tiga PNG beserta SVG sumber: nomor 65 penutup noda, 93 bagian dalam huruf hias, dan 99 pertukaran motif. Ketiganya sudah dibuka dan dicocokkan dengan stem, opsi, kunci, serta bahasan. Marker dan kolom gambar memakai basename sama; bahasan tidak memuat marker.
5. Kurasi pertama memeriksa kelas, semester, istilah, dan keterkaitan pengayaan dengan proses revisi. Kurasi kedua membaca seluruh stem–kunci–bahasan dan memeriksa hitungan, urutan, batas tindakan, serta hubungan lapisan. Skenario cat diperjelas sebagai campuran dalam wadah yang belum dipakai.
6. Kurasi ketiga membaca seluruh opsi sulit sesudah pengacakan dan memeriksa diagram. Soal tata judul yang terlalu dekat diganti menjadi aturan gambar bertaut; penghitungan sisa bahan diganti penelusuran URUNG; dugaan perubahan awan diganti perbaikan kontras pada dua latar. Soal pusat mata, lubang huruf, dan halaman berlipat diperkuat dengan beberapa syarat yang diperiksa bersama.
7. [verify.py](verify.py) memeriksa 31 model terbatas: pertukaran minimum, komposisi transformasi, ketercapaian pola warna, penutup persegi panjang, simetri, batas posisi, tata huruf, riwayat URUNG, ketergantungan urutan, salinan versi, lubang, campuran, perbandingan ukuran, pemilihan sasaran tindakan, kontras, bidang putih tertutup, pasangan tindakan, penggantian warna–bentuk, dan keterkaitan gambar. Model tidak menggantikan pembacaan semantik atau uji psikometrik.
8. [audit.json](audit.json) dan [review.json](review.json) menyimpan hasil pemeriksaan, checksum CSV, dan SHA256 raw PNG. Paket siap untuk tinjauan silang dan pemeriksaan native oleh pengelola utama; penulis tidak mengimpor sendiri.

9. Tinjauan silang menambahkan larangan tambalan, sisipan, dan sambungan pada daun satu potong; memperjelas tujuan mulut serta tulisan tidak simetris; dan mengganti dua soal langsung dengan riwayat bunga baru/gugur serta jumlah kelopak terpasang/terlihat. Lima butir beserta seluruh opsi dan bahasannya diperiksa ulang. Ketiga PNG tidak berubah.


<!-- language-review-20261204-271 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 69 soal direvisi dan 31 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 8 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-271.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
