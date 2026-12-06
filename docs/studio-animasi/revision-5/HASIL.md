# Revisi 5 — suara tiap karakter, hook, dan sambungan frasa

5 Desember 2026. Implementasi pada Project Pintar `/www/wwwroot/study/studio-animasi/`; akses melalui `/studio/`. Permintaan pengguna: semua karakter mempunyai suara berbeda, pembuka sebelum percakapan, dan ucapan lebih mengalir terutama sesudah koma. Adegan revisi 4 menjadi dasar dan tidak dibangun ulang.

## Hasil kreatif

Pembuka 5,06 detik: Bima menatap penonton dan berkata **“Diskon lima puluh persen terus dua puluh persen. Kamu bakal bayar berapa?”** Tampilan `50% + 20% = 70%?` mengajak menebak; jawaban sebenarnya baru muncul melalui percakapan dan demonstrasi. Hook masuk langsung dari frame pertama, tanpa intro logo panjang atau narator tambahan.

Episode penuh mempunyai 10 adegan dan durasi timeline **41,95 detik**. Pembuka bersama respons awal berdurasi **12,95 detik**; potongan demonstrasi **11,39 detik** mulai pada 16,65. Semua durasi mengikuti rekaman dan jeda yang ditulis, tanpa time stretch. Bima tetap memakai dasar pembawaan B yang dipilih pengguna.

| Tokoh | Voice ID | Arahan |
| --- | --- | --- |
| Bima | `id-ID-ArdiNeural` | Spontan, penasaran, kadang terlalu yakin. |
| Nara | `id-ID-GadisNeural` | Jelas, tanggap, mengoreksi tanpa menggurui. |
| Pijar | `en-US-EmmaMultilingualNeural` | Cerah, hangat, mengajak menemukan jawaban. |
| Cipta | `en-US-AvaMultilingualNeural` | Berani mencoba dan antusias. |
| Tegar | `en-US-BrianMultilingualNeural` | Tenang dan sabar. |
| Rukun | `en-AU-WilliamMultilingualNeural` | Hangat, bersahabat, mengajak bekerja sama. |
| Waskita | `en-US-AndrewMultilingualNeural` | Reflektif, ingin memahami alasan. |

Tujuh **ID berbeda**, bukan satu rekaman yang diubah tinggi nadanya. Semua menggunakan layanan Edge yang sudah dipakai sebelumnya. Prefix `en-US`/`en-AU` pada suara multilingual adalah nama katalog; teks dan hasil rekaman tetap bahasa Indonesia. Katalog aktual disimpan dalam `available-voices.json`, dan bahasa keluaran diperiksa lewat sampel serta transkripsi lokal. Kesesuaian aksen/timbre tetap dinilai melalui pendengaran manusia.

Pilih kartu seorang tokoh lalu **Dengar** di studio. Ketujuh tokoh kini memiliki contoh suara, termasuk empat maskot yang belum berbicara pada episode diskon. Contoh suara memuat animasi mulut, memakai cache lokal, dapat dihentikan, dan tidak mengubah posisi waktu cerita.

## Perbaikan koma dan waktu

Teks pelafalan ditulis ulang sebagai frasa utuh:

- “Diskon separuh, tinggal…” menjadi **“Diskon separuh berarti tinggal…”**.
- “Nah, dua puluh…” langsung menjadi **“Dua puluh…”**.
- “Oh, jadi bayar…” menjadi **“Oh jadi bayarnya…”**.
- “Yuk, coba…” menjadi **“Yuk coba…”**.

Ini penulisan ulang spesifik berdasarkan maksud kalimat; tidak ada filter yang menghapus seluruh tanda baca. Titik pada “Coba pikir dulu. Dua puluh…” dan pertanyaan “Terus?” tetap memberi ruang berpikir. Seluruh jeda internal rekaman dipertahankan.

Pada penanda kata penyedia, gap “Oh” ke “jadi” turun dari 0,243 detik ke 0; gap setelah “separuh” yang semula 0,218 detik menjadi sambungan ke “berarti”. Penanda kata bukan pengukuran keheningan akustik atau nilai kealamian. Bukti: `phrasing-review.json`. Reaksi, subtitle, counter, kamera, dan durasi disusun ulang berdasarkan WAV baru.

Pemeriksaan gambar juga menemukan framing horizontal terlalu dekat pada hook dan penutup. Focal length hook direnggangkan dan kamera penutup disesuaikan supaya rambut Bima serta antena Pijar utuh. Rasio vertikal dan persegi mempertahankan komposisi yang sudah diperiksa.

## Implementasi yang dapat dipakai ulang

- `voices/cast.json`: sumber identitas dan arahan tujuh suara; `tools/voice_pipeline.py`: generasi dengan cache di luar web, word boundary, envelope, normalisasi tanpa pitch/time stretch/potongan internal.
- `tools/generate_voice_v5.py`: contoh tiap tokoh dan naskah episode; `tools/direct-diskon-v5.py`: arahan khusus isi episode. Mesin tidak menentukan hook berdasarkan nomor shot.
- `episode.voiceCast`: divalidasi agar identitas unik, suara dialog cocok, dan contoh rekaman merupakan aset lokal. Data lama tanpa casting tetap didukung.
- Contoh suara memakai clock AudioContext dan guard pembatalan agar respons unduhan yang terlambat tidak memutar suara tokoh sebelumnya.
- Ekspor menambah pilihan pembuka. Resep sembilan shot lama masih dapat diimpor: hook bertanda `optionalInRecipe` memakai bawaan, sedangkan kehilangan shot utama tetap ditolak. Local storage v4 tidak dihapus; v5 memakai kunci baru.
- Entry baru `assets/studio-v5.js`; entry/chunk lama tetap tersedia untuk pemulihan dan tab yang sudah terbuka.

## Bukti pengujian

- **17 tes unit lulus**: timeline, kata dan audio, pose deterministik, counter generik, validasi, kompatibilitas resep lama, tujuh identitas suara dan keamanan aset.
- `acceptance-v5.json`: 30 kasus seek (10 shot × 3 rasio), posisi root tetap sesuai data, mulut diam di luar rekaman, play/pause/seek/restart, ekspresi, simpan/reload, impor sembilan shot melalui input file, reset, dan pemutaran penuh 41,95 detik; tidak ada page error.
- Ketujuh tombol dengar benar-benar memulai rekaman berbeda, menggerakkan mulut dan menutupnya kembali saat pause. Perbaikan dilakukan setelah uji awal menemukan penutupan mulut menunggu frame berikutnya; pause audition kini merender pose diam langsung.
- Daftar adegan memakai kolom otomatis, sehingga penambahan hook tidak membuat kartu ke-10 jatuh ke baris baru. Uji terarah pada 320, 390 dan 1.440 px menunjukkan satu baris, tanpa overflow halaman, dan adegan terakhir tetap dapat dipilih; `timeline-layout.json`. Perubahan CSS ini tidak mengubah frame video.
- Simulasi browser lebar **320 dan 390 px**, tanpa overflow horizontal. Gambar hook dan hand-off diperiksa dalam tiga rasio; `landscape-correction.json` mencatat pemeriksaan tambahan setelah koreksi horizontal. **Belum pengujian HP fisik.**
- `voice-asr.json`: tujuh contoh karakter dan sepuluh ucapan ditranskripsi memakai model Whisper yang sudah tersedia lokal. Perbedaan kecil “Diskon”/“Diskone”, “aja”/“saja” dan “Projek”/“proyek” dicatat sebagai hasil ASR; bukan kepastian kesalahan pelafalan. Transkripsi campuran penuh mengenali angka, kata “Diskon”, dan “projek pintar”.
- `final-mix-review.json`: campuran browser 41,95 detik, **−15,87 LUFS**, **−3,22 dBTP**, **0 sampel clipping**. Tidak ada layanan ASR baru atau pengiriman audio ke penyedia baru.
- `opening-export.json` dan `opening-browser-playback.json`: ekspor pendek melalui UI nyata, **360×640**, H.264/AAC, **389 frame**, durasi file **12,970667 detik**. File didekode seluruhnya dan diputar Chrome sampai ended pada 1×, 0 dropped frame dan 0 error. Selisih dengan timeline 12,95 adalah batas frame/sampel encoder.
- Ekspor penuh selesai melalui UI: 1.259 frame, 360×640, H.264/AAC, durasi file 41,966667 detik. Seluruh frame/audio didekode, tidak ada interval hitam, dan sepuluh ucapan cocok dengan campuran browser (korelasi >0,999; offset 0 ms). Level audio MP4 −15,87 LUFS dan −3,23 dBTP. File diputar Chrome sampai ended pada 1×, tanpa dropped frame atau error. Bukti: `video-verification-v5.json` dan `video-browser-playback.json`. Pemeriksaan produksi/homepage dan hash penerapan dicatat pada `deployment-smoke.json` serta `deployment-manifest.json` setelah kandidat selesai.

Pascapenerapan: `/studio/` revisi 5 dan homepage mengembalikan HTTP 200 tanpa page error. Seluruh 18 aset suara berhasil dimuat. Audition Pijar memakai Emma dan selesai otomatis dengan mulut tertutup; tujuh identitas tetap unik. Controller Studio, entry v4, dan MP4 arsip memiliki hash yang sama dengan sebelum pekerjaan.

## Draf dan batas penilaian

- [Pembuka dan percakapan — sekitar 13 detik](/www/backup/project-pintar-studio-20261205-r5/deliverables/project-pintar-pembuka-v5-13s.mp4)
- [Episode lengkap — sekitar 42 detik](/www/backup/project-pintar-studio-20261205-r5/deliverables/project-pintar-diskon-v5-42s.mp4)
- [Tujuh contoh suara](/www/backup/project-pintar-studio-20261205-r5/deliverables/tujuh-suara-project-pintar.wav), urutan Bima, Nara, Pijar, Cipta, Tegar, Rukun, Waskita.
- [Nara](/www/backup/project-pintar-studio-20261205-r5/deliverables/contoh-suara-nara.wav) dan [Pijar](/www/backup/project-pintar-studio-20261205-r5/deliverables/contoh-suara-pijar.wav).

MP4 tetap draf **360p di luar direktori web**. Tautan video arsip publik tetap edisi 03. Studio interaktif diperbarui hanya setelah kandidat diverifikasi.

Suara masih sintetis. Pengukuran, ASR, pemeriksaan gambar dan playback otomatis tidak menggantikan penilaian subjektif atas intonasi/aksen. Agent tidak mengklaim mendengar video final secara manusiawi. Langkah berikutnya: nilai pembawaan melalui speaker HP, terutama Pijar dan sambungan frasa; gunakan casting yang dipilih untuk render resolusi tinggi berikutnya. Mulut tetap berbasis energi, belum fonem, dan sistem berjalan/kontak benda penuh tidak ditambahkan pada revisi suara ini.

Cadangan sebelum pekerjaan: `/www/backup/project-pintar-studio-20261205-r5/before/`. Tidak mengubah controller/hak akses studio, pembelajaran, pembayaran, kredit, akun, progres, database, atau konfigurasi layanan. Tidak ada commit, push, atau unggahan sosial.

## Sumber teknis

- [Dokumentasi client edge-tts](https://github.com/rany2/edge-tts): katalog, rate/volume/pitch, serta batas custom SSML. Parameter emosi tidak disisipkan sebagai tag yang tidak didukung.
- [Dukungan bahasa Microsoft](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts): rujukan multilingual; ketersediaan aktual tetap diperiksa pada katalog Edge, bukan diasumsikan dari Azure.
- [Standar produksi Study](../STANDAR-PRODUKSI.md): pedoman casting, hook, naskah pelafalan, akting, dan verifikasi episode berikutnya.
