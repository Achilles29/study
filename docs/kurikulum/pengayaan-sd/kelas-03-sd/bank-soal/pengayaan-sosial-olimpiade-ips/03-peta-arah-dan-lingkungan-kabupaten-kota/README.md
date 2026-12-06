# Peta, arah, dan lingkungan kabupaten/kota — Pengayaan IPS kelas 3 SD

1. Semester 1, materi 3 sesuai [kurikulum pengayaan IPS](../../../pengayaan-sosial-olimpiade-ips.md). Materi melengkapi peta IPAS Fase B. Semua wilayah, denah, jadwal, tarif, serta ketentuan akses merupakan rekaan pembelajaran.
2. Paket berisi 100 soal: nomor 1–30 mudah (`basic`), 31–60 sedang (`basic`), dan 61–100 sulit (`advanced`). Kelas `sd_3`; master mata pelajaran `pengayaan-sosial-olimpiade-ips`.
3. [Soal dan pembahasan](soal-dan-pembahasan.md) menampilkan semua pilihan, kunci, alasan, serta gambar. [impor.csv](impor.csv) mengikuti format aplikasi. [naskah.txt](naskah.txt) merupakan sumber tulisan individual.
4. [Riset](RESEARCH.md) mencatat Panduan IPAS 2025 halaman cetak 26–27, sumber primer orientasi, legenda, dan skala yang benar dibaca, serta batas penerapannya. Paket tidak diklaim identik dengan kisi-kisi resmi OSN 2026.
5. Lima ilustrasi SVG/PNG asli: peta layanan Soka untuk nomor 1/4/8/17/32, rute singgah 61, lembar bertumpang 73, dua zona 84, dan jembatan khusus 96. Semua PNG dibuka pada resolusi asli. Sembilan referensi cocok dan label terbaca. Data penting juga diberikan dalam teks. Checksum berkas PNG mentah tersimpan pada `sha256_images` di [review.json](review.json).
6. [verify_models.py](verify_models.py) memeriksa 40 aspek berhingga dari seluruh soal sulit; lihat [hasil pemeriksaan](verifikasi-model.txt). Model memeriksa aturan formal yang dinyatakan. Bahasa, pilihan jawaban, gambar, cakupan data, dan tujuan perjalanan dibaca terpisah; model bukan kalibrasi kesulitan empiris atau pemeriksaan rute kota nyata.
7. Tiga kurasi penulis telah dilaksanakan: seluruh 100 set dan 400 pilihan; seluruh 100 stimulus, kunci, dan pembahasan; kemudian seluruh 400 pilihan serta 40 soal sulit dibaca ulang. Lingkup dan perubahan nyata tercatat di [review.json](review.json).
8. Pembahasan membedakan ukuran tampilan, lokasi dan akses, wilayah dan zona layanan, ruas dan pos, panjang, waktu dan tarif, perjalanan pergi dan pulang, serta urutan rute. Arah mengikuti penunjuk. Warna atau garis terpendek tidak dijadikan jaminan akses.
9. Silang independen penuh telah selesai: 100 set dan 400 pilihan, lima PNG, serta 40 model. Delapan set nomor 9/14/20/71/77/88/94/95 direvisi dan dibaca ulang penulis. Tinjauan ulang independen atas delapan set lengkap telah menyetujui hasil revisi tanpa temuan lanjutan; paket telah diimpor terpusat dan aktif. Seluruh 100 soal cocok pada pembacaan balik database; lihat [bukti impor](import-receipt.json) dan bagian `import` pada [review.json](review.json).


<!-- language-review-20261204-307 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 31 soal direvisi dan 69 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 2 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-307.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
