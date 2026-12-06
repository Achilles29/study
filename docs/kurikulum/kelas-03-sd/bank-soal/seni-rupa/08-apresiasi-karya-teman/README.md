# Apresiasi karya teman — Seni Rupa kelas 3 SD

1. Materi 08 semester 2. [impor.csv](impor.csv) berisi 100 soal: 30 mudah, 30 sedang, dan 40 sulit; masing-masing empat opsi, satu kunci, dan pembahasan. Mapel `seni-rupa`, kelas `sd_3`. Sulit menggunakan tingkat `advanced`, lainnya `basic`.
2. [naskah.txt](naskah.txt) berisi naskah yang ditulis per butir. Kolom ketiganya ialah jawaban benar sebelum pengacakan. Skrip ekspor hanya mengacak opsi serta menyusun CSV.
3. [RESEARCH.md](RESEARCH.md) mencatat sumber Fase B dan buku pemerintah kelas III 2025. Materi memusatkan pengamatan karya, perbandingan beralasan, sumber maksud dan tafsir, serta penghargaan terhadap pembuat.
4. [gambar/](gambar/) memuat lima PNG dan SVG sumber yang dibuat sendiri. Empat kartu dipakai pada 61, 73, 80, 85; cermin pada 62; pita pada 78 dan 96; ujung tertutup pada 89; vas–wajah pada 94. Seluruh PNG telah dibuka serta dicocokkan dengan stem, opsi, kunci, dan bahasan.
5. Kurasi pertama memeriksa kelas, semester, bahasa seni, serta batas pengayaan. Tafsir pengamat tidak dianggap keadaan pribadi pembuat; warna tidak diberi arti tunggal untuk semua karya. Perizinan dibahas sebagai penghargaan dalam kegiatan kelas.
6. Kurasi kedua membaca ulang seluruh stem–kunci–bahasan dan memeriksa hitungan serta batas bukti. Tinggi benda dibedakan dari tinggi pajang, bagian gambar dari seluruh pajangan, bentuk asli dari batas bingkai, dan sambungan dari persilangan. Soal foto pasangan karya diperkuat menjadi tiga informasi yang harus disatukan.
7. Kurasi ketiga membaca seluruh opsi sulit setelah pengacakan dan mengecek kelima PNG. Soal yang terlalu dekat tentang jenis keterangan diganti pemilihan dua kartu dengan beberapa syarat, hubungan perbandingan tinggi, dan rute perbandingan tema–bahan. Soal sudut pandang model yang berulang diganti tinggi benda beserta alas. Label A–D dikecualikan secara eksplisit pada uji penyamaan warna.
8. [verify.py](verify.py) memeriksa 23 model terbatas, termasuk orbit cermin, pemetaan label, acuan arah, putaran, hitungan bunga, hubungan bertetangga, kombinasi kartu, urutan pembandingan, sambungan, perbandingan ukuran, pemasangan pita tanpa silang, susunan warna, rekonstruksi fragmen, bagian luas, dan sembilan kemungkinan label. Hasil ini mendukung pemeriksaan kunci dan tidak menggantikan uji psikometrik.
9. [audit.json](audit.json) serta [review.json](review.json) menyimpan checksum CSV, manifest SHA256 raw PNG, dan catatan tiga putaran. Penulis belum mengimpor; tinjauan silang, pemeriksaan native, impor serta baca balik ditangani pengelola utama.

10. Tinjauan silang memperkuat nomor 93 dengan rujukan penjelasan versi lama yang tidak otomatis berpindah ke dua burung baru; nomor 97 dengan rantai lukisan–foto terpotong–sketsa–tambahan digital; dan nomor 87 dengan dua batas pembicaraan yang perlu dihormati bersama. Tiga set lengkap dibaca ulang, 23 model lulus, serta kelima PNG tetap identik.


<!-- language-review-20261204-272 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 56 soal direvisi dan 44 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 7 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-272.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
