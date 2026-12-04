# Audit dan revisi mutu bahasa bank soal — mulai 4 Desember 2026

1. **Pekerjaan berlangsung; belum seluruh soal diperiksa secara editorial atau diperbaiki.** Sembilan materi kelas 1 (900 soal) sudah direvisi: delapan Bahasa Indonesia dan satu Matematika; angka ini bukan penyelesaian seluruh bank. Pengguna meminta semua soal buatan sebelumnya yang tidak sesuai [prompt bank soal](../PROMPT-BANK-SOAL.md) diperiksa dan direvisi. Penambahan materi baru ditunda selama prioritas ini ditangani.
2. Baseline memuat 73.480 ID bank: 72.265 aktif, 312 draft, dan 903 arsip. Satu ID dapat dipakai beberapa kelas/mapel. Semua ID dipertahankan; jumlah per kelas atau per file tidak boleh dijumlahkan sebagai jumlah soal unik.
3. Pemindaian mencakup seluruh 72.265 ID aktif dan 1.097 file impor, termasuk versi historis. Ada 70.180 ID aktif yang cocok dengan setidaknya satu baris impor beserta opsi, posisi kunci, dan cakupannya. Baris yang tidak cocok tidak otomatis dianggap salah atau belum terbit; revisi dan media perlu ditelusuri.
4. Penanda otomatis adalah **kandidat pembacaan**, bukan jumlah soal salah. Frasa umum atau bacaan bersama dapat sah. Penyaring awal juga melewatkan materi Urutan peristiwa kelas 1 yang memakai nama berbeda dan pengulangan kalimat pendek; pembacaan paket menemukan masalah tersebut.
5. Audit isi mencakup bahasa, pengulangan persoalan, kesesuaian kompetensi, ambiguitas, pengecoh, kunci, pembahasan, dan media. Pemeriksaan checksum/impor tidak menggantikan penilaian tersebut. Tingkat sulit tetap harus dipertanggungjawabkan sebagai tantangan sesuai usia; belum merupakan kalibrasi lomba.

## Revisi yang sudah diterapkan

1. **Tahap 01 — Bahasa Indonesia kelas 1, materi 08 Kalimat pengalaman: 100 soal dirancang ulang, aktif.** Ditemukan penggantian nama/kegiatan tanpa variasi persoalan, urutan pulang yang tidak masuk akal, pengecoh lemah, serta ketidakcocokan informasi gambar. Setelah penulisan ulang dan pembacaan isi/editorial, 100 baca balik sesuai; 73.380 ID lainnya tetap persis seperti baseline. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.
2. Materi 08 kini memakai dua rujukan kartu pengalaman; delapan rujukan yang tidak membantu dilepas. Seluruh gambar asli tetap tersedia. ID soal, ID opsi, posisi kunci, status, tag kesulitan, serta kelas/mapel tidak berubah. Jurnal 27 November dipertahankan sebagai riwayat.
3. Buka [naskah soal terkini](../kelas-01-sd/bank-soal/bahasa-indonesia/08-kalimat-pengalaman/SOAL-DAN-PEMBAHASAN.md), [file impor terkini](../kelas-01-sd/bank-soal/bahasa-indonesia/08-kalimat-pengalaman/impor.csv), [jurnal revisi](../kelas-01-sd/bank-soal/bahasa-indonesia/08-kalimat-pengalaman/REVISION-LANGUAGE-20261204-01.json), [hasil verifikasi](tahap-01/HASIL.json), [catatan kurasi](tahap-01/KURASI.json), dan [bukti revisi native](tahap-01/BUKTI-REVISI.json).

## Tahap lanjutan

1. **Tahap 02 — Urutan peristiwa kelas 1: 100 soal aktif direvisi.** Tiga pola pertanyaan berulang diganti dengan variasi urutan, rujukan, bagian hilang, cerita ulang, dan batas informasi. Ketiga rujukan gambar yang dipakai sesuai dua jenis kartu; tujuh rujukan berulang dilepas. [Naskah terkini](../kelas-01-sd/bank-soal/bahasa-indonesia/07-urutan-peristiwa/SOAL-DAN-PEMBAHASAN.md), [hasil](tahap-02/HASIL.json), [kurasi](tahap-02/KURASI.json), [bukti](tahap-02/BUKTI-REVISI.json).
2. **Tahap 03 — Berbicara tentang diri dan lingkungan kelas 1: 100 soal aktif direvisi.** Perbaikan mencakup ungkapan meminjam makanan untuk dimakan, maksud penutur yang tidak jelas, pengecoh kasar/tidak terkait, kepemilikan, dan pergantian sudut pandang. [Naskah terkini](../kelas-01-sd/bank-soal/bahasa-indonesia/02-berbicara-diri-dan-lingkungan/SOAL-DAN-PEMBAHASAN.md), [hasil](tahap-03/HASIL.json), [kurasi](tahap-03/KURASI.json), [bukti](tahap-03/BUKTI-REVISI.json). Pilihan ganda mengenali maksud percakapan; praktik berbicara tetap diperlukan.
3. **Tahap 04 — Bunyi, huruf, dan suku kata kelas 1: 100 soal aktif direvisi.** Empat puluh soal sulit lama hanya mencocokkan ejaan lengkap; diganti dengan penalaran huruf/suku, perubahan bertahap, serta beberapa syarat sekaligus. Kesalahan pilihan pada pembalikan huruf ditemukan dan diperbaiki sebelum penerapan. [Naskah terkini](../kelas-01-sd/bank-soal/bahasa-indonesia/03-bunyi-huruf-dan-suku-kata/SOAL-DAN-PEMBAHASAN.md), [hasil](tahap-04/HASIL.json), [kurasi](tahap-04/KURASI.json), [bukti](tahap-04/BUKTI-REVISI.json), [60 pemeriksaan pembanding termasuk seluruh 40 sulit](tahap-04/UJI-HURUF.json).
4. **Tahap 05 — Membaca kata dan kalimat kelas 1: 100 soal aktif direvisi.** Pola membawa barang ke tempat yang berulang diganti dengan bacaan pendek, dialog, instruksi, rujukan kata, sebab-akibat, serta inferensi yang tetap berbasis teks. Tiga kartu bacaan dibuka dan dicocokkan; tujuh rujukan tidak esensial dilepas. [Naskah terkini](../kelas-01-sd/bank-soal/bahasa-indonesia/04-membaca-kata-dan-kalimat/SOAL-DAN-PEMBAHASAN.md), [hasil](tahap-05/HASIL.json), [kurasi](tahap-05/KURASI.json), [bukti](tahap-05/BUKTI-REVISI.json).
5. Pada setiap tahap, 100 baca balik cocok dan 73.380 ID di luar tahap tersebut tetap utuh dibanding checkpoint sebelumnya. Tag sulit tetap merupakan penilaian editorial yang belum diuji pada peserta lomba. Capaian ini adalah lima materi / 500 butir, bukan seluruh bank.

## Checkpoint 500 revisi

1. [Verifikasi kumulatif 500 soal](VERIFIKASI-CHECKPOINT-500.json) dan [progres audit](PROGRES-AUDIT.json). Lima ratus baris CSV, kunci, opsi, pembahasan, cakupan dan status sesuai database. Sebanyak 72.980 ID di luar revisi tetap persis seperti baseline. Tidak ada ID baru atau penghapusan soal.
2. Sebanyak 500 soal aktif telah dibaca dan dirancang ulang. **71.765 soal aktif baseline di luar lima materi ini belum dinyatakan lulus pembacaan editorial ulang.** Pemindaian global bukan pengganti pembacaan itu. Draft tidak diaktifkan dan arsip tidak diubah.
3. Dua puluh dua referensi gambar dilepas dengan alasan yang dicatat; berkas gambar asli tidak dihapus. Delapan referensi gambar yang dipakai lolos pemeriksaan file native. Pemeriksaan pola panjang opsi menyisakan satu kandidat nomor59materi07: dibaca dalam konteks hubungan sebelum/sesudah, bukan dianggap otomatis salah karena panjangnya.

## Checkpoint 700 revisi

1. Tahap 06 — Menulis huruf dan kata kelas 1: 100 soal dirancang ulang. Contoh lama seperti membawa mata, kuku, atau jari diganti dengan latihan ejaan, spasi, nama diri, dan penyuntingan yang sesuai konteks. [Naskah](../kelas-01-sd/bank-soal/bahasa-indonesia/05-menulis-huruf-dan-kata/SOAL-DAN-PEMBAHASAN.md), [hasil](tahap-06/HASIL.json), [kurasi](tahap-06/KURASI.json), [bukti](tahap-06/BUKTI-REVISI.json).
2. Tahap 07 — Informasi gambar dan teks kelas 1: 100 soal dirancang ulang. Dari 100 gambar kartu seragam, 21 dipakai ulang untuk membaca baris, mencocokkan informasi, memahami perubahan, dan menggabungkan petunjuk. Soal lain memakai pesan, jadwal, label, pengumuman, dan petunjuk singkat. Seluruh gambar asli tetap tersimpan. [Naskah](../kelas-01-sd/bank-soal/bahasa-indonesia/06-informasi-gambar-dan-teks/SOAL-DAN-PEMBAHASAN.md), [hasil](tahap-07/HASIL.json), [kurasi](tahap-07/KURASI.json), [bukti](tahap-07/BUKTI-REVISI.json).
3. [Verifikasi 700 soal](VERIFIKASI-CHECKPOINT-700.json): 700 baca balik cocok, 72.780 ID lainnya tidak berubah sejak baseline. 29 rujukan gambar aktif lolos verifikasi berkas media; 101 rujukan tidak esensial dilepas. Belum menyatakan seluruh bank lulus.

## Checkpoint 800 revisi — Bahasa Indonesia kelas 1

1. Tahap 08: 100 soal menyimak cerita dan instruksi ditulis ulang. Versi lama tidak memiliki stimulus audio. Versi baru menggunakan 100 rekaman MP3 bahasa Indonesia melalui Piper; naskah stimulus tidak ditampilkan dalam prompt aplikasi. Setiap rekaman ditranskripsikan, 23 tuturan direkam ulang berdasarkan temuan, dan nomor 97 direkam ulang sekali lagi. Seluruh informasi yang diperlukan untuk kunci didukung transkripsi akhir. Batas: belum dinilai melalui pendengaran manusia.
2. [Naskah dan rekaman](../kelas-01-sd/bank-soal/bahasa-indonesia/01-menyimak-cerita-dan-instruksi/SOAL-DAN-PEMBAHASAN.md), [hasil](tahap-08/HASIL.json), [kurasi](tahap-08/KURASI.json), [bukti](tahap-08/BUKTI-REVISI.json), [transkripsi akhir](tahap-08/TRANSKRIPSI.json), [kurasi audio](tahap-08/AUDIO-REVIEW.json), [pemeriksaan pemutar native](tahap-08/PEMUTAR.json).
3. [Verifikasi kumulatif 800](VERIFIKASI-CHECKPOINT-800.json): 800 isi dan kunci cocok dengan database, 3.200 opsi, 100 rujukan audio dan 29 rujukan gambar tervalidasi, 72.680 ID lain tidak berubah. Seluruh delapan materi BI kelas 1 memiliki 30 mudah, 30 sedang, 40 sulit.
4. Pemeriksaan tambahan [integritas](INTEGRITAS-700.json) mencakup baseline 72.265 soal aktif setelah tahap07. 230 soal punya tiga pilihan (termasuk sumber yang diunggah pengelola); tidak ada opsi kosong atau jumlah kunci pilihan ganda keliru. Empat belas ekspresi matematika terurai sesuai kunci. [Konflik kunci identik](KONFLIK-KUNCI-700.json): tidak ditemukan konflik dalam pasangan prompt, opsi, media dan scope yang persis sama. Pemeriksaan terbatas tersebut tidak membuktikan seluruh materi benar.
5. **71.465 soal aktif lainnya belum lulus pembacaan editorial ulang.** Progres audit tidak disamakan dengan status penerbitan. Kelas 1 matematika dan mapel lain masih dalam antrean.

## Checkpoint 900 revisi

1. Tahap 09 — Matematika kelas 1, Bilangan 0–10 dan banyak benda: 100 soal dirancang ulang. Variasi menghitung, membaca angka, membandingkan, mengurutkan, komposisi bilangan, perubahan kelompok, dan penalaran beberapa syarat. Sepuluh gambar diperiksa dan sumber dipadankan pikselnya dengan media native. Empat soal yang tidak dapat dipetakan unik hanya dari prompt/opsi awal berhasil diidentifikasi dengan ID pada bukti impor dan media, tanpa perubahan ID.
2. [Naskah](../kelas-01-sd/bank-soal/matematika/01-bilangan-0-sampai-10/SOAL-DAN-PEMBAHASAN.md), [kurasi](tahap-09/KURASI.json), [hasil](tahap-09/HASIL.json), [bukti](tahap-09/BUKTI-REVISI.json), [uji 100 kunci termasuk seluruh 40 sulit](tahap-09/UJI-MATEMATIKA.json).
3. [Verifikasi kumulatif 900](VERIFIKASI-CHECKPOINT-900.json) dan [progres](PROGRES-AUDIT.json): 900 soal direvisi dan aktif, 72.580 ID lain tetap utuh, 71.365 soal aktif lain belum lulus pembacaan editorial ulang. Seluruh 100 rekaman audio dan 39 rujukan gambar dipadankan dengan berkas native. Tidak ada ID baru/hilang. Penambahan materi baru tetap ditunda.
4. Panduan Matematika 2025 Fase A (ekstraksi teks baris 668–698) dan kurikulum lokal kelas 1 materi 01 menjadi rujukan. Penalaran tingkat sulit merupakan klasifikasi editorial; belum pengujian standar lomba pada peserta.

## Cakupan yang masih harus diselesaikan

1. Seluruh paket di luar sembilan materi di atas masih memerlukan penilaian editorial ulang. Status aktif/selesai pada progres impor lama bukan tanda lulus audit bahasa ini.
2. Berikutnya Matematika kelas 1 materi 02 sampai 08, lalu mapel lain, kemudian mapel/kelas lain berdasarkan antrean temuan. Materi dan mapel lain tetap masuk antrean; tidak dinonaktifkan massal berdasarkan kata kunci.
3. [Ringkasan pemindaian awal](SKRINING.json), [kandidat berdasarkan frasa dan opsi](KANDIDAT.json), [kelompok awal berulang](AWAL-BERULANG.json), [konteks panjang bersama](KONTEKS-BERSAMA.json), serta [inventaris file dan pemetaan awal ke ID aktif](ANTRIAN-PAKET.json). Inventaris ini adalah baseline, bukan bukti setiap file sudah dibaca.

## Riset dan mekanisme revisi

1. Untuk tahap 01, [Panduan Bahasa Indonesia 2025](https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/4.%20Panduan%20Mata%20Pelajaran%20Bahasa%20Indonesia_16_09_2025_Revisi%203.pdf) diunduh dari situs resmi. Bagian yang dibaca adalah hasil ekstraksi baris 683–729, Fase A, termasuk menulis kalimat sederhana tentang diri, keluarga, dan lingkungan. [Kurikulum kelas 1](../kelas-01-sd/bahasa-indonesia.md) serta prompt dan pedoman lokal juga dibaca. Rincian hash dan batas ada pada catatan kurasi tahap 01.
2. Revisi memakai `Bank_model->save`, pemeriksaan ID/versi/fingerprint dan berkas sumber sebelum perubahan, deteksi duplikasi, lalu baca balik. Tidak memakai impor baru untuk mengganti soal lama. Perubahan yang bersamaan akan menghentikan penerapan target terkait agar ditinjau kembali.
3. Snapshot isi soal disimpan privat; laporan tidak memuat akun, kredensial, identitas pelapor, atau rincian pengguna. Tidak ada pesan eksternal, commit, deployment, atau perubahan UI dalam tahap ini.


## Rujukan tambahan tahap 04

1. [EYD V — Huruf vokal](https://ejaan.kemendikdasmen.go.id/eyd/penggunaan-huruf/huruf-vokal/), isi baris 57–73, dan [pemenggalan kata](https://ejaan.kemendikdasmen.go.id/eyd/penulisan-kata/pemenggalan-kata/), bagian 1 baris 90–156, dibaca sebelum revisi. Fokus pada huruf dan pemenggalan kata dasar, tanpa menguji pengecualian imbuhan lanjutan atau pelafalan e.
2. Beberapa permainan menghasilkan susunan huruf yang bukan kosakata; soal menyebutnya tulisan, bukan mengajarkannya sebagai kata baru. Nama Rita dinyatakan sebagai nama orang.
