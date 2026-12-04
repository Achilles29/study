from pathlib import Path
import csv,json,re,os
from package import destination,ROOT
HERE=Path(__file__).resolve().parent;BASE=ROOT/'docs/kurikulum/kelas-07-smp/bank-soal';report=json.loads((BASE/'AUDIT-TAHAP-1.json').read_text());assert report['status']=='complete'
progress=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
names={'matematika':'Matematika','bahasa-indonesia':'Bahasa Indonesia','ipa':'IPA'}
for s,title in names.items():
 entries=[x for x in report['materials']if x['subject']==s];readme=[f'# {title} — bank soal kelas 7 SMP','','1. Delapan materi pada rancangan satu tahun; materi 1–4 semester 1 dan 5–8 semester 2.','2. Seluruh 800 soal sudah diimpor, aktif, dan cocok saat baca balik. Tiap materi 30 mudah, 30 sedang, 40 sulit.',f"3. Komposisi: {sum(x['new']for x in entries)} baru dan {sum(x['shared']for x in entries)} dasar ber-ID bersama. Seluruh 320 sulit baru. Label kesulitan belum dikalibrasi peserta olimpiade.",'4. Rancangan bab mengikuti dokumen aplikasi dan CP Fase D; bukan daftar bab wajib nasional.','5. Lihat [riset](../RESEARCH-TAHAP-1.md), [audit](../AUDIT-TAHAP-1.json), dan [ringkasan kelas](../README.md).','','## Materi','']
 for e in entries:
  row=next(x for x in progress if x['folder']==e['folder']);p=ROOT/e['folder'];auth=json.loads((p/'AUTHORING.json').read_text());shared=[q for q in auth if'existing'in q];align=list(dict.fromkeys(q['source']['alignment']for q in shared));r=json.loads((p/'review.json').read_text())
  md=[f"# {row['materi']} — kelas 7 SMP",'',f"1. Mata pelajaran: {title}; semester {row['semester']}; materi {row['nomor_materi']}.",'2. Status: **aktif**, 100 soal cocok dengan isi database setelah impor.','3. Kesulitan: 30 mudah, 30 sedang, 40 sulit.',f"4. Asal: {e['new']} baru dan {e['shared']} dasar bersama. ID dan versi sumber tidak diubah.",'5. Dasar kurikulum: CP Fase D dan rancangan tahunan Project Pintar. Soal sulit menguji penalaran sesuai prasyarat; label belum dikalibrasi seleksi lomba.','6. Beberapa butir berbagi bacaan/kasus. Soal kuantitatif memuat variasi angka pada desain kompetensi yang dinyatakan; jumlah soal bukan jumlah konteks independen.','7. Berkas terbit dibekukan. Jangan membangun ulang CSV tanpa proses revisi dan pemeriksaan ID bersama.','','## Berkas pemeriksaan','', '1. [Soal, pilihan, kunci, pembahasan, dan gambar](SOAL-DAN-PEMBAHASAN.md).','2. [CSV impor](impor.csv) dan [checksum](impor.csv.sha256).','3. [Asal setiap butir](ASAL-BUTIR.json) dan [naskah terstruktur](AUTHORING.json).','4. [Kurasi](KURASI.json) dan [checksum hasil review](review.json).','5. [Bukti impor serta ID tersimpan](import-receipt.json).']
  if align:md+=['','## Pemetaan prasyarat','']+[f'{j}. {a}'for j,a in enumerate(align,1)]
  md+=['','## Gambar','']+[f'{j}. [{fn}](gambar/{fn}).'for j,fn in enumerate(r['sha256_images'],1)]
  md+=['','[Kembali ke mata pelajaran](../README.md).',''];(p/'README.md').write_text('\n'.join(md))
  readme.append(f"{e['number']}. [{row['materi']}]({p.name}/README.md) — semester {row['semester']}, 100 aktif; {e['new']} baru/{e['shared']} dasar.")
 (BASE/s/'README.md').write_text('\n'.join(readme)+'\n')
research='''# Riset kelas 7 — tiga mapel tahap 1

1. Tanggal pemeriksaan: 29 November 2026. CP Fase D mencakup kelas 7–9; delapan bab per mapel mengikuti rancangan tahunan aplikasi. Penerbitan ini menyelesaikan tiga mapel yang diminta, belum seluruh mata pelajaran kelas 7.
2. [Panduan Matematika 2025](https://repositori.kemendikdasmen.go.id/33608/) dan [PDF](https://repositori.kemendikdasmen.go.id/33608/1/5.%20Final%20Panduan%20Mata%20Pelajaran%20Matematika_12_09_2025_Revisi%203.pdf): bagian CP Fase D dan materi esensial bilangan, aljabar, pengukuran/geometri, data/peluang. Pemetaan meliputi bilangan bertanda, proporsi, ekuivalensi, batas linear, sudut, luas, data dan ruang sampel sederhana.
3. [Buku Matematika kelas VII](https://repositori.kemendikdasmen.go.id/35884/) dan [PDF](https://repositori.kemendikdasmen.go.id/35884/1/Matematika-BS-KLS-VII.pdf): daftar isi dan bagian bilangan bulat/rasional, rasio, bentuk aljabar untuk memeriksa prasyarat awal SMP. Soal buku tidak disalin. Bab aplikasi tidak diklaim identik dengan daftar isi satu buku ini.
4. [Panduan Bahasa Indonesia 2025](https://repositori.kemendikdasmen.go.id/33598/) dan [PDF](https://repositori.kemendikdasmen.go.id/33598/1/4.%20Panduan%20Mata%20Pelajaran%20Bahasa%20Indonesia_16_09_2025_Revisi%203.pdf): CP Fase D dan tipe teks esensial. Soal berfokus rincian, sebab-akibat fiksi, instruksi bersyarat, kredibilitas berita, puisi rakyat, korespondensi, tanggapan berbukti dan revisi/presentasi. Puisi, surat, nama, berita latihan, dan cerita baru merupakan karya latihan, bukan laporan peristiwa nyata.
5. [Panduan IPA 2025](https://repositori.kemendikdasmen.go.id/33613/) dan [PDF](https://repositori.kemendikdasmen.go.id/33613/1/8.%20Final%20Panduan%20Mata%20Pelajaran%20IPA_16_sep_2025_revisi%203.pdf): CP Fase D, identifikasi makhluk hidup, keterampilan proses/ketidakpastian, materi, kalor/pemuaian, gerak/gaya, ekologi dan posisi Bumi–Bulan–Matahari. Judul katalog dan sampul mempunyai tambahan teks jenjang yang membingungkan; isi dokumen secara jelas menjelaskan Fase D untuk SMP dan E untuk kelas X. Dokumen dipakai menurut bagian isi yang relevan.
6. [ACS: perilaku siswa dalam laboratorium](https://institute.acs.org/acs-center/lab-safety/education-training/high-school-labs/student-lab-code-of-conduct.html): instruksi, pengawasan, bahan tak dikenal, perlindungan dan pelaporan. Dipakai untuk prinsip keselamatan umum, bukan menggantikan SOP sekolah atau memindahkan kewajiban administrasi/standar Amerika secara otomatis ke Indonesia.
7. [NASA: pertanyaan tentang Bulan](https://science.nasa.gov/moon/top-moon-questions/): membedakan fase dari bayangan Bumi saat gerhana. [NASA: sebab musim](https://spaceplace.nasa.gov/seasons/en/): kemiringan sumbu dan penyinaran antarkedua belahan, bukan penjelasan tunggal jarak ke Matahari.
8. Keempat PDF utama berhasil diunduh dan diekstrak untuk membaca bagian relevan. Pembuka web gagal pada beberapa PDF besar/timeout; pembacaan dilanjutkan melalui unduhan lokal. Tidak mengklaim membaca setiap halaman atau memakai seluruh latihan buku. Jejak URL dan SHA tersimpan di [catatan riset](../../../../scripts/smp7_stage1/RESEARCH.json).
9. Batas asesmen: pilihan ganda menilai pengetahuan dan keputusan, tetapi tidak menggantikan praktik laboratorium, kegiatan pengamatan langsung, karya tulis utuh, diskusi, atau presentasi nyata. Label sulit merupakan penilaian editorial; belum diuji pada peserta atau ditetapkan setara olimpiade tertentu.
'''
(BASE/'RESEARCH-TAHAP-1.md').write_text(research)
readme='''# Bank soal kelas 7 SMP

1. Tahap 1 selesai: **Matematika, Bahasa Indonesia, dan IPA**, masing-masing delapan materi. Total **24 materi/2.400 soal aktif**.
2. Setiap materi berisi 100 soal: 30 mudah, 30 sedang, 40 sulit, dengan empat pilihan, kunci, dan pembahasan. Total 720 mudah/720 sedang/960 sulit.
3. Komposisi **1.860 baru/540 dasar terkurasi ber-ID bersama**. Seluruh 960 sulit merupakan butir baru. Dasar SD diposisikan sebagai prasyarat dan tidak disamarkan sebagai soal baru. Semua versi sumber dipertahankan.
4. Jumlah butir mencakup beberapa pertanyaan pada satu bacaan/kasus serta variasi desain hitungan; bukan 2.400 konteks independen. Kesulitan belum dikalibrasi pada peserta atau seleksi olimpiade.
5. Semua isi cocok saat baca balik database: prompt, opsi berurutan, kunci, pembahasan, mapel, kelas, tingkat, status, fingerprint, serta media. Ada 28 gambar berbeda pada 30 referensi; hash/piksel tersimpan cocok. Isi, opsi, versi, dan cakupan lama seluruh 52.401 soal sumber tetap utuh; hanya 540 cakupan kelas 7 ditambahkan pada ID dasar bersama.
6. Ini belum menuntaskan semua mapel kelas 7. Selanjutnya disarankan Bahasa Inggris, Pendidikan Pancasila, dan IPS; teater, agama/kepercayaan, serta muatan lokal tetap dilewati sesuai instruksi.

## Paket

1. [Matematika — 8 materi/800 aktif](matematika/README.md).
2. [Bahasa Indonesia — 8 materi/800 aktif](bahasa-indonesia/README.md).
3. [IPA — 8 materi/800 aktif](ipa/README.md).

## Bukti dan pemeriksaan

1. [Riset dan batas sumber](RESEARCH-TAHAP-1.md).
2. [Audit impor dan pelestarian isi](AUDIT-TAHAP-1.json).
3. [Verifikasi sumber dan kurasi](VERIFIKASI-ISI-TAHAP-1.json).
4. [985 pemeriksaan numerik/simbolik terpisah](../../../../scripts/smp7_stage1/NUMERIC-VERIFICATION.json).
5. [Progres seluruh kelas](../../bank-soal-progres.md).

## Pemeriksaan mutu yang dilakukan

1. Pemetaan kelas, semester, materi, prasyarat, dan sumber resmi sebelum menyusun.
2. Peninjauan isi baru, syarat, sebab-akibat, kunci serta pembahasan. Perbaikan mencakup rumus yang belum terinterpolasi pada sepuluh stem statistik, penegasan inferensi famili/genus, dan penjelasan singkat.
3. 127 rumusan kunci diringkas secara eksplisit dengan makna dijaga; 21 kelompok pengecoh diganti dengan alternatif bukti yang masih dalam konteks. Beberapa stem generik IPA diganti penyelidikan dengan faktor berbeda; gaya aksi–reaksi diperdalam menjadi resultan pada satu benda.
4. Matematika dan IPA kuantitatif dihitung kembali melalui pecahan eksak, enumerasi, konservasi energi, ruang sampel, dan pembandingan opsi aljabar/pertidaksamaan. Pemeriksaan ini tidak menggantikan telaah pedagogis peserta.
5. Semua 24 ilustrasi baru dan empat gambar sumber ditinjau pada lembar kontak; penggaris dan geometri juga dibuka ukuran penuh. Sudut dan pembagi sudut digambar sesuai konstruksi. Skala dan syarat gambar dijelaskan.
6. Seluruh 24 preflight native lolos sebelum apply. Sesudahnya impor dan baca balik per materi, dilanjutkan audit seluruh 2.400 serta perbandingan snapshot privat. Tidak mengubah importer SD atau mengaktifkan draft lama.
'''
(BASE/'README.md').write_text(readme)
marker='smp7-stage1-20261129';addition=f'''\n<!-- {marker} -->

## Kelas 7 tahap 1 — Matematika, Bahasa Indonesia, IPA

1. Selesai 29 November 2026: seluruh delapan materi pada masing-masing mapel, total 24 materi/2.400 aktif; tiap materi 30 mudah/30 sedang/40 sulit.
2. Komposisi 1.860 baru/540 dasar terkurasi ber-ID bersama. Seluruh 960 sulit baru. Variasi angka dan bacaan/kasus bersama dicatat terbuka; kesulitan belum dikalibrasi peserta olimpiade.
3. Ada 985 cek hitungan/simbolik terpisah, perbaikan 127 rumusan pilihan dan 21 kelompok pengecoh. Semua 2.400 isi cocok saat baca balik; 28 gambar berbeda pada 30 referensi cocok hash/piksel. Seluruh 52.401 soal sumber beserta opsi/versi/cakupan lama tetap utuh.
4. [Katalog kelas 7](kelas-07-smp/bank-soal/README.md), [riset](kelas-07-smp/bank-soal/RESEARCH-TAHAP-1.md), [audit](kelas-07-smp/bank-soal/AUDIT-TAHAP-1.json), [verifikasi](kelas-07-smp/bank-soal/VERIFIKASI-ISI-TAHAP-1.json).
5. Baru tiga mapel kelas 7 yang selesai. Berikutnya Bahasa Inggris, Pendidikan Pancasila, IPS; teater, agama/kepercayaan dan muatan lokal tetap dilewati.

<!-- /{marker} -->
'''
p=ROOT/'docs/kurikulum/bank-soal-progres.md';current=p.read_text();assert marker not in current;p.write_text(current+addition)
p=ROOT/'docs/kurikulum/README.md';current=p.read_text();assert marker not in current;p.write_text(current+f'\n<!-- {marker} -->\n\nBank soal tiga mapel prioritas kelas 7 selesai: [24 materi/2.400 aktif](kelas-07-smp/bank-soal/README.md), terdiri atas 1.860 baru dan 540 dasar dengan ID bersama. Ini belum seluruh mapel kelas 7.\n\n<!-- /{marker} -->\n')
# Correct the context-count metadata: standalone non-context items are not one shared case.
content=json.loads((HERE/'CONTENT-VERIFICATION.json').read_text())
for e in content['materials']:
 p=ROOT/next(x['folder']for x in report['materials']if x['subject']==e['subject']and x['number']==e['material']);a=json.loads((p/'AUTHORING.json').read_text());direct=sum(q['source'].get('case')==0 for q in a if'existing'not in q);contexts={(q['source']['authoring_file'],q['source']['case'])for q in a if'existing'not in q and q['source'].get('case',0)>0};e['new_reading_or_science_contexts']=len(contexts);e['new_standalone_text_items']=direct
 k=json.loads((p/'KURASI.json').read_text());k.update(new_reading_or_science_contexts=len(contexts),new_standalone_text_items=direct);(p/'KURASI.json').write_text(json.dumps(k,ensure_ascii=False,indent=2)+'\n')
(HERE/'CONTENT-VERIFICATION.json').write_text(json.dumps(content,ensure_ascii=False,indent=2)+'\n');(BASE/'VERIFIKASI-ISI-TAHAP-1.json').write_text((HERE/'CONTENT-VERIFICATION.json').read_text())
(HERE/'WORK.md').write_text('''# Kelas 7 tahap 1 — selesai

1. 29 November 2026: Matematika, Bahasa Indonesia, IPA, masing-masing delapan materi. Total 24/2.400 diimpor dan aktif; 30 mudah/30 sedang/40 sulit tiap materi.
2. Ada 1.860 baru/540 dasar ber-ID bersama; seluruh 960 sulit baru. Kuantitatif memakai 213 desain dengan lima variasi masing-masing, sebagian berupa situasi konsep berbeda. Teks baru memuat 116 konteks dan 15 soal mandiri, dengan beberapa pertanyaan per konteks.
3. Sumber utama panduan Fase D resmi dan buku VII diunduh; NASA dan ACS untuk konsep khusus. Batas pembacaan dalam RESEARCH-TAHAP-1.md. Tidak menyalin latihan buku atau mengklaim kesulitan terkalibrasi peserta.
4. 985 cek hitungan/simbolik; perbaikan 127 rumusan pilihan,21 set pengecoh,10 stem interpolasi statistik,penjelasan singkat,genus/famili,dan beberapa desain IPA yang terlalu generik. Seluruh sumber diikat dengan hash. Pilihan diperiksa lagi sesudah ekspor.
5. 24 ilustrasi baru dan empat sumber diperiksa pada lembar kontak; geometri serta penggaris dibuka penuh. 30 referensi pada 28 gambar berbeda cocok hash serta piksel tersimpan.
6. Seluruh preflight native lolos sebelum apply. Semua 2.400 prompt,opsi berurutan,kunci,pembahasan,mapel,kelas,tingkat,status,fingerprint,dan media cocok baca balik.
7. Snapshot privat /root/backups/smp7-stage1-20261129/before.json dan after.json. Semua52.401soal lama termasuk opsi,metadata,versi,dan cakupan lama persis tetap. Hanya540IDdasar mendapat cakupan kelas7tambahan;1.860IDbaru.
8. Importer SD tidak disentuh; alat khusus Import_reviewed_smp7_material dan wrapper hanya grade7tiga mapel. Tidak ada agen tambahan,commit,atau deploy. Statusdraft lama tidak diubah.
9. Hanya24baris CSVtarget diaktifkan. Katalog/progres lama dipertahankan dengan marker smp7-stage1-20261129. Paket terbit dibekukan: jangan jalankan build/penulis/kurasi penulis ulang. Revisi konten harus melalui versi dan pembacaan IDbersama.
10. Katalog publik docs/kurikulum/kelas-07-smp/bank-soal/README.md. Belum seluruhkelas7. Berikutnya BahasaInggris,PendidikanPancasila,IPS. Langkahterakhir:verify_files.py dan hasil ringkas kepada pengguna.
''')
print('Documents written; 24 material READMEs, 3 subject indexes and grade7 index.')
