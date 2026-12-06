# PJOK kelas 3 SD — Gizi seimbang serta kebersihan

1. Materi ketujuh PJOK kelas 3, semester 2, mengikuti `../../../pjok.md` pada rancangan kurikulum Project Pintar. CP Fase B berlaku untuk kelas III–IV; pembagian materi per semester merupakan rancangan aplikasi.
2. Terdapat 100 soal: 30 mudah, 30 sedang, 40 sulit. Baris 1–30 mudah, 31–60 sedang, 61–100 sulit. Soal sulit memakai penalaran lanjut dalam konteks pangan dan kebersihan, bukan standar medis atau klaim adanya olimpiade PJOK nasional.
3. `impor.csv` berisi empat pilihan, satu kunci, dan pembahasan setiap soal. Master mata pelajaran memakai `penjaskes`, kelas `sd_3`; level `basic` untuk mudah/sedang, `advanced` untuk sulit.
4. `soal-dan-pembahasan.md` memudahkan pemeriksaan manusia. `naskah.txt` merupakan sumber yang ditulis per butir; jawaban pertama di sumber adalah jawaban benar, sedangkan urutan pada CSV sudah diacak. Kunci CSV yang digunakan saat impor.
5. `RESEARCH.md` menjelaskan sumber, pembatasan materi, serta pemetaan. `review.json` mencatat tiga putaran kurasi penulis dan checksum. `audit.json` hanya memuat pemeriksaan struktur, bukan bukti kebenaran makna.
6. `verifikasi_model.py` memeriksa 32 model numerik/logika secara terpisah; pembacaan isi dan keamanan usia tetap dilakukan oleh penulis dan pemeriksa silang.
7. Semua informasi disediakan dalam teks; tidak ada rujukan gambar atau audio yang perlu diunduh. Gambar bersifat opsional dalam paket ini.
8. Ukuran kartu, biaya, waktu, ruang pendingin, dan porsi kegiatan adalah data soal. Anak tidak diminta menetapkan dosis makan, menilai tubuh teman, mencoba makanan yang dibatasi keluarganya, memasak dengan alat berbahaya, atau menilai keamanan pangan hanya dari tanggal.
9. Status: kurasi dan impor selesai; 100 soal aktif, dengan baca balik cocok 100/100. Bukti: [rekam impor](import-receipt.json).

Checksum SHA-256 CSV: `bf677c6a70f075ba09390409f1436e16a3252be95a19febae08c635469668159`


<!-- language-review-20261204-255 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 41 soal direvisi dan 59 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 6 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-255.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
