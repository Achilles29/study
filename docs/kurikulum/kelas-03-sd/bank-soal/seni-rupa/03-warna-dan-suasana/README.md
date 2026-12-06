# Warna dan suasana — Seni Rupa kelas 3 SD

1. Materi 03, semester 1. [impor.csv](impor.csv) memuat 100 soal: 30 mudah, 30 sedang, 40 sulit. Seluruhnya mempunyai empat opsi, satu kunci, dan pembahasan.
2. [naskah.txt](naskah.txt) menyimpan jawaban benar pada kolom ketiga sebelum pengacakan. Kode kelas `sd_3`, mapel `seni-rupa`; sulit memakai tingkat `advanced`, lainnya `basic`.
3. [RESEARCH.md](RESEARCH.md) mencatat model cat merah–kuning–biru, rujukan Fase B dan buku kelas III, serta pembatas penafsiran suasana. Model cat tidak disamakan dengan pencampuran cahaya layar. Percobaan khusus memberi data hasilnya dalam soal.
4. Empat diagram asli berada di [gambar/](gambar/), masing-masing PNG serta SVG sumber: lingkaran warna, tumpang plastik, petak palet, dan dua langkah pencerminan/putaran terang-gelap. Keempat PNG sudah dibuka dan diperiksa. Pada diagram plastik, ukuran kedua lembar disamakan antarcontoh; pada diagram dua langkah, gambar akhir sengaja kosong.
5. Marker `[GAMBAR: nama.png]` ada pada empat stem, dan kolom CSV `gambar` berisi basename yang sama. Tidak ada marker gambar pada bahasan. [review.json](review.json) menyimpan SHA256 raw PNG di `sha256_images`.
6. Tiga putaran kurasi mencakup lingkup dan fakta, pembacaan ulang semua kunci/opsi/bahasan, lalu keterbacaan, keselarasan gambar, dan duplikasi. Tugas resep yang terlalu mirip diganti dengan pembedaan media, percobaan tumpang, petak dua jenis kelompok, serta pemindahan campuran ke wadah bernama warna lain.
7. [verify.py](verify.py) mengecek 26 model terbatas, terutama perencanaan bahan, kapasitas, susunan warna, hubungan peran, dan transformasi. Model tidak menggantikan kurasi interpretasi suasana, pengujian psikometrik, atau percobaan fisik semua pigmen.
8. Pembahasan menyebut ciri/teks opsi, bukan urutan sebelum pengacakan. Penulis belum mengimpor; pengelola utama meninjau checksum dan hasil native sebelum publikasi.

9. Tinjauan tambahan memperkuat empat soal sulit: optimasi pencucian kuas dengan urutan lapisan, perbaikan petak yang menjaga seluruh baris dan kolom, ruang kemungkinan gradasi berbatas, serta pemilihan palet dengan pasangan berseberangan. Empat gambar tidak berubah.


<!-- language-review-20261204-267 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 68 soal direvisi dan 32 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 10 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-267.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
