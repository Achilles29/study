# Karya tiga dimensi — Seni Rupa kelas 3 SD

1. Materi 06 semester 2. [impor.csv](impor.csv) berisi 100 soal: 30 mudah, 30 sedang, 40 sulit, tiap soal mempunyai empat opsi, satu kunci, dan pembahasan. Kode kelas `sd_3`, mapel `seni-rupa`; sulit bertingkat `advanced`, lainnya `basic`.
2. [naskah.txt](naskah.txt) menyimpan teks soal yang ditulis per butir dan jawaban benar pada kolom ketiga sebelum pengacakan. Skrip ekspor hanya mengacak opsi dan menyusun CSV.
3. [RESEARCH.md](RESEARCH.md) memuat acuan Fase B dan bab bentuk tiga dimensi dalam buku pemerintah kelas III 2025. Pengayaan ruang, jaring, dan jumlah sambungan dibedakan dari tuntutan bab nasional. Ukuran, hasil uji, dan batas perlakuan mengikuti skenario yang diberikan.
4. [gambar/](gambar/) memuat tiga PNG serta SVG sumber. Soal 61 memakai tampak susunan kubus, 62 dan 63 memakai jaring kotak, 75 memakai dua rangka berbagi satu bidang. Ketiga PNG telah dibuka dan dicocokkan dengan teks, opsi, kunci, dan bahasan. Kolom `gambar` serta marker memuat basename yang sama; bahasan tidak memuat marker.
5. Kurasi pertama memeriksa cakupan kelas, semester, istilah bahan, dan pengayaan. Kurasi kedua membaca ulang seluruh stem–kunci–bahasan serta menghitung susunan, sambungan, dan bahan. Draf tinggi bangunan yang belum mempunyai hasil bulat diperbaiki sebelum ekspor final; seluruh opsi dihitung kembali.
6. Kurasi ketiga membaca seluruh opsi sulit setelah pengacakan, memeriksa gambar, dan membedakan soal yang terlalu dekat. Soal rasio bahan kedua diganti inferensi foto warna bidang; urutan foto menjadi keadaan yang sebagian dapat dibalik; penghubung tunggal menjadi optimasi gabungan Y/lurus; penghitungan daun diganti pertumbuhan ujung; diorama memakai beberapa syarat letak dan warna. Tugas yang memakai arah ruangan ditulis dengan istilah Indonesia.
7. [verify.py](verify.py) memeriksa 33 model terbatas, antara lain pelipatan dengan orientasi bidang 3D, kemungkinan tumpukan, graf rangka, pasangan bidang, bidang kubus, kelompok sambungan, bahan sisa, ukuran penghubung, dan susunan diorama. Model mendukung pemeriksaan kunci; ia tidak menggantikan tinjauan semantik atau pengujian psikometrik.
8. [audit.json](audit.json) dan [review.json](review.json) menyimpan catatan kurasi, checksum CSV, serta SHA256 raw PNG. Penulis belum mengimpor; tinjauan akhir dan pemeriksaan native ditangani pengelola utama.

9. Tinjauan pengelola memperkuat lima butir sulit: pemilihan urutan dengan waktu tunggu, tiga gelang dengan satu sambungan dibuka, massa serta cara pajang akhir, orientasi yang cocok pada dua ruang, dan bukaan untuk dua sasaran dengan satu sisi wajib utuh. Ketiga gambar sumber tetap identik.


<!-- language-review-20261204-270 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 84 soal direvisi dan 16 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 19 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-270.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
