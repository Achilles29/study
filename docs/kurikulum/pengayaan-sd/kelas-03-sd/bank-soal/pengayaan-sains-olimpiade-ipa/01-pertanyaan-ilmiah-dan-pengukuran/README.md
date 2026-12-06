# Pertanyaan ilmiah dan pengukuran — Pengayaan IPA kelas 3 SD

1. Unit pertama semester 1, sesuai [kurikulum pengayaan IPA kelas 3](../../../pengayaan-sains-olimpiade-ipa.md). Jalur pengayaan melengkapi IPAS Fase B; bukan mata pelajaran nasional terpisah.
2. Terdapat 100 soal: nomor 1–30 mudah, 31–60 sedang, 61–100 sulit. Semua mempunyai empat opsi, satu kunci, serta pembahasan. Master mapel `pengayaan-sains-olimpiade-ipa`, kelas `sd_3`; tingkat `basic` untuk mudah/sedang dan `advanced` untuk sulit.
3. [impor.csv](impor.csv) merupakan berkas impor. [soal-dan-pembahasan.md](soal-dan-pembahasan.md) memuat soal, pilihan, kunci, pembahasan, serta gambar untuk pemeriksaan manusia. `naskah.txt` ialah sumber tiap butir sebelum pengacakan; jawaban pertama di sumber adalah jawaban benar, sedangkan kunci CSV mengikuti hasil acak.
4. Dua diagram baru tersedia dalam folder `gambar/`, masing-masing SVG sumber dan PNG. Diagram pita dipakai pada 18/31/74, neraca pada 52/62. Skala dibaca dari angka yang digambar, bukan ukuran fisik layar. Seluruh fakta yang diperlukan tampak jelas; alt gambar pada Markdown menyebut data yang sama.
5. [RESEARCH.md](RESEARCH.md) mencatat sumber yang benar-benar dibaca dan batas akses silabus OSN 2026. Istilah olimpiade berarti pengayaan penalaran bertahap, bukan klaim paket identik kisi-kisi seleksi resmi. Kesulitan praktis tetap dapat ditinjau melalui uji coba guru/murid.
6. [review.json](review.json) mencatat tiga putaran kurasi. Pemeriksaan struktur di `audit.json` terpisah dari pembacaan makna. `verifikasi_model.py` menjalankan 39 pemeriksaan model pada soal sulit; nomor 78 diperiksa manual sebagai rentang perubahan waktu.
7. `bangun_paket.py` menserialisasi naskah yang ditulis per butir dan menautkan gambar lokal. Tidak membuat isi soal dari pola otomatis. Menjalankannya ulang akan mengubah artefak audit, sehingga paket yang sudah terbit perlu dikoordinasikan sebelum dibangun ulang.
8. Simulasi alat salah cetak, pergeseran pembacaan, batas kesalahan, aliran tetap, dan jam pasir ideal merupakan ketentuan eksplisit pada soal. Data tersebut tidak dijadikan jaminan semua alat nyata berperilaku sama. Percobaan menggunakan bahan aman dan pendamping; tidak ada percobaan mencicipi bahan tidak dikenal atau penanganan listrik oleh anak.
9. Status: kurasi dan impor selesai; 100 soal aktif, dengan baca balik cocok 100/100. Bukti: [rekam impor](import-receipt.json).

Checksum SHA-256 CSV: `d9c81925c6b0ae9c33cf2f352b489885189286344b2a6639d349d899c56cdc95`


<!-- language-review-20261204-297 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 76 soal direvisi dan 24 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 4 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-297.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
