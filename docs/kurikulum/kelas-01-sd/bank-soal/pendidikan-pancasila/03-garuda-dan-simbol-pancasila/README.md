# Garuda Pancasila dan simbol sila — Pendidikan Pancasila kelas 1 SD

Semester 1. Berkas `impor.csv` berisi 100 soal pilihan ganda: 30 mudah, 30 sedang, dan 40 sulit. Tingkat sulit menggunakan situasi dengan beberapa petunjuk dan menuntut alasan/pilihan yang cermat dalam cakupan kelas 1; tidak mengandalkan istilah hukum atau hafalan abstrak.

## Isi folder

1. `impor.csv` — soal, empat pilihan, kunci, pembahasan, tingkat, dan nama gambar.
2. `gambar/` — ilustrasi asli yang dirujuk penanda `[GAMBAR: nama.png]`.
3. `audit.json` — jumlah dan pemeriksaan struktur otomatis.

## Cakupan

Materi diambil dari capaian Fase A dengan bahasa, situasi, dan penalaran yang dibuat konkret untuk kelas 1. Pertanyaan nilai sosial memakai konteks yang cukup agar hanya satu pilihan menjadi tindakan paling tepat; pilihan identitas/kebiasaan tidak menyimpulkan sifat anak dari penampilan atau asalnya.

## Rujukan kurikulum

1. [Capaian Pembelajaran Pendidikan Pancasila, Keputusan BSKAP 046/H/KR/2025](https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf).
2. [Panduan Mata Pelajaran Pendidikan Pancasila Fase A–F, BSKAP 2025](https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/2.%20Final%20Panduan%20Mata%20Pelajaran%20Pendidikan%20Pancasila_12_09_2025_Revisi%203.pdf).
3. [Pendidikan Pancasila untuk SD/MI Kelas I, Buku Siswa 2023](https://buku.kemendikdasmen.go.id/katalog/pendidikan-pancasila-untuk-sdmi-kelas-i).
4. [Panduan Guru Pendidikan Pancasila untuk SD/MI Kelas I, Buku Guru 2023](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Pendidikan-Pancasila-BG-KLS-I.pdf).

## Rekonsiliasi 17 November 2026

1. [Baca soal dan pembahasan terkini](SOAL-DAN-PEMBAHASAN.md).
2. `review.json` dan `import-receipt.json` mencatat checksum serta ID soal aktif yang sudah dicocokkan dengan database.
3. Berkas `audit.json` lama merupakan catatan penyusunan awal; hasil rekonsiliasi terkini tersedia pada [laporan kelas 1](../../AUDIT-REKONSILIASI-20261117.json).


<!-- language-review-20261204-27 -->

## Revisi bahasa 4 Desember 2026

1. Seluruh 100 soal materi ini dirancang ulang untuk mengganti pola monoton; opsi dan pembahasan ikut diperbaiki. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. 14 rujukan ilustrasi orisinal ditambahkan melalui penyimpanan media native dan diverifikasi piksel.
3. [Jurnal revisi](REVISION-LANGUAGE-20261204-27.json), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../../audit-bahasa-20261204/README.md).
4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.


### Catatan ketepatan materi dan gambar (revisi tahap 27)

Empat belas kartu belajar orisinal ditambahkan pada soal 2, 4, 6, 8, 10, 31, 35, 40, 48, 54, 65, 74, 90, dan 97. Bentuk gambar dibuat sederhana untuk mengenali konsep; ilustrasi tersebut bukan penggandaan lengkap lambang resmi dan bukan acuan menghitung jumlah mata rantai atau bulu resmi. Semua gambar diperiksa secara visual, dipadankan piksel dengan berkas native, dan dicocokkan dengan pilihan serta kunci. Lihat [rancangan gambar](../../../../audit-bahasa-20261204/tahap-27/MEDIA-DESIGN.json), [daftar hash sumber](../../../../audit-bahasa-20261204/tahap-27/MEDIA-SOURCE.json), dan [uji fungsi render](../../../../audit-bahasa-20261204/tahap-27/UJI-MEDIA.json). Acuan fakta: [UU Nomor 24 Tahun 2009, Pasal 46–52 dan penjelasannya](https://www.peraturan.go.id/files/UU%2024%20Tahun%202009.pdf). Nilai sila dapat saling berkaitan; soal kontekstual menyebutkan tema yang paling langsung, bukan menganggap suatu perilaku hanya mungkin mencerminkan satu sila.
