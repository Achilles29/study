# Motif hias daerah — Seni Rupa kelas 3 SD

1. Materi 04 semester 1. [impor.csv](impor.csv) berisi 100 soal: 30 mudah, 30 sedang, 40 sulit, masing-masing dengan empat opsi, kunci, dan pembahasan. Kelas `sd_3`, mapel `seni-rupa`, sulit bertingkat `advanced`, lainnya `basic`.
2. [naskah.txt](naskah.txt) memuat soal yang ditulis satu per satu; kolom ketiga menyimpan jawaban benar sebelum pengacakan. Skrip ekspor hanya mengacak dan menulis CSV, tidak membuat variasi soal otomatis.
3. [RESEARCH.md](RESEARCH.md) menjelaskan cakupan kurikulum, sumber primer untuk kawung/parang/Mega Mendung, serta batas penamaan dan klaim asal budaya. Pola latihan ciptaan siswa dibedakan dari salinan motif tradisional utuh dan dari proses batik.
4. [gambar/](gambar/) memuat dua PNG dan SVG aslinya. Diagram sambungan pita dipakai soal 87, diagram pemulihan dua sumbu cermin dipakai soal 97. Keduanya telah dibuka dan dicocokkan dengan teks, ukuran, posisi, serta kunci. Kolom `gambar` menyimpan basename; marker hanya berada dalam soal, tidak pada bahasan.
5. Kurasi pertama memeriksa Fase B, semester, fakta motif, dan konteks sumber. Kurasi kedua menelusuri seluruh stem–kunci–bahasan, menguji susunan dan perhitungan, serta memperbaiki syarat pasangan cermin yang awalnya kurang eksplisit. Kurasi ketiga memeriksa seluruh opsi sulit setelah pengacakan, mengganti pengecoh yang terlalu jauh, membedakan beberapa pertanyaan sumber dan pola yang terlalu serupa, serta memeriksa gambar.
6. Soal sulit mencakup keterkaitan beberapa syarat: arah cap dan pencerminan, pengulangan pada sambungan dan lingkaran tertutup, celah sesudah perubahan ukuran, penempatan dengan ruang tepi, serta hubungan sumber yang mandiri atau saling menyalin. Kesulitan tidak dibuat hanya dengan memperpanjang bacaan.
7. [verify.py](verify.py) memeriksa 29 model terbatas. Hasilnya membantu memeriksa perhitungan dan kemungkinan susunan, tetapi tidak menggantikan pembacaan semantik, validasi budaya oleh seluruh komunitas, atau pengujian tingkat kesulitan pada murid.
8. [audit.json](audit.json) dan [review.json](review.json) mencatat checksum CSV, tiga putaran pembacaan, serta SHA256 raw PNG. Penulis tidak melakukan impor sendiri; pengelola utama menjalankan tinjauan akhir dan pemeriksaan aplikasi.


<!-- language-review-20261204-268 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 69 soal direvisi dan 31 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 16 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-268.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
