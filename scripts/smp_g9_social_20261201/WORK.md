# Status akhir: selesai

1. Ketiga mapel kelas9 selesai: IPS800, BahasaInggris800, PendidikanPancasila800. Seluruh24materi aktif; total2400IDbaru. Tiap materi30mudah/30sedang/40sulit.
2. Baca balik2400cocok;93pemeriksaan angka/kelayakan terpilih lulus;69580baris soal awal identik;tidak ada IDdihapus. Kelas9sekarang4800aktif pada6mapel/48materi.
3. Koreksi redaksi Inggris8butir17 selesai melalui nativeversionededit: IDsoal/opsi/kunci tetap,versi2. Berkasv1beku, versiaktif pada subfolderrevisi. Progres hanya24status+1penunjukfolder berubah, baris lain tetap.
4. Dua grafik sendiri/20referensi cocok hash/piksel; ditinjau ukuranpenuh. BerkasreviewMarkdown menampilkan stimulussekali, CSV/app tetapselfcontained.227tautan lokal,13PythonAST,5PHPlint,5pengaman ulang lulus.
5. Dokumen dan katalog selesai. Bukti COMPLETION.json, AUDIT-FINAL.json, FINAL-MANIFEST.json. Katalog: ../../docs/kurikulum/kelas-09-smp/bank-soal/README.md. Audit: ../../docs/kurikulum/kelas-09-smp/audit-tiga-mapel-20261201/README.md.
6. Sumber32rujukan dicatat beserta cakupanbacaan;6PDF/teks panduan dipindah ke backupprivat denganhash. Jangan rerun research_notes.py yang membuat registriawal; RESEARCH.json terkini adalah sumberfinal.
7. Tidak ada sisa pekerjaan untuk24materi ini. Jangan menjalankan ulang penulis/build/curate/publish pada paketterbit. Pemeriksa berkas boleh dijalankan ulang jika ada perubahan yang perlu diperiksa; snapshotbefore/after tidak boleh ditimpa.
8. Batas: sulit editorialbelumkalibrasi olimpiade; bukansemuabutir ideindependen; bukanpengujianUIbrowsermenyeluruh. Mapel/programlainkelas9belumselesai. Saran berikutPJOK,Informatika,KodingdanKecerdasanArtifisial; SeniTeater tidak dikerjakan dalam tahapini.

## Catatan pelaksanaan terdahulu

# Kelanjutan kelas 9 — IPS, Bahasa Inggris, Pendidikan Pancasila

1. Otorisasi: user meminta melanjutkan tiga mapel berikutnya, termasuk penyusunan, kurasi, impor, dan aktivasi. Target 24 materi, masing-masing 100 soal: 30 mudah, 30 sedang, 40 sulit.
2. Namespace ini terpisah dari pekerjaan sebelumnya dan thread lain. Jangan mengubah paket kelas 8 atau paket Matematika/IPA/Bahasa Indonesia kelas 9 yang sudah terbit. Jangan commit, reset, atau deploy perubahan aplikasi lain.
3. Baseline privat: `/root/backups/smp-g9-social-20261201/before.json`; progres dan katalog awal juga dicadangkan di folder itu. Snapshot setelah seluruh pekerjaan belum dibuat.
4. Draf ditulis eksplisit dalam `drafts/{mapel}-{nomor:02}.txt`. Lima kolom per baris: tingkat E/M/H, soal, jawaban, tiga pengecoh dipisah tilde, pembahasan. `@ nama|stimulus` menetapkan testlet sampai konteks berikutnya. `@` mengakhiri stimulus. Jangan menulis karakter pemisah pipa di dalam isi kolom.
5. Delapan materi IPS selesai ditulis, dikurasi, diimpor, dan aktif. Bahasa Inggris materi 1–2 juga sudah diimpor. Materi 3–4 sudah berisi100 draf tetapi belum dicatat kurasi/diekspor/diimpor. Bahasa Inggris5–8 serta semua Pendidikan Pancasila1–8 masih harus ditulis100 soal per materi.
6. Teks pertanyaan dan pengecoh ditulis per butir; tidak memakai generator penggantian nama/angka. Stimulus dipakai bersama dalam sebagian materi dan harus dinyatakan sebagai testlet. Tidak mengklaim seluruh butir adalah ide independen.
7. `EDITORIAL.json` menyimpan catatan peninjauan yang terikat SHA draf. Saat ini berisi IPS1–8 dan Bahasa Inggris1–2. Tambahkan catatan isi setelah meninjau materi baru; jangan otomatis menyatakan kajian semantik dari pemeriksaan struktur.
8. `build.py mapel nomor` membuat CSV/Markdown/asli/manifes dan status draf. `curate.py mapel nomor` memeriksa ikatan jawaban, opsi, draf, sumber, gambar, dan catatan editorial lalu menandai siap impor. Kedua alat menolak paket yang sudah memiliki bukti impor.
9. `publish.py mapel nomor` menjalankan CLI check lalu apply lewat fungsi aplikasi, mengharuskan100 baru0 reuse dan baca balik100. Dua berkas CLI baru: `scripts/import_smp_g9_social_20261201.php` dan `application/controllers/cli/Import_smp_g9_social_20261201.php`. Importer lama tetap utuh.
10. `register.py` menandai hanya baris progres dari cakupan ini yang sudah memiliki bukti publikasi; membuat README tiap materi. Perlu menjalankannya ulang setelah paket baru diterbitkan.
11. `verify_numbers.py` saat ini lulus49 pemeriksaan perhitungan dan batas pilihan IPS. Ini pemeriksaan angka terpilih, bukan pembuktian semua soal bahasa/sejarah/kewargaan. Tambahkan hitungan Inggris3–4 bila diperlukan: cangkir30 vs5 per pakai (10 pakai50, rata-rata3, impas6),8/10=80%,9–11=2jam,perubahan keberangkatan8ke7.30=30menit.
12. Dua gambar asli `images/kepadatan.png` dan `images/akses-pasar.png` telah dilihat ukuran penuh. Angkanya cocok: P300/Q500orang per km²; pasarA12/14,B8/16menit,batas15. Masing-masing gambar digunakan oleh satu testlet10 soal. Dibuat dengan `visuals.py` memakai matplotlib dalam venv sementara `/tmp/smp-g9-social-plot`; tidak mengubah dependensi aplikasi.
13. Riset resmi sudah diunduh dan bagian Fase D dibaca: panduan IPS, Inggris, Pancasila2025. Berkas PDF/teks ada di `research/`; pindahkan berkas sumber besar ke backup privat sebelum selesai dan buat daftar URL/hash/bagian yang dibaca agar repo tidak berisi20MB sumber yang tak diminta.
14. Semua soal numerik bertanda model/data latihan. Fakta sejarah utama dicocokkan dari museum resmi, ANRI, Setneg, KPU, MPR/BPIP, dan Kemenkeu. Tuliskan RISET.md/JSON dengan URL serta batas bacaan. Detail rujukan berada pada riwayat tool percakapan.
15. Batas wajib dinyatakan: level sulit editorial belum diuji peserta olimpiade; pilihan ganda bukan asesmen praktik/presentasi; testlet dinyatakan. Jangan menjamin tidak ada kesalahan sama sekali atau mengklaim pengujian browser yang tidak dilakukan.
16. Sisa akhir setelah24 paket terbit: snapshot after, verifikasi CSV/opsi/kunci/bahasan/scope/image terhadap DB, pastikan seluruh isi/opsi/versi/scopes soal awal tidak berubah dan hanya2400 pertanyaan baru ditambahkan, periksa hash/tautan/Python/PHP, pengaman impor ulang, katalog3mapel serta kelas9 dan progres global. Progres akhir hanya24 status di cakupan berubah dari baseline; bidang dan baris lain tetap.
17. Berikutnya setelah tugas ini: periksa progres kelas9 dan sarankan tiga mapel belum selesai berikutnya berdasarkan data, jangan menebak atau memulai kelas10.

18. Pembaruan: seluruh Inggris1–8 selesai100soal, dikurasi, diimpor, dan diregisteraktif. TotalIPS800+Inggris800=1600baruaktif. Pancasila1 sudah100draf, belum diekspor/dikurasi/impor. Pancasila2–8 belum ditulis.

19. Koreksi pascapublikasi Inggris8 butir17 ditemukan: frasa took notes and drawings diganti peran yang tepat. Native Bank_model.save mempertahankan ID121665, semuaIDopsi/kunci,prompt,bahasan,scope dan menaikkan versi1ke2. Bukti COPYEDIT-PLAN/RECEIPT.json. Paketawal/faildraftawal tetap beku; versiaktif di subfolder revisi-20261201 memakai draft -v2.txt. REVISIONS.json mengarahkan core.destination/draft_path. Native check100reuse0baru cocok untuk paketaktif. Finalprogres boleh berubah1folder tambahan pada Inggris8 selain24status; final2400IDbaru, bukan2401. Finalverifier hitung imporawal100 untuk Inggris8 dari receiptinduk, bedakan receiptversiaktif new0reused100 metodecopyedit. Jangan jalankan ulang publish pada versiaktif ini.

20. Pembaruan: Pancasila1–4 lengkap100masing-masing, dikurasi, diimpor/diregisteraktif (total20paket/2000baruaktif). Pancasila5 baru50draf, perlu50lagi;6–8belumditulis. Inggris3–8seluruhnyaaktif; koreksiInggris8sudahdiberiCSVrevisi,proofreadnative100,progressfolderpointerbaruterdokumentasi.
