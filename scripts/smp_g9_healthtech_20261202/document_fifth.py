from core import *
import os,shutil
report=json.loads((HERE/'CHECKPOINT-1500.json').read_text());assert report['completed_materials']==15 and report['pending_materials']==9
names={'pjok':'PJOK','informatika':'Informatika','koding-dan-kecerdasan-artifisial':'Koding dan Kecerdasan Artifisial'}
parent=ROOT/'docs/kurikulum/kelas-09-smp/audit-pjok-informatika-koding-20261202';audit=parent/'tahap-05';audit.mkdir(exist_ok=True)
for src,dst in [('CHECKPOINT-1500.json','CHECKPOINT-1500.json'),('RESEARCH.json','RISET-1500.json'),('EDITORIAL.json','CATATAN-KURASI-1500.json'),('FIFTH-NUMERIC-VERIFICATION.json','UJI-MATERI-05.json'),('STAGE05-REVIEW.json','REVIEW-SEBELUM-IMPOR.json')]:shutil.copyfile(HERE/src,audit/dst)
def rel(p,start):return os.path.relpath(p,start)
lines=['# Materi kelima kelas 9 — 4 Desember 2026','',
'1. PJOK, Informatika, serta Koding dan Kecerdasan Artifisial: materi kelima telah ditulis, dikurasi, diimpor, dan aktif. Putaran ini menambah **300 soal baru**. Tiap materi memiliki 30 mudah, 30 sedang, 40 sulit, empat pilihan, kunci dan pembahasan.',
'2. Kumulatif tiga mapel: **15 dari 24 materi / 1.500 soal aktif**, masing-masing 5 dari 8 materi / 500 soal. Semester 1 terisi dan satu materi semester 2 pada tiap mapel sudah aktif. Masih 9 materi / 900 soal; keseluruhan target belum selesai.',
'3. Seluruh 1.500 ekspor cocok dengan data aplikasi ketika dibaca balik. Sebanyak 90 pemeriksaan hitungan, penelusuran dan batas terpilih pada materi kelima lolos; kumulatif lima tahap 486 pemeriksaan. Pemeriksaan otomatis bukan bukti semantik seluruh soal.',
'4. Seluruh 73.180 soal yang ada sebelum putaran ini, beserta opsi, cakupan dan versi, tetap identik pada snapshot sesudahnya. Ada tepat 300 ID baru tanpa penghapusan. Kelas 9 kini memiliki 6.300 soal aktif pada 63 materi; mapel/program lain tetap mengikuti progres keseluruhan.',
'5. Tiga gambar baru dipakai pada 24 soal. Kumulatif empat belas gambar pada 110 soal. Gambar baru dilihat langsung; checksum sumber dan file tersimpan serta kesamaan piksel diperiksa. Uji halaman melalui peramban tidak dilakukan pada tahap ini.',
'6. Tidak ada teks soal baru yang sama persis dengan 73.180 soal sebelumnya setelah normalisasi spasi dan penanda gambar. Pemeriksaan ini tidak membuktikan seluruh kemiripan konsep telah dieliminasi.',
'7. Label sulit merupakan penilaian editorial, belum kalibrasi peserta kompetisi. Soal pilihan ganda mendampingi praktik atau proyek.','',
'## Tiga paket baru','']
for i,s in enumerate(SUBJECTS,1):
 r=next(r for r in report['published']if r['subject']==s and r['material']==5);p=ROOT/r['folder'];assert r['semester']=='2'
 lines.append(f"{i}. **{names[s]} — {r['topic']}**: [baca soal]({rel(p/'SOAL-DAN-PEMBAHASAN.md',audit)}); [CSV]({rel(p/'impor.csv',audit)}); [kurasi]({rel(p/'KURASI.json',audit)}); [bukti impor]({rel(p/'import-receipt.json',audit)}).")
lines+=['','## Isi dan kurasi','',
'1. PJOK membahas bentuk, keseimbangan, tumpuan, level, arah, transisi, durasi, kendali akhir, ruang, bantuan, koordinasi pasangan dan revisi rangkaian. Tugas gerak dibatasi pada pembelajaran yang dipilih guru; matras tidak dianggap jaminan semua unsur aman.',
'2. Informatika membedakan pengolahan dan penyajian, RAM dan penyimpanan, jadwal satu inti, LAN dan jalur luar, DNS, klien-server serta cache. Kasus alamat privat, bit/byte dan komponen waktu memakai asumsi eksplisit agar model tidak disalahartikan sebagai seluruh sistem nyata.',
'3. Koding/KA memakai rumus metrik yang diberikan. Kasus menguji penyebut presisi/recall, penyebut nol, F1, ketimpangan kategori, perubahan ambang, biaya kesalahan, perbandingan berpasangan, galat numerik, kelompok, perkiraan peluang, validasi, acuan dan tinjauan petugas.',
'4. Kalimat satuan MSE diperjelas sebelum impor: acuan dan perkiraan memakai satuan yang sama, sedangkan MSE bersatuan kuadrat besaran asal. Kasus ambang menunjukkan contoh konkret ketika presisi turun; tidak mengajarkan peningkatan presisi sebagai jaminan mutlak.',
'5. Penulis membaca ulang soal, empat opsi, kunci dan pembahasan. Pemeriksaan terpilih memakai kode referensi terpisah dan mengikat hash serta baris draf. Belum ada penelaah pendidik independen atau kalibrasi peserta.',
'6. CP berlaku per fase; penomoran dan semester mengikuti rancangan repository. Definisi teknis dari sumber resmi dipakai untuk pengecekan konsep; kasus dan angka disusun sendiri.',
'7. Stimulus bersama ditampilkan sekali di Markdown untuk keterbacaan. CSV dan aplikasi tetap membawa stimulus penuh per butir. Paket terbit dikunci dari impor ulang.','',
'## Bukti pemeriksaan','',
'1. [Audit kumulatif](CHECKPOINT-1500.json); [90 pemeriksaan materi kelima](UJI-MATERI-05.json); [review sebelum impor](REVIEW-SEBELUM-IMPOR.json).',
'2. [Riset dan batas pembacaan](RISET-1500.json); [catatan kurasi](CATATAN-KURASI-1500.json).',
'3. [Riwayat materi keempat](../tahap-04/README.md); [riwayat checkpoint 600](../CHECKPOINT-600.json).','',
'## Pekerjaan tersisa','']
for s in SUBJECTS:
 lines += [f'### {names[s]}','']
 for r in report['pending']:
  if r['mapel']==s:lines.append(f"{r['nomor_materi']}. {r['materi']} — belum dibuat, semester {r['semester']}.")
 lines.append('')
(audit/'README.md').write_text('\n'.join(lines))
for s in SUBJECTS:
 folder=ROOT/'docs/kurikulum/kelas-09-smp/bank-soal'/s;p=folder/'README.md';back=BACK/f'{s}-catalog-before-stage05.md'
 if p.exists()and not back.exists():back.write_bytes(p.read_bytes());back.chmod(0o600)
 text=[f'# {names[s]} — bank soal kelas 9','',
'1. Status: 5 dari 8 materi / 500 soal aktif. Semester 1 terisi; materi pertama semester 2 aktif, tiga materi berikutnya belum dibuat.',
'2. Setiap materi aktif memiliki 30 mudah, 30 sedang, 40 sulit beserta kunci dan pembahasan.',
f"3. [Audit terkini dan pekerjaan tersisa]({rel(audit/'README.md',folder)}).",'','## Materi','']
 for r in SCOPE:
  if r['mapel']!=s:continue
  target=ROOT/r['folder'];text.append(f"{r['nomor_materi']}. [{r['materi']}]({target.name}/README.md) — aktif, 100 soal, semester {r['semester']}."if(target/'import-receipt.json').exists()else f"{r['nomor_materi']}. {r['materi']} — belum dibuat, semester {r['semester']}.")
 p.write_text('\n'.join(text)+'\n')
marker='smp-g9-healthtech-stage05-20261204'
def banner(path,body):
 original=path.read_text();start='<!-- '+marker+' -->';end='<!-- /'+marker+' -->'
 if start in original:
  first,rest=original.split(start,1);_,last=rest.split(end,1);new=first+start+'\n\n'+body+'\n\n'+end+last
 else:new=start+'\n\n'+body+'\n\n'+end+'\n\n---\n\n## Riwayat kondisi sebelumnya\n\n'+original
 assert path.read_text()==original,'Concurrent document change';path.write_text(new)
body=['# Bank soal kelas 9 SMP — status terbaru','',
'1. Aktif **6.300 soal / 63 materi**. Enam mapel sudah lengkap delapan materi. PJOK, Informatika, Koding/KA masing-masing lima dari delapan materi / 500 soal.',
'2. Putaran materi kelima menambah 300 soal. Capaian ketiga mapel menjadi 15 dari 24 materi / 1.500 soal. Masih 9 materi / 900 soal; ketiganya belum lengkap.',
'3. [Audit terbaru, berkas impor, dan daftar tersisa](../audit-pjok-informatika-koding-20261202/tahap-05/README.md). Seluruh 1.500 cocok saat baca balik; 486 pemeriksaan hitungan dan penelusuran terpilih lolos.',
'4. Berikutnya materi 6: Aktivitas ritmik; Keamanan informasi; Privasi dan kepemilikan data.',
'5. Matematika materi 2–3 tetap memiliki keterangan [pengayaan transisi Fase E](../matematika.md). Label sulit belum dikalibrasi peserta kompetisi. Mapel/program lain mengikuti progres keseluruhan.','',
'## Katalog saat ini','']
for i,(s,title)in enumerate([('matematika','Matematika'),('ipa','IPA'),('bahasa-indonesia','Bahasa Indonesia'),('ips','IPS'),('bahasa-inggris','Bahasa Inggris'),('pendidikan-pancasila','Pendidikan Pancasila'),*names.items()],1):
 text='5/8 materi — 500 aktif, tiga materi belum'if s in names else'8/8 materi — 800 aktif';body.append(f'{i}. [{title}]({s}/README.md) — {text}.')
banner(ROOT/'docs/kurikulum/kelas-09-smp/bank-soal/README.md','\n'.join(body))
banner(ROOT/'docs/kurikulum/bank-soal-progres.md','\n'.join(['## Pembaruan materi kelima kelas 9 — 4 Desember 2026','',
'1. PJOK, Informatika, Koding dan Kecerdasan Artifisial: materi 1–5 aktif pada setiap mapel, kumulatif 15 materi / 1.500 soal baru. Masih 9 materi semester 2 dari target 24 materi.',
'2. Putaran ini menambah 300 soal, tiap materi 30 mudah, 30 sedang, 40 sulit. Seluruh 1.500 ekspor cocok dengan data aplikasi; 486 pemeriksaan hitungan dan penelusuran terpilih lolos.',
'3. Kelas 9 kini 6.300 soal / 63 materi aktif. Seluruh 73.180 soal yang ada sebelum putaran ini tetap utuh pada snapshot.',
'4. [Katalog kelas 9](kelas-09-smp/bank-soal/README.md); [audit terbaru dan pekerjaan tersisa](kelas-09-smp/audit-pjok-informatika-koding-20261202/tahap-05/README.md).',
'5. Berikutnya materi 6–8 ketiga mapel. Seni Teater tetap dilewati; label sulit merupakan penilaian editorial.']))
banner(parent/'README.md','\n'.join(['# Pembaruan terbaru — 1.500 soal pada tiga mapel kelas 9','',
'1. Materi 1–5 masing-masing PJOK, Informatika, Koding/KA aktif: 15 materi / 1.500 soal. Masih 9 materi dari target ketiga mapel.',
'2. [Buka audit terkini, tiga paket baru, dan daftar tersisa](tahap-05/README.md).',
'3. Bagian di bawah merupakan riwayat checkpoint sebelumnya; angka lama tidak menggambarkan status terkini.']))
(HERE/'WORK.md').write_text('# Kelas 9: PJOK, Informatika, Koding dan KA\n\n1. Status berlangsung, belum selesai. Target 24 materi / 2.400 soal; capaian **15 materi / 1.500 aktif**, lima materi pada setiap mapel. Masih 9 materi semester 2.\n2. Berikutnya materi 6: PJOK Aktivitas ritmik, Informatika Keamanan informasi, Koding/KA Privasi dan kepemilikan data. Lanjut materi 7–8.\n3. [Checkpoint terbaru](CHECKPOINT-1500.json); [90 uji materi kelima](FIFTH-NUMERIC-VERIFICATION.json); [audit terbaca](../../docs/kurikulum/kelas-09-smp/audit-pjok-informatika-koding-20261202/tahap-05/README.md).\n4. Snapshot privat /root/backups/smp-g9-healthtech-20261202: before.json awal 71.980; before-stage05.json sebelum putaran ini 73.180; checkpoint-1500.json sesudah 73.480. Jangan timpa snapshot. after.json belum dibuat karena target belum selesai.\n5. Lima belas paket terbit dibekukan. Jangan mengubah draf/CSV aktif atau mengimpor ulang. Revisi harus melalui versi yang benar.\n6. Alat checkpoint dan document lama merupakan riwayat. Gunakan verify_1500.py, document_fifth.py, verify_files_1500.py untuk tahap ini; jangan menurunkan katalog dengan generator lama.\n7. Putaran ini menambah 300 soal asli, 3 gambar/24 referensi, 90 uji terpilih. Kumulatif 14 gambar/110 referensi, 486 uji. Tidak ada perubahan UI, commit atau deploy.\n')
print('Updated catalogs to 1500, retaining archived checkpoints and histories')
