"""Record the completed coding/AI enrichment after native readback, preserving older reports."""
from build import *
import csv
BASE=ROOT/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal';CORE=ROOT/'docs/kurikulum/kelas-06-sd/bank-soal'
assert not(BASE/'VERIFIKASI-TAHAP-9.json').exists(),'Final catalog frozen'
A=json.loads((BASE/'AUDIT-TAHAP-9.json').read_text());assert A['status']=='complete'and A['exact_database_content_matches']==800
R=json.loads((HERE/'CONTENT-REVIEW.json').read_text());S=SUBJECTS[0];NAME='Koding dan Kecerdasan Artifisial Pradasar'
rows=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
summary=[f'# {NAME} — bank soal kelas 6 SD','',
'1. **Delapan materi/800 soal diimpor dan aktif.** Setiap materi 30 mudah, 30 sedang dan 40 sulit, lengkap kunci serta pembahasan. Materi 1–4 semester satu; 5–8 semester dua.',
'2. **471 baru dan 329 dasar terkurasi dengan ID bersama.** Isi, opsi, kunci, pembahasan, ID serta versi sumber dipertahankan. Seluruh 320 sulit baru memakai 64 konteks, lima pertanyaan per konteks.',
'3. Siklus model AI serta bias/ketidakpastian seluruhnya baru. Efisiensi/pengujian berisi 70 baru/30 dasar; struktur program 41 baru/59 dasar; empat materi lain masing-masing 40 baru/60 dasar. Satu dasar loop yang ambigu dikeluarkan dan diganti soal sedang baru.',
'4. Tidak ada ID atau prompt ternormalisasi yang mengulang 11.200 cakupan kelas 6 sebelumnya. Sembilan gambar berbeda pada sembilan soal: delapan baru dan satu dasar. Gambar dibuka bersama konteks; hash serta piksel tersimpan sesuai sumber.',
f'5. [Kurikulum](../../{S}.md), [riset](../RESEARCH-TAHAP-9.md), [audit](../AUDIT-TAHAP-9.json), [katalog pengayaan](../README.md).',
'6. Jalur ini mendukung KKA pilihan Fase C. Delapan unit tahunan merupakan susunan Project Pintar, bukan mapel wajib terpisah. Label sulit belum dikalibrasi pada peserta atau seleksi tertentu. Simulasi tanpa perangkat dan proyek dengan pendamping tetap diperlukan.','','## Materi','']
for n in range(1,9):
 p=destination(S,n);row=next(r for r in rows if r['folder']==str(p.relative_to(ROOT)));m=next(m for m in A['materials']if m['number']==n)
 summary.append(f'{n}. [Semester {row["semester"]}: {row["materi"]}]({p.name}/README.md) — 100 aktif; {m["new"]} baru/{m["shared"]} dasar bersama.')
 (p/'README.md').write_text('\n'.join([f'# {row["materi"]} — kelas 6 SD','',
 f'1. **{NAME}; semester {row["semester"]}; aktif.** 100 soal: 30 mudah, 30 sedang, 40 sulit. Seluruh isi sesuai pada baca balik database sesudah impor.',
 f'2. **Komposisi:** {m["new"]} baru/{m["shared"]} dasar terkurasi dengan ID bersama. Seluruh 40 sulit baru memakai delapan konteks, lima pertanyaan per konteks.',
 f'3. **Cakupan:** {ALIGNMENT[S][n]}',
 '4. [Soal, kunci dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [CSV impor](impor.csv), [gambar](gambar/), [asal butir](ASAL-BUTIR.json).',
 '5. [Kurasi](KURASI.json), [bukti impor](import-receipt.json), [status pemeriksaan](review.json), [checksum](impor.csv.sha256).',
 f'6. [Kurikulum](../../../{S}.md), [riset](../../RESEARCH-TAHAP-9.md), [ringkasan tahap](../../TAHAP-9.md), [katalog mapel](../README.md).',
 '7. Aturan program, biaya langkah, kebijakan dan skor mengikuti simulasi yang dijelaskan. Skor yakin bukan peluang benar yang terkalibrasi. Anak tidak diminta membuat akun AI atau membagikan rahasia; kegiatan memakai data rekaan dan pendampingan.','']))
(BASE/S/'README.md').write_text('\n'.join(summary)+'\n')
notes=json.loads((HERE/'RESEARCH-NOTES.json').read_text());(BASE/'RESEARCH-NOTES-TAHAP-9.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2)+'\n')
research=['# Riset kelas 6 — Koding dan Kecerdasan Artifisial Pradasar','',
'1. Kurikulum delapan unit pengayaan, pedoman mutu dan progres dibaca sebelum penyusunan. Riset dilakukan 27 November 2026. Rancangan diperiksa terhadap KKA pilihan serta Informatika/Literasi Digital yang sudah aktif.',
'2. Panduan resmi KKA dan CP Fase C menjadi landasan instruksi terstruktur, sistem digital, etika serta klasifikasi sederhana. Efisiensi pencarian, pemisahan data pengembangan/uji dan matriks kesalahan diperluas lewat simulasi dengan aturan eksplisit. Ini pengayaan editorial, bukan klaim seluruh rinciannya bab wajib kelas 6 atau kisi-kisi olimpiade resmi.',
'3. Dasar pengayaan kelas 5 unit 1/2/3/4/7/8 dipetakan sebagai prasyarat. Awalnya 330 dasar dipilih tanpa tumpang tindih ID/prompt dengan 11.200 cakupan kelas 6. Pembacaan ulang menemukan satu dasar struktur program yang dapat ditafsirkan reset setiap putaran; butir itu dikeluarkan dari target, sumber terbit dibiarkan utuh, lalu ditulis pengganti sedang baru. Final 471 baru/329 dasar bersama.',
'4. Materi 5/6 seluruhnya baru agar siklus model, kesalahan per kondisi, cakupan jawaban dan dampak tidak sekadar mengulang klasifikasi dasar. Materi 3 mendapat 30 sedang baru untuk efisiensi/pengujian. Seluruh 320 sulit baru disusun pada 64 konteks, lima pertanyaan berbeda per konteks.',
'5. Semua rekaman, model, tabel, skor, peraturan akses serta biaya merupakan simulasi yang dibuat untuk soal. Tidak meminta data pribadi nyata, akun AI anak, atau keputusan penting tentang orang dari prediksi model. Izin karya mengikuti kesepakatan eksplisit kasus, bukan ringkasan hukum universal.','','## Sumber primer yang benar-benar dibaca','',
'1. [Panduan resmi KKA 2025](https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/33.%20Final%20Panduan%20Mata%20Pelajaran%20Panduan%20Mata%20Pelajaran%20Koding%20dan%20Kecerdasan%20Artifisial_12_Sep_2025_revisi%203.pdf). PDF diunduh; hasil ekstraksi baris 701–746, 1135–1265 dan 1419–1484 dibaca untuk empat elemen Fase C, pemetaan kelas 5/6 dan contoh pembelajaran kontekstual. Tidak mengklaim seluruh PDF dibaca.',
'2. [CP 046/H/KR/2025](https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf). Hasil ekstraksi baris 12420–12520 membedakan Fase C dari Fase D; pengayaan tambahan tidak diklaim seluruhnya CP wajib kelas 6.',
'3. [Scratch Foundation: debugging](https://www.scratchfoundation.org/learn/learning-library/debugging). Definisi dan uraian sumber belajar tentang urutan, kejadian, kondisi, data serta perbaikan bertahap dibaca. Video dan seluruh lampiran tidak diklaim dibuka.',
'4. [Google: pembagian dataset](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets). Badan artikel dan latihan dibaca untuk data latihan/pengembangan/uji, pengaruh pemakaian ulang, duplikasi dan perbedaan kondisi nyata. Konsep disederhanakan; tidak mengajarkan optimisasi atau statistik tingkat lanjut.',
'5. [Google: evaluasi bias](https://developers.google.com/machine-learning/crash-course/fairness/evaluating-for-bias). Badan artikel menjelaskan agregat dapat menutupi kegagalan sebagian kelompok. Halaman lanjutan tentang rumus keadilan lain tidak dibaca, dan tidak ada satu ukuran yang diklaim definisi adil universal.',
'6. [UNESCO: panduan AI generatif dalam pendidikan](https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research?hub=66973). Artikel pengantar dibaca untuk privasi, kendali manusia, penggunaan sesuai usia dan validasi. Buku lengkap 48 halaman tidak diunduh/diklaim dibaca. Tidak menyimpulkan batas usia suatu produk dari artikel ini.',
'7. [CISA: praktik keamanan siber](https://www.cisa.gov/topics/cybersecurity-best-practices). Permintaan URL lembar tip lama diarahkan ke halaman HTML ini; bagian pengantar kebersihan siber dibaca, bukan PDF. Digunakan untuk menjaga kode/akun, memperbarui perangkat dan memeriksa pesan, tanpa mengklaim semua risiko hilang dengan satu lapis pengamanan.',
'8. [FAQ resmi KKA](https://kodingka.kemendikdasmen.go.id/soal-sering-ditanya/). Bagian status pilihan kelas 5/6 serta pembelajaran kontekstual/proyek dibaca. Kalimat transisional dan angka perangkat pada halaman tidak dipakai sebagai persyaratan universal terkini.','','## Kurasi serta hasil','',
'1. Peringkasan pilihan dilakukan secara eksplisit. Pembacaan ulang sesudahnya menangkap beberapa pemetaan suntingan yang meleset, termasuk dua kunci hitungan dan frasa dampak; semuanya dikoreksi sebelum ekspor akhir dan impor. Makna syarat hasil, pengawasan manusia serta kontribusi AI dipertegas kembali.',
'2. Satu dasar loop yang ambigu dikeluarkan, diganti soal yang jelas menetapkan nilai awal sekali sebelum dua panggilan. Pembahasan satu soal ragu diperluas agar menjelaskan penyebut. Pengecoh pecahan setara pada dua soal diganti untuk menghindari pembacaan ganda.',
f'3. Ada {len(R["targeted_semantic_checks"])} cek makna awal kasus dan {len(R["independent_computational_checks"])} pemeriksaan terpisah atas jadwal berprasyarat, batas sumber daya, pergerakan robot, jejak loop/fungsi, enam penyelingan skrip, pencarian biner, himpunan pemicu, biaya persiapan, identitas pesan, pemisahan sesi, matriks kesalahan, persentase, bobot dampak dan kriteria rilis.',
'4. Seluruh 800 prompt, empat opsi, kunci, pembahasan, tingkat, kelas dan mapel diikat ke naskah atau sumber terbit. ID/versi/isi 329 dasar dipertahankan. Pembacaan ulang sumber bersifat terarah terutama keadaan program, batas, identitas, akses, ringkasan dan satu soal bergambar; tidak diklaim audit manual baru seluruh opsi 329 dasar.',
'5. Sesudah koreksi, 110 dari 471 jawaban benar baru paling panjang sendiri, 51 paling pendek sendiri. Tinjauan bentuk membantu mengurangi petunjuk kunci tetapi bukan kalibrasi psikometrik. Pengecoh diperiksa bersama konteks; panjang saja tidak menilai kesulitan.',
'6. Sembilan gambar berbeda pada sembilan soal dibuka dan dicocokkan: delapan baru serta satu dasar. Diagram matriks membedakan baris label rujukan dari kolom prediksi. Ilustrasi dasar sengaja memuat draf 5+6=12 untuk dikoreksi menjadi 11, bukan kunci yang salah. Hash dan piksel sumber/tersimpan cocok setelah impor.',
'7. Delapan paket lolos preflight native sebelum apply. Baca balik seluruh 800 isi cocok, termasuk opsi berurutan, kunci, pembahasan, mapel, kelas, tingkat, status, media serta ID/versi dasar. Dua berkas importer tidak diubah pada tahap ini.',
'8. Isi 11.200 cakupan kelas 6 sebelumnya, 11.200 kelas 3, 11.200 kelas 4 dan 12.322 kelas 5 tetap utuh pada bidang yang diperiksa; 47 draft kelas 5 tetap draft. Hanya delapan baris progres pradasar kelas 6 berubah, dokumen progres diberi tambahan, laporan tahap 1–8 dibekukan.',
'9. Pemeriksaan melengkapi kurasi, bukan jaminan bebas kesalahan mutlak, seluruh antarmuka teruji atau kesulitan terkalibrasi. [Sumber/hash](RESEARCH-NOTES-TAHAP-9.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-9.json), [preflight](PREFLIGHT-TAHAP-9.json), [audit](AUDIT-TAHAP-9.json), [verifikasi berkas](VERIFIKASI-TAHAP-9.json).','']
(BASE/'RESEARCH-TAHAP-9.md').write_text('\n'.join(research))
(BASE/'TAHAP-9.md').write_text('''# Kelas 6 tahap 9 — Koding dan Kecerdasan Artifisial Pradasar

1. Selesai 27 November 2026: delapan materi/800 soal diimpor dan aktif. Tiap materi 30 mudah, 30 sedang, 40 sulit, lengkap kunci serta pembahasan.
2. Komposisi 471 baru/329 dasar terkurasi dengan ID bersama. Siklus model serta bias/ketidakpastian masing-masing 100 baru; efisiensi/pengujian 70 baru/30 dasar; struktur program 41 baru/59 dasar; empat materi lain masing-masing 40 baru/60 dasar. Semua 320 sulit baru memakai 64 konteks.
3. Satu dasar ambigu dikeluarkan dan diganti sedang baru; sumber terbit tidak diubah. Peringkasan pilihan diperiksa ulang dan revisi yang meleset dikoreksi sebelum impor. Pembahasan singkat diperluas dan pilihan pecahan setara dirapikan. Ada 64 cek makna dan 148 cek model/perhitungan/dasar terarah.
4. Sembilan gambar berbeda pada sembilan soal dibuka: delapan baru dan satu dasar. Hash serta piksel media tersimpan sesuai sumber.
5. Delapan paket lolos pemeriksaan native sebelum apply. Baca balik 800 isi cocok termasuk opsi, kunci, pembahasan, kelas, mapel, tingkat, status, gambar serta ID/versi dasar. Importer tidak diubah.
6. Isi 11.200 cakupan kelas 6 sebelumnya, 11.200 kelas 3, 11.200 kelas 4 dan 12.322 kelas 5 tetap utuh pada bidang yang diperiksa. Kelas 5 tetap 12.275 published/47 draft. Laporan tahap 1–8 dipertahankan; hanya delapan baris progres paket ini diaktifkan.
7. Kumulatif kelas 6: 10 mapel inti aplikasi/80 materi/8.000 aktif ditambah lima pengayaan/40 materi/4.000 aktif. Total 120 materi/12.000 ID unik aktif; 6.261 baru/5.739 dasar bersama. Pengayaan saja 2.291 baru/1.709 dasar.
8. [Katalog mapel](koding-dan-kecerdasan-artifisial-pradasar/README.md), [katalog pengayaan](README.md), [katalog inti](../../../kelas-06-sd/bank-soal/README.md), [riset](RESEARCH-TAHAP-9.md), [audit](AUDIT-TAHAP-9.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-9.json), [verifikasi berkas](VERIFIKASI-TAHAP-9.json), [preflight](PREFLIGHT-TAHAP-9.json).
9. Lima pengayaan kelas 6 telah selesai sesuai rancangan paket. Teater yang masih berstatus belum dibuat pada CSV tetap dikecualikan sesuai instruksi; agama/kepercayaan dan muatan lokal juga tidak ditambahkan. Tidak mengklaim seluruh mata pelajaran wajib nasional atau semua CP telah tercakup.
10. Berikutnya disarankan audit mutu SD, terutama soal yang dilaporkan, kesesuaian mapel, bahasa dan kunci, serta meninjau alasan 47 draft kelas 5 tanpa otomatis mengaktifkannya. Sesudah itu mulai tiga mapel prioritas kelas 7: Matematika, Bahasa Indonesia dan IPA.
11. Pengayaan mendukung KKA pilihan Fase C. Label sulit belum dikalibrasi peserta/seleksi. Simulasi mempunyai aturan eksplisit; skor bukan peluang pasti, penggunaan memerlukan pendamping dan tidak meminta akun AI pribadi anak. Pemeriksaan tidak menjadi jaminan bebas kesalahan mutlak atau seluruh antarmuka teruji.
''')
p=BASE/'README.md';assert p.read_bytes()==(BACKUP/'enrichment-README.md').read_bytes(),'Concurrent catalog update'
lines=p.read_text().splitlines();lines[2]='1. **Lima mapel, 40 materi/4.000 soal diimpor dan aktif.** Tiap materi 30 mudah, 30 sedang, 40 sulit. Komposisi 2.291 baru/1.709 dasar terkurasi dengan ID bersama.'
i=next(i for i,t in enumerate(lines)if t.startswith('6. Bersama'))
lines[i:i+2]=[
'6. [Koding dan Kecerdasan Artifisial Pradasar](koding-dan-kecerdasan-artifisial-pradasar/README.md): 8 materi/800 aktif, 471 baru/329 dasar. [Ringkasan tahap 9](TAHAP-9.md), [riset](RESEARCH-TAHAP-9.md), [audit](AUDIT-TAHAP-9.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-9.json), [verifikasi berkas](VERIFIKASI-TAHAP-9.json).',
'7. Bersama [jalur inti aplikasi](../../../kelas-06-sd/bank-soal/README.md), kelas 6 memiliki 120 materi/12.000 ID unik aktif; 6.261 baru/5.739 dasar bersama. Angka ini bukan 12.000 soal baru atau klaim seluruh CP/silabus nasional tercakup.',
'8. Seluruh lima pengayaan selesai sesuai rancangan paket. Berikutnya disarankan audit mutu bank SD sebelum tiga mapel prioritas kelas 7. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.']
lines[-1]=lines[-1].replace('8. Pengayaan','9. Pengayaan');p.write_text('\n'.join(lines)+'\n')
p=CORE/'README.md';assert p.read_bytes()==(BACKUP/'core-README.md').read_bytes(),'Concurrent core catalog update'
s=p.read_text();repl={
'Kelas 6 belum seluruh mata pelajaran/jalur aplikasi.':'Lima jalur pengayaan selesai dan dicatat tersendiri pada nomor 9.',
'9. **Pengayaan tahap 5–8:** Informatika dan Literasi Digital, Logika dan Berpikir Kritis, Sains Olimpiade IPA serta Sosial Olimpiade IPS, 32 materi/3.200 aktif (1.820 baru/1.380 dasar). Bersama jalur inti: 112 materi/11.200 ID unik aktif.':'9. **Pengayaan tahap 5–9:** Informatika/Literasi Digital, Logika/Berpikir Kritis, Sains Olimpiade IPA, Sosial Olimpiade IPS serta Koding/KA Pradasar, 40 materi/4.000 aktif (2.291 baru/1.709 dasar). Bersama jalur inti: 120 materi/12.000 ID unik aktif.',
'1. Koding dan Kecerdasan Artifisial pradasar kelas 6 (pengayaan), delapan materi belum dibuat. Periksa tumpang tindih dengan KKA pilihan serta Informatika/Literasi Digital sebelum penyusunan.':'1. Audit mutu SD: prioritaskan soal berlapor, kesesuaian mapel, bahasa dan kunci; tinjau alasan 47 draft kelas 5 tanpa otomatis mengaktifkannya. Setelah itu mulai Matematika, Bahasa Indonesia dan IPA kelas 7.',
'2. Satu pengayaan kelas 6 / delapan materi masih belum dibuat; riset serta pemetaan perlu sesuai kelas dan jalurnya.':'2. Lima pengayaan kelas 6 telah selesai sesuai rancangan paket, bukan klaim semua CP nasional tercakup.'}
for a,b in repl.items():assert a in s;s=s.replace(a,b)
p.write_text(s)
p=ROOT/'docs/kurikulum/bank-soal-progres.md';before=p.read_bytes();assert before==(BACKUP/'progres.md').read_bytes(),'Concurrent progress document update'
addition='''

<!-- sd6-stage9-pradasar-20261127 -->

## Kelas 6 tahap 9 — Koding dan Kecerdasan Artifisial Pradasar

1. Selesai 27 November 2026: delapan materi/800 soal diimpor dan aktif; tiap materi 30 mudah, 30 sedang, 40 sulit. Komposisi 471 baru/329 dasar bersama. Seluruh 320 sulit baru memakai 64 konteks. Satu dasar loop yang ambigu dikeluarkan dan diganti sedang baru tanpa mengubah sumber terbit.
2. Riset panduan/CP KKA, Scratch, Google, UNESCO dan CISA dicatat dengan batas pembacaan. Kurasi memperbaiki pilihan yang sempat berubah makna, frasa syarat, pembahasan singkat dan pecahan setara sebelum impor. Ada 64 cek makna serta 148 cek perhitungan/model/dasar terarah. Label sulit belum dikalibrasi pada peserta/seleksi.
3. Sembilan gambar berbeda dibuka dan sesuai konteks. Baca balik 800 isi cocok termasuk opsi, kunci, pembahasan, mapel, kelas, tingkat, status serta media. Hash/piksel media dan ID/versi dasar sesuai sumber. Isi 11.200 cakupan kelas 6 sebelumnya serta kelas 3/4/5 tetap utuh pada bidang yang diperiksa; 47 draft kelas 5 tetap draft. Importer tidak diubah.
4. Kumulatif kelas 6: 10 mapel inti aplikasi serta lima pengayaan, 120 materi/12.000 ID unik aktif; 6.261 baru/5.739 dasar bersama. [Katalog](pengayaan-sd/kelas-06-sd/bank-soal/README.md), [ringkasan](pengayaan-sd/kelas-06-sd/bank-soal/TAHAP-9.md), [riset](pengayaan-sd/kelas-06-sd/bank-soal/RESEARCH-TAHAP-9.md), [audit](pengayaan-sd/kelas-06-sd/bank-soal/AUDIT-TAHAP-9.json), [verifikasi isi](pengayaan-sd/kelas-06-sd/bank-soal/VERIFIKASI-ISI-TAHAP-9.json), [verifikasi berkas](pengayaan-sd/kelas-06-sd/bank-soal/VERIFIKASI-TAHAP-9.json).
5. Seluruh lima pengayaan kelas 6 selesai sesuai rancangan paket. Teater yang masih tertulis belum dibuat tetap dikecualikan sesuai instruksi. Agama/kepercayaan dan muatan lokal tidak ditambahkan. Selanjutnya disarankan audit mutu SD, terutama soal berlapor dan status draft kelas 5; sesudahnya tiga mapel prioritas kelas 7.

<!-- /sd6-stage9-pradasar-20261127 -->
'''
assert p.read_bytes()==before;p.write_bytes(before.rstrip()+addition.encode())
print('Stage9 catalogs, sources, research and additive progress documented.')
