"""Write catalogs for this enrichment only; append progress and bound core changes."""
from build import *
import csv
BASE=ROOT/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal';CORE=ROOT/'docs/kurikulum/kelas-06-sd/bank-soal'
assert not(BASE/'VERIFIKASI-TAHAP-5.json').exists(),'Final catalog frozen.'
A=json.loads((BASE/'AUDIT-TAHAP-5.json').read_text());assert A['status']=='complete'and A['exact_database_content_matches']==800
S=SUBJECTS[0];NAME='Informatika dan Literasi Digital'
rows=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
summary=[f'# {NAME} — bank soal kelas 6 SD','',
'1. **Delapan materi, 800 soal diimpor dan aktif.** Tiap materi 30 mudah, 30 sedang, 40 sulit, lengkap dengan kunci dan pembahasan. Empat materi per semester.',
'2. **380 baru dan 420 dasar terkurasi dengan ID bersama.** Isi, ID, versi, urutan opsi, kunci dan penjelasan sumber dipertahankan. Semua 320 sulit baru memakai 64 konteks, lima pertanyaan per konteks.',
'3. Grafik dipetakan ke unit 6, sedangkan kualitas, sampel dan ketidakpastian ke unit 3. Unit 3: 67 baru/33 dasar; unit 6: 73 baru/27 dasar. Enam unit lain masing-masing 40 baru/60 dasar.',
'4. Sebelas gambar berbeda pada 15 soal: delapan baru, tiga dasar. Seluruh media diperiksa bersama konteks; hash dan piksel tersimpan cocok setelah impor.',
f'5. [Kurikulum](../../{S}.md), [riset](../RESEARCH-TAHAP-5.md), [audit](../AUDIT-TAHAP-5.json), [katalog pengayaan](../README.md).',
'6. Pengayaan Project Pintar, bukan Informatika wajib nasional di SD. Kesulitan editorial belum dikalibrasi pada peserta atau seleksi tertentu. Soal tertulis melengkapi diskusi, praktik dan proyek.','', '## Materi','']
for n in range(1,9):
 p=destination(S,n);r=next(r for r in rows if r['folder']==str(p.relative_to(ROOT)));m=next(m for m in A['materials']if m['number']==n)
 summary.append(f'{n}. [Semester {r["semester"]}: {r["materi"]}]({p.name}/README.md) — 100 aktif; {m["new"]} baru/{m["shared"]} dasar bersama.')
 text=[f'# {r["materi"]} — {NAME}, kelas 6 SD','',
 f'1. **Semester {r["semester"]}; aktif.** 100 soal: 30 mudah, 30 sedang, 40 sulit. Seluruh isi cocok pada baca balik setelah impor.',
 f'2. **Komposisi:** {m["new"]} baru dan {m["shared"]} dasar terkurasi memakai ID bersama. Semua 40 sulit baru dalam delapan konteks, lima pertanyaan per konteks.',
 f'3. **Cakupan:** {ALIGNMENT[S][n]}',
 '4. [Soal, kunci dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [CSV impor](impor.csv), [gambar](gambar/), [asal butir](ASAL-BUTIR.json).',
 '5. [Kurasi](KURASI.json), [bukti impor](import-receipt.json), [status pemeriksaan](review.json), [checksum](impor.csv.sha256).',
 f'6. [Kurikulum](../../../{S}.md), [riset](../../RESEARCH-TAHAP-5.md), [ringkasan tahap](../../TAHAP-5.md), [katalog mapel](../README.md).',
 '7. Jalur pengayaan editorial, bukan daftar bab wajib pemerintah. Kesulitan belum dikalibrasi pada peserta atau seleksi tertentu; praktik dan pendampingan tetap diperlukan.','']
 (p/'README.md').write_text('\n'.join(text))
(BASE/S/'README.md').write_text('\n'.join(summary)+'\n')
notes=json.loads((HERE/'RESEARCH-NOTES.json').read_text());(BASE/'RESEARCH-NOTES-TAHAP-5.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2)+'\n')
research=['# Riset kelas 6 — Informatika dan Literasi Digital','',
'1. Kurikulum pengayaan Project Pintar dibaca sebelum penulisan; sumber primer ditelaah sebelum menyusun kasus. Pemeriksaan 24 November 2026. Delapan unit dibagi empat per semester.',
'2. Struktur SD kelas VI pada Permendikdasmen 13/2025 tidak mencantumkan Informatika sebagai mapel wajib tersendiri. CP 046/H/KR/2025 menjelaskan CP Informatika Fase A/B/C tidak ditetapkan; berpikir komputasional dan literasi digital diintegrasikan pada pembelajaran SD. Koding/KA Fase C memberi rujukan literasi digital pradasar. Delapan unit ini tetap pengayaan editorial, bukan CP Informatika nasional Fase C tersendiri.',
'3. Tingkat kelas dijaga melalui dataset kecil, perintah yang dijelaskan, jaringan sederhana dan keputusan berbukti. Tidak memakai konfigurasi teknis, pemrograman lanjutan, akun pribadi atau rahasia nyata sebagai prasyarat.',
'4. Cakupan: komponen serta aliran data; pencarian dan asal bukti; kualitas dan ketidakpastian; jaringan/identitas/izin; respons insiden dengan pendamping; grafik dan narasi jujur; karya yang dapat diakses serta sesuai ketentuan penggunaan; proyek lintas pelajaran.',
'5. Komposisi 380 baru/420 dasar bersama. Dari kelas 5: unit sistem→1; pencarian→2; kualitas/sampel unit data→3; jaringan→4; keamanan→5; grafik unit data→6; karya/atribusi→7; berkas/kolaborasi→8 sebagai prasyarat pengelolaan proyek. Unit 3 mempunyai 27 dasar baru dan 40 sulit baru; unit 6 mempunyai 33 dasar baru dan 40 sulit baru. Enam unit lain masing-masing 40 baru dan 60 dasar bersama.',
'6. Seluruh 320 sulit baru dalam 64 konteks, lima pertanyaan per konteks. Pertanyaan menguji unsur berbeda pada kasus bersama; bukan 320 cerita terpisah dan bukan klaim 800 soal baru.','', '## Sumber primer yang dibaca','']
for i,(key,r)in enumerate(notes['official_documents'].items(),1):research.append(f'{i}. [Dokumen resmi {key}]({r["url"]}). {r["read_scope"]} Hash unduhan dan ukuran dicatat pada JSON sumber.')
for i,r in enumerate(notes['primary_sources_read'],3):research.append(f'{i}. [{r["url"].split("/")[2]}]({r["url"]}). {r["read_scope"]} Penggunaan: {r["applied"]}')
research+=['','## Kurasi dan batas bukti','',
'1. Naskah baru, kunci, pengecoh dan penjelasan ditinjau ulang. Sebanyak 188 pilihan benar diringkas setelah dominasi jawaban terpanjang ditemukan. Pada ekspor akhir, 106 dari 380 pilihan benar baru paling panjang sendiri, 65 paling pendek sendiri; panjang bukan dasar penetapan kebenaran atau kalibrasi kesulitan.',
'2. Dua puluh tujuh dasar grafik yang semula masuk kualitas data dipindahkan ke visualisasi; diganti 27 dasar kualitas data baru. ID tidak dihitung pada dua unit. Alternatif akses video juga diperjelas agar mencakup ucapan, bunyi penanda, dan gerak penting.',
'3. Ada 64 pemeriksaan makna awal kasus dan 68 cek perhitungan, hubungan, aturan atau dasar terarah. Pemeriksaan otomatis mengikat seluruh 800 prompt/opsi/kunci/penjelasan ke sumber setelah pengacakan. Ini melengkapi pembacaan, bukan penggantinya.',
'4. Seluruh 11 gambar berbeda dibuka bersama soal, termasuk tiga gambar dasar pada tujuh butir. Delapan gambar baru menampilkan masukan kasus; draf sumbu batang terpotong sengaja menjadi bahan kritik, bukan contoh grafik yang disarankan.',
'5. Dasar terkurasi diperiksa pemetaannya serta diikat persis ke ID, versi, urutan opsi, kunci dan penjelasan sumber. Pembacaan ulang sumber dilakukan terarah; tidak mengklaim kurasi manual penuh baru seluruh opsi 420 dasar.',
'6. Dua halaman CISA tidak terbuka karena 403; tidak diklaim telah dibaca. Sumber NCSC yang terbuka dipakai untuk prinsip keselamatan. Saluran pelaporan luar negeri tidak diadopsi sebagai prosedur sekolah Indonesia.',
'7. Ketentuan izin dan perilaku layanan dinyatakan dalam kasus. Tidak menggeneralisasi izin sekolah, menjamin sandi/dua langkah tanpa risiko, atau menyamakan semua grafik dengan sumbu wajib nol. Kegiatan tetap didampingi serta tersedia sebagai simulasi tanpa akun nyata.',
'8. [Catatan sumber/hash](RESEARCH-NOTES-TAHAP-5.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-5.json), [preflight](PREFLIGHT-TAHAP-5.json), [audit](AUDIT-TAHAP-5.json), [verifikasi berkas](VERIFIKASI-TAHAP-5.json).','']
(BASE/'RESEARCH-TAHAP-5.md').write_text('\n'.join(research))
(BASE/'TAHAP-5.md').write_text('''# Kelas 6 tahap 5 — Informatika dan Literasi Digital

1. Selesai 24 November 2026: delapan materi pengayaan/800 soal diimpor dan aktif. Tiap materi 100 soal dengan 30 mudah, 30 sedang, 40 sulit, kunci dan pembahasan.
2. Komposisi 380 baru dan 420 dasar terkurasi dengan ID bersama. Unit kualitas data 67 baru/33 dasar; visualisasi 73 baru/27 dasar; enam unit lain masing-masing 40 baru/60 dasar. Semua 320 sulit baru memakai 64 konteks.
3. Kurasi meringkas 188 pilihan benar, memperjelas alternatif akses video dan memindahkan 27 dasar grafik ke unit yang tepat. Ada 64 cek makna kasus dan 68 cek penalaran/perhitungan/aturan terarah. Tidak mengklaim semua 800 soal baru atau kalibrasi olimpiade formal.
4. Sebelas gambar berbeda pada 15 butir diperiksa bersama konteks: delapan baru dan tiga dasar. Hash serta piksel sumber/tersimpan cocok.
5. Seluruh delapan paket lolos preflight sebelum apply. Baca balik 800 isi cocok: prompt, empat opsi berurutan, kunci, pembahasan, mapel, kelas, tingkat, status, media serta ID/versi dasar.
6. Importer diperluas secara terbatas untuk jalur pengayaan kelas 6. Dua pola menerima/menolak 29 variasi kelas dengan hasil sesuai; lima jalur tidak sah ditolak. Pemeriksaan native satu paket inti kelas 6 dan satu pengayaan kelas 5 tetap siap dengan 100 butir bersama, tanpa impor ulang keduanya.
7. Isi 8.000 soal kelas 6 sebelumnya, 11.200 cakupan kelas 3, 11.200 kelas 4 serta 12.322 kelas 5 tetap utuh pada bidang yang diperiksa. Hanya delapan baris progres materi ini diaktifkan; seluruh laporan kelas 6 tahap 1–4 dipertahankan.
8. Kelas 6 kini 10 mapel inti aplikasi/80 materi/8.000 soal, ditambah satu pengayaan/8 materi/800 soal. Total 88 materi/8.800 ID unik aktif; 4.350 baru dan 4.450 dasar bersama secara kumulatif.
9. [Katalog mapel](informatika-dan-literasi-digital/README.md), [katalog pengayaan](README.md), [katalog inti](../../../kelas-06-sd/bank-soal/README.md), [riset](RESEARCH-TAHAP-5.md), [audit](AUDIT-TAHAP-5.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-5.json), [verifikasi berkas](VERIFIKASI-TAHAP-5.json), [preflight](PREFLIGHT-TAHAP-5.json).
10. Berikutnya Logika dan Berpikir Kritis kelas 6; kemudian Sains Olimpiade IPA, Sosial Olimpiade IPS, serta Koding/KA pradasar dengan pemeriksaan tumpang tindih. Empat pengayaan/32 materi belum dibuat. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.
11. Informatika SD ini pengayaan editorial, bukan mata pelajaran wajib nasional tersendiri. Kesulitan belum dikalibrasi peserta atau seleksi tertentu. Latihan tertulis melengkapi praktik, diskusi, proyek dan penilaian guru; hasil pemeriksaan bukan jaminan bebas kesalahan mutlak atau uji seluruh antarmuka.
''')
(BASE/'README.md').write_text('''# Bank soal pengayaan kelas 6 SD

1. **Satu mapel, delapan materi/800 soal diimpor dan aktif.** Setiap materi 30 mudah, 30 sedang, 40 sulit. Komposisi 380 baru/420 dasar terkurasi dengan ID bersama.
2. [Informatika dan Literasi Digital](informatika-dan-literasi-digital/README.md): delapan materi/800 aktif. [Ringkasan tahap 5](TAHAP-5.md), [riset](RESEARCH-TAHAP-5.md), [audit](AUDIT-TAHAP-5.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-5.json), [verifikasi berkas](VERIFIKASI-TAHAP-5.json).
3. Bersama [jalur inti aplikasi](../../../kelas-06-sd/bank-soal/README.md), kelas 6 memiliki 88 materi/8.800 ID unik aktif; 4.350 baru/4.450 dasar bersama. Angka ini bukan 8.800 soal baru atau klaim seluruh CP nasional sudah tercakup.
4. Empat pengayaan/32 materi masih belum dibuat: Logika dan Berpikir Kritis, Sains Olimpiade IPA, Sosial Olimpiade IPS, serta Koding/KA pradasar. Disarankan mulai Logika dan Berpikir Kritis. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.
5. Pengayaan mengikuti rancangan tahunan Project Pintar untuk tingkat kelas; bukan daftar mapel wajib SD. Kesulitan editorial belum menjadi kalibrasi peserta atau seleksi lomba tertentu. [Pedoman mutu](../../../PEDOMAN-MUTU-BANK-SOAL.md), [progres bank](../../../bank-soal-progres.md).
''')
p=CORE/'README.md';assert p.read_bytes()==(BACKUP/'core-README.md').read_bytes(),'Concurrent core catalog change; reconcile bounded edits.'
t=p.read_text().replace('Empat tahap selesai:','Empat tahap inti selesai:')
anchor='8. Kesulitan editorial belum menjadi kalibrasi peserta atau standar seleksi tertentu. Urutan tahunan aplikasi mengembangkan Fase C dan melengkapi praktik. [Pedoman mutu](../../PEDOMAN-MUTU-BANK-SOAL.md).'
assert anchor in t;t=t.replace(anchor,anchor+'\n9. **Pengayaan tahap 5:** Informatika dan Literasi Digital, 8 materi/800 aktif (380 baru/420 dasar). Bersama jalur inti: 88 materi/8.800 ID unik aktif. [Katalog pengayaan](../../pengayaan-sd/kelas-06-sd/bank-soal/README.md).')
a='1. Informatika dan Literasi Digital kelas 6 (pengayaan), delapan materi yang masih kosong. Setelah itu Logika dan Berpikir Kritis, Sains Olimpiade IPA, Sosial Olimpiade IPS, lalu Koding/KA pradasar dengan pemeriksaan tumpang tindih.'
b='1. Logika dan Berpikir Kritis kelas 6 (pengayaan), delapan materi belum dibuat. Setelah itu Sains Olimpiade IPA, Sosial Olimpiade IPS, lalu Koding/KA pradasar dengan pemeriksaan tumpang tindih.';assert a in t;t=t.replace(a,b).replace('Lima pengayaan kelas 6 / 40 materi masih belum dibuat','Empat pengayaan kelas 6 / 32 materi masih belum dibuat');p.write_text(t)
p=ROOT/'docs/kurikulum/bank-soal-progres.md';before=p.read_bytes();assert b'sd6-stage5-digital-20261124'not in before
addition='''

<!-- sd6-stage5-digital-20261124 -->

## Kelas 6 tahap 5 — Informatika dan Literasi Digital

1. Selesai 24 November 2026: delapan materi pengayaan/800 soal diimpor dan aktif; tiap materi 30 mudah, 30 sedang, 40 sulit. Ada 380 baru/420 dasar terkurasi dengan ID bersama; seluruh 320 sulit baru memakai 64 konteks.
2. Kurasi memperbaiki dominasi jawaban panjang, pemetaan 27 dasar grafik ke visualisasi, dan uraian akses video. Ada 64 cek makna kasus dan 68 cek terarah. Sebelas gambar berbeda pada 15 butir diperiksa; piksel sumber/tersimpan cocok.
3. Seluruh 800 isi cocok setelah impor, termasuk opsi, kunci, pembahasan, kelas, mapel, status, tingkat, media, serta ID/versi dasar. Isi 8.000 soal kelas 6 sebelumnya dan cakupan kelas 3/4/5 tetap utuh pada bidang yang diperiksa. Importer mendapat dukungan terbatas untuk pengayaan kelas 6 dengan pemeriksaan jalur baru dan lama.
4. Kumulatif kelas 6: 10 mapel inti aplikasi dan satu pengayaan, 88 materi/8.800 ID unik aktif; 4.350 baru/4.450 dasar bersama. [Katalog](pengayaan-sd/kelas-06-sd/bank-soal/README.md), [ringkasan](pengayaan-sd/kelas-06-sd/bank-soal/TAHAP-5.md), [riset](pengayaan-sd/kelas-06-sd/bank-soal/RESEARCH-TAHAP-5.md), [audit](pengayaan-sd/kelas-06-sd/bank-soal/AUDIT-TAHAP-5.json), [verifikasi isi](pengayaan-sd/kelas-06-sd/bank-soal/VERIFIKASI-ISI-TAHAP-5.json), [verifikasi berkas](pengayaan-sd/kelas-06-sd/bank-soal/VERIFIKASI-TAHAP-5.json).
5. Berikutnya Logika dan Berpikir Kritis kelas 6; empat pengayaan/32 materi masih belum dibuat. Agama/kepercayaan, muatan lokal dan teater tetap dilewati. Kesulitan editorial belum dikalibrasi pada peserta atau seleksi tertentu; jalur ini bukan Informatika wajib nasional SD.

<!-- /sd6-stage5-digital-20261124 -->
'''
assert p.read_bytes()==before;p.write_bytes(before.rstrip()+addition.encode())
(BASE/'IMPORTER-CHECK-TAHAP-5.json').write_text((HERE/'IMPORTER-CHECK.json').read_text())
print('Stage5 catalogs, research, scoped core catalog update and additive progress written.')
