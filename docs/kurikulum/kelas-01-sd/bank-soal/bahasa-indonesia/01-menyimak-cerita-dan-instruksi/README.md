# Menyimak cerita dan instruksi singkat — Kelas 1 SD

Semester 1. Berkas `impor.csv` memuat 100 soal pilihan ganda: mudah 30, sedang 30, sulit 40. Kolom kesulitan dan kode mapel/kelas sudah mengikuti format impor Project Pintar.

## Isi folder

1. `impor.csv` — soal, empat pilihan, kunci, pembahasan, tingkat, dan nama gambar.
2. `gambar/` — ilustrasi PNG yang dirujuk kolom `gambar` dan penanda `[GAMBAR: nama.png]`.
3. `audit.json` — ringkasan jumlah serta pemeriksaan struktur.

## Catatan mutu

1. Soal ditulis khusus untuk bank ini dan disesuaikan dengan lingkup CP Fase A serta materi kelas 1. Naskah tidak menyalin soal buku.
2. Tingkat sulit memakai penalaran beberapa langkah dengan kosakata tetap dekat dengan pengalaman kelas 1. Label ini adalah tingkat tantangan internal, bukan pengesahan atau klaim setara lomba tertentu.
3. Pilihan ganda hanya mengukur pengenalan/pemahaman. Keterampilan menyimak, berbicara, dan menulis tetap perlu diamati lewat praktik lisan atau tulisan oleh pendamping/guru.
4. Pembahasan menyatakan alasan kunci. Penanda gambar muncul di soal; teks juga menyertakan informasi penting agar soal tetap dapat dibacakan.

## Rujukan

1. [CP Fase A, Keputusan BSKAP 046/H/KR/2025](https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf).
2. [Panduan Mata Pelajaran Bahasa Indonesia 2025, bagian Fase A](https://repositori.kemendikdasmen.go.id/33598/1/4.%20Panduan%20Mata%20Pelajaran%20Bahasa%20Indonesia_16_09_2025_Revisi%203.pdf).
3. [Buku Bahasa Indonesia kelas I edisi revisi, sebagai inspirasi tingkat bahasa](https://repositori.kemendikdasmen.go.id/35871/).
4. [Panduan Pembelajaran dan Asesmen 2025](https://kurikulum.kemendikdasmen.go.id/file/1755668120_manage_file.pdf).


## Revisi mutu 27 November 2026

1. 20 soal diperjelas dengan ID, posisi kunci, kelas dan mapel tetap. Tidak ada soal baru pada materi ini.
2. Seluruh 100 baris ekspor sesuai database setelah revisi. [Catatan revisi dan checksum](REVISION-QUALITY-20261127.json), [naskah baca](SOAL-DAN-PEMBAHASAN.md).
3. Naskah mentah awal dan audit lama dipertahankan sebagai riwayat; revisi terbit terkini dicatat terpisah.


<!-- language-review-20261204-08 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dirancang ulang untuk mengganti pola monoton; opsi dan pembahasan ikut diperbaiki. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 100 rekaman MP3 bahasa Indonesia ditambahkan; naskah stimulus tidak ditampilkan pada prompt siswa.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-08.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.

## Rekaman menyimak

1. [Manifest rekaman](REVISI-AUDIO.json), [catatan kurasi](REVISI-AUDIO-REVIEW.json), [transkripsi pembanding](REVISI-TRANSKRIPSI.json).
2. Berkas MP3 tersedia di folder rekaman-revisi-20261204. Semua 100 rujukan audio diuji lewat parser dan renderer native. Transkripsi otomatis mendukung pemeriksaan informasi jawaban; belum ada penilaian pendengaran manusia.
