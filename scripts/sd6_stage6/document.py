"""Document only the completed logic stage and bounded cumulative catalog changes."""
from build import *
import csv
BASE=ROOT/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal';CORE=ROOT/'docs/kurikulum/kelas-06-sd/bank-soal'
assert not(BASE/'VERIFIKASI-TAHAP-6.json').exists(),'Final catalog frozen.'
A=json.loads((BASE/'AUDIT-TAHAP-6.json').read_text());assert A['status']=='complete'and A['exact_database_content_matches']==800
R=json.loads((HERE/'CONTENT-REVIEW.json').read_text());S=SUBJECTS[0];NAME='Logika dan Berpikir Kritis'
rows=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
summary=[f'# {NAME} — bank soal kelas 6 SD','',
'1. **Delapan materi, 800 soal diimpor dan aktif.** Tiap materi 30 mudah, 30 sedang, 40 sulit, lengkap dengan kunci dan pembahasan. Empat materi per semester.',
'2. **410 baru dan 390 dasar terkurasi dengan ID bersama.** Isi, ID, versi, urutan opsi, kunci serta penjelasan sumber dipertahankan. Seluruh 320 sulit baru memakai 64 konteks, lima pertanyaan per konteks.',
'3. Unit peluang: 70 baru/30 dasar, termasuk 30 dasar peluang baru. Unit proyek: seluruh 100 baru. Enam unit lain masing-masing 40 baru/60 dasar; sumber data dan sampel dipetakan ke statistik, bukan disamakan dengan bias kognitif.',
'4. Sembilan gambar berbeda pada 14 soal: delapan baru dan satu dasar. Seluruh gambar dibuka bersama soal; hash dan piksel tersimpan cocok setelah impor.',
f'5. [Kurikulum](../../{S}.md), [riset](../RESEARCH-TAHAP-6.md), [audit](../AUDIT-TAHAP-6.json), [katalog pengayaan](../README.md).',
'6. Jalur pengayaan Project Pintar, bukan mata pelajaran wajib nasional tersendiri. Kesulitan editorial belum dikalibrasi pada peserta atau seleksi lomba tertentu. Pilihan ganda melengkapi diskusi, benda konkret, eksperimen aman dan proyek.','','## Materi','']
for n in range(1,9):
 p=destination(S,n);r=next(r for r in rows if r['folder']==str(p.relative_to(ROOT)));m=next(m for m in A['materials']if m['number']==n)
 summary.append(f'{n}. [Semester {r["semester"]}: {r["materi"]}]({p.name}/README.md) — 100 aktif; {m["new"]} baru/{m["shared"]} dasar bersama.')
 text=[f'# {r["materi"]} — {NAME}, kelas 6 SD','',
 f'1. **Semester {r["semester"]}; aktif.** 100 soal: 30 mudah, 30 sedang, 40 sulit. Seluruh isi cocok pada baca balik setelah impor.',
 f'2. **Komposisi:** {m["new"]} baru dan {m["shared"]} dasar terkurasi dengan ID bersama. Seluruh 40 sulit baru memakai delapan konteks, lima pertanyaan per konteks.',
 f'3. **Cakupan:** {ALIGNMENT[S][n]}',
 '4. [Soal, kunci dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [CSV impor](impor.csv), [gambar](gambar/), [asal butir](ASAL-BUTIR.json).',
 '5. [Kurasi](KURASI.json), [bukti impor](import-receipt.json), [status pemeriksaan](review.json), [checksum](impor.csv.sha256).',
 f'6. [Kurikulum](../../../{S}.md), [riset](../../RESEARCH-TAHAP-6.md), [ringkasan tahap](../../TAHAP-6.md), [katalog mapel](../README.md).',
 '7. Pengayaan editorial, bukan daftar bab wajib pemerintah. Kesulitan belum dikalibrasi peserta atau seleksi tertentu; praktik serta penjelasan lisan tetap diperlukan.','']
 (p/'README.md').write_text('\n'.join(text))
(BASE/S/'README.md').write_text('\n'.join(summary)+'\n')
notes=json.loads((HERE/'RESEARCH-NOTES.json').read_text());(BASE/'RESEARCH-NOTES-TAHAP-6.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2)+'\n')
research=['# Riset kelas 6 — Logika dan Berpikir Kritis','',
'1. Rancangan delapan unit pada kurikulum Project Pintar dibaca sebelum penyusunan. Sumber primer diperiksa 25 November 2026 sebelum penulisan kasus; unit 1–4 semester satu, unit 5–8 semester dua.',
'2. Struktur kelas VI pada Permendikdasmen 13/2025 tidak mencantumkan Logika dan Berpikir Kritis sebagai mapel wajib tersendiri. Jalur ini merupakan pengayaan lintas pelajaran. CP Matematika Fase C menjadi rujukan penalaran, pola, data serta perbandingan peluang; delapan unit dan seluruh perluasannya bukan daftar bab pemerintah.',
'3. Prasyarat dijaga melalui aturan eksplisit, benda konkret, himpunan kecil dan data sederhana. Median, rentang, pecahan peluang, faktor pengganggu dan ketidakpastian diperkenalkan melalui definisi atau kasus, tanpa menganggap semua merupakan bab wajib nasional kelas 6. Kasus sebab-akibat memakai simulasi kertas, tanaman, mobil mainan dan layanan sekolah; tidak membuat klaim medis.',
'4. Tahapan strategi NRICH membantu memilih kerja mundur, representasi, pemisahan kasus dan pemeriksaan seluruh pilihan. Kasus serta angka ditulis sendiri. Artikel peluang NRICH merupakan rujukan pedagogi usia 5–11 dengan latar Inggris historis, bukan penetapan kurikulum Indonesia saat ini.',
'5. Sumber Science Toolkit digunakan pada kontrol faktor, pengulangan nyata dan perbedaan ketepatan dari hasil yang sekadar berdekatan. Tidak memakai uji signifikansi atau inferensi statistik formal sebagai prasyarat.',
'6. Pemetaan dasar kelas 5: pola/kontra contoh→1; keputusan berkriteria→2; pencacahan→3 sebanyak 30; data 30 dan sampel 30→4; sebab-akibat→5; klaim digital→6; argumen/bukti→7. Unit 8 seluruhnya baru. Tiga puluh dasar peluang baru memastikan unit 3 mencakup peluang, bukan hanya pencacahan.',
'7. Total 410 baru/390 dasar terkurasi bersama; 320 sulit baru dalam 64 konteks, lima pertanyaan berbeda per konteks. ID, isi dan versi dasar terbit dipertahankan. Tidak mengklaim 800 cerita atau soal baru.','','## Sumber primer yang dibaca','']
for i,(key,r)in enumerate(notes['official_documents'].items(),1):research.append(f'{i}. [Dokumen resmi {key}]({r["url"]}). {r["read_scope"]} Hash serta ukuran unduhan dicatat pada JSON sumber.')
for i,r in enumerate(notes['primary_sources_read'],3):research.append(f'{i}. [{r["url"].split("/")[2]}]({r["url"]}). {r["read_scope"]} Penggunaan: {r["applied"]}')
research+=['','## Temuan kurasi dan verifikasi','',
'1. Tenggat kedatangan paket dinyatakan telah lewat agar “belum tiba” sah sebagai kontra contoh. Aturan ambil merata diperjelas. Pilihan pecahan yang setara dihilangkan; hitungan delapan dari empat belas tidak diberi pengecoh yang bernilai sama.',
'2. Kasus tim dua anak ditambah larangan pasangan C–D agar mengembangkan dasar pencacahan: lima pasangan tanpa jabatan dan sepuluh susunan dengan jabatan. Kasus salinan jawaban menyebut dua salinan tambahan secara eksplisit agar hitungan sepuluh jawaban unik tidak ambigu.',
'3. Sebanyak 117 pilihan benar dipadatkan, kemudian 38 pilihan diperhalus lagi karena terlalu terpotong atau kurang alami. Pada naskah akhir, 118 dari 410 jawaban benar baru paling panjang sendiri dan 52 paling pendek sendiri. Panjang bukan dasar kebenaran maupun bukti kalibrasi.',
f'4. Ada {len(R["targeted_semantic_checks"])} cek makna awal kasus dan {len(R["independent_computational_checks"])} cek perhitungan/aturan/dasar terarah. Model independen memeriksa permutasi, rute, pembelian minimum, permainan, ruang peluang, batas nonrespons, rata-rata, dan perubahan komposisi sampel. Ikatan ekspor memastikan 800 prompt, opsi, kunci dan pembahasan sesuai sumber setelah pengacakan.',
'5. Sembilan gambar berbeda dibuka: delapan diagram baru dan satu gambar dasar pada enam soal. Angka, arah, label serta batas visual dicocokkan dengan soal. Empat belas referensi media cocok hash dan piksel sumber/tersimpan setelah impor.',
'6. Pemetaan 390 dasar diperiksa dan seluruh isi diikat ke sumber terbit. Pembacaan ulang sumber dilakukan terarah, terutama pencacahan, statistik serta enam butir bergambar; tidak diklaim kurasi manual baru seluruh opsi 390 dasar.',
'7. Halaman EEF hanya dibuka sebagai pengantar/metadata, bukan PDF panduan penuh. Halaman Berkeley timeout. Keduanya tidak dijadikan sumber isi terperinci. Tidak menggunakan panduan OSN tahun berjalan; label sulit belum merupakan kalibrasi lomba atau peserta.',
'8. Seluruh delapan paket lolos pemeriksaan native sebelum apply. Baca balik 800 soal cocok termasuk mapel, kelas, tingkat, status, urutan opsi, kunci, pembahasan, media serta ID/versi dasar. Importer tidak diubah pada tahap ini.',
'9. Bukti pemeriksaan melengkapi pembacaan; tidak membuktikan bebas kesalahan mutlak atau seluruh antarmuka teruji. [Catatan sumber](RESEARCH-NOTES-TAHAP-6.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-6.json), [preflight](PREFLIGHT-TAHAP-6.json), [audit](AUDIT-TAHAP-6.json), [verifikasi berkas](VERIFIKASI-TAHAP-6.json).','']
(BASE/'RESEARCH-TAHAP-6.md').write_text('\n'.join(research))
(BASE/'TAHAP-6.md').write_text('''# Kelas 6 tahap 6 — Logika dan Berpikir Kritis

1. Selesai 25 November 2026: delapan materi pengayaan/800 soal diimpor dan aktif. Tiap materi 100 soal: 30 mudah, 30 sedang, 40 sulit, lengkap dengan kunci serta pembahasan.
2. Komposisi 410 baru dan 390 dasar terkurasi dengan ID bersama. Unit peluang 70 baru/30 dasar; unit proyek seluruh 100 baru; enam unit lain masing-masing 40 baru/60 dasar. Semua 320 sulit baru memakai 64 konteks, lima pertanyaan per konteks.
3. Kurasi memperjelas tenggat paket, aturan ambilan merata, pecahan setara, larangan pasangan dan salinan tambahan. Pilihan benar dipadatkan pada 117 butir, lalu diperhalus kembali pada 38 butir. Ada 64 cek makna kasus serta 127 cek perhitungan, aturan dan dasar terarah.
4. Sembilan gambar berbeda pada 14 soal diperiksa: delapan baru dan satu dasar. Seluruh hash serta piksel sumber/tersimpan cocok.
5. Delapan paket lolos preflight sebelum apply. Seluruh 800 isi cocok sesudah impor: prompt, empat opsi berurutan, kunci, penjelasan, mapel, kelas, tingkat, status, media serta ID/versi dasar. Dua berkas importer tetap persis seperti keadaan awal tahap ini.
6. Isi 8.800 cakupan kelas 6 sebelumnya, 11.200 kelas 3, 11.200 kelas 4 serta 12.322 kelas 5 tetap utuh pada bidang yang diperiksa. Sebanyak 47 draft kelas 5 tetap draft. Hanya delapan baris progres materi ini diaktifkan; laporan tahap 1–5 dipertahankan.
7. Kelas 6 kini sepuluh mapel inti aplikasi/80 materi/8.000 soal, ditambah dua pengayaan/16 materi/1.600 soal. Total 96 materi/9.600 ID unik aktif; kumulatif 4.760 baru dan 4.840 dasar bersama.
8. [Katalog mapel](logika-dan-berpikir-kritis/README.md), [katalog pengayaan](README.md), [katalog inti](../../../kelas-06-sd/bank-soal/README.md), [riset](RESEARCH-TAHAP-6.md), [audit](AUDIT-TAHAP-6.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-6.json), [verifikasi berkas](VERIFIKASI-TAHAP-6.json), [preflight](PREFLIGHT-TAHAP-6.json).
9. Berikutnya Sains Olimpiade IPA kelas 6; kemudian Sosial Olimpiade IPS serta Koding/KA pradasar dengan pemeriksaan tumpang tindih. Tiga pengayaan/24 materi belum dibuat. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.
10. Jalur ini pengayaan editorial, bukan mapel Logika wajib nasional tersendiri. Kesulitan belum dikalibrasi pada peserta atau seleksi tertentu. Soal tertulis melengkapi praktik, diskusi, proyek serta penilaian guru; pemeriksaan bukan jaminan bebas kesalahan mutlak atau uji seluruh antarmuka.
''')
p=BASE/'README.md';assert p.read_bytes()==(BACKUP/'enrichment-README.md').read_bytes(),'Concurrent enrichment catalog change.'
p.write_text('''# Bank soal pengayaan kelas 6 SD

1. **Dua mapel, 16 materi/1.600 soal diimpor dan aktif.** Tiap materi 30 mudah, 30 sedang, 40 sulit. Komposisi 790 baru/810 dasar terkurasi dengan ID bersama.
2. [Informatika dan Literasi Digital](informatika-dan-literasi-digital/README.md): delapan materi/800 aktif, 380 baru/420 dasar. [Ringkasan tahap 5](TAHAP-5.md), [riset](RESEARCH-TAHAP-5.md), [audit](AUDIT-TAHAP-5.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-5.json), [verifikasi berkas](VERIFIKASI-TAHAP-5.json).
3. [Logika dan Berpikir Kritis](logika-dan-berpikir-kritis/README.md): delapan materi/800 aktif, 410 baru/390 dasar. [Ringkasan tahap 6](TAHAP-6.md), [riset](RESEARCH-TAHAP-6.md), [audit](AUDIT-TAHAP-6.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-6.json), [verifikasi berkas](VERIFIKASI-TAHAP-6.json).
4. Bersama [jalur inti aplikasi](../../../kelas-06-sd/bank-soal/README.md), kelas 6 memiliki 96 materi/9.600 ID unik aktif; 4.760 baru/4.840 dasar bersama. Angka ini bukan 9.600 soal baru atau klaim seluruh CP nasional sudah tercakup.
5. Tiga pengayaan/24 materi masih belum dibuat: Sains Olimpiade IPA, Sosial Olimpiade IPS serta Koding/KA pradasar. Disarankan mulai Sains Olimpiade IPA. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.
6. Pengayaan mengikuti rancangan tahunan Project Pintar untuk tingkat kelas; bukan daftar mapel wajib SD. Kesulitan editorial belum menjadi kalibrasi peserta atau seleksi lomba tertentu. [Pedoman mutu](../../../PEDOMAN-MUTU-BANK-SOAL.md), [progres bank](../../../bank-soal-progres.md).
''')
p=CORE/'README.md';assert p.read_bytes()==(BACKUP/'core-README.md').read_bytes(),'Concurrent core catalog change.'
s=p.read_text();old='9. **Pengayaan tahap 5:** Informatika dan Literasi Digital, 8 materi/800 aktif (380 baru/420 dasar). Bersama jalur inti: 88 materi/8.800 ID unik aktif.';new='9. **Pengayaan tahap 5–6:** Informatika dan Literasi Digital serta Logika dan Berpikir Kritis, 16 materi/1.600 aktif (790 baru/810 dasar). Bersama jalur inti: 96 materi/9.600 ID unik aktif.';assert old in s;s=s.replace(old,new)
old='1. Logika dan Berpikir Kritis kelas 6 (pengayaan), delapan materi belum dibuat. Setelah itu Sains Olimpiade IPA, Sosial Olimpiade IPS, lalu Koding/KA pradasar dengan pemeriksaan tumpang tindih.';new='1. Sains Olimpiade IPA kelas 6 (pengayaan), delapan materi belum dibuat. Setelah itu Sosial Olimpiade IPS, lalu Koding/KA pradasar dengan pemeriksaan tumpang tindih.';assert old in s;s=s.replace(old,new).replace('Empat pengayaan kelas 6 / 32 materi masih belum dibuat','Tiga pengayaan kelas 6 / 24 materi masih belum dibuat');p.write_text(s)
p=ROOT/'docs/kurikulum/bank-soal-progres.md';before=p.read_bytes();assert b'sd6-stage6-logic-20261125'not in before
addition='''

<!-- sd6-stage6-logic-20261125 -->

## Kelas 6 tahap 6 — Logika dan Berpikir Kritis

1. Selesai 25 November 2026: delapan materi pengayaan/800 soal diimpor dan aktif, tiap materi 30 mudah, 30 sedang, 40 sulit. Komposisi 410 baru/390 dasar terkurasi dengan ID bersama; 320 sulit baru memakai 64 konteks.
2. Kurasi memperjelas tenggat, pecahan setara, larangan pasangan serta duplikasi jawaban. Pilihan yang terlalu dipadatkan diperhalus kembali. Ada 64 cek makna kasus serta 127 cek terarah. Sembilan gambar berbeda pada 14 butir dibuka; hash dan piksel tersimpan cocok.
3. Baca balik 800 isi cocok termasuk opsi, kunci, pembahasan, kelas, mapel, tingkat, status, media dan ID/versi dasar. Isi 8.800 cakupan kelas 6 sebelumnya serta kelas 3/4/5 tetap utuh pada bidang yang diperiksa. Dua berkas importer tidak diubah.
4. Kumulatif kelas 6: sepuluh mapel inti aplikasi dan dua pengayaan, 96 materi/9.600 ID unik aktif; 4.760 baru/4.840 dasar bersama. [Katalog](pengayaan-sd/kelas-06-sd/bank-soal/README.md), [ringkasan](pengayaan-sd/kelas-06-sd/bank-soal/TAHAP-6.md), [riset](pengayaan-sd/kelas-06-sd/bank-soal/RESEARCH-TAHAP-6.md), [audit](pengayaan-sd/kelas-06-sd/bank-soal/AUDIT-TAHAP-6.json), [verifikasi isi](pengayaan-sd/kelas-06-sd/bank-soal/VERIFIKASI-ISI-TAHAP-6.json), [verifikasi berkas](pengayaan-sd/kelas-06-sd/bank-soal/VERIFIKASI-TAHAP-6.json).
5. Berikutnya Sains Olimpiade IPA kelas 6; tiga pengayaan/24 materi masih belum dibuat. Agama/kepercayaan, muatan lokal dan teater tetap dilewati. Jalur logika merupakan pengayaan editorial lintas pelajaran, dengan kesulitan yang belum dikalibrasi pada peserta atau seleksi lomba tertentu.

<!-- /sd6-stage6-logic-20261125 -->
'''
assert before==(BACKUP/'progres.md').read_bytes(),'Concurrent progress document change; reconcile before append.'
assert p.read_bytes()==before;p.write_bytes(before.rstrip()+addition.encode())
print('Stage6 catalogs, research, bounded cumulative edits and additive progress written.')
