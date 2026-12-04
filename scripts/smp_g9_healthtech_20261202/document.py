from core import *
import os,shutil,re
report=json.loads((HERE/'CHECKPOINT-600.json').read_text())
assert report['status']=='in_progress'and report['completed_materials']==6
names={'pjok':'PJOK','informatika':'Informatika','koding-dan-kecerdasan-artifisial':'Koding dan Kecerdasan Artifisial'}
audit=ROOT/'docs/kurikulum/kelas-09-smp/audit-pjok-informatika-koding-20261202';audit.mkdir(exist_ok=True)
for src,dst in [('CHECKPOINT-600.json','CHECKPOINT-600.json'),('RESEARCH.json','RISET.json'),('EDITORIAL.json','CATATAN-KURASI.json'),('NUMERIC-VERIFICATION.json','UJI-MATERI-01.json'),('SECOND-NUMERIC-VERIFICATION.json','UJI-MATERI-02.json')]:shutil.copyfile(HERE/src,audit/dst)
def rel(p,parent):return os.path.relpath(p,parent)
lines=['# Progres PJOK, Informatika, serta Koding dan KA kelas 9','',
'1. Status **belum selesai**: 6 dari 24 materi telah diimpor dan aktif; 18 materi belum dibuat. Target keseluruhan 2.400 soal, capaian saat pemeriksaan ini 600 soal baru.',
'2. Ketiga mapel masing-masing memiliki dua materi awal aktif, yaitu 200 soal. Setiap materi berisi 30 mudah, 30 sedang, dan 40 sulit, beserta empat pilihan, kunci, dan pembahasan.',
'3. Seluruh 600 ekspor cocok dengan data aplikasi saat dibaca balik. Ada 192 pemeriksaan hitungan, batas, dan penelusuran terpilih. Pemeriksaan otomatis ini tidak menggantikan telaah makna soal.',
'4. Sebanyak 71.980 baris soal lama beserta opsi, cakupan, dan versi tetap identik pada snapshot sebelum dan sesudah. Tidak ada ID dihapus. Kelas 9 kini memiliki 5.400 soal aktif: enam mapel lengkap dan tiga mapel yang baru terisi sebagian.',
'5. Lima ilustrasi asli digunakan pada 38 soal. File sumber dan file tersimpan diperiksa checksum serta kesamaan piksel; kelimanya dilihat langsung. Uji antarmuka melalui peramban tidak dilakukan pada tahap ini.',
'6. Label sulit adalah penilaian editorial dan belum dikalibrasi peserta olimpiade. Soal sulit PJOK menilai analisis taktik sesuai mata pelajaran; pilihan ganda tetap mendampingi praktik.',
'7. Berkas paket yang sudah terbit dikunci dari impor ulang. Snapshot basis data berada di penyimpanan privat, bukan dalam folder unduhan.','',
'## Paket aktif','']
for i,r in enumerate(report['published'],1):
 p=ROOT/r['folder'];lines.append(f"{i}. {names[r['subject']]} — materi {r['material']}: **{r['topic']}**, semester {r['semester']}. [Baca soal]({rel(p/'SOAL-DAN-PEMBAHASAN.md',audit)}); [CSV]({rel(p/'impor.csv',audit)}); [bukti impor]({rel(p/'import-receipt.json',audit)}).")
lines.extend(['','## Urutan yang masih harus diselesaikan',''])
for s in SUBJECTS:
 lines.extend([f'### {names[s]}',''])
 for r in report['pending']:
  if r['mapel']==s:lines.append(f"{r['nomor_materi']}. {r['materi']} — belum dibuat, semester {r['semester']}.")
 lines.append('')
lines.extend(['## Bukti dan batas pemeriksaan','',
'1. [Audit checkpoint](CHECKPOINT-600.json); [sumber riset dan bagian yang dibaca](RISET.json); [catatan kurasi per materi](CATATAN-KURASI.json).',
'2. [94 pemeriksaan materi pertama](UJI-MATERI-01.json) dan [98 pemeriksaan materi kedua](UJI-MATERI-02.json). Rekaman mengikat hash dan baris naskah yang diperiksa.',
'3. Penulis membaca soal, empat opsi, kunci, serta pembahasan; perhitungan terpilih diuji dengan kode terpisah. Belum ada penelaah pendidik independen atau uji kalibrasi peserta.',
'4. CP berlaku per fase. Penomoran materi dan semester mengikuti rancangan Project Pintar, bukan klaim urutan bab wajib nasional per kelas.',
'5. Stimulus bersama ditampilkan satu kali dalam Markdown agar mudah dibaca. CSV dan aplikasi tetap membawa stimulus penuh di setiap soal.',
f"6. [Naskah sumber dan alat pemeriksaan]({rel(HERE/'WORK.md',audit)}); [progres keseluruhan](../../bank-soal-progres.md).",''])
(audit/'README.md').write_text('\n'.join(lines))
# Catalogs contain all eight expected materials, with six explicitly pending per subject.
for s in SUBJECTS:
 folder=ROOT/'docs/kurikulum/kelas-09-smp/bank-soal'/s
 text=[f'# {names[s]} — bank soal kelas 9','',
 '1. Status: sebagian selesai, 2 dari 8 materi aktif / 200 soal baru. Enam materi berikutnya belum dibuat.',
 '2. Setiap materi aktif berisi 30 mudah, 30 sedang, 40 sulit, disertai kunci dan pembahasan.',
 f"3. [Audit dan daftar pekerjaan tersisa]({rel(audit/'README.md',folder)}).",'','## Materi','']
 for r in SCOPE:
  if r['mapel']!=s:continue
  p=ROOT/r['folder']
  if(p/'import-receipt.json').exists():text.append(f"{r['nomor_materi']}. [{r['materi']}]({p.name}/README.md) — aktif, 100 soal, semester {r['semester']}.")
  else:text.append(f"{r['nomor_materi']}. {r['materi']} — belum dibuat, semester {r['semester']}.")
 (folder/'README.md').write_text('\n'.join(text)+'\n')
# Prepend an idempotent current banner and preserve the previous history verbatim.
marker='smp-g9-healthtech-20261202'
def banner(path,body,backup_name):
 original=path.read_text();backup=BACK/backup_name
 if not backup.exists():backup.write_text(original);backup.chmod(0o600)
 tag='<!-- '+marker+' -->';end='<!-- /'+marker+' -->'
 if tag in original:
  prefix,rest=original.split(tag,1);_,suffix=rest.split(end,1);new=prefix+tag+'\n\n'+body+'\n\n'+end+suffix
 else:new=tag+'\n\n'+body+'\n\n'+end+'\n\n---\n\n## Riwayat sebelumnya\n\n'+original
 assert path.read_text()==original,'Concurrent doc change; retry without overwriting'
 path.write_text(new)
classdir=ROOT/'docs/kurikulum/kelas-09-smp/bank-soal'
body=['# Bank soal kelas 9 SMP — status terbaru','',
'1. Total aktif: **5.400 soal pada 54 materi**. Enam mapel sudah lengkap; PJOK, Informatika, dan Koding/KA baru dua dari delapan materi masing-masing.',
'2. Tahap 2 Desember 2026 ini menambah 600 soal baru dalam enam materi. Target tiga mapel masih belum selesai: 18 materi / 1.800 soal belum dibuat.',
'3. [Audit 600 soal dan pekerjaan tersisa](../audit-pjok-informatika-koding-20261202/README.md). Seluruh 600 cocok saat baca balik; 192 pemeriksaan hitungan/trace terpilih lolos.',
'4. Berikutnya materi 3: Atletik dan performa diri; Algoritma dan modularitas Informatika; Dataset dan visualisasi Koding/KA. Setelah itu lanjut materi 4–8 ketiga mapel.',
'5. Matematika materi 2–3 tetap memiliki keterangan [pengayaan transisi Fase E](../matematika.md). Label sulit belum dikalibrasi peserta olimpiade.','',
'## Katalog saat ini','']
for i,(s,title)in enumerate([('matematika','Matematika'),('ipa','IPA'),('bahasa-indonesia','Bahasa Indonesia'),('ips','IPS'),('bahasa-inggris','Bahasa Inggris'),('pendidikan-pancasila','Pendidikan Pancasila'),*names.items()],1):
 suffix='2/8 materi — 200 soal aktif, belum lengkap'if s in names else'8/8 materi — 800 soal aktif'
 body.append(f'{i}. [{title}]({s}/README.md) — {suffix}.')
banner(classdir/'README.md','\n'.join(body),'kelas-09-bank-README.md')
body=['## Pembaruan 2 Desember 2026 — tiga mapel kelas 9 masih berlangsung','',
'1. PJOK, Informatika, Koding dan Kecerdasan Artifisial: materi 1–2 masing-masing aktif, total enam materi / 600 soal baru. Target tiga mapel 24 materi / 2.400 soal belum selesai; masih 18 materi.',
'2. Setiap materi aktif memiliki 30 mudah, 30 sedang, dan 40 sulit. Seluruh 600 cocok saat dibaca balik; 192 pemeriksaan hitungan dan penelusuran terpilih lolos.',
'3. Kelas 9 kini 54 materi / 5.400 soal aktif: enam mapel lengkap dan tiga mapel terisi sebagian. Tidak ada perubahan pada 71.980 baris soal lama dalam snapshot tahap ini.',
'4. [Katalog kelas 9](kelas-09-smp/bank-soal/README.md); [audit dan daftar tersisa](kelas-09-smp/audit-pjok-informatika-koding-20261202/README.md).',
'5. Tahap berikutnya tetap menyelesaikan materi 3–8 pada ketiga mapel ini. Seni Teater tetap dilewati. Label sulit merupakan penilaian editorial, bukan kalibrasi kompetisi.']
banner(ROOT/'docs/kurikulum/bank-soal-progres.md','\n'.join(body),'progres-before-current-banner.md')
(HERE/'WORK.md').write_text('# Kelas 9: PJOK, Informatika, Koding dan KA\n\n1. Status **berlangsung**, belum selesai. Target 24 materi / 2.400 soal; capaian terverifikasi 6 materi / 600 soal baru aktif.\n2. Materi 1 dan 2 selesai pada setiap mapel; materi 3–8 pada ketiganya belum dibuat. Jangan menyebut tiga mapel ini selesai.\n3. Lihat [checkpoint](CHECKPOINT-600.json), [catatan editorial](EDITORIAL.json), [riset](RESEARCH.json), dan [audit yang dapat dibaca](../../docs/kurikulum/kelas-09-smp/audit-pjok-informatika-koding-20261202/README.md).\n4. Sebelum mengubah basis data: snapshot privat before.json di /root/backups/smp-g9-healthtech-20261202. Checkpoint sesudah 600: checkpoint-600.json. Jangan menimpa snapshot. Snapshot akhir after.json belum dibuat karena pekerjaan belum selesai.\n5. Enam paket published dibekukan. Jangan membangun ulang CSV, mengubah draf atau mengimpor ulang; perubahan membutuhkan alur revisi berversi.\n6. Urutan selanjutnya: PJOK 3 Atletik dan performa diri; Informatika 3 Algoritma dan modularitas; Koding/KA 3 Dataset dan visualisasi. Lanjut 4–8 setelahnya.\n7. Pekerjaan thread lain dan berkas impor lama tidak diubah; tidak ada commit atau deploy.\n')
print('Documented six published materials and eighteen pending; preserved previous history')
