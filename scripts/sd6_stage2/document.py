"""Write only this stage's catalog entries; preserve the preceding stage documents."""
from build import *
import csv,os
BASE=ROOT/'docs/kurikulum/kelas-06-sd/bank-soal';NAMES={'bahasa-inggris':'Bahasa Inggris','pendidikan-pancasila':'Pendidikan Pancasila','pjok':'PJOK'}
assert not(BASE/'VERIFIKASI-TAHAP-2.json').exists(),'Published catalog frozen; use bounded edits.'
A=json.loads((BASE/'AUDIT-TAHAP-2.json').read_text());assert A['status']=='complete'and A['exact_database_content_matches']==2400
progress=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
for s in SUBJECTS:
 summary=[f'# {NAMES[s]} — bank soal kelas 6 SD','',f'1. Delapan materi tahunan, 800 soal sudah diimpor dan aktif. Setiap materi100soal:30mudah,30sedang,40sulit.'.replace('materi100soal:30mudah,30sedang,40sulit','materi 100 soal: 30 mudah, 30 sedang, 40 sulit'),f'2. Komposisi {sum(m["new"]for m in A["materials"]if m["subject"]==s)} baru dan {sum(m["shared"]for m in A["materials"]if m["subject"]==s)} dasar terkurasi memakai ID bersama; isi/versi sumber tidak digandakan.',f'3. [Kurikulum](../../{s}.md), [riset tahap 2](../RESEARCH-TAHAP-2.md), [audit bank](../AUDIT-TAHAP-2.json), [katalog kelas 6](../README.md).','', '## Materi','']
 for n in range(1,9):
  p=destination(s,n);r=next(r for r in progress if r['folder']==str(p.relative_to(ROOT)));m=next(m for m in A['materials']if m['subject']==s and m['number']==n)
  summary.append(f'{n}. [Semester {r["semester"]}: {r["materi"]}]({p.name}/README.md) — 100 aktif; {m["new"]} baru/{m["shared"]} dasar bersama.')
  lines=[f'# {r["materi"]} — {NAMES[s]}, kelas 6 SD','',f'1. **Semester {r["semester"]}; status aktif.** 100 soal: 30 mudah, 30 sedang, 40 sulit. Impor serta baca balik100butir cocok.'.replace('balik100butir','balik 100 butir'),f'2. **Komposisi:** {m["new"]} baru dan {m["shared"]} dasar terkurasi dengan ID bersama. Semua40sulit baru dalam delapan kasus; lima pertanyaan per konteks, bukan40cerita terpisah.'.replace('Semua40sulit','Semua 40 sulit').replace('bukan40cerita','bukan 40 cerita'),f'3. **Cakupan:** {ALIGNMENT[s][n]}',f'4. [Naskah soal, kunci dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [CSV impor](impor.csv), [gambar](gambar/), [asal butir](ASAL-BUTIR.json).','5. [Catatan kurasi](KURASI.json), [hasil impor](import-receipt.json), [status pemeriksaan](review.json), [checksum CSV](impor.csv.sha256).',f'6. [Kurikulum](../../../{s}.md), [riset](../../RESEARCH-TAHAP-2.md), [ringkasan tahap](../../TAHAP-2.md), [katalog mapel](../README.md).','7. Sulit adalah penilaian editorial yang belum dikalibrasi peserta/seleksi tertentu. Pilihan ganda melengkapi praktik dan penilaian guru.','']
  (p/'README.md').write_text('\n'.join(lines))
 (BASE/s/'README.md').write_text('\n'.join(summary)+'\n')
research=json.loads((HERE/'RESEARCH-NOTES.json').read_text());descriptions={
'english':'CP Fase C (teks lokal baris1000–1078), deskripsi1773–1807 dan prosedur1890–1925. Teks pendek sederhana; capaian B1 guru/akhir jenjang tidak dijadikan tuntutan siswa kelas6.',
'pancasila':'CP Fase C (teks lokal baris633–663): nilai Pancasila, norma/hak-kewajiban, Pembukaan, musyawarah, keragaman dan wilayah. Tidak membaca seluruh panduan.',
'pjok':'CP Fase C (baris837–869) dan contoh integrasi kesehatan/pertolongan1986–2085. Variasi/transfer gerak, taktik, inklusi, kebiasaan aktif serta batas pertolongan; bukan seluruh panduan.'}
for k,v in research['official_guides'].items():v['reviewed']=descriptions[k]
source_notes=[
('https://jdih.dpr.go.id/index/uu1945','Pembukaan, Pasal1/18, perlindungan anak/anti-diskriminasi28B/H/I/J, pendidikan31, budaya32 dan bahasa36. Bagian negara kepulauan dibaca; label nomor pada halaman terpotong, tidak disalin. Contoh kelas bukan peraturan perundang-undangan.'),
('https://www.unicef.org/indonesia/media/2806/file/aksi-bergizi-siswa-2019.pdf','PDF AKSI BERGIZI unduhan tahap1; sesi3 dan19 dibaca ulang, sesi18 telah dibaca tahap1. Variasi pubertas, kebersihan dan dukungan fasilitas. Tidak memakai kalimat tabel yang menyebut sel telur keluar dari rahim; tidak menulis dosis suplemen.'),
('https://www.healthdirect.gov.au/life-stages/teenagers-health/puberty-for-boys','Bagian perubahan fisik, variasi, testis/sperma, mimpi basah, suara dan kebersihan dibaca. Materi siswa dibatasi pada pendidikan kesehatan sesuai usia; tidak memakai ambang usia sebagai diagnosis.'),
('https://www.nhs.uk/conditions/periods/','Overview, variasi awal dan produk menstruasi; tidak menyalin taksiran volume atau rentang siklus dewasa sebagai aturan bagi semua murid.'),
('https://www.nhs.uk/conditions/burns-and-scalds/','Pendinginan luka bakar panas dengan air mengalir sejuk20menit, larangan es langsung/bahan oles/cabut kain melekat, bantuan medis sesuai berat keadaan.'),
('https://www.nhs.uk/conditions/nosebleed/','Duduk condong depan, penekanan bagian lunak, gejala memerlukan bantuan. Tidak menyalin nomor telepon Inggris atau membakukan semua penyebab mimisan.'),
('https://www.nhs.uk/conditions/head-injury-and-concussion/','Gejala setelah benturan, gangguan respons dan perlunya penilaian; tidak memakai izin kembali olahraga dari voting atau tampilan tanpa luka luar.'),
('https://www.nhs.uk/conditions/sprains-and-strains/','Perlindungan/istirahat, kompres dingin terbungkus dan tanda membutuhkan penilaian. Tidak meminta anak memanipulasi tulang, mendiagnosis, atau menguji dengan berjalan paksa.'),
('https://www.nhs.uk/conditions/heat-exhaustion-heatstroke/','Hentikan aktivitas, kurangi paparan panas, gangguan respons perlu bantuan segera; tidak memaksa cairan bila menelan tidak aman.'),
('https://www.who.int/news-room/fact-sheets/detail/physical-activity','Manfaat dan ragam gerak termasuk berjalan, bersepeda serta wheeling. Tidak mengambil angka rekomendasi durasi yang tidak dibaca untuk soal ini.'),
('https://pusatinformasi.rumahpendidikan.kemendikdasmen.go.id/hc/id/articles/55607998287001-Apa-itu-Program-Program-Pengembangan-Kompetensi-Guru-Sekolah-Dasar-Mengajar-Bahasa-Inggris-PKGSD-MBI','Penjelasan Pasal33 Permendikdasmen13/2025: pilihan sesuai kesiapan sampai2026/27, wajib2027/28. Label status pada kurikulum Inggris kelas6 diperjelas; urutan delapan materi tetap.')]
research['sources_read']=[{'url':u,'used':t}for u,t in source_notes]
research['health_download_sha256']='76dca636e123c7945f089c03cb325dab3ebf3a97d843f4860368c9c794b362f2'
research['access_notes']=['Tiga panduan resmi berhasil diunduh dan diekstrak; hash unduhan dicatat. Bagian yang disebut dibaca, bukan seluruh dokumen.','Panduan Pancasila timeout di penampil web, tetapi unduhan langsung dan ekstraksi berhasil.','UNICEF Rahasia Dua Dunia timeout pada tahap ini; Red Cross nosebleed/head-injury menolak akses403. Tidak mengklaim membaca isi lengkap sumber tersebut.','NHS first-aid redirect ke indeks St John Ambulance. Indeks dilihat, bukan seluruh panduan tindakan; detail klinis diambil dari halaman NHS khusus yang disebut.','Rancangan tahunan aplikasi Fase C kelas5–6 dikembangkan sebagai urutan kelas6; bab/semester bukan daftar nasional baku.']
(HERE/'RESEARCH-NOTES.json').write_text(json.dumps(research,ensure_ascii=False,indent=2)+'\n');(BASE/'RESEARCH-NOTES-TAHAP-2.json').write_text(json.dumps(research,ensure_ascii=False,indent=2)+'\n')
lines=['# Riset kelas 6 SD — tahap 2','', '1. Riset dilakukan sebelum penulisan; diperiksa 23 November 2026. Tiga mapel, delapan materi per mapel, sesuai semester pada dokumen kurikulum kelas 6.', '2. **Acuan fase:** CP Fase C mencakup kelas 5–6. Pemilihan topik/semester mengikuti rancangan tahunan Project Pintar. Tidak mengklaim bab nasional baku maupun kalibrasi olimpiade.', '3. **Bahasa Inggris:** interaksi dan pendapat, tempat/peristiwa, prosedur, recount, rencana bersyarat, dua teks, penyuntingan pesan/cerita, keselarasan lisan/visual/teks. Soal pilihan ganda tidak menggantikan percakapan, menyimak langsung, menulis bebas atau presentasi.', '4. **Pendidikan Pancasila:** nilai terpadu, hukum dasar/Pembukaan, hak-kewajiban, identitas, musyawarah, persatuan, hubungan wilayah dan aksi warga. Wilayah contoh disebut rekaan; aturan kelas tidak diposisikan sebagai undang-undang atau kewenangan mengubah UUD.', '5. **PJOK:** variasi teknik dan keputusan gerak, taktik bola besar, keterampilan bola kecil, atletik, senam/ritmik, rencana kebugaran, pubertas dan pertolongan awal. Aturan modifikasi dinyatakan. Tidak dipenuhi dengan soal hitung skor yang menyimpang dari kompetensi gerak.', '6. **Kesehatan:** pengetahuan sesuai usia, variasi perkembangan, kebersihan serta privasi. Pertolongan awal menekankan keselamatan, bantuan dewasa/tenaga terlatih, batas kemampuan dan pelaporan fakta. Tidak meminta diagnosis, dosis obat, tindakan klinis tanpa keterampilan atau pemaksaan gerak.', '7. **Dasar bersama:** 1.200 soal dari paket terkurasi dipilih sesuai prasyarat dan dibagi tanpa berulang di kelas 6. Isi, versi, kunci dan urutan opsi dipertahankan. 1.200 soal baru termasuk 960 sulit dalam 192 konteks. Tidak mengklaim semua 2.400 baru.', '8. **Status Inggris SD diperjelas:** pilihan sesuai kesiapan sampai 2026/2027 dan wajib mulai 2027/2028, mengikuti penjelasan kementerian. Tingkat B1 pada program guru bukan target siswa kelas 6.','', '## Panduan resmi','']
for i,(k,v)in enumerate(research['official_guides'].items(),1):lines.append(f'{i}. [Panduan {k} 2025]({v["url"]}). {v["reviewed"]}')
lines+=['','## Sumber konsep dan kesehatan','']
for i,(u,t)in enumerate(source_notes,1):lines.append(f'{i}. [{u.split("/")[2]} — {u.split("/")[-1] or u.split("/")[-2]}]({u}). {t}')
lines+=['','## Kurasi dan bukti','', '1. Penulisan, pembacaan ulang konteks/soal-kunci, pemeriksaan makna dan pengikatan ekspor dipisahkan. Temuan diperbaiki sebelum impor; catatan bukan klaim membaca ulang seluruh sumber lama.', '2. Semua 27 gambar berbeda dibuka: 24 diagram baru dan 3 dasar, dipakai pada 33 butir. Diagram peta, alur, waktu dan posisi dicocokkan dengan konteks.', '3. [Verifikasi isi](VERIFIKASI-ISI-TAHAP-2.json) mencatat 192 pemeriksaan makna kasus dan 21 pemeriksaan/model terarah; [audit bank](AUDIT-TAHAP-2.json) mencatat baca balik semua 2.400 isi dan preservasi data sebelumnya.', '4. [Catatan sumber dan hash](RESEARCH-NOTES-TAHAP-2.json), [preflight](PREFLIGHT-TAHAP-2.json), [verifikasi berkas](VERIFIKASI-TAHAP-2.json).', '5. Pemeriksaan tidak menjamin bebas kesalahan mutlak. Label sulit merupakan penilaian editorial, belum kalibrasi tingkat seleksi atau peserta.','']
(BASE/'RESEARCH-TAHAP-2.md').write_text('\n'.join(lines))
(BASE/'TAHAP-2.md').write_text('''# Kelas 6 tahap 2 — Bahasa Inggris, Pendidikan Pancasila, PJOK

1. Selesai 23 November 2026: tiga mapel, 24 materi, 2.400 soal diimpor dan aktif. Masing-masing mapel800soal; tiap materi100soal:30mudah,30sedang,40sulit.
2. Bahasa Inggris410baru/390dasar bersama; Pendidikan Pancasila350baru/450dasar; PJOK440baru/360dasar. Total1.200baru dan1.200dasar terkurasi dengan ID bersama. Seluruh960sulit baru dalam192konteks.
3. Pemetaan PJOK dibetulkan agar teknik variasi dan taktik mengambil dasar yang tepat. Pertanyaan waktu undangan Inggris diperjelas, asumsi roda putar dihapus, pengecoh kamera/tas diperbaiki serta hari pengamatan disebut eksplisit. Gambar anyaman dirapikan agar teks tidak tertimpa garis.
4. Ada27gambar berbeda (24baru/3dasar) pada33butir; semuanya dibuka dan dicocokkan dengan konteks. Piksel sumber dan penyimpanan cocok setelah impor.
5. Pemeriksaan format24paket dan preflight24paket lolos sebelum impor. Seluruh2.400isi cocok pada baca balik: prompt, opsi, kunci, pembahasan, kelas/mapel, status, kesulitan, media, serta ID dan versi dasar.192pemeriksaan makna kasus dan21model/pemeriksaan terarah melengkapi pembacaan ulang.
6. Isi2.400soal kelas6 tahap1,11.200cakupan kelas3,11.200kelas4 dan12.322kelas5 tetap utuh. Semua4.800IDkelas6 kini unik dan aktif; tidak ada irisan soal tahap2 dengan tahap1.
7. Kurikulum Inggris kelas6 diperjelas: pilihan sesuai kesiapan sampai2026/27 dan wajib2027/28. Delapan topik tetap mengikuti rancangan aplikasi FaseC.
8. [Katalog](README.md), [riset](RESEARCH-TAHAP-2.md), [audit](AUDIT-TAHAP-2.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-2.json), [verifikasi berkas](VERIFIKASI-TAHAP-2.json), [preflight](PREFLIGHT-TAHAP-2.json).
9. Kelas6 kini enam mapel/48materi/4.800soal aktif. Lanjutkan Seni Musik, Seni Rupa dan Seni Tari kelas6. Agama/kepercayaan, muatan lokal serta teater tetap dilewati; pengayaan menunggu tahap sesudahnya.
10. Label sulit belum dikalibrasi pada peserta atau seleksi olimpiade tertentu. Pilihan ganda melengkapi praktik serta penilaian guru; audit tidak membuktikan bebas kesalahan mutlak.
''')
# Fix only intentionally compact numeric phrases in this newly authored summary.
p=BASE/'TAHAP-2.md';t=p.read_text()
import re
t=re.sub(r'(?<=[A-Za-z])(\d)',r' \1',t);t=re.sub(r'(?<=\d)(?=[A-Za-z])',' ',t);t=t.replace('kelas 6','kelas 6').replace('FaseC','Fase C');p.write_text(t)
old=BASE/'README.md';assert old.read_bytes()==(BACKUP/'README.md').read_bytes(),'Catalog changed concurrently; reconcile before overwriting'
old.write_text('''# Bank soal kelas 6 SD

1. **Dua tahap selesai: enam mapel, 48 materi, 4.800 soal diimpor dan aktif.** Tiap mapel 800 soal; setiap materi 100 butir dengan 30 mudah, 30 sedang, 40 sulit. Kelas 6 belum seluruh mata pelajaran.
2. **Komposisi kumulatif:** 2.480 baru dan 2.320 dasar terkurasi memakai ID bersama. Tidak dihitung sebagai 4.800 soal baru; semua ID kelas 6 unik. Isi dan versi dasar dipertahankan.
3. **Tahap 1:** Matematika, Bahasa Indonesia, IPAS; 2.400 aktif (1.280 baru/1.120 dasar). [Ringkasan](TAHAP-1.md), [riset](RESEARCH.md), [audit](AUDIT-TAHAP-1.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-1.json), [verifikasi berkas](VERIFIKASI-TAHAP-1.json).
4. **Tahap 2:** Bahasa Inggris, Pendidikan Pancasila, PJOK; 2.400 aktif (1.200 baru/1.200 dasar). [Ringkasan](TAHAP-2.md), [riset](RESEARCH-TAHAP-2.md), [audit](AUDIT-TAHAP-2.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-2.json), [verifikasi berkas](VERIFIKASI-TAHAP-2.json).
5. CSV impor, naskah baca, kunci, pembahasan, gambar, catatan kurasi dan bukti impor tersedia per materi. Tahap 1 memiliki33gambar berbeda pada34butir; tahap2 memiliki27gambar berbeda pada33butir.
6. Kesulitan editorial belum merupakan kalibrasi peserta atau standar seleksi tertentu. Urutan tahunan aplikasi mengikuti Fase C dan melengkapi praktik. [Pedoman mutu](../../PEDOMAN-MUTU-BANK-SOAL.md).

## Mata pelajaran

1. [Matematika](matematika/README.md): 8 materi, 800 aktif; 460 baru/340 dasar bersama.
2. [Bahasa Indonesia](bahasa-indonesia/README.md): 8 materi, 800 aktif; 380 baru/420 dasar bersama.
3. [IPAS](ipas/README.md): 8 materi, 800 aktif; 440 baru/360 dasar bersama.
4. [Bahasa Inggris](bahasa-inggris/README.md): 8 materi, 800 aktif; 410 baru/390 dasar bersama.
5. [Pendidikan Pancasila](pendidikan-pancasila/README.md): 8 materi, 800 aktif; 350 baru/450 dasar bersama.
6. [PJOK](pjok/README.md): 8 materi, 800 aktif; 440 baru/360 dasar bersama.

## Urutan berikutnya

1. Seni Musik, Seni Rupa dan Seni Tari kelas 6, masing-masing mengikuti delapan materi tahunan.
2. Kemudian mata pelajaran lain yang masih kosong dan pengayaan. Pendidikan agama/kepercayaan, muatan lokal dan teater tetap dilewati sesuai arahan.
3. Gunakan [progres bank](../../bank-soal-progres.md) sebelum memulai tahap berikutnya.
'''.replace('memiliki33gambar berbeda pada34butir; tahap2 memiliki27gambar berbeda pada33butir','memiliki 33 gambar berbeda pada 34 butir; tahap 2 memiliki 27 gambar berbeda pada 33 butir'))
p=ROOT/'docs/kurikulum/bank-soal-progres.md';before=p.read_bytes();marker='sd6-stage2-three-20261123';assert marker not in before.decode()
addition='''

<!-- sd6-stage2-three-20261123 -->

## Kelas 6 tahap 2 — Bahasa Inggris, Pendidikan Pancasila, PJOK

1. Selesai 23 November 2026: **24 materi / 2.400 soal diimpor dan aktif**, delapan materi / 800 soal per mapel. Tiap materi 30 mudah, 30 sedang, 40 sulit.
2. **1.200 baru dan 1.200 dasar terkurasi dengan ID bersama**; seluruh 960 sulit baru dalam 192 konteks. Identitas serta isi/versi dasar tetap.
3. Semua 2.400 isi cocok pada baca balik. Seluruh 27 gambar berbeda pada 33 butir dibuka; piksel sumber dan tersimpan cocok. Isi kelas 3/4/5 dan 2.400 soal kelas 6 tahap 1 utuh.
4. Kelas 6 kini **enam mapel / 48 materi / 4.800 ID soal unik dan aktif**. [Katalog](kelas-06-sd/bank-soal/README.md), [ringkasan](kelas-06-sd/bank-soal/TAHAP-2.md), [riset](kelas-06-sd/bank-soal/RESEARCH-TAHAP-2.md), [audit](kelas-06-sd/bank-soal/AUDIT-TAHAP-2.json), [verifikasi isi](kelas-06-sd/bank-soal/VERIFIKASI-ISI-TAHAP-2.json), [verifikasi berkas](kelas-06-sd/bank-soal/VERIFIKASI-TAHAP-2.json).
5. Berikutnya Seni Musik, Seni Rupa dan Seni Tari kelas 6, lalu mapel tersisa/pengayaan. Agama/kepercayaan, muatan lokal dan teater tetap dilewati. Label sulit belum terkalibrasi seleksi atau peserta.

<!-- /sd6-stage2-three-20261123 -->
'''
assert p.read_bytes()==before;p.write_bytes(before.rstrip()+addition.encode())
print('Stage2 catalogs, research and bounded progress section written.')
