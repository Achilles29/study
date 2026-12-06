# Kolase serta cetak — Seni Rupa kelas 3 SD

1. Materi 05, semester 2. [impor.csv](impor.csv) berisi 100 soal: 30 mudah, 30 sedang, 40 sulit, dengan empat opsi, satu kunci, dan pembahasan tiap soal. Kelas `sd_3`, mapel `seni-rupa`; sulit memakai tingkat `advanced`, lainnya `basic`.
2. [naskah.txt](naskah.txt) menyimpan teks yang ditulis per soal dan jawaban benar pada kolom ketiga sebelum pengacakan. Skrip ekspor hanya menyusun CSV; variasi soal tidak dihasilkan dengan mengganti nama atau angka otomatis.
3. [RESEARCH.md](RESEARCH.md) memuat sumber kurikulum dan buku pemerintah kelas III 2025. Bahan yang tetap menjadi tempelan dibedakan dari alat pemindah warna serta penutup yang diangkat kembali. Data pengeringan, kemampuan alat, dan uji gantung dibatasi pada model yang dinyatakan dalam soal.
4. [gambar/](gambar/) berisi tiga PNG dan SVG sumber untuk soal 80, 85, 93: pembukaan lipatan, persilangan anyaman, dan minimum lokasi lem pada enam pita. Ketiganya sudah dibuka serta dibandingkan dengan teks, opsi, kunci, dan pembahasan. Marker gambar hanya ada pada stem; kolom CSV `gambar` memakai basename yang sama.
5. Tiga putaran kurasi dilakukan: pemeriksaan lingkup dan istilah; pembacaan ulang 100 stem–kunci–bahasan disertai model; kemudian pembacaan 40 set opsi sulit sesudah pengacakan, pembatasan klaim, keselarasan gambar, dan pemeriksaan pengulangan. Beberapa soal diganti substantif karena terlalu mirip: perahu dua sisi, penghitungan himpunan kedua, dan perencanaan tiga bunga dengan sela.
6. Soal sulit yang ditingkatkan meliputi diagnosis sudut cap lewat putaran dan penggantian kertas, alokasi tiga bahan berdasar sifat, minimum pertukaran tiga bentuk, perbandingan foto yang arahnya berubah, perak dengan acuan terang, minimum lokasi perekat, serta laporan yang hanya sebagian benar.
7. [verify.py](verify.py) mengecek 24 model terbatas untuk penutupan bidang, waktu, jumlah bahan, lipatan, anyaman, operasi bentuk, pemilihan lokasi, dan laporan. Model tidak menjamin kualitas semantik semua soal, tidak menggantikan praktik bahan, dan bukan kalibrasi tingkat kesulitan pada murid.
8. [review.json](review.json) menyimpan SHA256 CSV serta raw PNG, dan [audit.json](audit.json) mencatat hasil struktur serta kurasi. Penulis belum mengimpor; pengelola utama melakukan tinjauan akhir, pemeriksaan native, dan publikasi.

Koreksi terarah 10 November 2026: butir 6 memperjelas pengecoh menjadi “kain dari serat plastik”, karena kain tenun dapat memakai serat tumbuhan. Kunci tetap daun gugur; seluruh 100 butir dibaca balik melalui model aplikasi dan cocok.


<!-- language-review-20261204-269 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 86 soal direvisi dan 14 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 22 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-269.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
