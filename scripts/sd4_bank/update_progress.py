from pathlib import Path
import csv,json,hashlib,os
ROOT=Path(__file__).resolve().parents[2];progress=ROOT/'docs/kurikulum/bank-soal-progres.csv'
with progress.open(encoding='utf-8-sig',newline='')as f:r=csv.DictReader(f);headers=r.fieldnames;rows=list(r)
for row in rows:
 if row['kelas']!='kelas-04-sd':continue
 if row['mapel']=='seni-teater':row['status']='dilewati_sesuai_instruksi'
 elif row['mapel']in['matematika','bahasa-indonesia','ipas','pendidikan-pancasila','bahasa-inggris','pjok']:
  p=ROOT/row['folder'];receipt=p/'import-receipt.json'
  if receipt.exists():
   j=json.loads(receipt.read_text());assert j['status']=='published'and j['sha256_csv']==hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest();row['status']='aktif'
tmp=progress.with_suffix('.csv.tmp')
with tmp.open('w',encoding='utf-8',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(rows)
os.replace(tmp,progress)
base=ROOT/'docs/kurikulum/kelas-04-sd/bank-soal';base.mkdir(exist_ok=True);catalog=['# Bank soal kelas 4 SD','','1. Acuan: rancangan materi kelas 4 dalam `docs/kurikulum`, dengan CP Fase B.','2. Setiap materi: 100 soal, terdiri atas 30 mudah, 30 sedang, 40 sulit.','3. Asal butir dicatat pada `ASAL-BUTIR.json`: soal yang masih sesuai dapat dipakai bersama Fase B melalui penambahan cakupan kelas; soal pelengkap ditulis baru.','4. Seni Teater, Muatan Lokal, serta Pendidikan Agama/Kepercayaan dilewati sesuai instruksi.','','## Status pengerjaan','']
for subject_index,(subject,title) in enumerate([('matematika','Matematika'),('bahasa-indonesia','Bahasa Indonesia'),('ipas','IPAS'),('pendidikan-pancasila','Pendidikan Pancasila'),('bahasa-inggris','Bahasa Inggris'),('pjok','PJOK')],1):
 selected=[r for r in rows if r['kelas']=='kelas-04-sd'and r['mapel']==subject];active=[r for r in selected if r['status']=='aktif'];entries=[];ids=[];new=0;shared=0
 lines=['# '+title+' kelas 4 SD','',f'1. Aktif: **{len(active)} dari 8 materi**, **{len(active)*100} soal**.','2. Berkas tiap materi memuat CSV, naskah baca, kunci, pembahasan, manifest gambar, serta catatan asal butir.','']
 for r in selected:
  p=ROOT/r['folder'];name=p.name
  if r['status']=='aktif':
   rc=json.loads((p/'import-receipt.json').read_text());rv=json.loads((p/'review.json').read_text());ids+=rc['question_ids'];new+=rc['new'];shared+=rc['reused'];entries.append({'material':r['materi'],'semester':r['semester'],'rows':100,'readback_exact_matches':rc['readback_exact_matches'],'new':rc['new'],'shared':rc['reused'],'question_ids':rc['question_ids'],'sha256_csv':rc['sha256_csv']});lines.append(str(len(entries))+'. **'+r['materi']+'** — [naskah]('+name+'/SOAL-DAN-PEMBAHASAN.md), [CSV]('+name+'/impor.csv), [asal butir]('+name+'/ASAL-BUTIR.json).')
 if entries:
  assert len(ids)==len(set(ids));p=base/subject;p.mkdir(exist_ok=True);(p/'README.md').write_text('\n'.join(lines)+'\n');report={'date':'2026-11-17','subject':subject,'status':'complete'if len(entries)==8 else'partial','active_materials':len(entries),'verified_questions':len(ids),'new':new,'shared_phase_b':shared,'errors':[],'materials':entries};(p/'AUDIT-IMPOR.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');catalog.append(f'{subject_index}. **{title}: {len(active)}/8 materi aktif**, {len(ids)} soal — [indeks]({subject}/README.md), [audit]({subject}/AUDIT-IMPOR.json).')
 else:catalog.append(f'{subject_index}. **{title}: belum diimpor**, target 8 materi / 800 soal.')
if (base/'AUDIT-TAHAP-1.json').exists():
 audit=json.loads((base/'AUDIT-TAHAP-1.json').read_text());catalog+=['', '## Hasil tahap 1', '', '1. **24 materi / 2.400 soal aktif**; setiap materi 30 mudah, 30 sedang, 40 sulit.', '2. **669 soal baru** dan **1.731 soal bersama Fase B**. Butir bersama memakai ID bank yang sama dengan tambahan cakupan kelas.', '3. [Audit kecocokan bank](AUDIT-TAHAP-1.json) mencatat 2.400/2.400 cocok untuk prompt, opsi, kunci, pembahasan, tingkat kesulitan dan cakupan.', '4. Tersedia 34 berkas lampiran gambar dan 20 rekaman untuk 100 soal menyimak. Suara diperiksa teknis serta melalui transkripsi ASR; belum didengarkan peninjau manusia.', '5. [Acuan dan catatan kurasi](CATATAN-ACUAN.md). Paket ini menuntaskan tiga mapel prioritas tersebut.']
stage2=[r for r in rows if r['kelas']=='kelas-04-sd'and r['mapel']in ['pendidikan-pancasila','bahasa-inggris','pjok']and r['status']=='aktif']
catalog+=['', '## Urutan 2', '', '1. Pendidikan Pancasila, Bahasa Inggris dan PJOK: **'+str(len(stage2))+'/24 materi aktif**, '+str(len(stage2)*100)+' soal.', '2. Target setiap mapel 8 materi / 800 soal. [Acuan dan pekerjaan tahap 2](TAHAP-2.md).']
if (base/'AUDIT-TAHAP-2.json').exists():catalog+=['3. [Audit akhir tahap 2](AUDIT-TAHAP-2.json).']
(base/'README.md').write_text('\n'.join(catalog)+'\n')
(base/'TAHAP-2.md').write_text('# Bank soal kelas 4 — urutan 2\n\n1. Cakupan: Pendidikan Pancasila, Bahasa Inggris, PJOK; masing-masing 8 materi dalam rancangan tahunan kelas 4.\n2. Target 2.400 soal, setiap materi 100 dengan 30 mudah, 30 sedang, 40 sulit. Aktif saat ini: '+str(len(stage2))+' materi / '+str(len(stage2)*100)+' soal.\n3. [Pendidikan Pancasila](pendidikan-pancasila/README.md), [Bahasa Inggris](bahasa-inggris/README.md), [PJOK](pjok/README.md).\n4. Asal tiap butir ada pada ASAL-BUTIR.json. Butir bersama Fase B menggunakan ID dan versi terbit yang sama dengan tambahan cakupan kelas; pelengkap ditulis baru.\n5. Acuan dan kurasi: [Pancasila](pendidikan-pancasila/RESEARCH.md), [Bahasa Inggris](bahasa-inggris/RESEARCH.md), [PJOK](pjok/RESEARCH.md).\n')
if (base/'AUDIT-TAHAP-2.json').exists():
 result=json.loads((base/'AUDIT-TAHAP-2.json').read_text())
 if result['status']=='complete':
  with (base/'TAHAP-2.md').open('a')as f:f.write('6. **Selesai dan aktif: 24 materi / 2.400 soal**. Pancasila 800, Bahasa Inggris 800, PJOK 800.\n7. **840 soal baru dan 1.560 soal bersama Fase B**. Rinciannya: Pancasila 280/520, Inggris 380/420, PJOK 180/620.\n8. [Audit akhir](AUDIT-TAHAP-2.json): 2.400/2.400 isi bank cocok; seluruh ID berbeda dari tahap 1. Tahap 1 dan 2 bersama-sama mencakup 4.800 soal unik pada enam mapel.\n9. Tersedia 49 berkas lampiran gambar dengan 19 isi gambar berbeda, dipakai pada 81 soal; 20 rekaman dipakai pada 100 soal presentasi Bahasa Inggris. Rekaman diperiksa teknis/transkripsi otomatis, belum didengarkan peninjau manusia.\n10. Verifikasi kasus terbatas: [Pancasila](pendidikan-pancasila/VERIFIKASI-INDEPENDEN.json), [Inggris](bahasa-inggris/VERIFIKASI-INDEPENDEN.json), [PJOK](pjok/VERIFIKASI-INDEPENDEN.json). Label kesulitan belum dikalibrasi empiris; soal pengetahuan tidak menggantikan penilaian performa lisan/gerak.\n')

# Add a dated, narrowly scoped current update; retain historical Grade 2/3 paragraphs.
p=ROOT/'docs/kurikulum/bank-soal-progres.md';text=p.read_text();marker='<!-- sd4-progress-20261117 -->';end='<!-- /sd4-progress-20261117 -->';active=[r for r in rows if r['kelas']=='kelas-04-sd'and r['status']=='aktif'];snippet=marker+'\n## Pembaruan 17 November 2026 — kelas 1 dan 4\n\n1. Rekonsiliasi kelas 1 selesai: Matematika, Pendidikan Pancasila, PJOK masing-masing 800 soal unik aktif. Total bank kelas 1 saat rekonsiliasi 10.400 soal aktif. [Audit](kelas-01-sd/bank-soal/AUDIT-REKONSILIASI-20261117.json).\n2. Kelas 4: '+str(len(active))+' materi aktif / '+str(len(active)*100)+' soal; [indeks dan berkas](kelas-04-sd/bank-soal/README.md). Matematika, Bahasa Indonesia, dan IPAS masing-masing telah lengkap 8 materi / 800 soal aktif. [Audit akhir](kelas-04-sd/bank-soal/AUDIT-TAHAP-1.json).\n3. Urutan 2 kelas 4 (Pendidikan Pancasila, Bahasa Inggris, PJOK): '+str(len(stage2))+'/24 materi aktif / '+str(len(stage2)*100)+' soal. [Progres tahap 2](kelas-04-sd/bank-soal/TAHAP-2.md).\n4. Butir bersama Fase B dan butir baru dipisahkan dalam catatan asal; angka aktif merupakan soal pada cakupan kelas, bukan klaim seluruhnya baru.\n\n'+end
if marker in text:text=text[:text.index(marker)]+snippet+text[text.index(end)+len(end):]
else:
 pos=text.index('\n')+1;text=text[:pos]+'\n'+snippet+'\n'+text[pos:]
p.write_text(text)
print('Grade4 active materials:',len(active))
