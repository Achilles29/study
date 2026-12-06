# Cetak dan kolase — kelas 2 SD

1. **Posisi: ** Seni Rupa, Fase A, semester 1, materi 4.
2. **Isi: ** 100 soal; mudah 1–30, sedang 31–60, sulit 61–100. Setiap soal mempunyai empat pilihan, satu kunci, dan pembahasan. Sebagian soal menggunakan dua diagram asli.
3. **Baca soal: ** [Soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md). [Sumber penulisan](naskah.txt) menyimpan jawaban benar sebelum pilihan diacak.
4. **Impor: ** [impor.csv](impor.csv), kelas `sd_2`, mapel `seni-rupa`, tingkat `basic` atau `advanced`. [Checksum](impor.csv.sha256), [review](review.json), dan [audit](audit.json) mencatat versi yang dikurasi. Aktivasi dilakukan melalui impor terpusat.
5. **Riset dan gambar: ** [Catatan riset](RESEARCH.md); berkas SVG sumber dan PNG siap pakai berada dalam [gambar](gambar/). Penanda gambar pada soal cocok dengan basename PNG dan manifest SHA.
6. **Kurasi yang dilakukan: ** satu pembacaan aktual 100 soal, seluruh 400 pilihan, kunci, dan pembahasan dari CSV yang sudah diacak. Pemeriksaan terarah meliputi 40 soal sulit, gambar, kondisi percobaan, batas bukti, dan pilihan yang dapat menimbulkan tafsir ganda. Sebanyak 32 set yang berubah dibaca ulang lengkap; presisi akhir 65/75/93 serta konteks gambar 83 juga dibaca ulang.
7. **Pemeriksaan tambahan: ** [verify.py](verify.py) memeriksa 16 kasus terbatas yang membutuhkan penelusuran pilihan/urutan; validasi struktur grade 2 lulus. Pemeriksaan tersebut membantu menemukan kesalahan hitung dan tidak menggantikan pembacaan bahasa atau praktik berkarya.
8. **Batas: ** label sulit menunjukkan pengayaan penalaran dalam konteks seni, belum merupakan hasil kalibrasi empiris. Jawaban teori tidak menggantikan keterampilan membuat karya. Tidak ada klaim bahwa validasi struktur menjamin seluruh mutu soal.


<!-- language-review-20261204-156 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dibaca ulang; 36 soal direvisi dan 64 soal yang memenuhi penilaian editorial dipertahankan tanpa perubahan versi. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 16 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-156.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.
