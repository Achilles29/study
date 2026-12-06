# Studio Cerita Project Pintar

Studio animasi 3D mandiri untuk konten promosi. Pintu masuk pada instalasi ini:
**https://www.projectpintar.com/studio/**.

[Video arsip edisi 03](https://www.projectpintar.com/studio/assets/video/project-pintar-diskon-portrait.mp4?v=3)
tersedia dalam 480×854, H.264/AAC, 30 fps. Hasil ini sudah didekode ulang dan
diperiksa dengan FFprobe; rincian ada di `../docs/studio-animasi/revision-3/video-verification.json`.

## Isi edisi 05

- Rumah Pintar berupa diorama 3D, panggung melingkar, rumah, rak buku, tanaman, lampu dan dua suasana.
- Lima maskot resmi: Pijar, Cipta, Tegar, Rukun, Waskita. Referensi visual tetap berasal dari `../assets/branding/profil/`; sifat dan kutipannya mengikuti `branding_helper.php`.
- Dua tokoh manusia baru: Bima dan Nara.
- Episode “Diskon kok tidak sama?”, sepuluh adegan termasuk hook, 41,95 detik. Perhitungan: Rp100.000 → Rp50.000 → Rp40.000; total potongan 60%.
- Pratinjau bersuara, seek, pause, kamera adegan, gerakan, jelajah dengan drag/zoom, senja/malam, foto PNG, subtitle SRT, dan skenario JSON.
- Video 16:9, 9:16, 1:1; pilihan resolusi 360, 480, 720, 1080; 30 fps. MP4 H.264 + AAC jika didukung browser, WebM VP9 + Opus dengan ekstensi yang benar sebagai fallback.
- Ekspor per frame; dialog, musik dan subtitle menjadi bagian file hasil. Audio di pratinjau dan ekspor berasal dari buffer campuran yang sama.

## Batas pemisahan dari aplikasi belajar

Semua sumber dan aset baru ada di direktori ini. Satu controller baru,
`application/controllers/Studio.php`, melayani daftar berkas publik yang dibatasi.
Satu tautan **Studio animasi** ditambahkan pada sidebar pengelola, kelompok Konten & ujian.
Tidak ada perubahan routes, konfigurasi server, database,
controller belajar, atau paket JavaScript aplikasi utama. Studio tidak menjalankan
migrasi, tidak memiliki endpoint penulisan server, dan tidak mempublikasikan konten
ke media sosial. Controller melepaskan kunci sesi sebelum menyajikan aset.

Pengaturan hanya tersimpan pada `localStorage` dengan kunci
`projectpintar.studio.v5`. Skenario yang diimpor hanya boleh mengubah kamera dan
gerakan dan ekspresi adegan yang dikenal, format dan cahaya; tidak dapat memasukkan
JavaScript, URL audio atau aset baru. Berkas sumber, node_modules dan alat produksi
tidak disajikan oleh controller.

## Mengembangkan

```sh
cd /www/wwwroot/study/studio-animasi
npm ci --ignore-scripts
npm run build
npm test
```

Jangan memakai perintah build dari direktori aplikasi utama untuk studio ini.
Build hanya menyusun `src/main.js` ke `assets/studio-v5.js` beserta chunk lokal dan
lisensi dependensi. Aset audio dan episode tidak dihapus saat build. Bundle hasil
build dan paket audio disertakan agar server PHP tidak perlu menjalankan Node.

Pemetaan sumber:

| Berkas | Tanggung jawab |
| --- | --- |
| `src/characters.js` | Geometri karakter, pengendali anggota tubuh, ekspresi, gerakan khas. |
| `src/world.js` | Set, pencahayaan, framing vertikal/horizontal, demonstrasi 100 keping. |
| `src/main.js` | Antarmuka, transport, penyimpanan, unduhan, pengendalian ekspor. |
| `src/compositor.js` | Teks matematika, identitas dan subtitle yang ikut ke video. |
| `src/audio.js` | Dekode suara lokal, campuran musik/dialog, sinkronisasi pratinjau. |
| `src/export.js` | H.264/AAC atau VP9/Opus, backpressure encoder, pembatalan. |
| `src/timeline.js` | Pemilihan adegan, validasi skenario, SRT. |
| `episodes/diskon.json` | Naskah dan waktu sumber episode. |
| `src/performance.js` | Waktu ujaran, transisi gestur, respons pendengar. |
| `src/surfaces.js` | Peta warna, roughness, dan normal prosedural. |
| `src/photo.js` | Path tracing foto PNG dengan HDR dan pembatalan. |
| `tools/generate_voice_v5.py` | Produksi/cache tujuh identitas suara, contoh per tokoh, hook dan dialog. |

Pratinjau statis lokal bisa disajikan dari **root study** agar gambar profil tetap
terbaca, misalnya `python3 -m http.server 8126 --bind 127.0.0.1 --directory
/www/wwwroot/study`, lalu buka `/studio-animasi/`. Hentikan server lokal setelah
selesai. URL produksi `/studio/` memakai controller terpisah.

## Audio

Setiap tokoh sekarang mempunyai **voice ID berbeda**. Bima tetap Ardi, Nara tetap Gadis, Pijar Emma Multilingual, Cipta Ava Multilingual, Tegar Brian Multilingual, Rukun William Multilingual, dan Waskita Andrew Multilingual. Semua memakai layanan Edge yang sudah digunakan, bukan integrasi layanan berbayar baru. Bahasa rekaman tetap Indonesia; suara multilingual diperiksa lewat sampel, penanda kata dan ASR lokal. Kelayakan aksen dan pembawaan tetap memerlukan review dengar.

Pilih kartu karakter lalu **Dengar** untuk memutar contoh suaranya, termasuk empat maskot yang tidak berbicara dalam episode ini. Mulut mengikuti envelope rekaman selama contoh diputar dan kembali diam saat dihentikan. Pemutaran episode/ekspor tetap memakai rekaman lokal tanpa memanggil TTS.

```sh
STUDIO_AUDIO_CACHE=/path/to/private-audio-cache /path/to/isolated-venv/bin/python tools/generate_voice_v5.py --profiles --episode
python3 tools/direct-diskon-v5.py
STUDIO_ASR_MODEL=/path/to/existing/local-model /path/to/asr-venv/bin/python tools/review_voice_v5.py
```

Jalankan alat produksi pada salinan kerja. `voices/cast.json` menjadi sumber identitas dan contoh teks; `tools/voice_pipeline.py` menangani cache, word boundary, envelope, dan normalisasi. Generator membutuhkan client `edge-tts` yang sudah tersedia, FFmpeg, serta jaringan hanya untuk rekaman yang belum tercache. Cache disimpan di luar web. `../docs/studio-animasi/revision-5/diskon-staged.json` adalah hasil suara sebelum arahan visual ditambahkan. Tidak ada perubahan pitch, time stretch, atau pemangkasan jeda internal.

Naskah pelafalan ditulis sebagai frasa percakapan utuh, tanpa koma yang menyisipkan jeda pada “Oh jadi…” atau “Yuk coba…”. Titik/pertanyaan tetap digunakan saat memang ada pergantian gagasan. Hook Bima menghadap penonton selama 5,06 detik sebelum masuk percakapan. Subtitle, reaksi, serta demonstrasi mengikuti waktu kata yang baru.

Dokumen [riset revisi 2](../docs/studio-animasi/revision-2/RISET-DAN-KEPUTUSAN.md) memuat sumber desain, perbandingan suara, keputusan dan batas penilaian. [Atribusi](ATTRIBUTION.md) mencatat asal aset. Menu **Dengar** memutar satu dialog. Karakter dibangun ulang dengan wajah yang mengikuti permukaan kepala, bentuk spesies berbeda, serta rambut manusia yang menyatu. Mulut mengikuti energi rekaman dan kembali diam saat jeda.

## Pemeriksaan browser dan video

`tools/browser-check.mjs` memakai Puppeteer dan Chrome yang disediakan lingkungan.
Atur `PUPPETEER_MODULE`, `CHROME_BIN`, dan `STUDIO_TEST_URL` bila berbeda. URL default
adalah server lokal di atas. Bukti disimpan dalam `../docs/studio-animasi/`.

```sh
node tools/browser-check.mjs
STUDIO_TEST_URL=https://www.projectpintar.com/studio/ node tools/render-pilot.mjs
```

`render-pilot.mjs` menekan tombol ekspor pada UI nyata, lalu menyimpan video yang
dihasilkan. Ini bukan pengganti renderer. Rendering tanpa GPU pada server lebih
lambat daripada browser dengan GPU; gunakan prioritas proses rendah pada server
bersama. Periksa file dengan FFprobe/FFmpeg serta tinjau gambar dan audio sebelum
menjadikannya materi publikasi.

Pilot edisi 03 memakai `tools/render-frames.mjs` untuk menyimpan frame dari
renderer dan compositor studio yang sama, kemudian dikodekan dengan FFmpeg.
Ini jalur cadangan ketika konteks grafis browser pada server terputus selama
ekspor panjang. Frame disimpan di luar web dan browser dimulai ulang setiap
120 frame; proses dapat dilanjutkan dari frame yang sudah selesai. Audio memakai
WAV episode, offset dialog, serta gain yang sama dengan pratinjau. Ekspor melalui
UI tetap tersedia; penanganan pembatalan kini juga membebaskan encoder yang
tertahan saat konteks grafis hilang. Bukti uji ada di
`../docs/studio-animasi/revision-3/context-loss-check.json`.

## Batas versi ini

Karakter adalah interpretasi 3D prosedural dengan bentuk mainan sederhana,
belum model Blender dengan skinning dan rig wajah penuh. Mulut mengikuti envelope audio, tetapi belum lip-sync fonem. Suara bersifat sintetis, bukan
penampilan aktor suara. Editor saat ini mengubah pementasan episode pilot;
penulisan episode baru dilakukan lewat sumber naskah dan generator audio.

WebGL diperlukan untuk panggung. Ekspor membutuhkan WebCodecs melalui HTTPS atau
localhost; dukungan dan kecepatan mengikuti browser/perangkat. MP4 penuh ditahan
di memori sampai finalisasi. Uji browser otomatis tidak menggantikan uji pada HP
fisik atau penilaian artistik pemilik brand.

## Revisi 3: percakapan dan referensi pencahayaan

- Rig lengan memiliki sendi siku. Gerak masuk/keluar, napas, arah pandang, kedipan, dan anggukan pendengar dihitung dari waktu absolut agar seek dan ekspor konsisten.
- Kamera adegan berpindah dengan transisi halus. Pilihan **Setinggi mata · 22 mm** berada 1,6 unit di atas lantai panggung (y=1,95; lantai y=0,35).
- Posisi kiri/kanan pasangan tetap konsisten ketika giliran bicara berpindah. Geometri latar memakai lebih sedikit segmen daripada wajah karakter agar panggung lebih ringan.
- Permukaan memiliki peta warna bertekstur, roughness, dan normal yang dibuat lokal. UV dipertahankan pada geometri gabungan.
- Pencahayaan pratinjau memakai HDR langit asli dan satu directional sun untuk bayangan. Ini render real-time, bukan path tracing.
- **Foto sinematik** memakai WebGLPathTracer, tiga pantulan, HDR sebagai sumber matahari/lingkungan, dan menonaktifkan lampu tambahan selama render. Frame dibekukan hingga sampel selesai. Sampel 16 untuk uji cepat, 64 untuk hasil lebih halus; gambar tetap dapat mengandung noise. Dapat dibatalkan dan diunduh sebagai PNG.
- Hasil riset/aset/uji berada di `../docs/studio-animasi/revision-3/`.

Referensi pengguna: [video Send Sendi Kurniawan](https://www.facebook.com/share/r/1HMQ5Xnv7E/?mibextid=wwXIfr). Tiga arahan pada keterangannya diterapkan sebagai variasi material, foto dengan pantulan cahaya, serta kamera setinggi mata. Identitas dan gaya mainan maskot dipertahankan.

## Revisi 4: standar produksi dan arahan yang dapat dipakai ulang

[Standar produksi animasi dan suara](../docs/studio-animasi/STANDAR-PRODUKSI.md)
menjelaskan alur A/B → pemilihan pembawaan → timing → akting/kamera → ekspor.
Kandidat final memakai pembawaan B yang dipilih pengguna, 44,06 detik, dengan
potongan acuan 12,47 detik. Kandidat MP4 tetap berupa draf lokal; tautan video
arsip edisi 03 tidak diganti otomatis.

- `src/direction.js`: validasi/adaptasi data episode, cue kata, kamera per rasio,
  dan keadaan counter. Tidak menggunakan nomor shot atau angka diskon di mesin.
- Ekspresi, reaksi, gestur, penekanan dan arah pandang kini merupakan arahan data.
  Kamera memakai cut/hold atau move eksplisit. Posisi tokoh tidak diinterpolasi
  melintasi lantai; perubahan blocking memerlukan cut.
- Detail counter memperlihatkan pengurangan/sorotan. Subtitle frasa diperbesar
  pada 1:1 dan disinkronkan dengan penanda kata; SRT mengikuti cue yang sama.
- Resep v1 masih diterima, resep v2 menambahkan ekspresi. Impor tidak dapat
  memasukkan kode, asset URL, atau dialog baru.
- Ekspor dapat memilih episode lengkap, adegan aktif, atau potongan acuan;
  resolusi 360p ditambahkan untuk iterasi. Campuran audio diambil dari buffer
  preview yang sama, dengan ducking musik saat dialog.

Generator lama tetap disimpan untuk arsip. Untuk v4, gunakan
`tools/generate_voice_v4.py` dan `tools/select_voice_v4_b.py`, lalu
`tools/direct-diskon.py` untuk menambahkan arahan ke hasil audio staging.
Periksa argumen `--help` pada generator sebelum menjalankannya; cache berada
di luar public web. Laporan pengujian, provenance dan pilihan B ada di
`../docs/studio-animasi/revision-4/`. Penilaian ASR/sinyal bukan penilaian dengar
subjektif; kandidat final tetap perlu ditinjau dengan speaker HP sebelum rilis.

## Revisi 5: suara tiap tokoh dan hook

Rincian di [hasil revisi 5](../docs/studio-animasi/revision-5/HASIL.md). Episode penuh 41,95 detik; pembuka + percakapan 12,95 detik; potongan demonstrasi 11,39 detik. Pilihan ekspor menambahkan pembuka. Pengaturan v4 tidak dihapus; v5 memakai kunci baru. Impor resep sembilan shot lama mengisi hook opsional dengan arahan bawaannya, dan tetap menolak kehilangan shot utama. Validator menolak voice ID ganda, dialog dengan suara yang tidak cocok, dan aset contoh suara dari URL bebas.
