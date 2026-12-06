# Studio Cerita revisi 4 — hasil dan batas pengujian

Tanggal: 4–5 Desember 2026. Proyek aktual: `/www/wwwroot/study`, controller `application/controllers/Studio.php`, halaman `/studio/`. Pengguna memilih **B** sebagai pembawaan yang lebih natural. Tidak ada penggantian identitas Ardi/Gadis atau layanan baru.

## Hasil

- Episode: **Diskon kok tidak sama?**, timeline 44,06 detik. MP4 memiliki durasi kontainer 44,074667 detik karena batas frame/sampel encoder.
- Potongan acuan B: 12,47 detik, mulai pada detik 15,44. Memuat percakapan, reaksi, dan demonstrasi harga yang berubah. Potongan final diambil dari ekspor episode penuh yang berhasil melalui UI studio.
- Figur mainan dan kelima maskot resmi dipertahankan. Wajah percakapan lebih besar, close-up bersih, kamera cut/hold, ekspresi terpisah dari bicara, serta cue reaksi berdasarkan kata.
- Demonstrasi menunjukkan 100 keping menjadi 50, menyorot 10 dari sisa 50, lalu menjadi 40. Hold tambahan 0,6 detik memberi waktu membaca harga akhir. Aritmetika berada pada data/alat penulis episode.
- Subtitle berbasis frasa, framing dan ukuran teks tersendiri untuk 9:16, 16:9, dan 1:1. Tidak ada perpindahan root sambil meluncur; perubahan blocking memakai cut.
- Kontrak skenario v2 divalidasi; data/resip lama tetap dapat dibaca. Impor pengaturan hanya mengubah field yang diizinkan, tanpa mengeksekusi JavaScript atau menerima URL aset bebas. Tidak menambahkan CMS, database, atau akun.

## Lokasi kandidat

Draf berada di luar direktori web dan belum diterbitkan sebagai konten promosi:

- [Potongan acuan B 12,47 detik](/www/backup/project-pintar-studio-20261204/deliverables/project-pintar-acuan-B-12s.mp4)
- [Episode B 44 detik](/www/backup/project-pintar-studio-20261204/deliverables/project-pintar-diskon-B-44s.mp4)
- [Contact sheet final 1](/www/backup/project-pintar-studio-20261204/work/docs/studio-animasi/revision-4/final-contact-1.jpg), [2](/www/backup/project-pintar-studio-20261204/work/docs/studio-animasi/revision-4/final-contact-2.jpg), [3](/www/backup/project-pintar-studio-20261204/work/docs/studio-animasi/revision-4/final-contact-3.jpg).

Tautan video publik di studio tetap berlabel **arsip edisi 03**. Episode interaktif menggunakan revisi 4; video arsip tidak ditimpa.

## Audit awal: teramati dan inferensi

Gambar produksi awal pada tiga rasio diperiksa langsung. Teramati: wajah kecil pada demonstrasi, karakter setengah terpotong pada close-up, ruang langit berlebih, dan teks persegi terlalu kecil. Koordinat runtime menunjukkan perpindahan root Nara/Pijar yang besar antarshot; ini mendukung diagnosis karakter bergeser tanpa locomotion. Playback awal hingga selesai dan clock AudioContext diperiksa secara instrumentasi; ini bukan klaim mendengar atau menonton video terus-menerus secara manusiawi. Bukti: `audit/audit-summary.json`, `audit/live-audit.json` serta gambar di direktori kerja privat.

## Pengujian kandidat

| Pemeriksaan | Hasil dan bukti |
| --- | --- |
| Build dan tes terarah | Build berhasil; 15 tes unit lulus. Meliputi waktu, aset/cue, mulut diam, pose deterministik, validasi skenario, counter generik, kompatibilitas lama, override ekspresi dan pembatalan encoder. |
| Kontrol UI | Play/pause/seek/restart, 3 rasio, ekspresi, simpan/reload, impor v1 melalui input file, dan reset lulus. `acceptance-v4.json`. |
| Determinisme | 27 pasangan seek pada 9 shot × 3 rasio menghasilkan pose sama; root sesuai posisi data pada awal/tengah/akhir shot. |
| Preview episode penuh | Berjalan hingga 44,06 detik; AudioContext tetap running; tidak ada page error. |
| Ekspor UI | Uji potongan prototipe 12,94 detik berhasil; kandidat penuh B diekspor dengan tombol UI sebenarnya pada 360×640, 30 fps, H.264/AAC. Tidak merender ulang resolusi tinggi tiap iterasi. |
| Validitas MP4 | Seluruh 1.322 frame dan audio berhasil didekode; tidak ada interval frame hitam. Potongan B juga berhasil didekode. `video-verification-v4.json`. |
| Pemutaran file final | Chrome headless memutar dari awal sampai ended, kecepatan 1×, audio tidak muted; 1.322 frame, 0 dropped frame, audio decoded, 0 error. `video-browser-playback.json`. |
| Sinkron audio ekspor | Sembilan ucapan dibandingkan terhadap campuran Web Audio: korelasi >0,9999 dan offset terukur 0 ms. |
| Level dan kata | Campuran final −15,96 LUFS, −3,27 dBTP, 0 clipping. ASR lokal mengenali urutan angka dan brand; satu perbedaan transkripsi “Sebentar”/“Sebenar” dicatat, bukan dianggap bukti salah pelafalan. `final-mix-review.json`, `final-mix-transcript.txt`. |
| Pemeriksaan gambar | 32 frame final di awal/akhir shot dan sekitar cut ditinjau melalui contact sheet; framing Pijar diperbaiki agar antena dan catatan tidak bertumpuk. Tiga rasio juga ditinjau pada preview. |
| Tampilan HP | Simulasi browser lebar 320 dan 390 px tanpa overflow horizontal; screenshot 390 px diperiksa. Belum diuji pada HP fisik. |

Pemeriksaan pascapenerapan pada URL produksi dan homepage dicatat terpisah dalam `deployment-smoke.json`. Hash penerapan dan cadangan ada di `deployment-manifest.json`.

## Batas dan tindak lanjut

Pemilihan B oleh pengguna merupakan keputusan kreatif pada sampel percakapan. Agent tidak mengklaim pendengaran subjektif pada episode final; ASR, pengukuran, decode, dan playback otomatis tidak menilai sepenuhnya intonasi atau kenyamanan speaker HP. Dengarkan draf penuh pada HP sebelum memilih kandidat publikasi.

Suara masih TTS dengan dua voice ID. Mulut mengikuti energi dan bentuk dasar, bukan fonem. Belum ada locomotion dengan kaki menapak atau sistem genggam/kontak objek penuh. Kandidat yang diperiksa adalah 360p; hasil 720p/1080p perlu pemeriksaan tersendiri setelah pembawaan disetujui. Video berikutnya memakai [standar produksi](../STANDAR-PRODUKSI.md), dimulai dari naskah dan suara sebelum timing adegan.

Cadangan lengkap: `/www/backup/project-pintar-studio-20261204/before/`. Controller/hak akses Studio, pembelajaran, pembayaran, kredit, akun, progres, dan konfigurasi layanan tidak diubah. Tidak ada migration, restart layanan bersama, commit, push, atau unggahan sosial.
