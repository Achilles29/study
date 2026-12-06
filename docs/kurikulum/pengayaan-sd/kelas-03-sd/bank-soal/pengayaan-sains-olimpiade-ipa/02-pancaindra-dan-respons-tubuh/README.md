# Pancaindra dan respons tubuh — Kelas 3 SD

1. Mata pelajaran: Pengayaan Sains dan Persiapan Olimpiade IPA (`pengayaan-sains-olimpiade-ipa`).
2. Kelas `sd_3`, semester 1, materi 02. Pengayaan melengkapi IPAS Fase B; bukan mata pelajaran wajib nasional tersendiri.
3. Jumlah: 100 soal pilihan ganda, 30 mudah, 30 sedang, 40 sulit. Soal sulit memakai tingkat `advanced`; lainnya `basic`.
4. Baca [soal dan pembahasan](soal-dan-pembahasan.md) untuk memeriksa seluruh opsi dan kunci. Berkas [impor.csv](impor.csv) memuat teks yang sama dalam format impor.
5. Paket ini memakai teks lengkap. Nama kartu, urutan nada, dan model pada soal merupakan uraian skenario; tidak merujuk gambar atau audio yang hilang. Kolom `gambar` kosong seluruhnya.
6. Topik: fungsi indra; hubungan informasi, saraf, dan tanggapan; perbedaan aroma dan rasa dasar; kekeliruan peta lidah; akses informasi; pengamatan terkendali dan batas kesimpulan.
7. Tantangan sulit mencakup dua hipotesis, catatan salah, kemungkinan yang tersisa, perbandingan bagian benar, ambang dalam model, dan penggabungan bukti beberapa indra. Aturan model selalu diberikan; tidak dianggap norma kesehatan anak.
8. Tidak ada tugas menghirup bahan tak dikenal, mencicipi bahan percobaan, menatap matahari, memaparkan bunyi keras, atau menilai diagnosis dari permainan. Contoh gangguan/keluhan mengarahkan anak meminta bantuan orang dewasa.
9. Riset dan batas penggunaan sumber: [RESEARCH.md](RESEARCH.md). Tiga tahap kurasi dan keterbatasan model tercatat dalam [review.json](review.json), audit format di [audit.json](audit.json).
10. Pemeriksaan mandiri: `python3 verifikasi_model.py`. Ada 32 pemeriksaan model pada 31 butir berbeda, termasuk satu contoh nonbulat tambahan. Sembilan butir sulit lainnya dinilai melalui pembacaan konsep/sumber, bukan dipaksakan menjadi hitungan.
11. SHA-256 CSV: `97b7442765ac7a653a92eeaeea2cbe411293426c93ae703a977123593f2a8265`.
12. Status: kurasi dan impor selesai; 100 soal aktif, dengan baca balik cocok 100/100. Bukti: [rekam impor](import-receipt.json).


<!-- language-review-20261204-298 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 49 soal direvisi dan 51 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 6 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-298.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
