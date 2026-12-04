from core import *
import os,shutil

MARK='smp-g9-social-20261201';AUDIT=ROOT/'docs/kurikulum/kelas-09-smp/audit-tiga-mapel-20261201';BASE=ROOT/'docs/kurikulum/kelas-09-smp/bank-soal'
report=json.loads((HERE/'AUDIT-FINAL.json').read_text());assert report['status']=='complete'
def link(folder,target,label):return f'[{label}]({os.path.relpath(target,folder)})'
def write(p,text):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text.rstrip()+'\n')
def preserve_edit(p,text,prepend=False):
 old=p.read_text()if p.exists()else'';assert MARK not in old,(p,'Already documented')
 if p.exists():shutil.copyfile(p,BACK/('doc__'+str(p.relative_to(ROOT)).replace('/','__')))
 block='<!-- '+MARK+' -->\n\n'+text.rstrip()+'\n\n<!-- /'+MARK+' -->\n'
 output=block+'\n---\n\n## Riwayat pembaruan sebelumnya\n\n'+old if prepend and old else old+'\n\n'+block
 write(p,output)

AUDIT.mkdir(parents=True,exist_ok=True)
for source,target in [('AUDIT-FINAL.json','AUDIT.json'),('NUMERIC-VERIFICATION.json','VERIFIKASI-HITUNGAN-IPS.json'),('ADDITIONAL-NUMERIC-VERIFICATION.json','VERIFIKASI-HITUNGAN-TAMBAHAN.json'),('EDITORIAL.json','KURASI-EDITORIAL.json'),('RESEARCH.json','RISET.json')]:save(AUDIT/target,json.loads((HERE/source).read_text()))
save(AUDIT/'REVISI-REDAKSI.json',dict(plan=json.loads((HERE/'COPYEDIT-PLAN.json').read_text()),result=json.loads((HERE/'COPYEDIT-RECEIPT.json').read_text()),current_packet=str(destination('bahasa-inggris',8).relative_to(ROOT))))
research=json.loads((HERE/'RESEARCH.json').read_text());text=['# Riset tiga mapel kelas 9','',
'1. Urutan delapan materi per mapel mengikuti rancangan satu tahun pada repositori. CP nasional dipakai sebagai acuan fase, bukan diklaim menetapkan bab atau semester baku.',
'2. Stimulus, data latihan, dan cerita dibuat untuk soal ini. Kutipan ketentuan hukum dibedakan dari kasus rekaan. Tidak ada foto pihak luar yang dimasukkan.',
'3. Cakupan bacaan sumber dicatat apa adanya: bagian panduan yang dibaca, halaman yang dibuka, atau cuplikan pencarian. Bukan seluruh dokumen dibaca penuh.','',
'## Rujukan','']
text.extend(f"{i}. [{s['title']}]({s['url']}). {s['read']}"for i,s in enumerate(research['sources'],1));write(AUDIT/'RISET.md','\n'.join(text))

for s in SUBJECTS:
 folder=destination(s,1).parent;rows=sorted((r for r in SCOPE if r['mapel']==s),key=lambda r:int(r['nomor_materi']))
 title={'ips':'IPS','bahasa-inggris':'Bahasa Inggris','pendidikan-pancasila':'Pendidikan Pancasila'}[s]
 text=[f'# {title} — bank soal kelas 9 SMP','',
 '1. Aktif: delapan materi / 800 soal baru. Setiap materi 30 mudah, 30 sedang, dan 40 sulit.',
 '2. Berkas soal, kunci, pembahasan, CSV, asal butir, checksum, dan bukti impor tersedia per materi.',
 '3. Bacaan bersama ditampilkan sekali dalam Markdown; CSV dan aplikasi tetap memuat stimulus lengkap pada setiap soal.',
 '4. Tingkat sulit adalah penilaian editorial, belum dikalibrasi peserta olimpiade. Pilihan ganda mendampingi asesmen praktik, tulisan, atau presentasi.',
 '5. '+link(folder,AUDIT/'README.md','Audit dan sumber penelitian')+'.','',
 '## Materi aktif','']
 for i,r in enumerate(rows,1):text.append(f"{i}. Semester {r['semester']}: "+link(folder,destination(s,int(r['nomor_materi']))/'README.md',r['materi'])+' — 100 soal aktif.')
 preserve_edit(folder/'README.md','\n'.join(text),prepend=True)

text=['# Audit bank soal IPS, Bahasa Inggris, Pendidikan Pancasila — kelas 9','',
'1. Selesai: tiga mapel / 24 materi / 2.400 soal baru, semuanya sudah diimpor dan aktif. Tidak memakai ulang soal kelas lain dalam tahap ini.',
'2. Tiap materi: 30 mudah, 30 sedang, 40 sulit. Total tahap ini: 720 mudah, 720 sedang, 960 sulit.',
'3. Baca balik 2.400 soal cocok: isi, opsi, kunci, pembahasan, kesulitan, cakupan mapel/kelas, dan gambar. Seluruh 69.580 baris soal yang ada sebelum tahap ini tetap utuh, termasuk versi, status, opsi, dan cakupannya.',
'4. Sebanyak 93 pemeriksaan angka dan kelayakan terpilih lulus: 49 IPS dan 44 tambahan. Ini tidak diklaim sebagai pembuktian otomatis seluruh penafsiran bahasa, sejarah, atau kewargaan.',
'5. Dua grafik karya sendiri dilihat ukuran penuh. Seluruh 20 referensi gambarnya cocok hash sumber serta piksel media aplikasi.',
'6. Kurasi lanjutan menemukan satu frasa pada pilihan benar Bahasa Inggris materi 8 butir 17. Redaksi diperbaiki melalui mekanisme versi aplikasi; ID soal, seluruh ID opsi, kunci, isi soal, pembahasan, dan cakupan tetap. Versi naik 1 ke 2. Berkas awal tetap menjadi riwayat dan versi aktif berada pada subfolder revisi.',
'7. Sejumlah pertanyaan berbagi stimulus sebagai testlet. Markdown memperlihatkan bacaan sekali agar mudah diperiksa; CSV dan aplikasi menyertakan bacaan lengkap tiap butir. Tidak mengklaim seluruh butir merupakan ide independen.',
'8. Label sulit merupakan penilaian editorial, belum diuji pada peserta olimpiade. Asesmen tertulis pilihan ganda tidak menggantikan praktik, presentasi, dan tulisan terbuka. Pengujian antarmuka browser menyeluruh tidak dilakukan karena perubahan ini berfokus pada konten dan jalur impor.',
'9. Kelas 9 kini total enam mapel / 48 materi / 4.800 soal aktif. Mapel/program lainnya belum selesai; Seni Teater tidak dikerjakan dalam tahap ini.',
'','## Bukti','',
'1. [Audit database](AUDIT.json).',
'2. [Kurasi editorial dan checksum sumber](KURASI-EDITORIAL.json).',
'3. [Hitungan IPS](VERIFIKASI-HITUNGAN-IPS.json); [hitungan tambahan](VERIFIKASI-HITUNGAN-TAMBAHAN.json).',
'4. [Catatan koreksi redaksi](REVISI-REDAKSI.json).',
'5. [Riset dan cakupan bacaan](RISET.md); [manifes sumber](RISET.json).',
'6. [Verifikasi akhir berkas](VERIFIKASI-BERKAS.json).',
'','## Paket aktif','']
for i,e in enumerate(report['materials'],1):text.append(f"{i}. {e['subject'].replace('-',' ').title()}, semester {e['semester']}, materi {e['material']}: "+link(AUDIT,ROOT/e['folder']/'README.md',e['topic'])+'.')
write(AUDIT/'README.md','\n'.join(text))

text=['# Bank soal kelas 9 SMP — status terbaru','',
'1. Aktif: enam mapel / 48 materi / 4.800 soal.',
'2. Tahap tambahan ini: IPS, Bahasa Inggris, Pendidikan Pancasila; 24 materi / 2.400 soal baru. Tiap materi 30 mudah, 30 sedang, 40 sulit.',
'3. '+link(BASE,AUDIT/'README.md','Audit, verifikasi, dan seluruh berkas tahap ini')+'.',
'4. Matematika materi 2–3 tetap diberi keterangan pengayaan transisi Fase E; '+link(BASE,ROOT/'docs/kurikulum/kelas-09-smp/matematika.md','lihat klarifikasi kurikulum')+'.',
'5. Mapel/program lain belum seluruhnya selesai. Saran tahap berikut: PJOK, Informatika, serta Koding dan Kecerdasan Artifisial.',
'','## Katalog aktif','']
for i,s in enumerate(['matematika','ipa','bahasa-indonesia',*SUBJECTS],1):text.append(f'{i}. '+link(BASE,BASE/s/'README.md',s.replace('-',' ').title())+' — 8 materi / 800 aktif.')
preserve_edit(BASE/'README.md','\n'.join(text),prepend=True)

for rel in['docs/kurikulum/bank-soal-progres.md','docs/kurikulum/README.md']:
 p=ROOT/rel;text=['## Pembaruan 1 Desember 2026 — tiga mapel kelas 9','',
'1. IPS, Bahasa Inggris, Pendidikan Pancasila selesai: masing-masing 8 materi / 800 soal baru aktif; total 24 materi / 2.400.',
'2. Setiap materi 30 mudah, 30 sedang, 40 sulit. Baca balik seluruh 2.400 cocok; 93 pemeriksaan angka terpilih lulus.',
'3. Kelas 9 kini enam mapel / 48 materi / 4.800 soal aktif. Mapel/program lain belum seluruhnya selesai.',
'4. '+link(p.parent,BASE/'README.md','Katalog kelas 9')+'; '+link(p.parent,AUDIT/'README.md','audit dan catatan revisi')+'.',
'5. Satu redaksi pilihan Bahasa Inggris diperjelas melalui versi aplikasi; berkas awal disimpan dan progres menunjuk paket revisi aktif.',
'6. Berikutnya: PJOK, Informatika, Koding dan Kecerdasan Artifisial kelas 9. Label sulit tetap editorial, belum dikalibrasi peserta olimpiade.']
 preserve_edit(p,'\n'.join(text),prepend=rel.endswith('bank-soal-progres.md'))
print('Documented24 active packets,3 subject catalogues,and current class9/global progress')
