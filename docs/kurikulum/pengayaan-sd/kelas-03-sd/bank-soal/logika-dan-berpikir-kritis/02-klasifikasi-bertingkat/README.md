# Klasifikasi bertingkat — Kelas 3 SD

1. Unit 2 semester 1 [kurikulum pengayaan logika](../../../logika-dan-berpikir-kritis.md). Pengayaan lintas pelajaran, bukan mata pelajaran wajib baru.
2. Berisi 100 soal: 30 mudah, 30 sedang, 40 sulit. Tantangan sulit berupa hierarki, irisan, aturan bersyarat, optimasi kategori dan kecukupan informasi; belum dikalibrasi lewat peserta olimpiade.
3. [Naskah siap dibaca](soal-dan-pembahasan.md) memuat seluruh soal, pilihan, kunci, pembahasan dan gambar. [CSV impor](impor.csv) menjadi acuan impor dan huruf kunci. [Naskah penulis](naskah.txt) menyimpan satu baris per soal, jawaban benar sebelum pengacakan.
4. [Riset](RESEARCH.md), [tiga putaran kurasi](review.json), [audit struktur](audit.json), [40 model terpisah](verify.py). Seluruh 100 set/400 opsi dibaca, seluruh 40 sulit dibaca kembali, revisi ditinjau lengkap. Hasil model melengkapi pemeriksaan semantik.
5. Tiga PNG asli beserta SVG di [folder gambar](gambar): delapan kartu, pohon keping, dan diagram dua kelompok. Semuanya dibuka;18 soal memakai gambar. Warna juga ditulis dengan kata, ukuran diberi label.
6. Status: kurasi dan impor selesai; 100 soal aktif, dengan baca balik cocok 100/100. Bukti: [rekam impor](import-receipt.json).
7. SHA-256 CSV: `57f1678d63138a0978b9672e6606bc51631b46ee93a27b65c24df4f5cd375262`. Manifest sidik PNG ada pada review.json.


<!-- language-review-20261204-282 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 61 soal direvisi dan 39 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. Tidak ada perubahan media.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-282.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
