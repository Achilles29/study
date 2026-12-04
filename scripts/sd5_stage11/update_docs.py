from pathlib import Path
from build_science import ROOT,BACKUP,SUBJECT,destination
base=destination(SUBJECT,1).parent.parent
core=ROOT/'docs/kurikulum/kelas-05-sd/bank-soal/README.md';enrich=base/'README.md';progress=ROOT/'docs/kurikulum/bank-soal-progres.md'
assert core.read_text()==(BACKUP/'core-catalog-before.md').read_text()
assert enrich.read_text()==(BACKUP/'enrichment-catalog-before.md').read_text()
assert progress.read_text()==(BACKUP/'progres.md').read_text()
s=core.read_text();s=s[:s.index('13. **Total bank kelas 5:')]+'''13. **Tahap 11, jalur pengayaan:** Sains dan Persiapan Olimpiade IPA — 800 aktif, **493 baru dan 307 dasar bersama**. [Katalog](../../pengayaan-sd/kelas-05-sd/bank-soal/pengayaan-sains-olimpiade-ipa/README.md), [rincian](../../pengayaan-sd/kelas-05-sd/bank-soal/TAHAP-11.md), [audit](../../pengayaan-sd/kelas-05-sd/bank-soal/AUDIT-TAHAP-11.json), [verifikasi berkas](../../pengayaan-sd/kelas-05-sd/bank-soal/VERIFIKASI-TAHAP-11.json). Seluruh 800 butir cocok setelah impor; isi sebelumnya serta kelas sumber yang diperiksa tetap terjaga.
14. **Total bank kelas 5: 10.675 soal unik aktif**, terdiri atas 8.000 butir inti aplikasi, 2.400 pengayaan, dan 275 soal lama. Dari 10.400 butir pada 104 materi tahap 1–11, 7.019 dibuat baru dan 3.381 dasar digunakan bersama. Sebanyak 47 draf lama tetap. Audit tahap sebelumnya menggambarkan posisi saat terbit; soal lama bukan bukti kelengkapan materi.
15. [Pedoman mutu bank soal](../../PEDOMAN-MUTU-BANK-SOAL.md) tetap berlaku: kesesuaian mapel, bahasa, pengecoh, kunci, gambar, asal butir dan baca balik impor. Tingkat sulit editorial belum dikalibrasi peserta atau kisi-kisi lomba tertentu.
16. **Berikutnya pengayaan Sosial Olimpiade IPS kelas 5**, lalu Koding/KA pradasar. Dua jalur pengayaan / 16 materi masih belum dibuat. Agama/kepercayaan, muatan lokal dan teater tetap dilewati. Sepuluh mapel inti dan tiga pengayaan selesai belum berarti seluruh pengayaan kelas 5 tuntas.
'''
core.write_text(s)
enrich.write_text('''# Bank soal pengayaan kelas 5 SD

1. **Tiga jalur / 24 materi / 2.400 soal aktif:** [Informatika dan Literasi Digital](informatika-dan-literasi-digital/README.md), [Logika dan Berpikir Kritis](logika-dan-berpikir-kritis/README.md), serta [Sains dan Persiapan Olimpiade IPA](pengayaan-sains-olimpiade-ipa/README.md). Tiap materi 30 mudah, 30 sedang, 40 sulit, empat opsi, kunci serta pembahasan.
2. Tahap 9: 383 baru dan 417 dasar bersama. [Rincian](TAHAP-9.md), [audit saat terbit](AUDIT-TAHAP-9.json), [verifikasi berkas](VERIFIKASI-TAHAP-9.json).
3. Tahap 10: 480 baru dan 320 dasar bersama. [Rincian](TAHAP-10.md), [audit saat terbit](AUDIT-TAHAP-10.json), [verifikasi berkas](VERIFIKASI-TAHAP-10.json).
4. Tahap 11: 493 baru dan 307 dasar bersama. [Rincian](TAHAP-11.md), [audit saat terbit](AUDIT-TAHAP-11.json), [verifikasi berkas](VERIFIKASI-TAHAP-11.json). Semua 320 sulit tahap ini baru; 12 gambar berbeda dipakai pada 14 soal.
5. Paket mengikuti rancangan pengayaan Project Pintar untuk satu tahun dan melengkapi pembelajaran inti. Kesulitan editorial belum dikalibrasi peserta atau dinyatakan setara seleksi tertentu. Praktik dan penilaian proses tetap diperlukan.
6. Bersama [sepuluh mapel inti aplikasi](../../../kelas-05-sd/bank-soal/README.md), kelas 5 mempunyai 104 materi / 10.400 butir dipetakan; komposisi 7.019 baru dan 3.381 dasar bersama. Total bank 10.675 soal unik aktif termasuk 275 soal lama, dengan 47 draf lama tetap. Audit tahap sebelumnya menyimpan posisi saat diterbitkan.
7. **Berikutnya Sosial Olimpiade IPS kelas 5**, lalu Koding/KA pradasar. Dua jalur / 16 materi belum dibuat; tumpang tindih dengan materi inti perlu ditinjau. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.
''')
(base/'TAHAP-11.md').write_text('''# Tahap 11 — pengayaan Sains dan Persiapan Olimpiade IPA kelas 5 SD

1. **Delapan materi / 800 soal diimpor dan aktif.** Masing-masing 30 mudah, 30 sedang, 40 sulit, dengan empat opsi, satu kunci dan pembahasan. Ada 493 baru dan 307 dasar bersama. Semua 320 sulit baru dalam 64 kasus. Fotosintesis serta cahaya/bunyi seluruhnya baru.
2. [Katalog dan file impor](pengayaan-sains-olimpiade-ipa/README.md), [rancangan tahunan](../pengayaan-sains-olimpiade-ipa.md), [riset dan batas akses sumber](pengayaan-sains-olimpiade-ipa/RESEARCH.md).
3. Kurasi mengeluarkan 16 kandidat lama dengan salah ketik dan satu prompt yang telah ada di bank kelas 5, lalu menulis penggantinya. Spasi serta pengecoh baru diperbaiki. Terdapat 105 pemeriksaan butir terarah dan 31 model/perhitungan terpisah. Dua belas gambar berbeda dibuka bersama konteksnya.
4. Seluruh 800 butir cocok saat dibaca kembali dari bank, termasuk soal, opsi, kunci, pembahasan, mapel, kelas, tingkat, status aktif dan media. Hash serta piksel gambar tersimpan cocok dengan sumber. [Audit bank](AUDIT-TAHAP-11.json), [verifikasi berkas](VERIFIKASI-TAHAP-11.json), [pemeriksaan sumber dan model](pengayaan-sains-olimpiade-ipa/VERIFIKASI.json).
5. Isi 9.922 cakupan kelas 5 sebelumnya dan masing-masing 11.200 cakupan kelas 3 serta 4 yang disnapshot tetap terjaga pada bidang yang diperiksa. Sebanyak 47 draf kelas 5 tetap. Hanya delapan baris progres pengayaan mapel ini diubah menjadi aktif. Kode aplikasi tidak perlu diubah pada tahap ini.
6. Kumulatif kelas 5: sepuluh mapel inti dan tiga pengayaan, 104 materi / 10.400 butir dipetakan, 7.019 baru dan 3.381 dasar bersama. Ditambah 275 soal aktif lama menjadi 10.675 soal unik aktif. Jumlah lama bukan bukti kelengkapan materi.
7. Label sulit belum dikalibrasi peserta atau kisi-kisi seleksi tertentu. Silabus OSN 2026 dari tautan portal resmi belum dapat dibaca penuh karena keterbatasan akses; tidak mengklaim pemetaan lengkap terhadapnya. Pembelajaran tetap perlu investigasi aman, diskusi, praktik dan penilaian proses. Data model tidak menjadi diagnosis atau ambang keselamatan nyata.
8. Berikutnya pengayaan Sosial Olimpiade IPS, lalu Koding/KA pradasar kelas 5. Dua jalur / 16 materi masih menunggu. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.
''')
progress.write_text(progress.read_text().rstrip()+'''

<!-- sd5-stage11-science-20261122 -->
## Pembaruan 22 November 2026 — kelas 5 tahap 11

1. Pengayaan Sains dan Persiapan Olimpiade IPA selesai: delapan materi / 800 soal aktif; tiap materi 30 mudah, 30 sedang, 40 sulit. Ada 493 baru dan 307 dasar terkurasi dengan ID bersama tanpa perubahan isi. Semua 320 sulit baru dalam 64 kasus; fotosintesis serta cahaya/bunyi seluruhnya baru.
2. Kurasi mencakup penggantian 16 kandidat salah ketik dan satu prompt yang sudah ada, perbaikan pengecoh serta spasi, 105 pemeriksaan butir terarah dan 31 model/perhitungan terpisah. Dua belas gambar berbeda pada 14 soal diperiksa. Seluruh 800 butir cocok sesudah impor, termasuk opsi, kunci, pembahasan, mapel, kelas, tingkat, status dan media; hash serta piksel gambar tersimpan cocok.
3. Isi 9.922 cakupan kelas 5 sebelumnya serta masing-masing 11.200 cakupan kelas 3 dan 4 yang disnapshot tetap terjaga. Sebanyak 47 draf kelas 5 tetap. Hanya delapan baris progres mapel pengayaan ini diubah menjadi aktif.
4. Total sepuluh mapel inti dan tiga pengayaan: 104 materi / 10.400 butir dipetakan, 7.019 baru dan 3.381 dasar bersama. Dengan 275 soal aktif lama menjadi 10.675 soal unik aktif. Audit tahap sebelumnya tetap menggambarkan posisi saat diterbitkan.
5. [Katalog materi](pengayaan-sd/kelas-05-sd/bank-soal/pengayaan-sains-olimpiade-ipa/README.md), [riset](pengayaan-sd/kelas-05-sd/bank-soal/pengayaan-sains-olimpiade-ipa/RESEARCH.md), [audit](pengayaan-sd/kelas-05-sd/bank-soal/AUDIT-TAHAP-11.json), [verifikasi berkas](pengayaan-sd/kelas-05-sd/bank-soal/VERIFIKASI-TAHAP-11.json). Paket melengkapi IPAS; kesulitan editorial belum kalibrasi peserta atau seleksi olimpiade tertentu. Praktik serta penilaian proses tetap diperlukan.
6. Berikutnya Sosial Olimpiade IPS kelas 5, lalu Koding/KA pradasar. Dua jalur / 16 materi belum dibuat. Agama/kepercayaan, muatan lokal dan teater tetap dilewati; seluruh pengayaan kelas 5 belum dinyatakan selesai.
<!-- /sd5-stage11-science-20261122 -->
''')
print('Stage11 catalogs and progress updated; earlier sections preserved.')
