"""Append stage13 and update current totals, retaining earlier stage evidence."""
from build_pradasar import ROOT,BACKUP,SUBJECT,destination
base=destination(SUBJECT,1).parent.parent
core=ROOT/'docs/kurikulum/kelas-05-sd/bank-soal/README.md'
enrich=base/'README.md'
progress=ROOT/'docs/kurikulum/bank-soal-progres.md'
for p,b in[(core,'core-catalog-before.md'),(enrich,'enrichment-catalog-before.md'),(progress,'progres.md')]:
 assert p.read_text()==(BACKUP/b).read_text(),('Concurrent document change',str(p))
s=core.read_text()
s=s[:s.index('15. **Total bank kelas 5:')]+'''15. **Tahap 13, jalur pengayaan:** Koding dan Kecerdasan Artifisial pradasar — 800 aktif, **701 baru dan 99 dasar bersama**. [Katalog](../../pengayaan-sd/kelas-05-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/README.md), [rincian](../../pengayaan-sd/kelas-05-sd/bank-soal/TAHAP-13.md), [audit](../../pengayaan-sd/kelas-05-sd/bank-soal/AUDIT-TAHAP-13.json), [verifikasi berkas](../../pengayaan-sd/kelas-05-sd/bank-soal/VERIFIKASI-TAHAP-13.json). Seluruh 800 butir cocok sesudah impor; isi sebelumnya dan kelas sumber yang diperiksa tetap terjaga.
16. **Total bank kelas 5: 12.275 soal unik aktif**, terdiri atas 8.000 butir inti aplikasi, 4.000 pengayaan dan 275 soal lama. Dari 12.000 butir pada 120 materi tahap 1–13, 8.103 dibuat baru dan 3.897 dasar digunakan bersama. Sebanyak 47 draf lama tetap. Audit tahap sebelumnya menggambarkan posisi saat terbit; soal lama bukan bukti kelengkapan materi.
17. [Pedoman mutu bank soal](../../PEDOMAN-MUTU-BANK-SOAL.md) tetap berlaku: kesesuaian mapel, bahasa, pengecoh, kunci, gambar, asal butir dan baca balik impor. Tingkat sulit editorial belum dikalibrasi peserta atau kisi-kisi lomba tertentu. Soal pilihan ganda tidak menggantikan praktik, proyek dan penilaian proses.
18. **Daftar kerja kelas 5 selesai untuk sepuluh mapel inti aplikasi dan lima pengayaan.** Agama/kepercayaan, muatan lokal dan teater tetap dilewati; delapan baris teater tetap belum dibuat. Ini pemetaan tahunan aplikasi, bukan klaim semua CP dua tahun Fase C atau semua mata pelajaran nasional tercakup. **Berikutnya kelas 6: Matematika, Bahasa Indonesia dan IPAS**, masing-masing delapan materi yang masih belum dibuat pada progres.
'''
core.write_text(s)
enrich.write_text('''# Bank soal pengayaan kelas 5 SD

1. **Lima jalur / 40 materi / 4.000 soal aktif:** [Informatika dan Literasi Digital](informatika-dan-literasi-digital/README.md), [Logika dan Berpikir Kritis](logika-dan-berpikir-kritis/README.md), [Sains dan Persiapan Olimpiade IPA](pengayaan-sains-olimpiade-ipa/README.md), [Sosial Olimpiade IPS](pengayaan-sosial-olimpiade-ips/README.md), dan [Koding/KA Pradasar](koding-dan-kecerdasan-artifisial-pradasar/README.md). Tiap materi 30 mudah, 30 sedang, 40 sulit, empat opsi, satu kunci serta pembahasan.
2. Tahap 9: 383 baru dan 417 dasar bersama. [Rincian](TAHAP-9.md), [audit saat terbit](AUDIT-TAHAP-9.json), [verifikasi berkas](VERIFIKASI-TAHAP-9.json).
3. Tahap 10: 480 baru dan 320 dasar bersama. [Rincian](TAHAP-10.md), [audit saat terbit](AUDIT-TAHAP-10.json), [verifikasi berkas](VERIFIKASI-TAHAP-10.json).
4. Tahap 11: 493 baru dan 307 dasar bersama. [Rincian](TAHAP-11.md), [audit saat terbit](AUDIT-TAHAP-11.json), [verifikasi berkas](VERIFIKASI-TAHAP-11.json). Semua 320 sulit tahap ini baru; 12 gambar berbeda dipakai pada 14 soal.
5. Tahap 12: 383 baru dan 417 dasar bersama. [Rincian](TAHAP-12.md), [audit saat terbit](AUDIT-TAHAP-12.json), [verifikasi berkas](VERIFIKASI-TAHAP-12.json). Semua 320 sulit tahap ini baru; 11 gambar berbeda dipakai pada 18 soal.
6. Tahap 13: 701 baru dan 99 dasar bersama. [Rincian](TAHAP-13.md), [audit saat terbit](AUDIT-TAHAP-13.json), [verifikasi berkas](VERIFIKASI-TAHAP-13.json). Semua 320 sulit tahap ini baru; sembilan gambar berbeda pada sembilan soal. Seluruh 800 butir cocok sesudah impor, termasuk media.
7. Bersama [sepuluh mapel inti aplikasi](../../../kelas-05-sd/bank-soal/README.md), kelas 5 mempunyai 120 materi / 12.000 butir dipetakan; komposisi 8.103 baru dan 3.897 dasar bersama. Total bank 12.275 soal unik aktif termasuk 275 soal lama, dengan 47 draf lama tetap. Audit tahap sebelumnya menyimpan posisi saat diterbitkan.
8. Rancangan tahunan aplikasi dan seluruh lima jalur pengayaan dalam daftar kerja sudah dipetakan. Ini tidak berarti semua CP Fase C dua tahun atau seluruh asesmen praktik tercakup. Label sulit belum dikalibrasi peserta atau seleksi tertentu. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.
9. **Berikutnya kelas 6: Matematika, Bahasa Indonesia dan IPAS.** Ketiganya masih berstatus belum dibuat pada progres, masing-masing delapan materi. Riset dan pemilihan dasar perlu memeriksa kesesuaian serta tumpang tindih sebelum penulisan.
''')
(base/'TAHAP-13.md').write_text('''# Tahap 13 — Koding dan Kecerdasan Artifisial pradasar kelas 5

1. **Delapan materi / 800 soal diimpor dan aktif.** Tiap materi 30 mudah, 30 sedang, 40 sulit, empat opsi, satu kunci dan pembahasan. Ada 701 baru dan 99 dasar bersama; semua 320 sulit baru dalam 64 kasus. Lima materi seluruhnya baru.
2. [Katalog dan file impor](koding-dan-kecerdasan-artifisial-pradasar/README.md), [rancangan tahunan](../koding-dan-kecerdasan-artifisial-pradasar.md), [riset dan batas sumber](koding-dan-kecerdasan-artifisial-pradasar/RESEARCH.md).
3. Kandidat dasar yang sudah ada pada kelas 5 tidak dimasukkan ulang. Sebanyak 99 fondasi relevan dipilih dari bagian debugging, generatif dan aksesibilitas kelas 4; ID serta isi sumber tetap. Empat kandidat generatif dikeluarkan karena salah ketik atau konteks yang diganti baru. Seluruh asal tercatat per materi.
4. Kurasi memperbaiki 121 set pengecoh serta satu syarat perencanaan waktu yang dapat ditafsirkan sebagai penggantian fitur. Ada 105 pemeriksaan butir terarah dan 38 model/perhitungan terpisah. Sembilan gambar berbeda dibuka bersama teksnya; gambar draf salah diberi konteks audit dan kuncinya membetulkan kesalahan tersebut.
5. Seluruh 800 butir cocok saat dibaca kembali: soal, opsi berurutan, kunci, pembahasan, mapel, kelas, tingkat, status dan media. Hash serta piksel gambar tersimpan cocok. [Audit](AUDIT-TAHAP-13.json), [verifikasi berkas](VERIFIKASI-TAHAP-13.json), [pemeriksaan sumber dan model](koding-dan-kecerdasan-artifisial-pradasar/VERIFIKASI.json).
6. Isi 11.522 cakupan kelas 5 sebelumnya serta masing-masing 11.200 cakupan kelas 3 dan 4 yang disnapshot tetap terjaga pada bidang yang diperiksa. Sebanyak 47 draf lama kelas 5 tetap. Hanya delapan baris progres pradasar ini diubah menjadi aktif. Kode aplikasi tidak perlu diubah pada tahap ini.
7. Kumulatif kelas 5: sepuluh mapel inti aplikasi dan lima pengayaan, 120 materi / 12.000 butir dipetakan, 8.103 baru dan 3.897 dasar bersama. Ditambah 275 soal aktif lama menjadi 12.275 soal unik aktif. Semua jalur pengayaan dalam daftar kerja selesai; agama/kepercayaan, muatan lokal dan teater tetap dilewati.
8. Pendalaman fungsi, pengujian dan evaluasi mengikuti rancangan aplikasi dengan aturan eksplisit; bukan klaim seluruh rincian wajib nasional kelas 5 atau soal resmi lomba. Proyek dan praktik tetap diperlukan. Paket terbit dibekukan dan koreksi harus tercatat.
9. Berikutnya kelas 6, mulai Matematika, Bahasa Indonesia dan IPAS. Masing-masing delapan materi masih belum dibuat pada progres. Pemetaan yang selesai untuk satu tahun aplikasi tidak menyatakan seluruh CP Fase C dua tahun selesai.
''')
progress.write_text(progress.read_text().rstrip()+'''

<!-- sd5-stage13-pradasar-20261122 -->
## Pembaruan 22 November 2026 — kelas 5 tahap 13

1. Koding dan Kecerdasan Artifisial pradasar selesai: delapan materi / 800 soal aktif; tiap materi 30 mudah, 30 sedang dan 40 sulit. Ada 701 baru serta 99 dasar bersama tanpa perubahan sumber. Semua 320 sulit baru dalam 64 kasus; lima materi seluruhnya baru.
2. Dasar yang sudah ada di kelas 5 tidak dimasukkan ulang. Empat kandidat generatif dikeluarkan karena salah ketik atau konteks kelas yang diganti baru. Kurasi memperbaiki 121 set pengecoh dan memperjelas satu syarat waktu. Ada 105 pemeriksaan butir terarah, 38 model/perhitungan terpisah dan sembilan gambar yang diperiksa bersama konteks.
3. Seluruh 800 butir cocok sesudah impor, termasuk opsi, kunci, pembahasan, mapel, kelas, tingkat, status serta media. Hash dan piksel gambar cocok. Isi 11.522 cakupan kelas 5 sebelumnya serta masing-masing 11.200 cakupan kelas 3 dan 4 tetap terjaga pada bidang yang diperiksa. Sebanyak 47 draf lama tetap; hanya delapan baris progres jalur ini diubah menjadi aktif.
4. Kumulatif sepuluh mapel inti aplikasi dan lima pengayaan: 120 materi / 12.000 butir dipetakan, 8.103 baru dan 3.897 dasar bersama. Dengan 275 soal lama menjadi 12.275 soal unik aktif. Audit tahap sebelumnya tetap menyimpan posisi saat diterbitkan.
5. [Katalog](pengayaan-sd/kelas-05-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/README.md), [riset](pengayaan-sd/kelas-05-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/RESEARCH.md), [audit](pengayaan-sd/kelas-05-sd/bank-soal/AUDIT-TAHAP-13.json), [verifikasi berkas](pengayaan-sd/kelas-05-sd/bank-soal/VERIFIKASI-TAHAP-13.json). Kesulitan belum dikalibrasi peserta atau seleksi tertentu; praktik, proyek dan penilaian proses tetap diperlukan.
6. Seluruh jalur dalam daftar kerja kelas 5 sudah dipetakan, di luar agama/kepercayaan, muatan lokal dan teater yang tetap dilewati. Delapan baris teater tetap belum dibuat. Ini bukan klaim seluruh CP Fase C dua tahun atau semua mapel nasional tercakup.
7. Berikutnya kelas 6: Matematika, Bahasa Indonesia dan IPAS, masing-masing delapan materi belum dibuat pada progres. Riset serta pemilihan dasar perlu memeriksa tingkat kelas dan tumpang tindih sebelum penulisan.
<!-- /sd5-stage13-pradasar-20261122 -->
''')
print('Stage13 catalogs and progress updated; earlier evidence preserved.')
