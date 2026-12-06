# Standar produksi Studio Cerita Project Pintar

Revisi 5, 5 Desember 2026. Berlaku untuk `studio-animasi/` dan halaman `/studio` pada instalasi Study. Episode diskon merupakan contoh produksi, bukan batas jenis cerita yang dapat dibuat.

## Keputusan kreatif dan identitas

Pertahankan figur 3D ramah menyerupai mainan. Identitas lima maskot mengikuti `assets/branding/profil/` dan `application/helpers/branding_helper.php`: Pijar ingin tahu, Cipta berani mencoba, Tegar tekun, Rukun hangat, Waskita ingin memahami. Bima spontan dan kadang terlalu yakin; Nara tanggap dan mengoreksi tanpa menggurui. Pijar mengajak menemukan jawaban. Hindari detail realistis yang membuat bagian wajah tidak selaras.

Pengguna memilih **sampel B** sebagai pembawaan yang lebih natural. Keputusan ini menggantikan pilihan A sementara. Pada revisi 5 pengguna meminta setiap karakter berbeda: Bima/Ardi, Nara/Gadis, Pijar/Emma Multilingual, Cipta/Ava Multilingual, Tegar/Brian Multilingual, Rukun/William Multilingual, Waskita/Andrew Multilingual. Gunakan tujuh voice ID tersendiri pada provider lama; jangan menyamakan perubahan rate/pitch dengan pergantian identitas. Sumber casting ada di `studio-animasi/voices/cast.json`.

## Alur produksi

1. Tulis tujuan pelajaran, kekeliruan tokoh, dan perubahan pemahamannya. Pisahkan subtitle, `spokenText`, serta arahan penampilan.
2. Buat dua alternatif percakapan 10–15 detik; nilai pertukaran respons secara utuh. Gunakan provider/identitas yang sudah diizinkan. Simpan cache berdasarkan teks dan parameter aktual.
3. Pilih pembawaan sebelum menyusun timing. Ambil durasi WAV, penanda kata, envelope, dan jeda yang diperlukan; jangan memaksa audio masuk ke durasi lama.
4. Susun potongan acuan dengan percakapan, reaksi, dan demonstrasi. Iterasi memakai 360p atau 480p. Periksa ekspor nyata sebelum menerapkan pola ke seluruh episode.
5. Terapkan pola ke episode penuh, lalu periksa semua rasio dan pemutaran dari awal sampai akhir. Perubahan naskah atau voice memerlukan evaluasi ulang cue kata dan durasi.
6. Simpan kandidat, bukti pengujian, dan catatan keterbatasan. Publikasi/promosi merupakan tindakan terpisah; jangan otomatis mengunggah atau mengganti video terbit.

## Naskah dan arahan suara

`text`/`subtitles` adalah tulisan yang dibaca penonton. `spokenText` mengatur pelafalan, misalnya **Project Pintar** ditulis sebagai **Projek Pintar** untuk TTS. Angka pelajaran ditulis sebagai kata pada `spokenText`; nilai numeriknya berada pada data demonstrasi.

Untuk setiap ucapan, catat `purpose` dan `direction`: maksud, emosi, intensitas atau penekanan, tempo, jeda, serta hubungan dengan respons sebelumnya. Arahan tersebut untuk penulis/sutradara; tidak dimasukkan sebagai teks yang diucapkan dan tidak dipaksakan menjadi parameter mesin yang tidak didukung.

Implementasi saat ini memakai client Edge TTS yang sudah digunakan sebelumnya. Parameter yang benar-benar diteruskan: teks, voice ID, rate, pitch netral, volume, dan permintaan word boundary. B menjadi dasar: rate native +3% untuk Bima dan +2% untuk Nara/Pijar. Revisi 5 memperbaiki sambungan frasa tanpa koma setelah kata pembuka. Jangan menghapus seluruh tanda baca secara otomatis; tulis ulang frasa, lalu pertahankan jeda kalimat yang mempunyai maksud. Tidak memakai SSML emosi yang tidak didukung, pitch anak buatan, time stretch, atau pemotongan jeda internal.

Pertahankan jeda untuk berpikir dan membaca. Jeda tepi boleh dibersihkan dengan margin ujaran aman; jangan memotong napas atau suku kata. Generator v5 mempertahankan bagian internal rekaman. Gunakan cache, simpan teks/parameter/provenance/hash, dan regenerasi hanya baris yang berubah.

## Audio dan batas penilaian

- Target dialog sekitar −18 LUFS per rekaman; konsistensi antarkarakter tidak berarti meratakan seluruh dinamika.
- Periksa true peak, clipping, potongan kata, bunyi awal/akhir, serta pengucapan angka, persen, rupiah, nama, dan istilah pelajaran.
- Musik otomatis turun ketika dialog aktif. Efek tidak boleh menutupi kata penting; sumbernya harus rekaman lokal yang diizinkan.
- Campuran Web Audio yang sama menjadi sumber preview dan ekspor. Ekspor rentang mengambil sampel audio dari waktu awal rentang, bukan memutar ulang dialog dari nol.
- Envelope 30 Hz menggerakkan bukaan mulut. Lebar mulut memakai pendekatan bentuk dasar berdasarkan kata; **bukan lip-sync fonem**. Mulut harus kembali diam saat tidak ada energi ujaran.
- ASR membantu mengecek kata dan angka. Pengukuran sinyal memeriksa level dan timing. Keduanya **bukan pengganti pendengaran manusia** untuk intonasi, akting, atau kenyamanan speaker HP.
- Pada revisi ini, pengguna memilih A/B secara kreatif. Agent memverifikasi ASR, bentuk gelombang, playback, dan gambar; tidak mengklaim mendengar kandidat final secara subjektif.

## Kamera, pementasan, dan keterbacaan

Gunakan two-shot ketika hubungan antartokoh penting, close-up bersih untuk reaksi, detail untuk demonstrasi, dan wide untuk pengenalan/penutup yang mempunyai tujuan. Jangan mempertahankan tokoh setengah terpotong di tepi tanpa maksud komposisi.

9:16, 1:1, dan 16:9 mempunyai posisi kamera, focal length, dan tata letak grafis sendiri. Wajah percakapan harus terbaca pada preview selebar sekitar 360–390 piksel. Subtitle persegi tidak boleh memakai skala teks landscape. Hindari teks bertumpuk dengan wajah, antena, atau bagian demonstrasi yang sedang dijelaskan.

Subtitle dipecah menurut frasa/kalimat dan mengikuti waktu kata. Bagian bawah disediakan sebagai area subtitle; informasi tambahan ditempatkan terpisah. Periksa minimal 320 px dan 390 px melalui simulasi browser, lalu lakukan uji HP fisik sebelum menyatakan pengalaman perangkat nyata terverifikasi.

Default kamera adalah **cut dan hold**, bukan kamera yang selalu melayang. `transition.type = move` menggerakkan kamera hanya ketika ditulis oleh sutradara. Perpindahan di dalam `cameraPlan` juga dapat memakai move dengan durasi eksplisit. Jangan mengubah sumbu kiri/kanan percakapan tanpa alasan.

## Akting dan tubuh

Urutan yang dituju: mendengar → memproses → bereaksi → menjawab. Reaksi mempunyai cue kata/kejadian sendiri, bukan persentase durasi yang sama di setiap shot. Gestur memulai anticipation, mencapai penekanan, kemudian settling. Beri kesempatan diam; mulut, badan, dan tangan tidak perlu semuanya bergerak terus.

Ekspresi tersedia: netral, penasaran, ragu, terkejut, berpikir, paham, senang, kecewa ringan. Alis, kelopak, bentuk senyum dan kemiringan kepala menyampaikan ekspresi; aktivitas bicara tetap berjalan bersamanya. Override ekspresi di inspector tidak menghilangkan gestur tangan.

Posisi root tokoh tetap selama shot. Perubahan blocking memerlukan cut. Gerak berjalan belum memiliki locomotion/foot planting yang layak; kontrol langkah di tempat tidak ditawarkan. Resep lama dengan nilai `walk` tetap dapat dibaca sebagai pose diam. Pijar tetap melayang dengan sayap, sedangkan karakter menapak tidak memakai bob terbang.

Arah pandang dihitung dari posisi tokoh yang sedang dipentaskan. Gestur menunjuk memakai target properti dan arah lengan menuju target. Ini belum sistem memegang benda atau simulasi kontak penuh; jangan menulis adegan menggenggam/menyerahkan objek sebelum attachment dan kontaknya benar-benar dibuat serta diperiksa.

## Demonstrasi sebab-akibat

Perlihatkan dasar perhitungan, perubahan, dan hasilnya secara berurutan. Komponen `counter` mendukung total, nilai per keping, penyorotan, pengurangan, dan reset; angka/teks pelajaran berada di data episode.

Contoh diskon: tampilkan 100 keping → potong 50 → gunakan 50 keping sebagai dasar kedua → sorot 10 dari 50 → kurangi menjadi 40. Keping yang dipotong memudar, sedangkan sisa dan sorotan memakai warna berbeda. Beri hold agar hasil 40.000 terbaca sebelum cut ke reaksi Bima. Akhiri dengan penghematan 60.000/60%; jangan menyimpulkan 70%.

Jangan menumpuk formula panjang, subtitle panjang, gerak tubuh besar, dan efek pada waktu yang sama. Pada detail demonstrasi, karakter boleh berbicara di luar gambar; reaksi kembali mendapat shot sendiri.

## Kontrak skenario versi 2

Eksekusi generik: `src/direction.js`, `performance.js`, `world.js`, `compositor.js`, `audio.js`. Isi episode: `episodes/diskon.json`. `tools/direct-diskon-v5.py` adalah penulis data khusus contoh diskon; aturan aritmetika tidak tersebar dalam renderer.

Field penting:

| Bagian | Data |
| --- | --- |
| Episode | `schemaVersion`, `id`, `title`, `duration`, `staging`, `props`, `music`, `audioMix`, `sfx`, `previewRange` |
| Shot | `id`, `purpose`, `start`, `duration`, `speaker`, `listener`, `text`, `spokenText`, `direction` |
| Audio | `audio`, `voiceId`, `voiceOffset`, `voiceDuration`, `words`, `envelope` |
| Akting | `actors` untuk ekspresi/gaze/blocking awal; `acting` untuk cue, expression, gesture, nod, accent, target, anticipation/duration/intensity |
| Kamera | `camera`, `cameraPlan`, `transition`, `framing.portrait/landscape/square` |
| Visual | `props`, `events`, `display`, `subtitles` |

Cue `at` dapat berupa detik lokal shot, `{word, occurrence, offset}`, atau `{end:true, offset}`. Waktu kata relatif terhadap WAV; `voiceOffset` ditambahkan saat cue dikompilasi. Semua pose, ekspresi, kamera, subtitle, dan counter dievaluasi dari waktu absolut. Seek mundur harus mengembalikan keadaan yang sama tanpa akumulasi frame.

Validator memeriksa timeline, batas rekaman/cue, aktor, ekspresi, framing, tipe transisi, aset lokal, batas counter, dan kontinuitas pengurangan. Data v1 diadaptasi ke kontrak internal v2. Resep pengaturan v1 dan v2 diterima; impor hanya boleh mengubah field yang diizinkan pada shot yang sudah dikenal. JavaScript, URL aset bebas, dan isi episode baru tidak dieksekusi atau dimuat dari impor. Local storage v3/v4 tidak dihapus; v5 memakai ruang pengaturan baru. Resep sembilan shot lama tetap dapat diimpor: shot baru bertanda `optionalInRecipe` memakai bawaan. Shot utama yang hilang, tidak dikenal atau duplikat tetap ditolak.

UI ini belum CMS episode. Penulisan episode berikutnya dilakukan melalui data dan alat produksi yang sudah ada, tanpa database atau akun baru.

## Pemeriksaan kandidat dan pemulihan

Jalankan build studio dan tes terarah. Periksa play/pause/seek/restart, tiga rasio, ekspresi, simpan/reload/impor/reset, ekspor pendek yang dapat diputar, dan kandidat penuh. Periksa frame di setiap perubahan kamera, ekspresi, serta kejadian counter; lakukan decode media penuh dan cocokkan audio hasil dengan campuran browser. Pemeriksaan seluruh frame secara otomatis bukan klaim telah menonton setiap frame secara manusiawi.

Simpan snapshot sebelum mengganti aset aktif. Tambahkan chunk ber-hash baru dan pertahankan chunk lama supaya tab yang sudah terbuka tidak kehilangan encoder. Jangan mengubah controller pembelajaran, pembayaran, kredit, akun, progres, hak akses Studio, layanan bersama, atau konfigurasi server. Jangan commit/push/migration atau publikasi otomatis.

Cadangan revisi ini: `/www/backup/project-pintar-studio-20261205-r5/before/`. Kandidat video disimpan di luar web pada direktori deliverables dalam cadangan kerja yang sama. Bukti audit awal ada di `revision-4/`; perbaikan suara dan hook serta pengujian terbaru ada di `revision-5/`.

## Hook dan pemisahan identitas suara

Mulai dari konflik atau pertanyaan konkret, sekitar 3–5 detik; durasi final mengikuti rekaman yang baik. Hindari intro logo panjang atau narator yang mengulang dialog. Contoh revisi 5: Bima menatap penonton dan menantang tebakan harga sebelum beralih ke two-shot dengan Nara. Jangan memberi jawaban akhir pada hook.

Definisikan voice ID, arah pembawaan, teks sampel, dan parameter native di casting. Semua dialog harus cocok dengan identitas suara tokohnya. Audition tiap karakter memakai rekaman terpisah dan cache, tanpa menambah tokoh ke episode hanya untuk memamerkan suara. Label penyedia seperti warm/cheerful bukan jaminan kualitas akting; nilai bahasa Indonesia, aksen, penekanan, serta perbedaan timbre lewat review manusia.

Koma bukan perintah akting. Penulisan “Oh jadi bayarnya…” menjaga satu frasa; titik pada “Coba pikir dulu. Dua puluh…” memberi tempat bereaksi. Ukur gap kata untuk melihat perubahan timing, tetapi jangan menganggap angka tersebut ukuran kealamian. Durasi jeda yang bermakna tidak dipangkas demi mengejar durasi tetap.
