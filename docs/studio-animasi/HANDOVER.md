# Handover Studio Cerita — 25 November 2026

## Baseline dan lingkup

- Checkout: `/www/wwwroot/study`, baseline commit `0bfdb77` dengan banyak perubahan
  pengguna yang sudah ada sebelum pekerjaan. Tidak ada commit/push otomatis.
- Baseline isi 2.812 berkas terlacak direkam sebelum pekerjaan. Perbandingan
  sesudah implementasi menunjukkan tidak ada berkas lama yang berubah.
- Penambahan: `studio-animasi/`, `application/controllers/Studio.php`, dokumen
  serta bukti dalam `docs/studio-animasi/`.
- Tidak ada migrasi database atau perubahan konfigurasi web server, routes,
  paket root, halaman belajar, autentikasi, atau penjadwal media sosial.
- Pintu masuk: https://www.projectpintar.com/studio/ ; tidak ditambahkan ke menu
  publik utama, dengan `noindex` untuk halaman studio.

## Fitur yang tersedia

Lima maskot resmi dan Bima/Nara dalam set 3D; cerita diskon 52,985 detik; 9 adegan;
suara lokal dan musik asli; kamera, gerakan, senja/malam, jelajah, PNG, JSON, SRT,
ekspor MP4/WebM, rasio 16:9/9:16/1:1. Pengaturan tersimpan di browser pengguna.

## Verifikasi

- Build bundle terpisah lulus.
- Empat pengujian timeline, batas seek, SRT, validasi skenario lulus.
- PHP lint controller baru lulus.
- Browser Chrome + software WebGL: 7 karakter/9 adegan terbuka; pemilihan tokoh,
  gesture, playback audio, pause, penyimpanan setelah reload, ekspor awal dan
  pembatalan berhasil. Tidak ada pageerror pada pemeriksaan tersebut.
- Layout 320px dan 390px diperiksa tanpa overflow horizontal halaman; pratinjau
  vertikal diperbesar pada ponsel. Ini emulasi viewport, bukan HP fisik.
- HTTP studio, bundle, episode, audio: 200. Akses alat sumber melalui controller:
  404. Halaman utama serta masuk aplikasi belajar: 200.
- **Ekspor penuh yang berhasil:** tombol ekspor pada situs publik menghasilkan
  MP4 H.264, 480×854, 30 fps, 1.590 frame, 53,000 detik, dengan AAC stereo 48 kHz.
  Ukuran 19.790.580 byte. Seluruh file berhasil didekode ulang oleh FFmpeg;
  volume rata-rata −21,1 dB dan puncak −3,7 dB. Metadata dan SHA-256 tersimpan
  dalam `video-verification.json`; frame video 02/12/25/38/49 detik diekstrak.
- File hasil yang telah diperiksa berada pada
  `studio-animasi/assets/video/project-pintar-diskon-portrait.mp4` dan tersedia
  melalui tautan pilot di studio. Controller mendukung HTTP byte ranges.
- Dua percobaan ekspor panjang 720p pada Chrome headless terputus karena frame
  browser terlepas; tidak ada hasil MP4 final dari percobaan itu dan **720p/1080p
  belum dinyatakan lulus ekspor penuh pada lingkungan ini**. Hasil 480p di atas
  dibuat dalam 458,7 detik pada software WebGL. Kecepatan GPU perangkat pengguna
  belum diukur. Tidak menganggap dukungan pilihan resolusi sebagai bukti pengujian.

## Batas dan kelanjutan

Ini pilot yang bisa digunakan dan dikembangkan. Geometri masih berupa karakter
mainan prosedural, belum model artistik ber-rig dari Blender; mulut belum fonem.
Suara memakai sintesis lokal. Lihat `studio-animasi/ATTRIBUTION.md` mengenai sumber
model suara dan penetapan lisensi suara untuk kampanye akhir. Tidak ada publikasi
ke IG, TikTok atau Threads dalam tugas ini.

Langkah berikut yang masuk akal: review rupa 7 tokoh; model/rig artistik dengan
ekspresi wajah yang lebih kaya; produksi suara final; editor penulisan episode;
gerakan mengambil/meletakkan properti; benchmark HP fisik; baru hubungkan hasil
video yang ditinjau ke antrean konten. Modul studio tidak memerlukan perubahan
backend pembelajaran untuk pekerjaan itu.
