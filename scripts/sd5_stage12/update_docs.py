"""Update this batch's catalogs with guards against concurrent document edits."""
from build_social import ROOT,BACKUP,SUBJECT,destination
base=destination(SUBJECT,1).parent.parent
core=ROOT/'docs/kurikulum/kelas-05-sd/bank-soal/README.md'
enrich=base/'README.md'
progress=ROOT/'docs/kurikulum/bank-soal-progres.md'
assert core.read_text()==(BACKUP/'core-catalog-before.md').read_text()
assert enrich.read_text()==(BACKUP/'enrichment-catalog-before.md').read_text()
assert progress.read_text()==(BACKUP/'progres.md').read_text()
s=core.read_text()
s=s[:s.index('14. **Total bank kelas 5:')]+'''14. **Tahap 12, jalur pengayaan:** Sosial Olimpiade IPS — 800 aktif, **383 baru dan 417 dasar bersama**. [Katalog](../../pengayaan-sd/kelas-05-sd/bank-soal/pengayaan-sosial-olimpiade-ips/README.md), [rincian](../../pengayaan-sd/kelas-05-sd/bank-soal/TAHAP-12.md), [audit](../../pengayaan-sd/kelas-05-sd/bank-soal/AUDIT-TAHAP-12.json), [verifikasi berkas](../../pengayaan-sd/kelas-05-sd/bank-soal/VERIFIKASI-TAHAP-12.json). Seluruh 800 butir cocok setelah impor; isi sebelumnya serta kelas sumber yang diperiksa tetap terjaga.
15. **Total bank kelas 5: 11.475 soal unik aktif**, terdiri atas 8.000 butir inti aplikasi, 3.200 pengayaan dan 275 soal lama. Dari 11.200 butir pada 112 materi tahap 1–12, 7.402 dibuat baru dan 3.798 dasar digunakan bersama. Sebanyak 47 draf lama tetap. Audit tahap sebelumnya menggambarkan posisi saat terbit; soal lama bukan bukti kelengkapan materi.
16. [Pedoman mutu bank soal](../../PEDOMAN-MUTU-BANK-SOAL.md) tetap berlaku: kesesuaian mapel, bahasa, pengecoh, kunci, gambar, asal butir dan baca balik impor. Tingkat sulit editorial belum dikalibrasi peserta atau kisi-kisi lomba tertentu.
17. **Berikutnya pengayaan Koding dan Kecerdasan Artifisial pradasar kelas 5.** Satu jalur pengayaan / delapan materi masih belum dibuat; tumpang tindih dengan Koding/KA inti dan literasi digital perlu ditinjau sebelum penulisan. Agama/kepercayaan, muatan lokal dan teater tetap dilewati. Sepuluh mapel inti dan empat pengayaan selesai belum berarti seluruh pengayaan kelas 5 tuntas.
'''
core.write_text(s)
enrich.write_text('''# Bank soal pengayaan kelas 5 SD

1. **Empat jalur / 32 materi / 3.200 soal aktif:** [Informatika dan Literasi Digital](informatika-dan-literasi-digital/README.md), [Logika dan Berpikir Kritis](logika-dan-berpikir-kritis/README.md), [Sains dan Persiapan Olimpiade IPA](pengayaan-sains-olimpiade-ipa/README.md), serta [Sosial Olimpiade IPS](pengayaan-sosial-olimpiade-ips/README.md). Tiap materi 30 mudah, 30 sedang, 40 sulit, empat opsi, satu kunci serta pembahasan.
2. Tahap 9: 383 baru dan 417 dasar bersama. [Rincian](TAHAP-9.md), [audit saat terbit](AUDIT-TAHAP-9.json), [verifikasi berkas](VERIFIKASI-TAHAP-9.json).
3. Tahap 10: 480 baru dan 320 dasar bersama. [Rincian](TAHAP-10.md), [audit saat terbit](AUDIT-TAHAP-10.json), [verifikasi berkas](VERIFIKASI-TAHAP-10.json).
4. Tahap 11: 493 baru dan 307 dasar bersama. [Rincian](TAHAP-11.md), [audit saat terbit](AUDIT-TAHAP-11.json), [verifikasi berkas](VERIFIKASI-TAHAP-11.json). Semua 320 sulit tahap ini baru; 12 gambar berbeda dipakai pada 14 soal.
5. Tahap 12: 383 baru dan 417 dasar bersama. [Rincian](TAHAP-12.md), [audit saat terbit](AUDIT-TAHAP-12.json), [verifikasi berkas](VERIFIKASI-TAHAP-12.json). Semua 320 sulit tahap ini baru; 11 gambar berbeda dipakai pada 18 soal. Seluruh 800 butir cocok sesudah impor.
6. Paket mengikuti rancangan pengayaan Project Pintar untuk satu tahun dan melengkapi pembelajaran inti. Kesulitan editorial belum dikalibrasi peserta atau dinyatakan setara seleksi tertentu. Praktik dan penilaian proses tetap diperlukan.
7. Bersama [sepuluh mapel inti aplikasi](../../../kelas-05-sd/bank-soal/README.md), kelas 5 mempunyai 112 materi / 11.200 butir dipetakan; komposisi 7.402 baru dan 3.798 dasar bersama. Total bank 11.475 soal unik aktif termasuk 275 soal lama, dengan 47 draf lama tetap. Audit tahap sebelumnya menyimpan posisi saat diterbitkan.
8. **Berikutnya Koding dan Kecerdasan Artifisial pradasar kelas 5.** Satu jalur / delapan materi belum dibuat; tumpang tindih dengan Koding/KA inti dan literasi digital perlu ditinjau. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.
''')
(base/'TAHAP-12.md').write_text('''# Tahap 12 — pengayaan Sosial Olimpiade IPS kelas 5 SD

1. **Delapan materi / 800 soal diimpor dan aktif.** Masing-masing 30 mudah, 30 sedang, 40 sulit, dengan empat opsi, satu kunci dan pembahasan. Ada 383 baru dan 417 dasar bersama tanpa perubahan isi sumber. Semua 320 sulit baru dalam 64 kasus; materi praaksara seluruhnya baru.
2. [Katalog dan file impor](pengayaan-sosial-olimpiade-ips/README.md), [rancangan tahunan](../pengayaan-sosial-olimpiade-ips.md), [riset dan batas akses sumber](pengayaan-sosial-olimpiade-ips/RESEARCH.md).
3. Kurasi mengeluarkan tiga kandidat dasar bermasalah dan menulis penggantinya; memperjelas pertanyaan migrasi, kekurangan kotak setelah perbaikan serta pengertian praaksara; memperbaiki pengecoh, spasi dan posisi kotak garis waktu. Ada 96 pemeriksaan butir terarah dan 42 model/perhitungan terpisah. Sebelas gambar berbeda pada 18 soal dibuka bersama konteksnya.
4. Seluruh 800 butir cocok saat dibaca kembali dari bank, termasuk soal, opsi, kunci, pembahasan, mapel, kelas, tingkat, status aktif dan media. Hash serta piksel gambar tersimpan cocok dengan sumber. [Audit bank](AUDIT-TAHAP-12.json), [verifikasi berkas](VERIFIKASI-TAHAP-12.json), [pemeriksaan sumber dan model](pengayaan-sosial-olimpiade-ips/VERIFIKASI.json).
5. Isi 10.722 cakupan kelas 5 sebelumnya dan masing-masing 11.200 cakupan kelas 3 serta 4 yang disnapshot tetap terjaga pada bidang yang diperiksa. Sebanyak 47 draf lama kelas 5 tetap. Hanya delapan baris progres pengayaan sosial ini diubah menjadi aktif. Kode aplikasi tidak perlu diubah pada tahap ini.
6. Kumulatif kelas 5: sepuluh mapel inti dan empat pengayaan, 112 materi / 11.200 butir dipetakan, 7.402 baru dan 3.798 dasar bersama. Ditambah 275 soal aktif lama menjadi 11.475 soal unik aktif. Jumlah lama bukan bukti kelengkapan materi.
7. Paket melengkapi dimensi sosial IPAS. Label sulit belum dikalibrasi pada peserta atau kisi-kisi seleksi tertentu. Kasus rekaan tidak dinyatakan sebagai sejarah faktual, dan sketsa letak bukan peta navigasi. Investigasi aman, diskusi perspektif dan penilaian proses tetap diperlukan.
8. Berikutnya pengayaan Koding dan Kecerdasan Artifisial pradasar kelas 5. Satu jalur / delapan materi masih menunggu; tinjau tumpang tindih dengan Koding/KA inti dan literasi digital. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.
''')
progress.write_text(progress.read_text().rstrip()+'''

<!-- sd5-stage12-social-20261122 -->
## Pembaruan 22 November 2026 — kelas 5 tahap 12

1. Pengayaan Sosial Olimpiade IPS selesai: delapan materi / 800 soal aktif; tiap materi 30 mudah, 30 sedang, 40 sulit. Ada 383 baru dan 417 dasar terkurasi dengan ID bersama tanpa perubahan isi. Semua 320 sulit baru dalam 64 kasus; materi praaksara seluruhnya baru.
2. Kurasi mencakup penggantian tiga kandidat dasar bermasalah, perbaikan pertanyaan migrasi, kotak dan pengertian praaksara, pengecoh serta spasi. Ada 96 pemeriksaan butir terarah dan 42 model/perhitungan terpisah. Sebelas gambar berbeda pada 18 soal diperiksa. Seluruh 800 butir cocok sesudah impor, termasuk opsi, kunci, pembahasan, mapel, kelas, tingkat, status dan media; hash serta piksel gambar tersimpan cocok.
3. Isi 10.722 cakupan kelas 5 sebelumnya serta masing-masing 11.200 cakupan kelas 3 dan 4 yang disnapshot tetap terjaga. Sebanyak 47 draf lama kelas 5 tetap. Hanya delapan baris progres mapel pengayaan ini diubah menjadi aktif.
4. Total sepuluh mapel inti dan empat pengayaan: 112 materi / 11.200 butir dipetakan, 7.402 baru dan 3.798 dasar bersama. Dengan 275 soal aktif lama menjadi 11.475 soal unik aktif. Audit tahap sebelumnya tetap menggambarkan posisi saat diterbitkan.
5. [Katalog materi](pengayaan-sd/kelas-05-sd/bank-soal/pengayaan-sosial-olimpiade-ips/README.md), [riset](pengayaan-sd/kelas-05-sd/bank-soal/pengayaan-sosial-olimpiade-ips/RESEARCH.md), [audit](pengayaan-sd/kelas-05-sd/bank-soal/AUDIT-TAHAP-12.json), [verifikasi berkas](pengayaan-sd/kelas-05-sd/bank-soal/VERIFIKASI-TAHAP-12.json). Paket melengkapi dimensi sosial IPAS; kesulitan editorial belum dikalibrasi pada peserta atau seleksi olimpiade tertentu. Kasus rekaan dibedakan dari sejarah nyata; praktik dan penilaian proses tetap diperlukan.
6. Berikutnya Koding dan Kecerdasan Artifisial pradasar kelas 5. Satu jalur / delapan materi belum dibuat; tinjau tumpang tindih dengan Koding/KA inti dan literasi digital. Agama/kepercayaan, muatan lokal dan teater tetap dilewati; seluruh pengayaan kelas 5 belum dinyatakan selesai.
<!-- /sd5-stage12-social-20261122 -->
''')
print('Stage12 catalogs and progress updated; earlier sections preserved.')
