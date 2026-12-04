from pathlib import Path
import csv,json,re
from build_logic import ROOT,BACKUP,SUBJECT,destination
base=destination(SUBJECT,1).parent.parent
core=ROOT/'docs/kurikulum/kelas-05-sd/bank-soal/README.md'
enrich=base/'README.md';progress=ROOT/'docs/kurikulum/bank-soal-progres.md'
assert core.read_text()==(BACKUP/'core-catalog-before.md').read_text()
assert enrich.read_text()==(BACKUP/'enrichment-catalog-before.md').read_text()
assert progress.read_text()==(BACKUP/'progres.md').read_text()
coretext=core.read_text();coretext=coretext[:coretext.index('12. **Total bank kelas 5:')]+'''12. **Tahap 10, jalur pengayaan:** Logika dan Berpikir Kritis — 800 aktif, **480 baru dan 320 dasar bersama**. [Katalog](../../pengayaan-sd/kelas-05-sd/bank-soal/logika-dan-berpikir-kritis/README.md), [rincian](../../pengayaan-sd/kelas-05-sd/bank-soal/TAHAP-10.md), [audit](../../pengayaan-sd/kelas-05-sd/bank-soal/AUDIT-TAHAP-10.json), [pemeriksaan berkas](../../pengayaan-sd/kelas-05-sd/bank-soal/VERIFIKASI-TAHAP-10.json). Seluruh 800 butir cocok dengan bank; isi sebelumnya dan kelas sumber yang diperiksa tetap terjaga.
13. **Total bank kelas 5: 9.875 soal unik aktif**, terdiri atas 8.000 butir inti aplikasi, 1.600 pengayaan, dan 275 soal lama. Dari 9.600 butir pada 96 materi tahap 1–10, 6.526 dibuat baru dan 3.074 dasar digunakan bersama. Sebanyak 47 draf lama tetap. Audit tahap lama menggambarkan posisi saat terbit masing-masing; soal lama bukan bukti kelengkapan kurikulum.
14. [Pedoman mutu bank soal](../../PEDOMAN-MUTU-BANK-SOAL.md) berlaku: kesesuaian mapel, bahasa natural, pemeriksaan kunci dan gambar, serta baca balik hasil impor.
15. **Berikutnya pengayaan Sains Olimpiade IPA kelas 5**, lalu Sosial Olimpiade IPS dan Koding/KA pradasar. Masih tiga mapel pengayaan / 24 materi belum dibuat. Agama/kepercayaan, muatan lokal, dan teater tetap dilewati. Sepuluh mapel inti aplikasi dan dua pengayaan selesai belum berarti seluruh pengayaan kelas 5 selesai.
'''
core.write_text(coretext)
enrich.write_text('''# Bank soal pengayaan kelas 5 SD

1. **Dua mapel / 16 materi / 1.600 soal aktif:** [Informatika dan Literasi Digital](informatika-dan-literasi-digital/README.md) dan [Logika dan Berpikir Kritis](logika-dan-berpikir-kritis/README.md). Setiap materi 30 mudah, 30 sedang, 40 sulit, lengkap dengan empat opsi, kunci serta pembahasan.
2. Tahap 9 memuat 383 baru dan 417 dasar bersama. [Rincian](TAHAP-9.md), [audit saat terbit](AUDIT-TAHAP-9.json), [verifikasi berkas](VERIFIKASI-TAHAP-9.json).
3. Tahap 10 memuat 480 baru dan 320 dasar bersama. [Rincian](TAHAP-10.md), [audit saat terbit](AUDIT-TAHAP-10.json), [verifikasi berkas](VERIFIKASI-TAHAP-10.json). Semua 320 soal sulit tahap ini baru, dengan sembilan gambar berbeda pada 14 soal.
4. Paket mengikuti rancangan pengayaan Project Pintar untuk satu tahun, bukan klaim urutan bab wajib pemerintah. Tingkat sulit editorial belum dikalibrasi peserta atau disamakan dengan standar lomba tertentu. Praktik serta penilaian proses tetap diperlukan.
5. Bersama [sepuluh mapel inti aplikasi](../../../kelas-05-sd/bank-soal/README.md), kelas 5 mempunyai 96 materi / 9.600 butir dipetakan, serta total bank 9.875 soal unik aktif termasuk 275 soal lama. Sebanyak 47 draf lama tetap. Komposisi kumulatif 6.526 baru / 3.074 dasar bersama.
6. **Berikutnya Sains Olimpiade IPA kelas 5**, lalu Sosial Olimpiade IPS dan Koding/KA pradasar: tiga mapel / 24 materi belum dibuat. Tumpang tindih dengan IPAS dan Koding/KA inti perlu ditinjau agar relevan. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.
''')
(base/'TAHAP-10.md').write_text('''# Tahap 10 — pengayaan Logika dan Berpikir Kritis kelas 5 SD

1. **Delapan materi / 800 soal selesai diimpor dan aktif.** Per materi: 30 mudah, 30 sedang, 40 sulit, empat opsi, satu kunci dan pembahasan. Ada 480 baru dan 320 dasar terkurasi dengan ID bersama. Seluruh 320 soal sulit baru dalam 64 kasus; pola dan kombinatorika seluruhnya baru.
2. [Katalog materi dan file impor](logika-dan-berpikir-kritis/README.md), [kurikulum tahunan](../logika-dan-berpikir-kritis.md), [riset dan kurasi](logika-dan-berpikir-kritis/RESEARCH.md).
3. Kurasi mencakup 179 pemeriksaan butir terarah, 28 model/perhitungan terpisah, perbaikan kalimat yang berulang dan spasi, penggantian kasus yang terlalu mirip, serta penegasan arti jumlah dan batas aturan. Sembilan gambar berbeda dibuka dan dicocokkan dengan teks.
4. Seluruh 800 butir cocok setelah dibaca kembali dari bank, termasuk opsi, kunci, pembahasan, mapel, kelas, tingkat, status aktif dan media. Hash serta piksel gambar tersimpan cocok. [Audit bank](AUDIT-TAHAP-10.json), [verifikasi berkas](VERIFIKASI-TAHAP-10.json), [pemeriksaan sumber dan model](logika-dan-berpikir-kritis/VERIFIKASI.json).
5. Isi 9.122 cakupan kelas 5 sebelumnya serta masing-masing 11.200 cakupan kelas 3 dan kelas 4 yang diperiksa tetap terjaga. Sebanyak 47 draf lama dipertahankan. Hanya delapan baris progres mapel pengayaan ini diubah menjadi aktif. Tidak ada perubahan kode aplikasi yang diperlukan pada tahap ini.
6. Total kelas 5: sepuluh mapel inti aplikasi dan dua pengayaan, 96 materi / 9.600 butir dipetakan, terdiri atas 6.526 baru dan 3.074 dasar bersama. Ditambah 275 soal aktif lama menjadi 9.875 soal unik aktif. Jumlah lama tidak dipakai sebagai bukti kelengkapan materi.
7. Kesulitan belum dikalibrasi peserta atau kisi-kisi olimpiade tertentu. Latihan tertulis perlu dilengkapi investigasi, diskusi alasan, karya dan penilaian proses. Pemeriksaan integritas tidak berarti seluruh antarmuka aplikasi telah diuji.
8. Berikutnya pengayaan Sains Olimpiade IPA kelas 5. Sosial Olimpiade IPS serta Koding/KA pradasar juga masih menunggu; total tiga mapel / 24 materi. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.
''')
append='''

<!-- sd5-stage10-logic-20261122 -->
## Pembaruan 22 November 2026 — kelas 5 tahap 10

1. Pengayaan Logika dan Berpikir Kritis selesai: delapan materi / 800 soal aktif. Tiap materi 30 mudah, 30 sedang, 40 sulit. Ada 480 baru dan 320 dasar terkurasi dengan ID bersama tanpa perubahan isi. Semua 320 sulit baru dalam 64 kasus; pola dan kombinatorika seluruhnya baru.
2. Kurasi memakai 179 pemeriksaan butir terarah dan 28 model/perhitungan terpisah. Sembilan gambar berbeda pada 14 soal diperiksa. Seluruh 800 soal, opsi, kunci, pembahasan, kelas, mapel, tingkat, status dan media cocok setelah impor; hash dan piksel media tersimpan cocok dengan sumber.
3. Isi 9.122 cakupan kelas 5 sebelumnya dan masing-masing 11.200 cakupan kelas 3 serta 4 yang disnapshot tetap terjaga. Sebanyak 47 draf kelas 5 tetap. Hanya delapan baris progres pengayaan mapel ini diubah menjadi aktif.
4. Kumulatif sepuluh mapel inti aplikasi dan dua pengayaan: 96 materi / 9.600 butir dipetakan, 6.526 baru dan 3.074 dasar bersama. Dengan 275 soal aktif lama, bank kelas 5 menjadi 9.875 soal unik aktif. Audit tahap sebelumnya tetap mencatat keadaan saat terbit masing-masing.
5. [Katalog materi](pengayaan-sd/kelas-05-sd/bank-soal/logika-dan-berpikir-kritis/README.md), [riset](pengayaan-sd/kelas-05-sd/bank-soal/logika-dan-berpikir-kritis/RESEARCH.md), [audit](pengayaan-sd/kelas-05-sd/bank-soal/AUDIT-TAHAP-10.json), [verifikasi berkas](pengayaan-sd/kelas-05-sd/bank-soal/VERIFIKASI-TAHAP-10.json). Jalur ini pengayaan aplikasi; kesulitan editorial belum kalibrasi peserta atau kisi-kisi lomba. Praktik dan penilaian proses tetap diperlukan.
6. Berikutnya pengayaan Sains Olimpiade IPA kelas 5, dilanjutkan Sosial Olimpiade IPS dan Koding/KA pradasar. Masih tiga mapel / 24 materi belum dibuat. Agama/kepercayaan, muatan lokal dan teater tetap dilewati. Seluruh pengayaan kelas 5 belum dinyatakan selesai.
<!-- /sd5-stage10-logic-20261122 -->
'''
progress.write_text(progress.read_text().rstrip()+append)
print('Updated stage10 catalogs and progress; prior sections preserved.')
