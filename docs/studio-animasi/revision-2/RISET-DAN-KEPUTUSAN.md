# Studio Cerita — riset dan keputusan revisi 2

Tanggal: 26 November 2026. Sasaran: memperbaiki daya tarik lima maskot resmi dan dua tokoh manusia, mengganti suara pilot yang terdengar mekanis, serta menyediakan akses dari sidebar pengelola. Acuan brand adalah `assets/branding/profil/`, terutama `poses/sahabat-belajar-bersama-v2.png`.

## Temuan desain dan batas bukti

Masalah yang teramati pada versi pertama: lapisan bola mata menonjol, hidung manusia besar, pipi sebagai bola terpisah, rambut berupa gumpalan, mulut oval yang berulang tanpa mengikuti rekaman, dan anatomi lima maskot yang terlalu mirip. Ini hasil peninjauan desain, bukan diagnosis yang dibuktikan oleh penelitian terhadap aplikasi ini.

1. [MacDorman et al. (2009), *Too real for comfort?*](https://pmc.ncbi.nlm.nih.gov/articles/PMC4264966/) mempelajari pengaruh detail, tekstur dan proporsi terhadap kesan menyeramkan. [MacDorman & Chattopadhyay (2016)](https://doi.org/10.1016/j.cognition.2015.09.019) menemukan bahwa ketidakselarasan tingkat realisme pada bagian karakter manusia/hewan dapat meningkatkan kesan tersebut. Implikasi untuk studio: seluruh wajah perlu memakai bahasa bentuk yang konsisten. Mata besar sendiri bukan kesalahan; referensi maskot resmi juga memakai mata besar.
2. [Glocker et al. (2009)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3260535/) menguji bentuk wajah bayi: dahi tinggi, pipi bulat, mata relatif besar, serta hidung dan mulut kecil berhubungan dengan penilaian kelucuan. Penelitian foto bayi ini bukan rumus universal untuk maskot; proporsi baru tetap ditentukan melalui review render.
3. [Pixar RenderMan, *Stylization at Pixar*](https://renderman.pixar.com/stories/stylization-at-pixar) menunjukkan hubungan antara siluet, bentuk, material, dan pencahayaan dalam stilisasi. [Disney Animation, Visual Development](https://www.disneyanimation.com/process/visual-development/) menempatkan karakter dan lingkungan dalam arah visual cerita yang sama. Penerapan: figur kartun matte, bentuk besar yang bersih, serta pencahayaan dengan fill yang menjaga wajah terbaca.
4. [Animation Mentor, *Appeal*](https://www.animationmentor.com/blog/appeal-the-12-basic-principles-of-animation/) membahas kejelasan desain dan variasi yang memiliki maksud. [Blinks and Eye Movements](https://www.animationmentor.com/blog/tutorial-animate-blinks-eye-movement/) menekankan hubungan pandangan, kepala dan kedipan, termasuk perbedaan spesies. Penerapan: kedipan berbeda waktunya, gerak idle lebih tenang, serta kepala Waskita lebih dominan daripada pergeseran pupil.
5. [Animation Mentor, *Some Tips for Animating Dialogue*](https://www.animationmentor.com/blog/some-tips-for-animating-dialogue/) mendahulukan akting tubuh dan frasa daripada artikulasi berlebihan. Penerapan: bukaan mulut kecil yang mengikuti envelope RMS rekaman, transisi ke senyum saat diam. Ini **bukan** lip sync berbasis fonem.

Sumber Animation Mentor/Pixar/Disney adalah panduan praktik profesional, bukan uji preferensi pengguna studio. Belum ada uji panel anak atau penilaian formal pemilik brand terhadap revisi ini.

## Bentuk yang diterapkan

| Tokoh | Identitas bentuk baru |
| --- | --- |
| Pijar | Kepala teal, antena melengkung, empat bidang sayap, abdomen kuning, melayang ringan. |
| Cipta | Ekor besar melingkar dengan aksen krem, telinga tupai, moncong/pipi krem mengikuti permukaan kepala. |
| Tegar | Empat kaki, tubuh rendah, tempurung teal dengan keping emas, kepala maju, kuku krem. |
| Rukun | Bentuk badan membulat, telinga kecil, moncong krem, kumis tipis, scarf teal, ekor memanjang. |
| Waskita | Badan burung, facial disc krem, sayap dengan lapisan bulu, paruh kecil, buku terbuka. |
| Bima | Hoodie kuning, mata lebih kecil, hidung kecil, rambut satu permukaan dengan garis rambut melengkung. |
| Nara | Baju coral, overall teal, jepit rambut, wajah lebih tenang, rambut menyatu. |

Mata dan blush dibuat sebagai permukaan melengkung yang mengikuti kepala. Tiga lapisan bola mata versi pertama dihapus. Bukaan mulut, gerak kepala, sayap, ekor dan anggota tubuh tetap berupa rig prosedural yang dapat dievaluasi pada waktu absolut. Thumbnail antarmuka dirender dari model yang sama dengan video.

## Perbandingan suara

| Opsi yang diperiksa | Hasil / keputusan |
| --- | --- |
| Piper `id_ID-news_tts-medium` versi pertama | Satu identitas suara dengan manipulasi pitch. Diganti; pemrosesan pitch tersebut tidak dipakai pada dialog baru. |
| [Microsoft Speech, dukungan bahasa](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support) | Mendokumentasikan Ardi/Gadis untuk Indonesia. Tidak mengasumsikan keduanya mendukung gaya anak/cheerful atau blendshape wajah. |
| [edge-tts](https://github.com/rany2/edge-tts) | Client komunitas untuk layanan suara konsumen Edge. Sampel Ardi berhasil. Dipakai untuk menghasilkan paket rekaman baru dengan Ardi/Gadis. Ini layanan online saat **generasi**, bukan model offline atau integrasi Azure berbayar. Tidak membutuhkan token generasi video; WAV disimpan untuk pemutaran dan ekspor lokal. |
| [Google Chirp 3 HD](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd) | Mendukung bahasa Indonesia; pilihan managed service jika kelak ada integrasi/kredensial. Tidak dipakai pada revisi ini. |
| [HeyGen](https://help.heygen.com/en/articles/11391932-voice-languages-we-support) | Dukungan Indonesia didokumentasikan secara umum. Katalog public yang ditanyakan dengan bahasa `id` pada sesi ini tidak mengembalikan voice ID, sehingga tidak melakukan generasi berbayar atau menebak ID. |
| [Supertonic 3](https://huggingface.co/Supertone/supertonic-3), [arsip resmi](https://github.com/supertone-oss-archive/supertonic) | Model ONNX sekitar 99M parameter mendukung `id`. Sampel M3 berhasil dibuat lokal pada CPU (12 steps, 1.08 speed). Source resmi telah diarsipkan September 2026: tidak dipilih sebagai ketergantungan aplikasi. Sampel dan alat eksperimen berada di `/tmp/pintar-supertonic`, bukan public web. Kode MIT, bobot OpenRAIL-M; bukan seluruhnya MIT. |
| [VoxCPM](https://github.com/OpenBMB/VoxCPM) | Alternatif lokal lebih besar; kebutuhan komputasi tidak cocok untuk eksperimen ringan pada server aplikasi bersama. Tidak diinstal. |

Keputusan: dua suara native Indonesia tanpa pitch shifting. Bima/Cipta/Tegar/Waskita memakai Ardi; Nara/Pijar/Rukun memakai Gadis. Perbedaan tempo kecil hanya membantu ritme kalimat, bukan tujuh identitas suara yang berbeda. Pemilihan ini berdasarkan dukungan bahasa, kelayakan, keberhasilan generasi, dan pemeriksaan transkripsi; **bukan hasil uji dengar buta**. Suara tetap sintetis, belum akting aktor suara profesional.

Manifest menyimpan voice ID, client, tempo, teks, SHA-256, dan durasi setiap WAV: `voice-manifest.json`. Rekaman baru tidak memakai suara Piper, kloning orang, atau efek tinggi nada. Musik asli tetap dipakai dengan fade akhir menyesuaikan durasi baru.

## Verifikasi dan cara menilai

- Model diperiksa lewat render depan, tiga perempat dan samping; bukti PNG pada folder ini. Pemeriksaan menemukan dan memperbaiki tumpang tindih warna dada.
- Pemeriksaan ASR Whisper small mencakup sembilan dialog; seluruh langkah aritmetika terbaca. ASR menulis “Diskone” pada satu baris serta “proyek pintar” untuk nama brand. Hal tersebut tidak cukup untuk menyimpulkan kesalahan pelafalan; transkripsi lengkap disimpan di `voice-asr-review.json`. ASR bukan penilaian keluwesan intonasi.
- Envelope 30 Hz berasal dari WAV sebenarnya dan digunakan untuk mulut saat preview maupun render. Durasi episode dihitung ulang dari rekaman.
- Tombol **Dengar** memutar satu adegan supaya pemilik brand dapat menilai suara dengan cepat. Dialog juga terdengar dalam pemutaran episode dan file ekspor.
- Menu **Konten & ujian → Studio animasi** menggunakan filter role pengelola yang sudah ada: system_admin dan content_editor. Studio memiliki tautan kembali ke pengelola.
- Tidak mengubah controller belajar, skema database, route aplikasi, konfigurasi server atau paket aplikasi utama. Source dan dependensi produksi tidak dilayani oleh controller studio.

Pemeriksaan teknis akhir: `../browser-check.json`, `../video-verification.json`, `acceptance-v2.json`, serta hasil `npm test`. Bukti ekspor menjelaskan resolusi yang benar-benar diuji; pilihan lain di UI tidak otomatis berarti seluruh kombinasi telah diuji.

## Hasil ekspor akhir

Pilot edisi 02 selesai diekspor melalui UI studio: 66 detik, 720×1280, 30 fps, 1.980 frame, H.264 + AAC stereo 48 kHz. Ukuran 17.435.922 byte. Seluruh video berhasil didekode dengan FFmpeg; mean audio −21,1 dB dan peak −3,3 dB. Frame Bima, Tegar/papan hitung, dan penutup ditinjau dari file ekspor. Render software pada server memakan 1.026,468 detik. Berkas siap tonton menggantikan pilot lama setelah verifikasi; pilot pertama dicadangkan sebagai `pilot-v1.mp4` di folder ini. Resolusi 1080p belum diuji sebagai ekspor penuh pada revisi ini.
