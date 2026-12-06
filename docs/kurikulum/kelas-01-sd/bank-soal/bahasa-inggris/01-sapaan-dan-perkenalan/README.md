# Sapaan dan perkenalan lisan — Bahasa Inggris kelas 1 SD

Semester 1. Berkas `impor.csv` memuat 100 soal pilihan ganda: 30 mudah, 30 sedang, dan 40 sulit. Kolom menggunakan kode mapel/kelas pada format impor Project Pintar. Tingkat “sulit” adalah tantangan penalaran internal, bukan klaim sertifikasi lomba.

## Isi folder

1. `impor.csv` — soal, empat pilihan, kunci, pembahasan, tingkat, dan nama gambar.
2. `gambar/` — gambar PNG yang dirujuk kolom `gambar` dan penanda `[GAMBAR: nama.png]` pada naskah.
3. `audit.json` — jumlah soal dan pemeriksaan struktur otomatis.

## Catatan pembelajaran

1. Bahasa Inggris pada kelas 1 merupakan pengayaan pilihan sesuai kesiapan satuan pendidikan. Jika diajarkan pada Fase A, materinya berfokus pada pengenalan bahasa dan komunikasi lisan yang menyenangkan serta kontekstual.
2. Kosakata, ujaran, dan kalimat dijaga tetap pendek dan dekat dengan pengalaman anak kelas 1. Soal sulit menambah tantangan melalui petunjuk, urutan, pengamatan, dan penalaran dalam lingkup bahasa tersebut; bukan dengan tata bahasa atau kosakata tingkat lanjut.
3. Pilihan ganda dapat memeriksa pemahaman kata dan ungkapan, tetapi tidak menggantikan praktik mendengar, berbicara, dan memberi respons lisan.
4. Soal ditulis khusus untuk bank ini. Ilustrasi dibuat untuk naskah ini dan tidak menyalin gambar buku.

## Rujukan

1. [Capaian Pembelajaran, Keputusan BSKAP 046/H/KR/2025 Lampiran II](https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf).
2. [Panduan Mata Pelajaran Bahasa Inggris 2025](https://repositori.kemendikdasmen.go.id/33628/1/3.%20Final%20Panduan%20Mata%20Pelajaran%20Bahasa%20Inggris_12_09_2025_Revisi%203.pdf), khususnya keterangan bahwa Bahasa Inggris diwajibkan mulai Fase B, sedangkan Fase A dapat diajarkan bila sekolah siap dan difokuskan pada pengenalan serta kemampuan lisan.
3. [Ketentuan masa transisi Bahasa Inggris SD](https://pusatinformasi.rumahpendidikan.kemendikdasmen.go.id/hc/id/articles/55607998287001-Apa-itu-Program-Program-Pengembangan-Kompetensi-Guru-Sekolah-Dasar-Mengajar-Bahasa-Inggris-PKGSD-MBI): pilihan sampai tahun ajaran 2026/2027 dan wajib mulai 2027/2028.
4. [Direktorat Sekolah Dasar — contoh modul ajar Fase A kelas 1](https://ditsd.kemendikdasmen.go.id/direktori/modul-dan-panduan): My Classroom, Let's Do It, Let's Answer the Color, dan Classroom Instruction.


<!-- language-review-20261204-17 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dirancang ulang untuk mengganti pola monoton; opsi dan pembahasan ikut diperbaiki. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. Tidak ada perubahan media.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-17.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.

### Rekaman revisi

Sebanyak 32 soal memakai rekaman ujaran bahasa Inggris dengan model Piper LJSpeech (medium). Rekaman asli yang digunakan terdapat di folder `rekaman-revisi-20261204/`; manifest, transkripsi, dan hasil pemeriksaan tersedia pada [manifest](REVISI-AUDIO.json), [kurasi audio](REVISI-AUDIO-REVIEW.json), serta [uji pemutar native](REVISI-PEMUTAR.json). Model dan dataset dinyatakan domain publik oleh [pembuat model](https://brycebeattie.com/files/tts/) dan [sumber dataset](https://keithito.com/LJ-Speech-Dataset/). Transkripsi diperiksa untuk mendukung kunci; bukan klaim pemeriksaan pendengaran manusia. Tidak ada gambar pada paket awal maupun versi ini.
