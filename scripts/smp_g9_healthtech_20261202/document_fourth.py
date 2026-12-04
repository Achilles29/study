from core import *
import os,shutil
report=json.loads((HERE/'CHECKPOINT-1200.json').read_text());assert report['completed_materials']==report['pending_materials']==12
names={'pjok':'PJOK','informatika':'Informatika','koding-dan-kecerdasan-artifisial':'Koding dan Kecerdasan Artifisial'}
parent=ROOT/'docs/kurikulum/kelas-09-smp/audit-pjok-informatika-koding-20261202';audit=parent/'tahap-04';audit.mkdir(exist_ok=True)
for src,dst in [('CHECKPOINT-1200.json','CHECKPOINT-1200.json'),('RESEARCH.json','RISET-1200.json'),('EDITORIAL.json','CATATAN-KURASI-1200.json'),('FOURTH-NUMERIC-VERIFICATION.json','UJI-MATERI-04.json'),('STAGE04-REVIEW.json','REVIEW-SEBELUM-IMPOR.json')]:shutil.copyfile(HERE/src,audit/dst)
def rel(p,start):return os.path.relpath(p,start)
lines=['# Materi keempat kelas 9 — 4 Desember 2026','',
'1. PJOK, Informatika, serta Koding dan Kecerdasan Artifisial: materi keempat telah ditulis, dikurasi, diimpor, dan aktif. Putaran ini menambah **300 soal baru**, masing-masing materi 30 mudah, 30 sedang, 40 sulit, empat pilihan, kunci, dan pembahasan.',
'2. Bank soal semester 1 ketiga mapel kini terisi: **4 materi / 400 soal per mapel**. Kumulatif **12 dari 24 materi / 1.200 soal aktif**. Masih 12 materi / 1.200 soal semester 2 belum dibuat; keseluruhan target belum selesai.',
'3. Seluruh 1.200 ekspor cocok dengan data aplikasi pada baca balik. Ada 99 pemeriksaan hitungan, penelusuran dan batas terpilih pada materi keempat; kumulatif 396 pemeriksaan. Ini tidak menggantikan penilaian makna seluruh soal.',
'4. Seluruh 72.880 soal yang ada sebelum putaran ini, termasuk opsi, cakupan dan versi, tetap identik pada snapshot sesudahnya. Putaran ini menambah tepat 300 ID tanpa penghapusan. Kelas 9 kini 6.000 soal aktif pada 60 materi.',
'5. Tiga gambar baru digunakan pada 30 soal. Kumulatif sebelas gambar pada 86 soal; gambar baru dilihat langsung, checksum sumber dan file tersimpan diperiksa, serta piksel dibandingkan. Tidak dilakukan uji halaman melalui peramban.',
'6. Tidak ada teks soal baru yang sama persis dengan 72.880 soal sebelumnya setelah normalisasi spasi dan penanda gambar. Pemeriksaan ini tidak membuktikan seluruh konsep berbeda.',
'7. Soal sulit memakai penalaran sesuai mapel dan kasus yang didefinisikan. Label sulit belum dikalibrasi peserta kompetisi. Soal pilihan ganda mendampingi praktik dan proyek.','',
'## Paket baru','']
for i,s in enumerate(SUBJECTS,1):
 r=next(r for r in report['published']if r['subject']==s and r['material']==4);p=ROOT/r['folder'];assert r['semester']=='1'
 lines.append(f"{i}. **{names[s]} — {r['topic']}**: [soal dan pembahasan]({rel(p/'SOAL-DAN-PEMBAHASAN.md',audit)}); [CSV]({rel(p/'impor.csv',audit)}); [kurasi]({rel(p/'KURASI.json',audit)}); [bukti impor]({rel(p/'import-receipt.json',audit)}).")
lines+=['','## Isi dan kurasi','',
'1. PJOK berisi pola langkah, respons cermin/ikuti yang didefinisikan, tumpuan, latihan pasangan nonkontak, urutan gerak, alternatif kegiatan, rubrik per komponen, isyarat, kendali ruang dan refleksi proses. Aturan kegiatan sekolah tidak diklaim sebagai regulasi kejuaraan.',
'2. Informatika memakai pseudocode dengan konvensi jelas. Kasus mencakup sentinel nol yang netral pada jumlah tetapi bukan hitungan, batas indeks, dan/atau, daftar bersama, keadaan antar-panggilan, penghentian, konversi gagal, ambang total, lintasan robot, dan maksimum negatif.',
'3. Koding/KA membedakan belajar dan inferensi, klasifikasi/regresi/pengelompokan, calon ambang, garis sederhana, tetangga terdekat, pusat kelompok, hafalan dan generalisasi, kebijakan tinjauan, petunjuk latar, serta pembaruan berversi. Seluruh rumus simulasi diberikan; hasil tidak dianggap jaminan dunia nyata.',
'4. Penulis membaca kembali soal, empat pilihan, kunci dan pembahasan. Pemeriksaan angka dilakukan melalui kode terpisah yang mengikat hash dan baris draf. Belum ada penelaah pendidik independen atau kalibrasi peserta.',
'5. CP berlaku per fase. Bab dan semester mengikuti rancangan repository; tutorial profesional yang dirujuk hanya dipakai untuk memeriksa konsep, bukan klaim kewajiban kurikulum SMP.',
'6. Stimulus bersama hanya ditampilkan sekali dalam Markdown untuk keterbacaan. CSV dan aplikasi menyertakan stimulus penuh per butir. Paket yang sudah terbit dikunci dari impor ulang.','',
'## Bukti pemeriksaan','',
'1. [Audit kumulatif](CHECKPOINT-1200.json); [99 pemeriksaan materi keempat](UJI-MATERI-04.json); [review sebelum impor](REVIEW-SEBELUM-IMPOR.json).',
'2. [Riset dan batas pembacaan sumber](RISET-1200.json); [catatan kurasi](CATATAN-KURASI-1200.json).',
'3. [Riwayat materi ketiga](../tahap-03/README.md); [riwayat checkpoint 600](../CHECKPOINT-600.json).','',
'## Materi semester 2 yang tersisa','']
for s in SUBJECTS:
 lines += [f'### {names[s]}','']
 for r in report['pending']:
  if r['mapel']==s:lines.append(f"{r['nomor_materi']}. {r['materi']} — belum dibuat, semester {r['semester']}.")
 lines.append('')
(audit/'README.md').write_text('\n'.join(lines))
for s in SUBJECTS:
 folder=ROOT/'docs/kurikulum/kelas-09-smp/bank-soal'/s;p=folder/'README.md';back=BACK/f'{s}-catalog-before-stage04.md'
 if p.exists()and not back.exists():back.write_bytes(p.read_bytes());back.chmod(0o600)
 text=[f'# {names[s]} — bank soal kelas 9','',
'1. Status: semester 1 terisi, 4 dari 8 materi / 400 soal aktif. Empat materi semester 2 belum dibuat.',
'2. Setiap materi aktif memiliki 30 mudah, 30 sedang, 40 sulit beserta kunci dan pembahasan.',
f"3. [Audit terkini dan pekerjaan tersisa]({rel(audit/'README.md',folder)}).",'','## Materi','']
 for r in SCOPE:
  if r['mapel']!=s:continue
  target=ROOT/r['folder'];text.append(f"{r['nomor_materi']}. [{r['materi']}]({target.name}/README.md) — aktif, 100 soal, semester {r['semester']}."if(target/'import-receipt.json').exists()else f"{r['nomor_materi']}. {r['materi']} — belum dibuat, semester {r['semester']}.")
 p.write_text('\n'.join(text)+'\n')
marker='smp-g9-healthtech-stage04-20261204'
def banner(path,body):
 original=path.read_text();start='<!-- '+marker+' -->';end='<!-- /'+marker+' -->'
 if start in original:
  first,rest=original.split(start,1);_,last=rest.split(end,1);new=first+start+'\n\n'+body+'\n\n'+end+last
 else:new=start+'\n\n'+body+'\n\n'+end+'\n\n---\n\n## Riwayat kondisi sebelumnya\n\n'+original
 assert path.read_text()==original,'Concurrent document change';path.write_text(new)
body=['# Bank soal kelas 9 SMP — status terbaru','',
'1. Aktif **6.000 soal / 60 materi**. Enam mapel sudah lengkap delapan materi. PJOK, Informatika, Koding/KA kini masing-masing empat dari delapan materi / 400 soal: bank soal semester 1 terisi, semester 2 belum.',
'2. Putaran materi keempat menambah 300 soal. Capaian ketiga mapel menjadi 12 dari 24 materi / 1.200 soal. Masih 12 materi / 1.200 soal yang belum dibuat.',
'3. [Audit terbaru, berkas impor, dan daftar tersisa](../audit-pjok-informatika-koding-20261202/tahap-04/README.md). Seluruh 1.200 cocok saat baca balik; 396 pemeriksaan hitungan dan penelusuran terpilih lolos.',
'4. Berikutnya materi 5: Rangkaian senam; Sistem komputer dan jaringan; Evaluasi model serta kesalahan.',
'5. Matematika materi 2–3 tetap memiliki keterangan [pengayaan transisi Fase E](../matematika.md). Label sulit belum dikalibrasi peserta kompetisi.','',
'## Katalog saat ini','']
for i,(s,title)in enumerate([('matematika','Matematika'),('ipa','IPA'),('bahasa-indonesia','Bahasa Indonesia'),('ips','IPS'),('bahasa-inggris','Bahasa Inggris'),('pendidikan-pancasila','Pendidikan Pancasila'),*names.items()],1):
 text='4/8 materi — 400 aktif, semester 2 belum'if s in names else'8/8 materi — 800 aktif';body.append(f'{i}. [{title}]({s}/README.md) — {text}.')
banner(ROOT/'docs/kurikulum/kelas-09-smp/bank-soal/README.md','\n'.join(body))
banner(ROOT/'docs/kurikulum/bank-soal-progres.md','\n'.join(['## Pembaruan materi keempat kelas 9 — 4 Desember 2026','',
'1. PJOK, Informatika, Koding dan Kecerdasan Artifisial: materi 1–4 aktif pada setiap mapel, kumulatif 12 materi / 1.200 soal baru. Bank soal semester 1 terisi; masih 12 materi semester 2 dari target 24 materi.',
'2. Putaran ini menambah 300 soal, tiap materi 30 mudah, 30 sedang, 40 sulit. Seluruh 1.200 ekspor cocok dengan data aplikasi; 396 pemeriksaan hitungan dan penelusuran terpilih lolos.',
'3. Kelas 9 kini 6.000 soal / 60 materi aktif. Seluruh 72.880 soal yang ada sebelum putaran ini tetap utuh pada snapshot.',
'4. [Katalog kelas 9](kelas-09-smp/bank-soal/README.md); [audit terbaru dan pekerjaan tersisa](kelas-09-smp/audit-pjok-informatika-koding-20261202/tahap-04/README.md).',
'5. Berikutnya materi 5–8 ketiga mapel. Seni Teater tetap dilewati; label sulit merupakan penilaian editorial.']))
banner(parent/'README.md','\n'.join(['# Pembaruan terbaru — 1.200 soal pada tiga mapel kelas 9','',
'1. Materi 1–4 masing-masing PJOK, Informatika, Koding/KA aktif: 12 materi / 1.200 soal. Bank soal semester 1 terisi; masih 12 materi semester 2.',
'2. [Buka audit terkini, tiga paket baru, dan daftar tersisa](tahap-04/README.md).',
'3. Bagian di bawah adalah riwayat checkpoint sebelumnya; angka lama tidak menggambarkan status terkini.']))
(HERE/'WORK.md').write_text('# Kelas 9: PJOK, Informatika, Koding dan KA\n\n1. Status berlangsung, belum selesai. Target 24 materi / 2.400 soal; capaian **12 materi / 1.200 aktif**, empat materi pada setiap mapel. Bank soal semester 1 terisi; masih 12 materi semester 2.\n2. Berikutnya materi 5: PJOK Rangkaian senam, Informatika Sistem komputer dan jaringan, Koding/KA Evaluasi model serta kesalahan. Lanjut materi 6–8.\n3. [Checkpoint terbaru](CHECKPOINT-1200.json); [99 uji materi keempat](FOURTH-NUMERIC-VERIFICATION.json); [audit terbaca](../../docs/kurikulum/kelas-09-smp/audit-pjok-informatika-koding-20261202/tahap-04/README.md).\n4. Snapshot privat /root/backups/smp-g9-healthtech-20261202: before.json awal 71.980; before-stage04.json sebelum putaran ini 72.880; checkpoint-1200.json sesudah 73.180. Jangan timpa snapshot. after.json belum dibuat karena target belum selesai.\n5. Dua belas paket terbit dibekukan. Jangan mengubah draf/CSV aktif atau mengimpor ulang. Revisi harus melalui versi yang benar.\n6. Alat checkpoint dan document lama adalah riwayat. Gunakan verify_1200.py, document_fourth.py, verify_files_1200.py untuk tahap ini; jangan menurunkan katalog dengan generator lama.\n7. Putaran 4 Desember menambah 300 soal asli, 3 gambar/30 referensi, 99 uji terpilih. Kumulatif 11 gambar/86 referensi, 396 uji. Tidak ada perubahan UI, commit atau deploy.\n')
print('Updated catalogs to 1200; archived earlier checkpoints and histories retained')
