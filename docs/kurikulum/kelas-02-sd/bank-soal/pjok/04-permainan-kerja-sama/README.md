# Permainan kerja sama — kelas 2 SD

1. PJOK materi 4 semester 1, Fase A; CSV memakai master `penjaskes`, kelas `sd_2`.
2. Ada 100 soal: 30 mudah, 30 sedang, 40 sulit. Meliputi peran, komunikasi, koordinasi, partisipasi, perencanaan alat dan peninjauan hasil. Aturan simulasi tidak menjadi target performa fisik.
3. Baca [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [CSV impor](impor.csv) dan [papan peran](gambar/lingkar-peran.png). Satu PNG asli dipakai tujuh soal.
4. [Riset primer](RESEARCH.md) dibaca sebelum penulisan. [Kurasi](review.json) mencatat satu pembacaan aktual 100 set/400 pilihan dan pembacaan ulang 12 set berubah.
5. `python verify_models.py` memeriksa 11 bagian yang memerlukan enumerasi atau penelusuran keadaan. Batas pemeriksaan disebut di sumber; ini tidak menggantikan penilaian bahasa dan konsep.
6. Penulis tidak mengimpor database. Impor dilakukan terpusat; sumber dan pembangun disertakan untuk pemeriksaan dan tidak dibangun ulang sesudah terbit.


<!-- language-review-20261204-140 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 78 soal direvisi dan 22 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 11 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-140.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
