# Siklus hidup dan variasi — Kelas 3 SD

1. Mapel `pengayaan-sains-olimpiade-ipa`, kelas `sd_3`, semester 1, unit 03. Pengayaan ini melengkapi IPAS Fase B.
2. Jumlah 100 soal: 30 mudah, 30 sedang, 40 sulit. `advanced` untuk sulit dan `basic` untuk lainnya.
3. Periksa [naskah lengkap](soal-dan-pembahasan.md) atau [CSV impor](impor.csv). Setiap soal mempunyai empat opsi, satu kunci, dan pembahasan.
4. Seluruh skenario dapat dibaca melalui teks. Foto yang disebut adalah bagian cerita pengamatan dengan data dijelaskan, bukan rujukan aset yang belum tersedia. Kolom `gambar` kosong seluruhnya.
5. Cakupan: tahap kupu-kupu, belalang, contoh katak kolam, ayam; pertumbuhan tanaman; variasi antarindividu; kebutuhan tahap; identitas pengamatan; pengaruh campuran umur dan batas kesimpulan.
6. Kesulitan diperluas melalui aliran antartahap, pencocokan identitas, durasi yang belum diketahui, pengamatan berselang, pembulatan ukuran, dan kecocokan sumber makanan. Istilah genetika formal tidak diwajibkan.
7. Lama tahap, jumlah menetas, batas pertambahan per hari, serta sumber daya pada soal adalah aturan model yang disebutkan. Tidak menjadi ramalan untuk semua hewan/tumbuhan atau instruksi mengurangi perawatan makhluk hidup.
8. Pengamatan tidak meminta menangkap satwa, membuka pupa, memindahkan berudu liar, atau merusak habitat. Pemesanan tanaman siap pakai pada76 dibedakan dari lama tumbuh daun/bunga.
9. [RESEARCH.md](RESEARCH.md) memuat sumber primer serta batas penggunaan. [review.json](review.json) memuat tiga tahap kurasi penulis; [audit.json](audit.json) menyimpan audit format dan SHA.
10. `python3 verifikasi_model.py` menjalankan 40 pemeriksaan pada 40 butir sulit berbeda. Kekuatan model beragam: ada enumerasi/optimasi lengkap, ada pemeriksaan aritmetika bagian data. Semuanya melengkapi pembacaan semantik, bukan menggantikan pemeriksaan konsep/fisiologi. Fakta variasi tetap ditelaah menggunakan sumber primer.
11. SHA-256 CSV: `33b376f341babd297e4645bbfa21f8b2f724a804d5596edf35785fe89113caf3`.
12. Status penulis: siap tinjauan pengelola sebelum impor. Penulis tidak mengimpor database; bukti penerbitan terbaru akan ditambahkan pengelola pada `review.json`.


<!-- language-review-20261204-299 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 42 soal direvisi dan 58 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 4 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-299.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
