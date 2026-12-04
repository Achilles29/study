# Audit mutu bank soal SD — 27 November 2026

1. **Selesai: 34 soal aktif diperbaiki dan 145 soal lama dinonaktifkan sementara sebagai draft.** Tidak ada ID dihapus atau soal baru ditambahkan. Seluruh 179 tindakan memakai penyimpanan native, versi isi bertambah satu, dan hasil baca balik sesuai.
2. Perbaikan aktif: 21 Bahasa Indonesia kelas 1, 11 Matematika kelas 2, satu Bahasa Inggris kelas 2 dan satu Koding/KA Pradasar kelas 5. Bahasa diperjelas, pembuka monoton dihilangkan, model pertumbuhan/jam diperbaiki dan pembahasan kosong dilengkapi. Arti kunci serta posisi pilihan benar tetap.
3. Penahanan sementara: 135 Matematika dan 10 IPA lama kelas 2, karena pengulangan atau perlu peninjauan jenjang. Dari 90 kelompok pertanyaan/kunci/media berulang, 34 juga mempunyai opsi sama setelah normalisasi tanda baca; kelompok lain berbeda pengecoh. Kasus di luar jenjang ditahan seluruhnya, bukan dipaksakan tetap aktif.
4. **Paket kurikulum 100 soal per materi tetap utuh.** Empat paket sumber yang memuat revisi disamakan dengan database: 400/400 baris sesuai. Naskah baca, CSV, checksum, manifest asal dan bukti revisi diperbarui. Naskah mentah awal serta laporan tahap lama tetap menjadi riwayat.
5. Sebanyak 47 draft kelas 5 dan 120 draft lama kelas 2 tetap dipertahankan; metadata sumbernya menyatakan pending_review. Audit ini tidak mengaktifkan atau mengganti status sumbernya. Kini kelas 2 memiliki 265 draft termasuk 145 yang baru ditahan.
6. Penyaringan sebelum tindakan mencakup 51.683 soal unik aktif: 51.466 pilihan ganda dan 217 uraian. Pemeriksaan sesudah tindakan mencakup 51.538 aktif, tanpa pembahasan kosong, opsi identik peka huruf besar-kecil, jumlah kunci tidak sah, penanda gambar rusak, konflik kunci identik atau kegagalan hitungan pada ekspresi yang berhasil diurai.
7. Pemeriksaan gambar: 1.195 berkas sebelum dan 1.193 yang masih dipakai soal aktif sesudah tindakan lolos hash, ukuran dan dekode. Seluruh media serta cakupan soal tetap; berkas yang tak lagi dipakai soal aktif tidak dihapus. Gambar balon/pisang dan soal negatif dibuka pada pembacaan terarah.
8. Tidak ada laporan pengguna yang masih terbuka. Satu laporan lama telah resolved dan koreksinya dipertahankan. Tidak ada pesan atau notifikasi eksternal dikirim.
9. Penyaringan struktural mencakup seluruh bank SD, sedangkan pembacaan semantik dilakukan terarah pada temuan serta 25 sampel dari 432 referensi kelas 4 yang dipakai bersama IPAS/pengayaan. Ini bukan klaim semua soal telah dibaca ulang manual atau bebas kesalahan mutlak.
10. Berikutnya disarankan mulai Matematika, Bahasa Indonesia dan IPA kelas 7 dengan riset Fase D. Catatan audit ini menjadi acuan untuk koreksi SD berikutnya bila ada laporan atau bukti baru.

## Berkas pemeriksaan

1. Kelas 1 — bahasa-indonesia, 21 published: [soal/kunci/pembahasan](kelas-01-sd/bahasa-indonesia/soal-aktif.md), [CSV](kelas-01-sd/bahasa-indonesia/soal-aktif.csv).
2. Kelas 2 — bahasa-inggris, 1 published: [soal/kunci/pembahasan](kelas-02-sd/bahasa-inggris/soal-aktif.md), [CSV](kelas-02-sd/bahasa-inggris/soal-aktif.csv).
3. Kelas 2 — ipa, 10 draft: [soal/kunci/pembahasan](kelas-02-sd/ipa/soal-draf.md), [CSV](kelas-02-sd/ipa/soal-draf.csv).
4. Kelas 2 — matematika, 135 draft: [soal/kunci/pembahasan](kelas-02-sd/matematika/soal-draf.md), [CSV](kelas-02-sd/matematika/soal-draf.csv).
5. Kelas 2 — matematika, 11 published: [soal/kunci/pembahasan](kelas-02-sd/matematika/soal-aktif.md), [CSV](kelas-02-sd/matematika/soal-aktif.csv).
6. Kelas 5 — koding-dan-kecerdasan-artifisial-pradasar, 1 published: [soal/kunci/pembahasan](kelas-05-sd/koding-dan-kecerdasan-artifisial-pradasar/soal-aktif.md), [CSV](kelas-05-sd/koding-dan-kecerdasan-artifisial-pradasar/soal-aktif.csv).

## Bukti dan batas

1. [Hasil audit](HASIL-AUDIT.json), [bukti revisi native](BUKTI-REVISI.json), [kurasi terarah](KURASI-TERARAH.json), [verifikasi akhir](VERIFIKASI.json).
2. [Penyaringan sebelum](PENYARINGAN-SEBELUM.json), [sesudah](PENYARINGAN-SESUDAH.json), [keputusan pengulangan](KEPUTUSAN-DUPLIKASI.json), [sampel lintas mapel](SAMPEL-LINTAS-MAPEL.json).
3. [Panduan resmi Matematika 2025](https://repositori.kemendikdasmen.go.id/33608/1/5.%20Final%20Panduan%20Mata%20Pelajaran%20Matematika_12_09_2025_Revisi%203.pdf), bagian Fase A, hasil ekstraksi sekitar baris 684–719: intuisi bilangan sampai 100, operasi konkret sampai 20, setengah/seperempat, pengukuran dan posisi. Rancangan kelas 2 aplikasi juga dibaca; nominal mata uang tidak otomatis dinilai salah jenjang hanya karena besar. [Hash dan ruang baca](SUMBER.json).
4. [Kurikulum Matematika kelas 2](../../kelas-02-sd/matematika.md), [Bahasa Indonesia kelas 1](../../kelas-01-sd/bahasa-indonesia.md), [Bahasa Inggris kelas 2](../../kelas-02-sd/bahasa-inggris.md), [pedoman mutu](../../PEDOMAN-MUTU-BANK-SOAL.md).
5. Pemeriksa hitungan menjaga pemisah ribuan Indonesia: 1.000 berarti seribu dalam soal terkait. Persamaan cerita, gambar, elipsis, cakupan usia serta bahasa tetap memerlukan pembacaan sesuai konteks. Huruf besar-kecil tidak disamakan pada soal yang memang menguji kapitalisasi.
6. Kelas 4 tetap 11.200 cakupan materi dengan 10.768 ID unik, karena 432 ID dipakai bersama IPAS dan pengayaan. Kelas 6 tetap 12.000 ID unik aktif; audit tidak mengubah pertanyaan kelas 3, 4 atau 6.

## Jumlah unik aktif per kelas

1. Kelas 1 SD: 10.400 ID unik aktif; 10.400 cakupan kelas/mapel.
2. Kelas 2 SD: 11.980 ID unik aktif; 11.980 cakupan kelas/mapel.
3. Kelas 3 SD: 11.200 ID unik aktif; 11.200 cakupan kelas/mapel.
4. Kelas 4 SD: 10.768 ID unik aktif; 11.200 cakupan kelas/mapel.
5. Kelas 5 SD: 12.275 ID unik aktif; 12.275 cakupan kelas/mapel.
6. Kelas 6 SD: 12.000 ID unik aktif; 12.000 cakupan kelas/mapel.
