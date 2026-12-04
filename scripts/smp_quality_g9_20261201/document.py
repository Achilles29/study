from core import *
from collections import defaultdict,Counter
import os,shutil
AUDIT=ROOT/'docs/kurikulum/kelas-08-smp/audit-mutu-20261201';BASE9=ROOT/'docs/kurikulum/kelas-09-smp/bank-soal';BASE8=ROOT/'docs/kurikulum/kelas-08-smp/bank-soal';MARK='smp-quality-g9-20261201'
report=json.loads((HERE/'AUDIT-FINAL.json').read_text());assert report['status']=='complete'
def link(folder,path,label):return f'[{label}]({os.path.relpath(path,folder)})'
def write(path,text):path.parent.mkdir(parents=True,exist_ok=True);path.write_text(text.rstrip()+'\n')
def append(path,text):
 old=path.read_text()if path.exists()else'';assert MARK not in old,(path,'Already documented')
 backup=BACK/('doc__'+str(path.relative_to(ROOT)).replace('/','__'))
 if path.exists():shutil.copyfile(path,backup)
 write(path,old+'\n\n<!-- '+MARK+' -->\n\n'+text+'\n<!-- /'+MARK+' -->')
AUDIT.mkdir(parents=True,exist_ok=True)
for name,target in [('AUDIT-FINAL.json','AUDIT.json'),('REPLACEMENT-PLAN.json','RENCANA-PENGGANTIAN.json'),('RETIRE-RECEIPT.json','BUKTI-REVISI.json'),('CONTENT-VERIFICATION.json','VERIFIKASI-ISI.json'),('NUMERIC-VERIFICATION.json','VERIFIKASI-HITUNGAN.json'),('RESEARCH.json','RISET.json'),('VISUAL-MANIFEST.json','VERIFIKASI-GAMBAR.json')]:
 save(AUDIT/target,json.loads((HERE/name).read_text()))
removals=json.loads((HERE/'REPLACEMENT-PLAN.json').read_text())
for e in report['materials']:
 g,s,n=e['grade'],e['subject'],e['material'];p=destination(g,s,n);r=next(r for r in(S8 if g==8 else S9)if r['mapel']==s and int(r['nomor_materi'])==n);review=json.loads((p/'review.json').read_text());receipt=json.loads((p/'import-receipt.json').read_text())
 text=[f"# {r['materi']} — kelas {g} SMP",'',f"1. Status: aktif; semester {r['semester']}.",'2. Jumlah 100 soal: 30 mudah, 30 sedang, 40 sulit.',f"3. Komposisi: {e['new']} butir baru dan {e['reused']} butir pakai ulang yang dicatat asal serta versinya.",'4. [Baca soal, kunci, dan pembahasan](SOAL-DAN-PEMBAHASAN.md); [CSV](impor.csv); [checksum](impor.csv.sha256).','5. [Asal butir](ASAL-BUTIR.json); [kurasi](KURASI.json); [bukti impor](import-receipt.json).',f"6. Lampiran {len(review['sha256_images'])} gambar. "+('[Folder gambar](gambar).'if review['sha256_images']else'Paket ini tidak memerlukan lampiran gambar.'),'7. Kasus/testlet dan varian dinyatakan; bukan seluruh butir merupakan ide independen. Label sulit editorial belum dikalibrasi peserta olimpiade.']
 if g==9 and s=='matematika'and n in[2,3]:
  text+=['8. **Pengayaan transisi Fase E.** Materi kuadrat tidak diklaim sebagai tuntutan wajib CP Fase D. '+link(p,ROOT/'docs/kurikulum/kelas-09-smp/matematika.md','Lihat klarifikasi kurikulum')+'.']
 if g==8:
  newids=defaultdict(list)
  for item,ident in zip(json.loads((p/'AUTHORING.json').read_text()),receipt['question_ids']):
   if'existing'not in item:newids[item['difficulty']].append(int(ident))
  old=defaultdict(list)
  for entry in removals:
   if entry['subject']==s and entry['material']==n:old[entry['difficulty']].append(entry)
  mapping=[]
  for difficulty,entries in old.items():
   assert len(entries)==len(newids[difficulty])
   for entry,ident in zip(entries,newids[difficulty]):mapping.append(dict(old_id=entry['id'],new_id=ident,difficulty=difficulty,old_action=entry['action'],reason=entry['reason'],new_version_of_old_question=entry['version']+1))
  save(p/'PENGGANTIAN-ID.json',dict(note='Pemetaan slot paket; soal pengganti dapat memakai kasus berbeda. Isi serta opsi soal lama disimpan.',entries=mapping))
  text+=['8. [Pemetaan slot penggantian](PENGGANTIAN-ID.json). Paket sebelum revisi tetap tersedia sebagai riwayat.']
 write(p/'README.md','\n'.join(text))
 if g==8:
  original=parent(g,s,n)/'README.md';prior=original.read_text();backup=BACK/('material-readme__'+s+'__'+str(n)+'.md');backup.write_text(prior);assert MARK not in prior
  banner=f"<!-- {MARK} -->\n\n# Versi aktif setelah audit 1 Desember 2026\n\n1. "+link(original.parent,p/'README.md','Buka paket aktif hasil revisi')+f" — 100 soal; {e['new']} pengganti dan {e['reused']} dipertahankan.\n2. "+link(original.parent,p/'SOAL-DAN-PEMBAHASAN.md','Baca soal dan pembahasan versi aktif')+"; "+link(original.parent,p/'impor.csv','CSV aktif')+".\n3. Berkas paket awal di bawah ini adalah riwayat penerbitan. Isi CSV awal tetap disimpan.\n\n<!-- /"+MARK+" -->\n\n"
  write(original,banner+prior)
for g in[8,9]:
 base=BASE8 if g==8 else BASE9
 for s in SUBJECTS:
  folder=parent(g,s,1).parent;rows=[r for r in(S8 if g==8 else S9)if r['mapel']==s];text=[f"## {'Revisi mutu'if g==8 else'Tahap awal'} {s.replace('-',' ').title()} — kelas {g}",'','1. Delapan materi aktif, 800 soal: 240 mudah, 240 sedang, 320 sulit.','2. Kunci, pembahasan, asal, checksum, dan bukti impor tersedia tiap materi. Kesulitan belum dikalibrasi kompetisi.','']
  for i,r in enumerate(rows,1):p=destination(g,s,int(r['nomor_materi']));text.append(f"{i}. Semester {r['semester']}: "+link(folder,p/'README.md',r['materi'])+' — 100 aktif.')
  append(folder/'README.md','\n'.join(text))
text=['# Audit mutu kelas 8 dan awal kelas 9 — 1 Desember 2026','',
'1. Seluruh 16.800 soal kelas 8 disaring secara struktural. Tidak ditemukan pembahasan kosong, placeholder, opsi identik persis, atau jumlah kunci tidak sesuai pada pemeriksaan tersebut.',
'2. Peninjauan isi diprioritaskan pada Matematika, IPA, dan Bahasa Indonesia: 24 materi / 2.400 soal. Sebanyak 770 slot diganti untuk kecocokan jenis teks dan kedalaman; penggantian ini tidak menyatakan seluruh kunci sumber lama salah.',
'3. Tindakan lama: 352 soal khusus kelas 8 diarsipkan; 418 ID bersama dilepas hanya cakupan kelas 8. Versi naik satu melalui fungsi aplikasi. Teks, kunci, ID opsi, dan gambar seluruh 66.758 soal lama tetap tersimpan.',
'4. Kelas 8 tetap 21 program / 168 materi / 16.800 soal aktif. Mata pelajaran lain belum menjalani peninjauan semantik sedalam tiga prioritas dalam tahap ini.',
'5. Kelas 9 tahap awal: Matematika, IPA, Bahasa Indonesia; 24 materi / 2.400 aktif. Komposisi 2.052 baru dan 348 prasyarat pakai ulang. Mapel lain kelas 9 belum selesai.',
'6. Seluruh 4.800 isi paket revisi dan baru cocok pada baca balik setelah normalisasi standar impor. Sebanyak 1.258 jawaban terpilih diperiksa dengan perhitungan/penelusuran terpisah. Sebanyak 105 ikatan jawaban konstanta ditinjau editorial dan tidak dihitung sebagai pembuktian terpisah.',
'7. Sebanyak 21 gambar berbeda / 26 referensi cocok hash serta piksel. Empat gambar baru ditinjau ukuran penuh; 17 gambar sumber ditinjau pada dua lembar kontak.',
'8. Kasus, testlet, dan varian dicatat terbuka. Tingkat sulit belum dikalibrasi pengguna atau peserta olimpiade. Pilihan ganda tidak menggantikan praktik, tulisan terbuka, dan penjelasan strategi.',
'9. Kurikulum Matematika kelas 9 diperjelas: persamaan/fungsi kuadrat pada materi 2–3 merupakan pengayaan transisi Fase E, tidak diklaim tuntutan inti Fase D.',
'','## Bukti','',
'1. [Audit database](AUDIT.json).','2. [Rencana per ID](RENCANA-PENGGANTIAN.json); [bukti revisi melalui aplikasi](BUKTI-REVISI.json).','3. [Verifikasi isi](VERIFIKASI-ISI.json); [verifikasi hitungan](VERIFIKASI-HITUNGAN.json); [verifikasi berkas](VERIFIKASI-BERKAS.json).','4. [Riset dan batas](RISET.json); [pemeriksaan gambar](VERIFIKASI-GAMBAR.json).',
'','## Paket aktif','']
for i,e in enumerate(report['materials'],1):text.append(f"{i}. Kelas {e['grade']} {e['subject'].replace('-',' ').title()}, materi {e['material']}: "+link(AUDIT,ROOT/e['folder']/'README.md','paket aktif')+'.')
write(AUDIT/'README.md','\n'.join(text))
research=json.loads((HERE/'RESEARCH.json').read_text());lines=['# Riset dan batas penggunaan','']
for i,s in enumerate(research['sources'],1):lines.append(f"{i}. [{s['title']}]({s['url']}). {s['read']}")
lines+=['','## Batas penilaian','']+[f'{i}. {x}'for i,x in enumerate(research['limits'],1)]
write(AUDIT/'RISET.md','\n'.join(lines))
base9text=['# Bank soal kelas 9 SMP — tahap awal','',
'1. Tiga mapel prioritas aktif: Matematika, IPA, Bahasa Indonesia. Total 24 materi / 2.400 soal.',
'2. Komposisi 2.052 soal baru dan 348 prasyarat pakai ulang; setiap materi 30 mudah, 30 sedang, 40 sulit. Kasus dan varian dicatat; label sulit belum dikalibrasi peserta kompetisi.',
'3. Materi Matematika 2–3 adalah pengayaan transisi Fase E. '+link(BASE9,ROOT/'docs/kurikulum/kelas-09-smp/matematika.md','Klarifikasi kurikulum')+'.',
'4. '+link(BASE9,AUDIT/'README.md','Audit kelas 8 dan bukti tahap ini')+'.',
'5. Mata pelajaran lain kelas 9 belum diselesaikan pada tahap awal ini.','']
for i,s in enumerate(SUBJECTS,1):base9text.append(f'{i}. '+link(BASE9,parent(9,s,1).parent/'README.md',s.replace('-',' ').title())+' — 8 materi / 800 aktif.')
if(BASE9/'README.md').exists():append(BASE9/'README.md','\n'.join(base9text))
else:write(BASE9/'README.md','\n'.join(base9text))
append(BASE8/'README.md','## Revisi mutu tiga prioritas — 1 Desember 2026\n\n1. Matematika, IPA, dan Bahasa Indonesia: 770 soal diganti. Jumlah kelas 8 tetap 16.800 aktif; paket awal menjadi riwayat dan versi aktif ditautkan pada tiap materi.\n2. '+link(BASE8,AUDIT/'README.md','Buka audit dan seluruh paket aktif')+'.\n3. Versi lama serta opsi tetap disimpan; sebagian ID bersama hanya dilepas dari cakupan kelas 8.')
# Guard the CSV and touch only the24 grade8 folder pointers and24 grade9 status rows.
progress=ROOT/'docs/kurikulum/bank-soal-progres.csv';raw=progress.read_bytes()
with progress.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;allrows=list(reader)
old8={r['folder']for r in S8};old9={r['folder']for r in S9};c8=c9=0
for r in allrows:
 if r['folder']in old8:r['folder']+='/revisi-20261201';c8+=1
 elif r['folder']in old9:r['status']='aktif';c9+=1
assert(c8,c9)==(24,24)
tmp=progress.with_suffix('.quality-g9.tmp')
with tmp.open('w',encoding='utf-8',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(allrows)
assert progress.read_bytes()==raw;os.replace(tmp,progress)
for rel in ['docs/kurikulum/README.md','docs/kurikulum/bank-soal-progres.md']:
 p=ROOT/rel;append(p,'## Audit mutu kelas 8 dan awal kelas 9 — 1 Desember 2026\n\n1. Kelas 8: audit struktur 16.800 soal; pendalaman tiga prioritas mengganti 770 soal. Total aktif tetap 16.800. Teks serta opsi lama disimpan, versi dan tindakan dicatat.\n2. Kelas 9: tiga mapel / 24 materi / 2.400 aktif; 2.052 baru dan 348 prasyarat pakai ulang. Tiap materi 30 mudah, 30 sedang, 40 sulit.\n3. Sebanyak 1.258 pemeriksaan hitungan terpilih lulus; 4.800 isi paket cocok pada baca balik. Label sulit belum dikalibrasi olimpiade.\n4. '+link(p.parent,AUDIT/'README.md','Audit dan bukti revisi')+'; '+link(p.parent,BASE9/'README.md','katalog kelas 9')+'.\n5. Berikutnya kelas 9 IPS, Bahasa Inggris, dan Pendidikan Pancasila; mapel lain kelas 9 belum diselesaikan tahap ini.')
print('Documented48 packages; CSV changes24 folder pointers plus24 statuses')
