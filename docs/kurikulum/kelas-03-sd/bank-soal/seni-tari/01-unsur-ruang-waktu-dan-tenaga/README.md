# Unsur ruang, waktu, dan tenaga — Seni Tari kelas 3 SD

1. Materi 01 semester 1. [impor.csv](impor.csv) memuat 100 soal: 30 mudah, 30 sedang, dan 40 sulit; masing-masing empat opsi, satu kunci, dan pembahasan. Mapel `seni-tari`, kelas `sd_3`. Sulit menggunakan tingkat `advanced`, lainnya `basic`.
2. [naskah.txt](naskah.txt) menyimpan soal yang ditulis per butir. Jawaban benar berada pada kolom ketiga sebelum pengacakan. Skrip ekspor hanya mengacak opsi serta menyusun format CSV.
3. [RESEARCH.md](RESEARCH.md) mencatat panduan resmi 2025 dan batas pengayaan. Fokusnya penggunaan ruang, tempo, ritme, durasi, kualitas tenaga, level, serta arah hadap.
4. [gambar/](gambar/) memuat empat PNG dan SVG sumber: nomor 62 rentangan awal pada satu garis ruang, 72 dua lintasan dengan ujung sama, 74 level dalam rentang waktu, dan 90 ruang dua ukuran pose. Seluruh PNG sudah dibuka serta diperiksa bersama teks dan kunci. Marker serta kolom gambar memakai basename sama; bahasan tidak memuat marker.
5. Kurasi pertama memeriksa sumber, kelas, semester, dan istilah. Tempo dibedakan dari durasi, tenaga dari bunyi, serta arah hadap dari perjalanan. Soal lebar rentangan tidak menganggap kuat atau cepat sebagai akibat yang otomatis.
6. Kurasi kedua membaca seluruh naskah dan pembahasan serta memeriksa hitungan. Kekeliruan awal tentang kiri–kanan saat penari membelakangi pengamat diperbaiki menjadi situasi saling berhadapan yang tepat. Acuan ruang, jeda, selang gerak, dan arti satu petak diperjelas; angka negatif pada model ruang dihapus agar cukup dijelaskan dengan batas atas–bawah.
7. Kurasi ketiga membaca seluruh hasil stem–kunci–bahasan dan 40 set opsi sulit setelah pengacakan. Soal tempo serta jangkauan yang terlalu dekat diganti; ritme mendapat butir tersendiri. Istilah pose yang semula memuat tempo diganti versi gerak. Pengecoh jalur sempit diperbaiki menjadi strategi waktu yang relevan, bukan klaim bahwa pelambatan memperlebar ruang. Tiga PNG dibuka dan dicocokkan.
8. [verify.py](verify.py) memeriksa 39 model terbatas: batas rentangan, arah tubuh, pilihan waktu, urutan level, pertukaran durasi, lintasan, tumpang tindih waktu, rekaman balik, jarak minimum antarfoto, mayoritas kualitas gerak, kecocokan ukuran, dan jumlah versi. Model mendukung pemeriksaan kunci, bukan jaminan tanpa kesalahan atau bukti kesulitan psikometrik.
9. [audit.json](audit.json) dan [review.json](review.json) memuat checksum CSV serta SHA256 raw PNG. Penulis belum mengimpor. Tinjauan silang, pemeriksaan native, impor dan baca balik ditangani pengelola utama.

10. Tinjauan silang mengganti empat soal yang terlalu langsung atau dekat: nomor 75 menjadi pembagian gerak dengan tiga kelompok syarat; 79 pilihan variasi dengan pembatas; 90 rute yang mempertimbangkan ukuran pose; dan 97 kesamaan waktu serta arah pada dua siklus. Nomor 86 memperjelas panjang lintasan. Kelima set lengkap dibaca ulang, 39 model lulus, dan satu diagram baru nomor 90 dibuka. Tiga PNG sebelumnya tetap identik.


<!-- language-review-20261204-273 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 53 soal direvisi dan 47 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 7 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-273.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
