"""Publish readable catalogs after exact database verification; preserve prior stage reports."""
from build import *
import csv
BASE=ROOT/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal';CORE=ROOT/'docs/kurikulum/kelas-06-sd/bank-soal'
assert not(BASE/'VERIFIKASI-TAHAP-8.json').exists(),'Final catalog frozen'
A=json.loads((BASE/'AUDIT-TAHAP-8.json').read_text());assert A['status']=='complete'and A['exact_database_content_matches']==800
R=json.loads((HERE/'CONTENT-REVIEW.json').read_text());S=SUBJECTS[0];NAME='Pengayaan Sosial dan Persiapan Olimpiade IPS'
rows=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
summary=[f'# {NAME} — bank soal kelas 6 SD','',
'1. **Delapan materi/800 soal diimpor dan aktif.** Tiap materi berisi 30 mudah, 30 sedang dan 40 sulit, lengkap kunci serta pembahasan. Materi 1–4 semester satu; 5–8 semester dua.',
'2. **500 baru dan 300 dasar terkurasi dengan ID bersama.** Isi, versi, opsi, kunci dan pembahasan sumber dipertahankan. Semua 320 sulit baru memakai 64 konteks, lima pertanyaan per konteks.',
'3. Kependudukan, warisan budaya dan data sosial seluruhnya baru. Lima materi lain masing-masing 40 baru/60 dasar bersama. Dasar budaya kelas 5 yang sudah masuk IPAS kelas 6 dikeluarkan sebelum penyusunan, sehingga tidak mengulang ID pada kelas yang sama.',
'4. Sepuluh gambar berbeda pada 16 soal: delapan gambar baru dan dua gambar dasar. Semua gambar dibuka dan dicocokkan dengan konteks; hash serta piksel media tersimpan sesuai sumber.',
f'5. [Kurikulum](../../{S}.md), [riset](../RESEARCH-TAHAP-8.md), [audit](../AUDIT-TAHAP-8.json), [katalog pengayaan](../README.md).',
'6. Pengayaan melengkapi IPAS. Silabus OSN SD 2026 bagian IPS dibaca sebagai rujukan cakupan; delapan unit ini bukan seluruh silabus. Kesulitan editorial belum dikalibrasi pada peserta atau seleksi tertentu. Diskusi, proyek dan penilaian guru tetap diperlukan.','','## Materi','']
for n in range(1,9):
 p=destination(S,n);row=next(r for r in rows if r['folder']==str(p.relative_to(ROOT)));m=next(m for m in A['materials']if m['number']==n)
 summary.append(f'{n}. [Semester {row["semester"]}: {row["materi"]}]({p.name}/README.md) — 100 aktif; {m["new"]} baru/{m["shared"]} dasar bersama.')
 text=[f'# {row["materi"]} — kelas 6 SD','',
 f'1. **{NAME}; semester {row["semester"]}; aktif.** 100 soal: 30 mudah, 30 sedang, 40 sulit. Seluruh isi cocok pada baca balik database setelah impor.',
 f'2. **Komposisi:** {m["new"]} baru dan {m["shared"]} dasar terkurasi dengan ID bersama. Seluruh 40 sulit baru memakai delapan konteks, lima pertanyaan per konteks.',
 f'3. **Cakupan:** {ALIGNMENT[S][n]}',
 '4. [Soal, kunci dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [CSV impor](impor.csv), [gambar](gambar/), [asal butir](ASAL-BUTIR.json).',
 '5. [Kurasi](KURASI.json), [bukti impor](import-receipt.json), [status pemeriksaan](review.json), [checksum](impor.csv.sha256).',
 f'6. [Kurikulum](../../../{S}.md), [riset](../../RESEARCH-TAHAP-8.md), [ringkasan tahap](../../TAHAP-8.md), [katalog mapel](../README.md).',
 '7. Data sosial, biaya dan aturan kasus adalah rekaan kecuali dinyatakan sebagai sejarah nyata bersumber. Aturan izin rekaman mengikuti kesepakatan pada soal. Label sulit belum menjadi kalibrasi peserta/seleksi.','']
 (p/'README.md').write_text('\n'.join(text))
(BASE/S/'README.md').write_text('\n'.join(summary)+'\n')
notes=json.loads((HERE/'RESEARCH-NOTES.json').read_text());(BASE/'RESEARCH-NOTES-TAHAP-8.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2)+'\n')
research=['# Riset kelas 6 — pengayaan Sosial Olimpiade IPS','',
'1. Rancangan tahunan pengayaan kelas 6, pedoman mutu dan progres dibaca sebelum penyusunan. Sumber primer diperiksa 27 November 2026 sebelum menulis soal. Delapan materi mengikuti folder kurikulum: empat per semester.',
'2. Struktur kelas VI, CP dan panduan IPAS Fase C dipakai untuk peta serta keadaan wilayah, perubahan sejarah, keragaman budaya, kegiatan ekonomi dan keterampilan proses. IPS Olimpiade merupakan pengayaan Project Pintar, bukan mapel wajib nasional tersendiri atau urutan bab wajib baru.',
'3. Provenans silabus memakai surat resmi Puspresnas 24 Mei 2026, nomor 0919/B/H3/PN.00/2026, butir 4, yang sebelumnya telah diperiksa dan mengarah ke microsite silabus. Pada tahap ini PDF SD diunduh lagi dan bagian IPS dibaca: metode, ruang, sosial/budaya, ekonomi dan sejarah. Surat tidak diklaim dibaca ulang seluruhnya. Delapan unit hanya bagian cakupan silabus dan belum dikalibrasi pada peserta lomba.',
'4. Dasar sosial kelas 5 dipetakan sebagai prasyarat: target peta mengambil unit 1, sejarah unit 4, ekonomi unit 7, perdagangan unit 6 dan investigasi unit 8; masing-masing 60 mudah/sedang. Seluruh 60 dasar budaya sumber ternyata sudah dipakai dalam IPAS kelas 6 sehingga dikeluarkan. Target kependudukan, budaya dan data sosial ditulis penuh baru. Total 500 baru/300 dasar bersama; ID, isi dan versi sumber tetap.',
'5. BPS dipakai untuk definisi kepadatan dan nonrespons. BI untuk fungsi uang, dengan pemisahan nominal dan daya beli; sumber pendidikan orang dewasa tidak dijadikan urutan bab wajib SD. Museum Sumpah Pemuda serta ANRI untuk tanggal, tahap dan perspektif sumber sejarah. UNESCO untuk pewarisan melalui praktik dan keterlibatan komunitas. Sumber peta dari repositori pendidikan adalah pelatihan guru dewasa, bukan buku kelas 6.',
'6. Semua data sosial, harga, anggaran dan aturan pembagian baru disusun sendiri serta dinyatakan rekaan. Tidak meminta pendapatan keluarga peserta atau merekomendasikan produk keuangan. Kesepakatan dokumentasi pada kasus tidak diklaim ringkasan hukum universal. Riwayat Indonesia nyata dibedakan dari arsip/cerita rekaan. Tidak ada lirik atau pidato panjang yang disalin.','','## Dokumen kurikulum dan cakupan','',
'1. [Struktur kurikulum](https://kurikulum.kemendikdasmen.go.id/file/1752637369_manage_file.pdf): hasil ekstraksi baris 1130–1185, struktur kelas VI serta IPAS.',
'2. [Capaian pembelajaran](https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf): baris 5455–5525, Fase C dan proses IPAS.',
'3. [Panduan IPAS](https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/7.%20Final%20Panduan%20Mata%20Pelajaran%20IPAS_03_10_2025_Revisi%204.pdf): baris 590–638, pemahaman dan proses Fase C.',
'4. [Silabus OSN SD 2026](https://drive.google.com/uc?export=download&id=1ilofWCiZm5HIOdQtFEU2EQKPF6v6yx1k): bagian IPS, hasil ekstraksi baris 1030–1288. Hash dan ukuran unduhan dicatat pada JSON sumber.',
'5. [Surat penunjuk silabus](https://pusatprestasinasional.kemendikdasmen.go.id/uploads/lampiran_pengumuman/2790228_1779583744_Surat-Informasi_update.pdf), [microsite yang dirujuk](https://s.id/SilabusOSNdikdas). Provenans dipertahankan dari penelusuran sebelumnya.','','## Sumber konsep dan fakta','',
'1. [BPS: kepadatan penduduk](https://sirusa.web.bps.go.id/sirusa/indikator/e374ea23-260a-e7a9-16e8-3a57d154f09d). Definisi dibaca; contoh angka lama tidak diperlakukan sebagai statistik terkini.',
'2. [BI: modul uang tingkat dasar](https://www.bi.go.id/id/edukasi/Documents/Buku-Panduan-Modul-Edukasi-Keuangan-Digital-Tingkat-Dasar-Modul-1-Uang.pdf). Bagian fungsi uang, hasil ekstraksi baris 1939–1995. Contoh harga baru menunjukkan daya beli dapat berubah walau nominal tetap.',
'3. [Museum Sumpah Pemuda: sejarah Sumpah Pemuda](https://muspada.kemenbud.go.id/sejarah-sumpah-pemuda/). Badan halaman baris 48–113: persiapan 3 Mei/12 Agustus, tiga rapat 27–28 Oktober 1928 serta urutan menjelang keputusan.',
'4. [ANRI: sejarah lembaga](https://www.anri.go.id/profil/sejarah). Badan halaman baris 104–163: arsip kolonial 1892, Arsip Negeri setelah 1945, tahap 1949. Tanggal proklamasi tidak diganti menjadi 1949. Kekeliruan tanggal kurator serta informasi kepemimpinan lama pada halaman tidak dipakai.',
'5. [UNESCO: living heritage and education](https://www.unesco.org/en/articles/living-heritage-and-education?hub=67098). Badan artikel berhasil diambil langsung setelah pratinjau web terbatas. Dibaca untuk kemitraan guru/komunitas, transmisi keterampilan dan pendekatan sesuai konteks; dugaan dampak migrasi pada artikel tidak dijadikan fakta sebab dalam soal.',
'6. [BPS: laporan 2018](https://ppid.bps.go.id/upload/doc/LAKIN_Deputi_Bidang_Statistik_Distribusi_dan_Jasa_Tahun_2018_1658475104.pdf). Hasil ekstraksi baris 817–821 tentang nonrespons dan risiko bias; angka tahun 2018 bukan statistik terkini atau kurikulum.',
'7. [Repositori pendidikan: modul kompetensi peta](https://repositori.kemendikdasmen.go.id/6008/1/kompetensi%20C-Email.pdf). Pelatihan guru Geologi Pertambangan 2016, baris 4454–4475 dan 4512–4515 untuk legenda, rasio skala dan tahun pemutakhiran. Bukan buku SD; bagian kontur/deklinasi yang tidak diperlukan tidak dipakai.',
'8. Akses halaman UNESCO ICH/PDF etik terkena pemeriksaan bot; potongan pencarian tidak dianggap pembacaan lengkap. Halaman bantuan ATR/BPN mengalami batas waktu, dan cuplikan BIG tidak dipakai sebagai pembacaan penuh. Rujukan yang benar-benar dibaca beserta batasnya tersedia pada JSON sumber.','','## Kurasi dan hasil pemeriksaan','',
'1. Dua rute minimum sama-sama 5 km dinyatakan bersama dalam satu opsi benar. Kata “tidak memilih kedua” diperjelas menjadi tidak memilih air maupun transportasi. Koreksi satu suara dijelaskan sebagai salah catat yang sudah ada, sehingga total jawaban tetap.',
'2. Lima stem dasar ditulis ulang agar tidak memiliki jawaban ganda: warga absen, satu rumah kosong, hasil sampel dibanding seluruh populasi, pengurangan irisan dan pertanyaan dua aspek. Kasus perpustakaan dibedakan dari kasus balai pada data serta prioritas: dua calon lolos, lalu biaya terendah memilih X. Gambar harga dikoreksi memakai kupon yang sama dengan soal.',
'3. Pilihan benar yang bertele-tele diringkas secara eksplisit, lalu dibaca bersama syarat serta pilihan lainnya. Pada hasil akhir 183 dari 500 jawaban benar baru paling panjang sendiri, 63 paling pendek sendiri. Pemeriksaan ini mengurangi petunjuk bentuk, bukan kalibrasi psikometrik.',
f'4. Ada {len(R["targeted_semantic_checks"])} pemeriksaan makna awal kasus dan {len(R["independent_computational_checks"])} pemeriksaan perhitungan/model/dasar terarah. Model terpisah menghitung seluruh rute sederhana, urutan langkah, neraca penduduk, waktu/kapasitas, harga, stok, irisan, persentase, nonrespons, bobot populasi dan peringkat beberapa kriteria.',
'5. Semua 800 prompt, opsi, kunci, pembahasan, mapel, kelas dan tingkat diikat ke naskah atau sumber terbit. Seluruh 300 dasar mempertahankan ID, isi dan versi; pembacaan ulang terarah terutama unit hitung, peta, kronologi, ekonomi serta delapan soal dasar bergambar. Tidak diklaim kurasi manual baru seluruh opsi pada 300 dasar.',
'6. Sepuluh gambar berbeda dibuka bersama konteks: delapan baru dan dua dasar. Ada 16 referensi gambar. Semua hash serta piksel media tersimpan sesuai sumber setelah impor.',
'7. Delapan paket lolos preflight sebelum apply. Seluruh 800 isi cocok pada baca balik database termasuk opsi berurutan, kunci, pembahasan, kelas, mapel, tingkat, status dan media. Isi kelas 3/4/5 serta 10.400 cakupan kelas 6 sebelumnya tetap utuh pada bidang yang diperiksa; 47 draft kelas 5 tetap draft.',
'8. Pemeriksaan melengkapi kurasi; bukan bukti bebas kesalahan mutlak atau seluruh antarmuka teruji. Kesulitan belum dikalibrasi peserta/seleksi. [Sumber/hash](RESEARCH-NOTES-TAHAP-8.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-8.json), [preflight](PREFLIGHT-TAHAP-8.json), [audit](AUDIT-TAHAP-8.json), [verifikasi berkas](VERIFIKASI-TAHAP-8.json).','']
(BASE/'RESEARCH-TAHAP-8.md').write_text('\n'.join(research))
(BASE/'TAHAP-8.md').write_text('''# Kelas 6 tahap 8 — pengayaan Sosial Olimpiade IPS

1. Selesai 27 November 2026: delapan materi/800 soal diimpor dan aktif. Tiap materi berisi 30 mudah, 30 sedang, 40 sulit, lengkap kunci serta pembahasan.
2. Komposisi 500 baru/300 dasar terkurasi bersama. Kependudukan, budaya dan data sosial seluruhnya baru; lima materi lain masing-masing 40 baru/60 dasar. Seluruh 320 sulit baru memakai 64 konteks, lima pertanyaan per konteks.
3. Dasar budaya kelas 5 yang sudah dipakai dalam IPAS kelas 6 dikeluarkan sebelum penyusunan. Kurasi memperbaiki rute minimum ganda, frasa irisan, sampel/populasi, koreksi suara, kasus penempatan layanan, pilihan yang bertele-tele dan spasi label. Ada 64 cek makna serta 93 cek perhitungan/model/dasar terarah.
4. Sepuluh gambar berbeda pada 16 soal dibuka: delapan baru dan dua dasar. Satuan harga pada gambar disamakan dengan soal. Hash serta piksel sumber/tersimpan cocok sesudah impor.
5. Delapan paket lolos preflight sebelum apply. Baca balik 800 isi cocok termasuk empat opsi berurutan, kunci, penjelasan, mapel, kelas, tingkat, status, media dan ID/versi dasar. Dua berkas importer tetap persis seperti keadaan awal.
6. Isi 10.400 cakupan kelas 6 sebelumnya, 11.200 kelas 3, 11.200 kelas 4 dan 12.322 kelas 5 dipertahankan pada bidang yang diperiksa; 47 draft kelas 5 tetap draft. Hanya delapan baris progres sosial diaktifkan, laporan tahap 1–7 dipertahankan.
7. Kumulatif kelas 6: 10 mapel inti aplikasi/80 materi/8.000 soal ditambah empat pengayaan/32 materi/3.200 soal. Total 112 materi/11.200 ID unik aktif; 5.790 baru/5.410 dasar bersama. Pengayaan saja 1.820 baru/1.380 dasar bersama.
8. [Katalog mapel](pengayaan-sosial-olimpiade-ips/README.md), [katalog pengayaan](README.md), [katalog inti](../../../kelas-06-sd/bank-soal/README.md), [riset](RESEARCH-TAHAP-8.md), [audit](AUDIT-TAHAP-8.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-8.json), [verifikasi berkas](VERIFIKASI-TAHAP-8.json), [preflight](PREFLIGHT-TAHAP-8.json).
9. Berikutnya Koding dan Kecerdasan Artifisial pradasar kelas 6; satu pengayaan/delapan materi belum dibuat. Periksa tumpang tindih dengan KKA pilihan serta Informatika/Literasi Digital sebelum menulis. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.
10. Pengayaan melengkapi IPAS. Bagian IPS silabus OSN SD 2026 dibaca untuk cakupan, bukan bukti seluruh silabus tercakup atau kesulitan terkalibrasi. Angka sosial merupakan rekaan; sejarah nyata diberi rujukan. Kurasi tidak menjadi jaminan bebas kesalahan mutlak atau pengujian seluruh antarmuka.
''')
p=BASE/'README.md';assert p.read_bytes()==(BACKUP/'enrichment-README.md').read_bytes(),'Concurrent catalog update'
old=p.read_text();lines=old.splitlines()
lines[2]='1. **Empat mapel, 32 materi/3.200 soal diimpor dan aktif.** Tiap materi 30 mudah, 30 sedang, 40 sulit. Komposisi 1.820 baru/1.380 dasar terkurasi dengan ID bersama.'
idx=next(i for i,t in enumerate(lines)if t.startswith('5. Bersama'))
lines[idx:idx+2]=[
'5. [Pengayaan Sosial Olimpiade IPS](pengayaan-sosial-olimpiade-ips/README.md): 8 materi/800 aktif, 500 baru/300 dasar. [Ringkasan tahap 8](TAHAP-8.md), [riset](RESEARCH-TAHAP-8.md), [audit](AUDIT-TAHAP-8.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-8.json), [verifikasi berkas](VERIFIKASI-TAHAP-8.json).',
'6. Bersama [jalur inti aplikasi](../../../kelas-06-sd/bank-soal/README.md), kelas 6 memiliki 112 materi/11.200 ID unik aktif; 5.790 baru/5.410 dasar bersama. Angka ini bukan 11.200 soal baru atau klaim seluruh CP/silabus nasional tercakup.',
'7. Satu pengayaan/delapan materi belum dibuat: Koding dan Kecerdasan Artifisial pradasar. Periksa tumpang tindih dengan KKA pilihan serta Informatika/Literasi Digital terlebih dahulu. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.']
lines[-1]=lines[-1].replace('7. Pengayaan','8. Pengayaan');p.write_text('\n'.join(lines)+'\n')
p=CORE/'README.md';assert p.read_bytes()==(BACKUP/'core-README.md').read_bytes(),'Concurrent core catalog update'
s=p.read_text();replacements={
'9. **Pengayaan tahap 5–7:** Informatika dan Literasi Digital, Logika dan Berpikir Kritis serta Sains Olimpiade IPA, 24 materi/2.400 aktif (1.320 baru/1.080 dasar). Bersama jalur inti: 104 materi/10.400 ID unik aktif.':'9. **Pengayaan tahap 5–8:** Informatika dan Literasi Digital, Logika dan Berpikir Kritis, Sains Olimpiade IPA serta Sosial Olimpiade IPS, 32 materi/3.200 aktif (1.820 baru/1.380 dasar). Bersama jalur inti: 112 materi/11.200 ID unik aktif.',
'1. Sosial Olimpiade IPS kelas 6 (pengayaan), delapan materi belum dibuat. Setelah itu Koding/KA pradasar dengan pemeriksaan tumpang tindih.':'1. Koding dan Kecerdasan Artifisial pradasar kelas 6 (pengayaan), delapan materi belum dibuat. Periksa tumpang tindih dengan KKA pilihan serta Informatika/Literasi Digital sebelum penyusunan.',
'2. Dua pengayaan kelas 6 / 16 materi masih belum dibuat;':'2. Satu pengayaan kelas 6 / delapan materi masih belum dibuat;'}
for a,b in replacements.items():assert a in s;s=s.replace(a,b)
p.write_text(s)
p=ROOT/'docs/kurikulum/bank-soal-progres.md';before=p.read_bytes();assert before==(BACKUP/'progres.md').read_bytes(),'Concurrent progress document update'
addition='''

<!-- sd6-stage8-social-20261127 -->

## Kelas 6 tahap 8 — pengayaan Sosial Olimpiade IPS

1. Selesai 27 November 2026: delapan materi/800 soal diimpor dan aktif; tiap materi 30 mudah, 30 sedang, 40 sulit. Komposisi 500 baru/300 dasar bersama. Seluruh 320 sulit baru memakai 64 konteks. Dasar budaya kelas 5 yang sudah dipakai pada kelas 6 dikeluarkan sebelum penyusunan.
2. Sumber primer dan bagian IPS silabus resmi OSN SD 2026 dibaca sebagai rujukan cakupan. Kurasi memperbaiki stem ambigu, rute minimum ganda, irisan, sampel/populasi, koreksi suara, pilihan dan spasi label. Ada 64 cek makna serta 93 cek perhitungan/model/dasar terarah. Kesulitan belum dikalibrasi pada peserta/seleksi.
3. Sepuluh gambar berbeda pada 16 soal dibuka; hash serta piksel tersimpan sesuai sumber. Baca balik 800 isi cocok termasuk opsi, kunci, pembahasan, mapel, kelas, tingkat, status, media serta ID/versi dasar. Isi 10.400 cakupan kelas 6 sebelumnya serta kelas 3/4/5 tetap utuh pada bidang yang diperiksa. Importer tidak diubah.
4. Kumulatif kelas 6: 10 mapel inti aplikasi dan empat pengayaan, 112 materi/11.200 ID unik aktif; 5.790 baru/5.410 dasar bersama. [Katalog](pengayaan-sd/kelas-06-sd/bank-soal/README.md), [ringkasan](pengayaan-sd/kelas-06-sd/bank-soal/TAHAP-8.md), [riset](pengayaan-sd/kelas-06-sd/bank-soal/RESEARCH-TAHAP-8.md), [audit](pengayaan-sd/kelas-06-sd/bank-soal/AUDIT-TAHAP-8.json), [verifikasi isi](pengayaan-sd/kelas-06-sd/bank-soal/VERIFIKASI-ISI-TAHAP-8.json), [verifikasi berkas](pengayaan-sd/kelas-06-sd/bank-soal/VERIFIKASI-TAHAP-8.json).
5. Berikutnya Koding dan Kecerdasan Artifisial pradasar kelas 6; satu pengayaan/delapan materi belum dibuat. Periksa tumpang tindih dengan KKA pilihan serta Informatika/Literasi Digital. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.

<!-- /sd6-stage8-social-20261127 -->
'''
assert p.read_bytes()==before;p.write_bytes(before.rstrip()+addition.encode())
print('Stage8 catalogs, sources, research and additive progress documented.')
