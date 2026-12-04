"""Document the reviewed science stage and only bounded cumulative catalog changes."""
from build import *
import csv
BASE=ROOT/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal';CORE=ROOT/'docs/kurikulum/kelas-06-sd/bank-soal'
assert not(BASE/'VERIFIKASI-TAHAP-7.json').exists(),'Final catalog frozen.'
A=json.loads((BASE/'AUDIT-TAHAP-7.json').read_text());assert A['status']=='complete'and A['exact_database_content_matches']==800
R=json.loads((HERE/'CONTENT-REVIEW.json').read_text());S=SUBJECTS[0];NAME='Pengayaan Sains dan Persiapan Olimpiade IPA'
rows=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
summary=[f'# {NAME} — bank soal kelas 6 SD','',
'1. **Delapan materi/800 soal diimpor dan aktif.** Tiap materi 30 mudah, 30 sedang, 40 sulit, lengkap kunci dan pembahasan. Materi 1–4 semester satu; 5–8 semester dua.',
'2. **530 baru dan 270 dasar terkurasi dengan ID bersama.** Isi, ID, versi, opsi, kunci serta pembahasan sumber tetap. Semua 320 sulit baru memakai 64 konteks, lima pertanyaan per konteks.',
'3. Listrik/magnet, tata surya serta investigasi lintas konsep seluruhnya baru. Energi berisi70baru/30dasar, termasuk30dasar sumber daya/efisiensi baru. Empat materi lain masing-masing40baru/60dasar. Sebanyak30dasar energi yang telah dipakai pada IPAS kelas6 dikeluarkan agar tidak menjadi pengulangan dalam kelas yang sama.',
'4. Dua belas gambar berbeda pada14soal: delapan baru, empat dasar. Gambar dibuka bersama soal; media tersimpan cocok hash serta pikselnya dengan sumber.',
f'5. [Kurikulum](../../{S}.md), [riset](../RESEARCH-TAHAP-7.md), [audit](../AUDIT-TAHAP-7.json), [katalog pengayaan](../README.md).',
'6. Silabus resmi OSN SD2026 dibaca sebagai rujukan cakupan. Delapan unit ini melengkapi IPAS dan hanya sebagian cakupan silabus, bukan klaim kalibrasi peserta/seleksi. Praktik aman, diskusi, proyek serta penilaian guru tetap diperlukan.','','## Materi','']
for n in range(1,9):
 p=destination(S,n);r=next(r for r in rows if r['folder']==str(p.relative_to(ROOT)));m=next(m for m in A['materials']if m['number']==n)
 summary.append(f'{n}. [Semester {r["semester"]}: {r["materi"]}]({p.name}/README.md) —100aktif; {m["new"]}baru/{m["shared"]}dasar bersama.')
 text=[f'# {r["materi"]} — {NAME}, kelas 6 SD','',
 f'1. **Semester {r["semester"]}; aktif.** 100soal:30mudah,30sedang,40sulit. Seluruh isi cocok pada baca balik sesudah impor.',
 f'2. **Komposisi:** {m["new"]}baru dan{m["shared"]}dasar terkurasi dengan ID bersama. Seluruh40sulit baru dalam8konteks, lima pertanyaan per konteks.',
 f'3. **Cakupan:** {ALIGNMENT[S][n]}',
 '4. [Soal, kunci dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [CSV impor](impor.csv), [gambar](gambar/), [asal butir](ASAL-BUTIR.json).',
 '5. [Kurasi](KURASI.json), [bukti impor](import-receipt.json), [status pemeriksaan](review.json), [checksum](impor.csv.sha256).',
 f'6. [Kurikulum](../../../{S}.md), [riset](../../RESEARCH-TAHAP-7.md), [ringkasan tahap](../../TAHAP-7.md), [katalog mapel](../README.md).',
 '7. Pengayaan editorial melengkapi IPAS. Kesulitan belum dikalibrasi pada peserta atau seleksi tertentu. Data kasus bukan diagnosis, target aktivitas atau ambang universal; gunakan simulasi/data serta pendampingan sesuai konteks.','']
 (p/'README.md').write_text('\n'.join(text))
(BASE/S/'README.md').write_text('\n'.join(summary)+'\n')
notes=json.loads((HERE/'RESEARCH-NOTES.json').read_text());(BASE/'RESEARCH-NOTES-TAHAP-7.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2)+'\n')
research=['# Riset kelas 6 — pengayaan Sains Olimpiade IPA','',
'1. Kurikulum pengayaan Project Pintar, pedoman mutu dan progres dibaca sebelum penyusunan. Sumber primer diperiksa26November2026sebelum menulis kasus. Delapan unit tahunan dibagi empat per semester.',
'2. Struktur kelasVI pada Permendikdasmen13/2025memuat IPAS, bukan mata pelajaran Sains Olimpiade tersendiri. CP serta panduan IPAS FaseC menjadi rujukan sistem organ, ekosistem, penghematan energi/iklim, tata surya dan keterampilan proses. Materi listrik, sifat bahan serta perluasan lain dipetakan sebagai pengayaan, bukan mengklaim seluruhnya bab wajib terpisah kelas6.',
'3. Surat Puspresnas24Mei2026nomor0919/B/H3/PN.00/2026butir4menautkan microsite silabus. Dari halaman itu diperoleh dua PDF: satu SMP yang dikeluarkan dari rujukan jenjang, satu SD2026 yang dibaca pada bagian IPA. Silabus SD meliputi metode, mekanisme organisme, ekologi, wujud, listrik/magnet, kalor, energi, bumi/tata surya serta perluasan lain. Paket8unit mengikuti rancangan aplikasi dan tidak mengklaim menutup seluruh silabus atau kalibrasi lomba.',
'4. Dasar kelas5 unit1/2/3/5 masing-masing60butir dipetakan sebagai prasyarat metode, tubuh, ekosistem dan materi. Unit7 hanya30dasar yang belum dipakai di kelas6. Tiga puluh lainnya sudah masuk IPAS kelas6 sehingga dikeluarkan, diganti30dasar sumber daya/efisiensi baru. Unit4/6/8semuanya baru. Total530baru/270dasar bersama, dengan ID, isi serta versi dasar dipertahankan.',
'5. NASA/NWS dipakai untuk fase, gerhana, skala dan musim. EIA untuk lintasan lengkap, kutub magnet, alur energi serta beda efisiensi/pengurangan pemakaian. NIH untuk fungsi organ serta pengaturan air; angka klinis tidak dijadikan target anak. NOAA untuk jejaring, dampak tak langsung dan respons lingkungan yang tidak seragam. ACS untuk batas sistem massa, pelarutan serta perubahan wujud.',
'6. Seluruh data angka, kriteria, gambar serta kasus baru disusun sendiri. Periode fase28hari merupakan asumsi latihan, bukan kalender astronomi presisi. Batas kadar garam, oksigen, suhu tanaman serta kebutuhan energi hanya berlaku pada model yang dinyatakan. Percobaan fisik menggunakan simulasi/data atau demonstrasi aman, tanpa menatap Matahari, stopkontak, konsumsi sampel atau pembebanan tubuh.','','## Sumber primer yang dibaca','']
for i,(key,r)in enumerate(notes['official_documents'].items(),1):research.append(f'{i}. [Dokumen {key}]({r["url"]}). {r["read_scope"]} Hash dan ukuran unduhan tersedia di JSON sumber.')
research.append(f'6. [Surat resmi penunjuk silabus]({notes["official_discovery"]["letter"]}), [microsite resmi]({notes["official_discovery"]["microsite"]}). Laman event tidak memberi tautan terbaca; tujuan PDF ditemukan pada data halaman microsite yang ditunjuk surat.')
for i,r in enumerate(notes['primary_sources_read'],7):research.append(f'{i}. [{r["url"].split("/")[2]}]({r["url"]}). {r["read_scope"]} Penggunaan: {r["applied"]}')
research+=['','## Temuan kurasi dan bukti','',
'1. Pengulangan30dasar energi dicegah sebelum ekspor. Rujukan gambar yang tidak disertakan di satu soal rotasi dihapus; poros diperjelas sebagai garis khayal. Spasi angka/satuan dan kode kelompok dirapikan.',
'2. Sebanyak210pilihan benar yang bertele-tele diringkas secara eksplisit, dibaca kembali bersama konteks dan opsi lain. Pada hasil akhir98dari530jawaban benar baru paling panjang sendiri dan96paling pendek sendiri; panjang tidak dijadikan bukti kalibrasi. Ungkapan dua bahan sama-sama menghantar dibedakan dari nilai konduktivitas sama, dan kemiringan belahan diperjelas sebagai sudut, bukan jarak.',
f'3. Ada{len(R["targeted_semantic_checks"])}cek makna awal kasus dan{len(R["independent_computational_checks"])}cek model/perhitungan/dasar terarah. Pemeriksaan terpisah menghitung neraca massa/air/energi, batas alat, faktor percobaan, kerapatan, kelayakan habitat, topologi sakelar, ruang posisi serta skala, siklus alat dan pasokan menurut waktu.',
'4. Semua800prompt, opsi, kunci, pembahasan, kelas, mapel serta tingkat pada ekspor diikat ke naskah atau sumber terbit. Pemetaan270dasar dibaca ulang secara terarah terutama ukuran, fisiologi, jejaring, massa dan6butir bergambar. Tidak diklaim kurasi manual baru seluruh opsi270dasar.',
'5. Seluruh12gambar berbeda dibuka bersama soal:8baru dan4dasar. Diagram rangkaian diperbaiki jaraknya agar baterai tidak tampak bertumpuk dengan sakelar. Pada14referensi, hash dan piksel tersimpan cocok dengan sumber sesudah impor.',
'6. Seluruh8paket lolos pemeriksaan native sebelum apply. Baca balik800isi cocok, termasuk urutan opsi, kunci, pembahasan, mapel, kelas, status, tingkat, media serta ID/versi dasar. Importer tidak diubah pada tahap ini.',
'7. Pemeriksaan isi serta berkas melengkapi pembacaan, bukan bukti bebas kesalahan mutlak atau seluruh antarmuka teruji. [Sumber/hash](RESEARCH-NOTES-TAHAP-7.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-7.json), [preflight](PREFLIGHT-TAHAP-7.json), [audit](AUDIT-TAHAP-7.json), [verifikasi berkas](VERIFIKASI-TAHAP-7.json).','']
(BASE/'RESEARCH-TAHAP-7.md').write_text('\n'.join(research))
(BASE/'TAHAP-7.md').write_text('''# Kelas 6 tahap 7 — pengayaan Sains Olimpiade IPA

1. Selesai26November2026:8materi/800soal diimpor dan aktif. Tiap materi100soal:30mudah,30sedang,40sulit, kunci dan pembahasan.
2. Komposisi530baru/270dasar terkurasi bersama. Metode, tubuh, ekosistem dan materi masing-masing40baru/60dasar. Energi70baru/30dasar; listrik/magnet, tata surya dan investigasi seluruhnya baru. Semua320sulit baru memakai64konteks, lima pertanyaan per konteks.
3. Tiga puluh dasar energi yang telah masuk IPAS kelas6dikeluarkan dan diganti30dasar sumber daya/efisiensi baru. Kurasi merapikan angka/satuan, poros, rujukan gambar, makna hantaran serta kemiringan. Sebanyak210pilihan benar diringkas. Ada64cek makna kasus serta152cek perhitungan/model/dasar terarah.
4. Dua belas gambar berbeda pada14butir dibuka dan diperiksa:8baru,4dasar. Gambar rangkaian diberi jarak agar sakelar dan baterai jelas. Semua hash serta piksel sumber/tersimpan cocok.
5. Delapan paket lolos preflight sebelum apply. Baca balik800isi cocok:prompt,4opsi berurutan, kunci, pembahasan, mapel, kelas, tingkat, status, media serta ID/versi dasar. Dua berkas importer tetap persis seperti keadaan awal.
6. Isi9.600cakupan kelas6sebelumnya,11.200kelas3,11.200kelas4serta12.322kelas5tetap utuh pada bidang yang diperiksa;47draft kelas5tetap draft. Hanya8baris progres sains diaktifkan dan laporan tahap1–6dipertahankan.
7. Kumulatif kelas6:10mapel inti aplikasi/80materi/8.000soal ditambah3pengayaan/24materi/2.400soal. Total104materi/10.400ID unik aktif,5.290baru/5.110dasar bersama. Pengayaan saja1.320baru/1.080dasar.
8. [Katalog mapel](pengayaan-sains-olimpiade-ipa/README.md), [katalog pengayaan](README.md), [katalog inti](../../../kelas-06-sd/bank-soal/README.md), [riset](RESEARCH-TAHAP-7.md), [audit](AUDIT-TAHAP-7.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-7.json), [verifikasi berkas](VERIFIKASI-TAHAP-7.json), [preflight](PREFLIGHT-TAHAP-7.json).
9. Berikutnya pengayaan Sosial Olimpiade IPS kelas6; kemudian Koding/KA pradasar dengan pemeriksaan tumpang tindih terhadap KKA pilihan. Dua pengayaan/16materi belum dibuat. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.
10. Sains Olimpiade merupakan pengayaan yang melengkapi IPAS. Silabus resmi OSNSD2026dibaca untuk cakupan, bukan bukti kesulitan terkalibrasi. Delapan unit bukan seluruh silabus. Data rekaan bukan diagnosis atau ambang alam universal; praktik aman, diskusi dan penilaian guru tetap diperlukan.
''')
p=BASE/'README.md';assert p.read_bytes()==(BACKUP/'enrichment-README.md').read_bytes(),'Concurrent enrichment catalog change.'
p.write_text('''# Bank soal pengayaan kelas 6 SD

1. **Tiga mapel,24materi/2.400soal diimpor dan aktif.** Tiap materi30mudah,30sedang,40sulit. Komposisi1.320baru/1.080dasar terkurasi dengan ID bersama.
2. [Informatika dan Literasi Digital](informatika-dan-literasi-digital/README.md):8materi/800aktif,380baru/420dasar. [Ringkasan tahap5](TAHAP-5.md), [riset](RESEARCH-TAHAP-5.md), [audit](AUDIT-TAHAP-5.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-5.json), [verifikasi berkas](VERIFIKASI-TAHAP-5.json).
3. [Logika dan Berpikir Kritis](logika-dan-berpikir-kritis/README.md):8materi/800aktif,410baru/390dasar. [Ringkasan tahap6](TAHAP-6.md), [riset](RESEARCH-TAHAP-6.md), [audit](AUDIT-TAHAP-6.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-6.json), [verifikasi berkas](VERIFIKASI-TAHAP-6.json).
4. [Pengayaan Sains Olimpiade IPA](pengayaan-sains-olimpiade-ipa/README.md):8materi/800aktif,530baru/270dasar. [Ringkasan tahap7](TAHAP-7.md), [riset](RESEARCH-TAHAP-7.md), [audit](AUDIT-TAHAP-7.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-7.json), [verifikasi berkas](VERIFIKASI-TAHAP-7.json).
5. Bersama [jalur inti aplikasi](../../../kelas-06-sd/bank-soal/README.md), kelas6memiliki104materi/10.400ID unik aktif;5.290baru/5.110dasar bersama. Angka ini bukan10.400soal baru atau klaim seluruh CP/silabus nasional telah tercakup.
6. Dua pengayaan/16materi belum dibuat:Sosial Olimpiade IPS dan Koding/KA pradasar. Disarankan mulai Sosial Olimpiade IPS. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.
7. Pengayaan mengikuti rancangan tahunan Project Pintar, bukan daftar mapel wajib SD. Kesulitan editorial belum menjadi kalibrasi peserta atau seleksi tertentu. [Pedoman mutu](../../../PEDOMAN-MUTU-BANK-SOAL.md), [progres bank](../../../bank-soal-progres.md).
''')
p=CORE/'README.md';assert p.read_bytes()==(BACKUP/'core-README.md').read_bytes(),'Concurrent core catalog change.'
s=p.read_text();old='9. **Pengayaan tahap 5–6:** Informatika dan Literasi Digital serta Logika dan Berpikir Kritis, 16 materi/1.600 aktif (790 baru/810 dasar). Bersama jalur inti: 96 materi/9.600 ID unik aktif.';new='9. **Pengayaan tahap 5–7:** Informatika dan Literasi Digital, Logika dan Berpikir Kritis serta Sains Olimpiade IPA,24materi/2.400aktif (1.320baru/1.080dasar). Bersama jalur inti:104materi/10.400ID unik aktif.';assert old in s;s=s.replace(old,new)
old='1. Sains Olimpiade IPA kelas 6 (pengayaan), delapan materi belum dibuat. Setelah itu Sosial Olimpiade IPS, lalu Koding/KA pradasar dengan pemeriksaan tumpang tindih.';new='1. Sosial Olimpiade IPS kelas6(pengayaan), delapan materi belum dibuat. Setelah itu Koding/KA pradasar dengan pemeriksaan tumpang tindih.';assert old in s;s=s.replace(old,new).replace('Tiga pengayaan kelas 6 / 24 materi masih belum dibuat','Dua pengayaan kelas 6 / 16 materi masih belum dibuat');p.write_text(s)
p=ROOT/'docs/kurikulum/bank-soal-progres.md';before=p.read_bytes();assert b'sd6-stage7-science-20261126'not in before
addition='''

<!-- sd6-stage7-science-20261126 -->

## Kelas 6 tahap 7 — pengayaan Sains Olimpiade IPA

1. Selesai26November2026:8materi/800soal diimpor dan aktif; tiap materi30mudah,30sedang,40sulit. Ada530baru/270dasar bersama. Seluruh320sulit baru memakai64konteks;30dasar energi yang sudah masuk IPAS kelas6dikeluarkan lalu diganti dasar sumber daya/efisiensi baru.
2. Sumber primer serta silabus resmi OSNSD2026dibaca untuk cakupan; kesulitan belum dikalibrasi pada peserta/seleksi. Kurasi mencakup64cek makna dan152cek terarah, perbaikan bahasa serta gambar. Dua belas gambar berbeda pada14butir dibuka, hash serta piksel sumber/tersimpan cocok.
3. Baca balik800isi cocok termasuk opsi, kunci, penjelasan, kelas, mapel, tingkat, status, media serta ID/versi dasar. Isi9.600cakupan kelas6sebelumnya serta kelas3/4/5tetap utuh pada bidang yang diperiksa. Importer tidak diubah.
4. Kumulatif kelas6:10mapel inti aplikasi dan3pengayaan,104materi/10.400ID unik aktif;5.290baru/5.110dasar bersama. [Katalog](pengayaan-sd/kelas-06-sd/bank-soal/README.md), [ringkasan](pengayaan-sd/kelas-06-sd/bank-soal/TAHAP-7.md), [riset](pengayaan-sd/kelas-06-sd/bank-soal/RESEARCH-TAHAP-7.md), [audit](pengayaan-sd/kelas-06-sd/bank-soal/AUDIT-TAHAP-7.json), [verifikasi isi](pengayaan-sd/kelas-06-sd/bank-soal/VERIFIKASI-ISI-TAHAP-7.json), [verifikasi berkas](pengayaan-sd/kelas-06-sd/bank-soal/VERIFIKASI-TAHAP-7.json).
5. Berikutnya Sosial Olimpiade IPS kelas6; dua pengayaan/16materi belum dibuat. Agama/kepercayaan, muatan lokal dan teater tetap dilewati. Jalur sains melengkapi IPAS dan tidak mengklaim seluruh silabusOSNatau bebas kesalahan mutlak.

<!-- /sd6-stage7-science-20261126 -->
'''
assert before==(BACKUP/'progres.md').read_bytes(),'Concurrent progress document change; reconcile before append.'
assert p.read_bytes()==before;p.write_bytes(before.rstrip()+addition.encode())
# Add spaces to new prose only, preserving URLs/filenames and frozen historical text.
import re
newpaths=[BASE/S/'README.md',*(destination(S,n)/'README.md'for n in range(1,9)),BASE/'README.md',BASE/'RESEARCH-TAHAP-7.md',BASE/'TAHAP-7.md']
def prose_spacing(t):
 parts=re.split(r'(\]\([^)]+\)|<!--.*?-->|0919/B/H3/PN\.00/2026)',t,flags=re.S)
 for i in range(0,len(parts),2):
  x=parts[i].replace('OSNatau','OSN atau').replace('kelasVI','kelas VI').replace('FaseC','Fase C').replace('OSNSD','OSN SD').replace('silabusOSN','silabus OSN').replace('26November','26 November');x=re.sub(r'(?<=[0-9])(?=[A-Za-z])',' ',x);x=re.sub(r'(?<=[A-Za-z])(?=[0-9])',' ',x);x=re.sub(r'(?<=\d)(?=[A-Za-z])',' ',x);x=re.sub(r',(?=\d)',', ',x);x=re.sub(r'([:;])(?=[A-Za-z0-9])',r'\1 ',x);x=x.replace(' —100',' — 100');parts[i]=x
 return''.join(parts)
for p in newpaths:p.write_text(prose_spacing(p.read_text()))
# Only the new bounded item/paragraphs of shared documents are normalized.
p=CORE/'README.md';s=p.read_text();s='\n'.join(prose_spacing(line)if line.startswith('9. **Pengayaan tahap 5–7:')else line for line in s.split('\n'));s=s.replace('Sosial Olimpiade IPS kelas6(pengayaan)','Sosial Olimpiade IPS kelas 6 (pengayaan)');p.write_text(s)
p=ROOT/'docs/kurikulum/bank-soal-progres.md';s=p.read_bytes();tail=s[len(before.rstrip()):].decode();p.write_bytes(before.rstrip()+prose_spacing(tail).encode())
print('Stage7 catalogs, research, bounded cumulative edits and additive progress written.')
