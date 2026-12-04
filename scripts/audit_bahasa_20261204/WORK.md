# Audit semua bank soal terhadap prompt 4 Desember 2026

1. Instruksi aktif: periksa dan perbaiki semua soal lama yang tidak sesuai prompt. Jangan menambah materi baru dahulu. Jangan menyatakan selesai sebelum seluruh cakupan ditinjau dan masalah yang ditemukan dibereskan.
2. Baca `docs/kurikulum/AGENTS.md`, `PROMPT-BANK-SOAL.md`, `PEDOMAN-MUTU-BANK-SOAL.md`. Tidak menggunakan subagent. Tidak mengubah pekerjaan UI dari thread lain.
3. Baseline privat `/root/backups/audit-bahasa-20261204/bank.json`: 73.480 ID, 72.265 aktif, 312 draft, 903 arsip. Banyak pemetaan bersama lintas kelas/mapel. Snapshot ditulis CLI baca-saja dengan `php -d memory_limit=1536M .../snapshot.php`; jangan timpa baseline.
4. `scan.py` memindai semua ID aktif dan 1.097 file impor termasuk riwayat. Laporan di `docs/kurikulum/audit-bahasa-20261204/`. Bendera sangat luas dan bukan jumlah salah; pemindaian awal melewatkan materi07 meskipun jelas template. Antrean awal tetap baseline, jangan ditandai lulus karena tidak ada flag.
5. Tahap01 selesai: kelas1 Bahasa Indonesia materi08, 100 soal ditulis ulang lengkap. Draf `bi1-08.txt`; sembilan perbaikan setelah pembacaan pengecoh. Dua referensi gambar nomor20/80 dipertahankan, delapan dilepas, file asli tidak dihapus. Semua10gambar sumber mempunyai hash sama, visual kartu: menyiram tanaman/di taman/puas.
6. `stage-01/PLAN.json`, `REVIEW.json`, `RECEIPT.json`, `RECONCILED.json` dibekukan. Native `run.php check|apply 01` sudah dijalankan. Snapshot `after-01.json`; 100 baca balik tepat dan 73.380 ID lain tetap persis. Sumber CSV/MD/checksum/audit/latest-revision direkonsiliasi. Jurnal lama utuh. Jangan jalankan ulang generator/reconcile tahap01.
7. Controller baru `application/controllers/cli/Revise_bank_language_20261204.php`: CLI+flag+hash, seluruh sumber/version/content diperiksa, native normalization, duplicate check, optimistic versioned save, posisi kunci dan scope tetap. Mendukung detach media yang tidak relevan. `run.php` membaca konfigurasi privat tanpa mencetak nilai.
8. Berikutnya materi07 Urutan peristiwa kelas1: semua100 prompt dan kunci sudah dibaca; opsi sampel baru dibaca. Tiga pola utama: 30 pertama memilih kegiatan pertama, 30 sedang mengulang sebelum/awal, 40 sulit menyalin urutan4peristiwa. Perlu rancangan ulang, jangan sekadar hapus “Cerita:”.
9. Gambar07: dua hash bergantian, sepuluh referensi. `07-010.png` sudah dilihat: memakai jas hujan→keluar rumah→berjalan di bawah hujan→menjemur jas hujan. `07-020.png` perlu dilihat sebelum dipakai; hash beda. Gambar03/05/07/09sama01,04/06/08/10sama02.
10. Rujukan primer PDF 31.089.575 byte SHA25661cfd4020251df77c98686ac6f5cdd02bab0569e642a23dbe89d36137a498532 di folder privat; ekstraksi `.txt`, baris683–729 benar-benar dibaca. Browse open gagal tetapi unduh URLkurikulum berhasil. Jangan mengklaim seluruhPDF dibaca.
11. Untuk tahap berikut gunakan nomor02, baseline verifikasi after01. `reconcile.py STAGE` mengharapkan after-STAGE.json dan sumber tetap. Sesuaikan penyiapan dan catatan kurasi dengan materi sebenarnya; jangan menyalin klaim pemeriksaan gambar atau cakupan dari tahap01.
12. Status global **belum selesai**, baru satu materi/100ID diperbaiki. Tugas ribuan paket harus dilanjutkan dengan catatan progres jujur, bukan menutup setelah sampel. Laporan manusia: `docs/kurikulum/audit-bahasa-20261204/README.md`.

## Checkpoint empat materi

1. Tahap02 selesai/reconciled: materi07, 100 soal aktif. Tiga rujukan gambar dipertahankan (10/50/80), tujuh dilepas. Kedua jenis kartu sudah dibuka dan diperiksa. Empat koreksi pascatulis termasuk menghindari menyamakan hadir dengan pasti bertemu.
2. Tahap03 selesai/reconciled: materi02, 100 soal aktif. Tidak ada media asal atau media baru. Lima perbaikan pascatulis termasuk kepemilikan bukumu yang kupinjam, tuntutan sulit74/91/99, dan panjang pengecoh78. Seluruh100 soal lama/opsi/pembahasan dibaca sebelum reauthoring.
3. Tahap04 sudah diterapkan dan baca balik100cocok; snapshot after04 dan rekonsiliasi diselesaikan sebelum verifikasi kumulatif. Materi03, huruf/suku, 100 soal. Draf awal72salah pilihan pembalikan sudah diperbaiki sebelum apply; 63/65/86/88hasil akhir dibuat familier;87Rita diperjelas sebagai nama. verify_letters.py memeriksa60 termasuk40sulit, lolos. Tidak ada media.
4. Semua stage01–04 PLAN/REVIEW/RECEIPT/RECONCILED yang sudah ada dibekukan. Jangan edit draf yang sudah terbit atau jalankan ulang prepare. Sumber empat paket telah mengikuti jurnal REVISION-LANGUAGE-20261204-XX.json. Jangan timpa catatan 27November.
5. Capaian400butir/4materi. Global tetap belum selesai: belum membaca editorial seluruh72.265soal aktif. 400yangdirevisi bukan seluruh bank. Berikutnya BI1materi04/05/06/01 dan kelas/mapel lain. Materi01menyimak jangan sekadar hilangkan kata Dengarkan: pertahankan stimulus aural yang benar.
6. Sumber resmi tambahan tahap04 EYDV HurufVokal baris57–73 dan PemenggalanKata bagian1 baris90–156 dibaca viaweb. Rinciannya diKURASI. Soal memakaihuruf/suku, tidak menyamakan semua grafem denganfonem dan tidakmenguji pelafalan e.
7. Alat pemindaian suffix satu kali menghasilkanPENGULANGAN-PERTANYAAN-PER-PAKET.json:55filedengansuffixberulang>=8, termasuk versilama. Kandidatsaja, bukanvonis. Nilaiantrean awal tetapbaseline; progresditulisPROGRES-AUDIT.jsonterpisah.

## Checkpoint terkini: lima materi / 500 revisi

1. Tahap05 sudah applied dan 100baca balik tepat, materi04Membaca kata dan kalimat. after05snapshotdanrekonsiliasidiselesaikan sebelum verifikasi kumulatif. Source100prompts/opsi/kunci/pembahasanlama dan100pengganti dibaca. Delapan perbaikan pascatulis29/34/35/36/70/75/95/100 dicatat.
2. Gambar04nomor10/70/100dibuka: Hani/apel/teras, Bima/penghapus/kelas, Nina/bantal/dapur. Ketiganya dipakai dengan kegiatanmembawa dinyatakan pada stimulus70/100, tidak disimpulkan dari kartu3rincian. Tujuh rujukanlain dilepas; semua fileasli utuh.
3. Stage01–05terbit dibekukan. Jangan ubahdraf/PLAN/REVIEW/RECEIPTyangsudahditerapkan. Semuarevisipada500IDberbeda,satu cakupan masing-masing. TotalIDtetap73.480/aktif72.265; tidak ada importsoalbaru. Checkpoint400tetapriwayat.
4. verify_current.py kini mendeteksi stage-*/RECONCILED.json dan snapshotafterstage palingakhir. LaporanbaruVERIFIKASI-CHECKPOINT-500.json; PROGRES-AUDIT.jsonmenyatakanbelumselesai. Lima paket500rows,60selectedletterchecks,22referensigambarasal dilepas.
5. Berikutnya BI1materi05Menulis huruf/kata,06Informasigambar/teks,01Menyimak(pertahankan stimulus aural), kemudian mapel/kelaslain. UsermemintaSEMUAyangtidaksesuai; janganmenandaiselesaisetelah500. Tidakadagoal/subagent/commit/deploy/notifikasieksternal.

8. Verifikasi500lolos:500CSV/kunci/pembahasan tepat,72.980IDlainutuh,22referensimedia dilepas,8referensi media tersimpan tervalidasi. PROGRES:71.765aktifbelumdinyatakanluluskurasiulang. READMEterbaru menautkan bukti500dan menyatakan belumselesaiglobal.


## Checkpoint lanjutan 700

1. Tahap06 materi05 dan tahap07 materi06 masing-masing 100 soal diterapkan dan direkonsiliasi. Cek terbaru 700 lulus; seluruh ID lain 72.780 tetap sama. Tidak ada soal baru. Media: 29 rujukan tersisa; 101 referensi gambar dilepas, tidak menghapus berkas.
2. Tahap06 referensi EYD V kapital, kata depan, tanda titik, tanda tanya dibaca. Draf dan review terbit dibekukan.
3. Tahap07 21 gambar kartu dibaca melalui 3 contact sheet dan dipakai untuk pertanyaan beragam; 79 gambar lain tidak dirujuk, berkas asli tetap tersedia.
4. Tahap08 materi01 menyimak: draf bi1-01-audio.txt berisi 100 tuturan dan pertanyaan. Tidak ada audio pada versi lama. Piper menghasilkan 100 MP3, decoding berhasil. Transkripsi sedang berjalan, belum diimpor. Jangan menandai materi selesai sebelum hasil transkripsi dibandingkan dengan naskah serta proses native diverifikasi.


## Checkpoint 800 — BI kelas 1 selesai pada cakupan revisi ini

1. Tahap08 materi01 sudah applied, snapshot after08, reconcile08, dan verifikasi kumulatif 800 lulus. 100 suara MP3 ditambahkan melalui penanda [SUARA:hash]. Seluruh prompt siswa tidak menampilkan teks stimulus; dokumen kurator menyimpan naskah, suara, transkripsi, dan kunci. Tidak ada perubahan UI.
2. ASR small untuk 100 rekaman awal; 10 cek tambahan medium; 23 nomor dibuat ulang lebih jelas, lalu97 sekali lagi. Semua100transkripsi akhir dibandingkan dengan pertanyaan/kunci. Tidak ada klaim penilaian pendengaran manusia. 100 pemutar native dan check/hash media berhasil. Berkas sumber folder rekaman-revisi-20261204 dan manifest dipadankan.
3. Capaian kumulatif800, 72.680 ID di luar revisi tetap utuh. 71.465 published unik baseline masih belum lulus kurasi ulang. 101 rujukan gambar dilepas, berkas asli tidak dihapus;29 rujukan gambar dan 100 audio diperiksa. Jangan jalankan lagi tahap01–08 revisi yang sudah dibekukan.
4. Scan integritas tambahan dan konflik kunci identik ada di dokumen publik. 230 soal3opsi termasuk unggahan pengelola, jangan ubah massal;14 ekspresi langsung lolos;tidak ada konflik key identik. Pemeriksaan otomatis bukan kurasi.
5. Berikutnya Matematika kelas1 materi01 bilangan0–10. Seluruh100prompt dan kunci telah dibaca, ditemukan banyak pola yang hanya mengubah angka, sebagian label sulit kurang menantang. Perlu pembacaan opsi/pembahasan dan gambar sebelum revisi. User meminta terus sampai semua selesai, status global masih in_progress.


## Checkpoint 900

1. Tahap09 sudah applied+reconciled+verified, Matematika kelas1 materi01 bilangan0–10. 100 kunci cocok referencecheck,40sulit seluruhnya dicek. 10 gambar dilihat dan pixel source vs native cocok. Pemetaan awal96/100 karena empat prompt+opsi identik untuk gambar berbeda; validasi receipt ID dan pixel menyelesaikan empat yang tersisa.
2. Draf math1-01.txt, prepare_stage09.py, verify_math1_01.py, stage09 frozen. Perbaikan pascatulis78total6agar syarat konsisten,84dua kali,91jumlah luar8,21/35wadah kosong,47cara hitung.
3. Capaian900butir, 9 materi (8 BI kelas1 dan 1 Matematika). Jumlah published72.265tetap;72.580 IDlain utuh dibandingbaseline73.480. 71.365 aktif lainnya belum kurasi editorial. 100 audio dan39image references valid. Tidak ada perubahan UI/commit/deploy.
4. Berikutnya matematika kelas1 materi02 sampai08 kemudian mapellain. Tidak menandai global selesai. Seluruh riwayat stage01–09 jangan diulang. 
