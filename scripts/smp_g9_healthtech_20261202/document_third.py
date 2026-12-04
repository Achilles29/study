from core import *
import os,shutil
report=json.loads((HERE/'CHECKPOINT-900.json').read_text());assert report['completed_materials']==9 and report['pending_materials']==15
names={'pjok':'PJOK','informatika':'Informatika','koding-dan-kecerdasan-artifisial':'Koding dan Kecerdasan Artifisial'}
parent=ROOT/'docs/kurikulum/kelas-09-smp/audit-pjok-informatika-koding-20261202';audit=parent/'tahap-03';audit.mkdir(exist_ok=True)
for src,dst in [('CHECKPOINT-900.json','CHECKPOINT-900.json'),('RESEARCH.json','RISET-900.json'),('EDITORIAL.json','CATATAN-KURASI-900.json'),('THIRD-NUMERIC-VERIFICATION.json','UJI-MATERI-03.json'),('STAGE03-REVIEW.json','REVIEW-SEBELUM-IMPOR.json')]:shutil.copyfile(HERE/src,audit/dst)
def rel(p,start):return os.path.relpath(p,start)
lines=['# Materi ketiga PJOK, Informatika, serta Koding dan KA kelas 9','',
'1. Ketiga materi ketiga telah selesai ditulis, dikurasi, diimpor, dan diaktifkan: **300 soal baru**. Tiap materi memiliki 30 mudah, 30 sedang, 40 sulit, empat pilihan, kunci, dan pembahasan.',
'2. Capaian keseluruhan tiga mapel: **9 dari 24 materi, 900 soal aktif**. Setiap mapel baru terisi 3 dari 8 materi / 300 soal. Masih 15 materi / 1.500 soal yang belum dibuat; pekerjaan keseluruhan belum selesai.',
'3. Seluruh 900 ekspor cocok dengan basis data ketika dibaca balik. Sebanyak 105 pemeriksaan hitungan, penelusuran, dan batas terpilih pada materi ketiga lolos; kumulatif tiga tahap 297 pemeriksaan.',
'4. Seluruh 72.580 baris soal yang ada sebelum putaran materi ketiga, beserta opsi, cakupan, serta versi, tetap identik dalam snapshot sesudahnya. Putaran ini menambah tepat 300 ID, tanpa penghapusan. Kelas 9 sekarang 5.700 soal aktif pada 57 materi.',
'5. Tiga gambar baru telah dilihat langsung dan digunakan pada 18 soal. Kumulatif delapan gambar pada 56 soal; checksum sumber dan file tersimpan serta kesamaan piksel diperiksa. Tidak dilakukan uji halaman melalui peramban.',
'6. Sebelum impor, 73 soal sulit diperkuat pengecohnya dan satu pertanyaan kelompok berurutan diperjelas agar tidak menimbulkan pilihan ganda yang sama-sama benar. Tidak ada teks soal baru yang sama persis dengan 72.580 soal terdahulu setelah normalisasi spasi dan penanda gambar; ini bukan pemeriksaan seluruh kemiripan konsep.',
'7. Label sulit merupakan penilaian editorial, belum kalibrasi peserta olimpiade. Kasus PJOK tetap terkait atletik dan evaluasi gerak; pilihan ganda mendampingi praktik.','',
'## Paket baru','']
for i,s in enumerate(SUBJECTS,1):
 r=next(r for r in report['published']if r['subject']==s and r['material']==3);p=ROOT/r['folder']
 lines.append(f"{i}. **{names[s]} — {r['topic']}**, semester {r['semester']}: [baca soal]({rel(p/'SOAL-DAN-PEMBAHASAN.md',audit)}); [CSV]({rel(p/'impor.csv',audit)}); [kurasi]({rel(p/'KURASI.json',audit)}); [bukti impor]({rel(p/'import-receipt.json',audit)}).")
lines.extend(['','## Bukti pemeriksaan','',
'1. [Audit kumulatif 900 soal](CHECKPOINT-900.json); [105 pemeriksaan materi ketiga](UJI-MATERI-03.json); [catatan review sebelum impor](REVIEW-SEBELUM-IMPOR.json).',
'2. [Sumber riset dan batas pembacaan](RISET-900.json); [catatan kurasi per mapel dan materi](CATATAN-KURASI-900.json).',
'3. [Tahap 600 soal sebelumnya](../README.md); [uji materi pertama](../UJI-MATERI-01.json); [uji materi kedua](../UJI-MATERI-02.json).',
'4. CP berlaku per fase; bab dan pembagian semester mengikuti rancangan repository. Soal memakai definisi kasus yang jelas tanpa mengklaim seluruh istilah sebagai bab wajib nasional kelas 9.',
'5. Seluruh pemeriksaan angka mengikat hash dan baris draf sumber. Penelusuran terbatas dibedakan dari alasan umum dalam pembahasan; pemeriksaan otomatis tidak membuktikan makna seluruh soal.',
'6. Stimulus bersama hanya ditampilkan sekali di Markdown agar mudah dibaca. CSV dan aplikasi menyertakan stimulus penuh per butir. Paket aktif dikunci dari impor ulang.',
'7. Belum ada penelaah pendidik independen atau kalibrasi peserta pada tahap ini.','',
'## Pekerjaan berikutnya',''])
for s in SUBJECTS:
 lines.extend([f'### {names[s]}',''])
 for r in report['pending']:
  if r['mapel']==s:lines.append(f"{r['nomor_materi']}. {r['topic'] if 'topic'in r else r['materi']} — belum dibuat, semester {r['semester']}.")
 lines.append('')
(audit/'README.md').write_text('\n'.join(lines))
# Current subject catalogs; historical packet CSV and receipts stay untouched.
for s in SUBJECTS:
 folder=ROOT/'docs/kurikulum/kelas-09-smp/bank-soal'/s;p=folder/'README.md';back=BACK/f'{s}-catalog-before-stage03.md'
 if p.exists()and not back.exists():back.write_bytes(p.read_bytes());back.chmod(0o600)
 text=[f'# {names[s]} — bank soal kelas 9','',
'1. Status: sebagian selesai, 3 dari 8 materi / 300 soal aktif. Lima materi berikutnya belum dibuat.',
'2. Setiap materi aktif memiliki 30 mudah, 30 sedang, 40 sulit, beserta kunci dan pembahasan.',
f"3. [Audit terbaru dan pekerjaan tersisa]({rel(audit/'README.md',folder)}).",'','## Materi','']
 for r in SCOPE:
  if r['mapel']!=s:continue
  p2=ROOT/r['folder']
  text.append(f"{r['nomor_materi']}. [{r['materi']}]({p2.name}/README.md) — aktif, 100 soal, semester {r['semester']}."if(p2/'import-receipt.json').exists()else f"{r['nomor_materi']}. {r['materi']} — belum dibuat, semester {r['semester']}.")
 p.write_text('\n'.join(text)+'\n')
marker='smp-g9-healthtech-stage03-20261202'
def banner(path,body):
 original=path.read_text();start='<!-- '+marker+' -->';end='<!-- /'+marker+' -->'
 if start in original:
  first,rest=original.split(start,1);_,last=rest.split(end,1);new=first+start+'\n\n'+body+'\n\n'+end+last
 else:new=start+'\n\n'+body+'\n\n'+end+'\n\n---\n\n## Riwayat kondisi sebelumnya\n\n'+original
 assert path.read_text()==original,'Concurrent document change';path.write_text(new)
body=['# Bank soal kelas 9 SMP — status terbaru','',
'1. Aktif **5.700 soal / 57 materi**. Enam mapel lengkap delapan materi; PJOK, Informatika, serta Koding/KA masing-masing baru tiga dari delapan materi.',
'2. Putaran materi ketiga menambah 300 soal. Capaian ketiga mapel menjadi 9 dari 24 materi / 900 soal. Masih 15 materi / 1.500 soal belum dibuat.',
'3. [Audit terbaru dan berkas materi ketiga](../audit-pjok-informatika-koding-20261202/tahap-03/README.md). Seluruh 900 cocok saat baca balik; 297 pemeriksaan hitungan dan penelusuran terpilih lolos.',
'4. Berikutnya materi 4: Bela diri atau aktivitas alternatif; Pemrograman serta debugging; Pembelajaran mesin konseptual.',
'5. Matematika materi 2–3 tetap memiliki keterangan [pengayaan transisi Fase E](../matematika.md). Label sulit belum dikalibrasi peserta kompetisi.','',
'## Katalog saat ini','']
for i,(s,title)in enumerate([('matematika','Matematika'),('ipa','IPA'),('bahasa-indonesia','Bahasa Indonesia'),('ips','IPS'),('bahasa-inggris','Bahasa Inggris'),('pendidikan-pancasila','Pendidikan Pancasila'),*names.items()],1):
 count='3/8 materi — 300 aktif, belum lengkap'if s in names else'8/8 materi — 800 aktif';body.append(f'{i}. [{title}]({s}/README.md) — {count}.')
banner(ROOT/'docs/kurikulum/kelas-09-smp/bank-soal/README.md','\n'.join(body))
banner(ROOT/'docs/kurikulum/bank-soal-progres.md','\n'.join(['## Pembaruan materi ketiga kelas 9 — 2 Desember 2026','',
'1. PJOK, Informatika, Koding dan Kecerdasan Artifisial: materi 1–3 aktif pada setiap mapel, kumulatif sembilan materi / 900 soal baru. Masih 15 dari target 24 materi yang belum dibuat.',
'2. Putaran baru menambah 300 soal; setiap materi tetap 30 mudah, 30 sedang, 40 sulit. Seluruh 900 ekspor cocok dengan data aplikasi; 297 pemeriksaan hitungan/trace terpilih lolos.',
'3. Kelas 9 kini 5.700 soal / 57 materi aktif. Tidak ada perubahan pada 72.580 baris soal yang ada sebelum putaran ini.',
'4. [Katalog kelas 9](kelas-09-smp/bank-soal/README.md); [audit terbaru dan pekerjaan tersisa](kelas-09-smp/audit-pjok-informatika-koding-20261202/tahap-03/README.md).',
'5. Berikutnya materi 4 ketiga mapel, lalu materi 5–8. Seni Teater tetap dilewati; label sulit merupakan penilaian editorial.']))
banner(parent/'README.md','\n'.join(['# Pembaruan terbaru — 900 soal pada tiga mapel kelas 9','',
'1. Materi 1–3 masing-masing PJOK, Informatika, Koding/KA sudah aktif: sembilan materi / 900 soal. Target 24 materi belum selesai; masih 15 materi.',
'2. [Buka audit terkini, tiga paket baru, dan daftar tersisa](tahap-03/README.md).',
'3. Bagian di bawah merekam kondisi checkpoint 600 soal sebelumnya; angka di sana merupakan riwayat.']))
(HERE/'WORK.md').write_text('# Kelas 9: PJOK, Informatika, Koding dan KA\n\n1. Status berlangsung, belum selesai. Target 24 materi / 2.400 soal; capaian terkini **9 materi / 900 soal aktif**, tiga materi pada setiap mapel. Masih 15 materi.\n2. Materi 1–3 selesai; berikutnya materi 4: PJOK Bela diri atau aktivitas alternatif, Informatika Pemrograman serta debugging, Koding/KA Pembelajaran mesin konseptual. Lanjut materi 5–8.\n3. [Checkpoint terbaru](CHECKPOINT-900.json); [105 uji materi ketiga](THIRD-NUMERIC-VERIFICATION.json); [audit terbaca](../../docs/kurikulum/kelas-09-smp/audit-pjok-informatika-koding-20261202/tahap-03/README.md).\n4. Snapshot privat di /root/backups/smp-g9-healthtech-20261202: before.json awal 71.980 soal; before-stage03.json sebelum putaran ini 72.580; checkpoint-900.json sesudah 72.880. Jangan timpa snapshot. after.json belum dibuat karena keseluruhan belum selesai.\n5. Sembilan paket terbit dibekukan. Jangan mengubah draf/CSV aktif atau mengimpor ulang. Revisi harus melalui versi yang benar. Semua berkas materi sebelumnya terjaga.\n6. Alat checkpoint 600 dan document.py adalah riwayat. Gunakan verify_900.py, document_third.py, verify_files_900.py untuk tahap terbaru; jangan menurunkan katalog dengan menjalankan generator lama.\n7. Putaran ini menambah 300 soal asli, 3 gambar/18 referensi, 105 uji terpilih. Kumulatif 8 gambar/56 referensi, 297 uji. Tidak ada perubahan UI, commit atau deploy.\n')
print('Updated current catalogs to 900; archived 600 checkpoint and histories retained')
