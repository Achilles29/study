"""Verify live content and preserve existing grades before marking eight materials active."""
from pathlib import Path
from collections import Counter
from PIL import Image,ImageChops
import csv,json,hashlib,re,os
from build_pancasila import ROOT,HERE,SUBJECT,BACKUP,destination,ALIGNMENT
BASE=ROOT/'docs/kurikulum/kelas-05-sd/bank-soal';SUB=BASE/SUBJECT
old=json.loads((BACKUP/'before-grade5.json').read_text())
live=json.loads(Path('/tmp/sd5-current-bank.json').read_text())
key=lambda q:(int(q['id']),q['subject'])
by_scope={key(q):q for q in live['questions']};old_scope={key(q):q for q in old['questions']}
fields=['id','prompt','explanation','status','content_version','fingerprint','image_json','question_difficulty','subject','grade','scope_difficulty','options','rights_status','source_note']
assert len(old_scope)==3522
for scope,q in old_scope.items():
 for field in fields:assert by_scope[scope][field]==q[field],(scope,field,'Prior Grade5 content changed')
for grade in ['sd_3','sd_4']:
 previous=json.loads((BACKUP/('before-grade'+grade[-1]+'.json')).read_text())['questions']
 current={key(q):q for q in json.loads(Path('/tmp/sd5-stage1-'+grade+'-preservation.json').read_text())['questions']}
 assert len(previous)==len(current)==11200
 for q in previous:
  for field in fields:assert current[key(q)][field]==q[field],(grade,q['id'],field,'Prior content changed')

ids=[];prompts=[];fps=[];new_ids=[];shared_ids=[];images=set();refs=0;materials=[]
for n in range(1,9):
 folder=destination(SUBJECT,n);rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
 receipt=json.loads((folder/'import-receipt.json').read_text());review=json.loads((folder/'review.json').read_text())
 origin=json.loads((folder/'ASAL-BUTIR.json').read_text());digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
 assert receipt['status']=='published'and receipt['new']==40 and receipt['reused']==60 and receipt['readback_exact_matches']==100
 assert len(rows)==len(origin)==len(receipt['question_ids'])==100
 assert digest==receipt['sha256_csv']==review['sha256_csv']
 assert Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40}
 for row,ident,fp,source in zip(rows,receipt['question_ids'],receipt['fingerprints'],origin):
  q=by_scope[int(ident),'ppkn'];assert q['status']=='published'and q['grade']=='sd_5'
  assert q['fingerprint']==fp and q['explanation']==row['bahasan']and q['scope_difficulty']==row['tingkat']
  assert q['question_difficulty']=={'mudah':'easy','sedang':'medium','sulit':'hard'}[row['kesulitan']]
  names=[name for name in row['gambar'].split('|')if name]
  def canonical(text):
   return re.sub(r'\[GAMBAR:\s*([^\]]+)\s*\]',lambda m:'[GAMBAR:'+str(names.index(m[1].strip())+1)+']',text)
  assert q['prompt']==canonical(row['soal'])and len(q['options'])==4
  assert sum(int(o['is_correct'])for o in q['options'])==1
  for letter,option in zip('abcd',q['options']):
   assert option['option_text']==canonical(row[letter])
   assert int(option['is_correct'])==int(letter.upper()==row['kunci'])
  if source['kind']=='shared_reviewed_foundation':
   assert int(ident)==source['question_id']and fp==source['fingerprint']
   assert int(q['content_version'])==source['content_version'];shared_ids.append(int(ident))
  else:
   assert source['grade']=='sd_5'and int(q['content_version'])==1;new_ids.append(int(ident))
  bundle=json.loads(q['image_json'])if q['image_json']else None
  attachments=[bundle]+bundle.get('additional_images',[])if bundle else[]
  assert len(attachments)==len(names)
  for name,image in zip(names,attachments):
   src=folder/'gambar'/name;stored=Path('/www/study-private/lesson-images')/image['storage_key']
   assert hashlib.sha256(src.read_bytes()).hexdigest()==review['sha256_images'][name]
   assert hashlib.sha256(stored.read_bytes()).hexdigest()==image['sha256']
   with Image.open(src)as a,Image.open(stored)as b:
    assert a.size==b.size and ImageChops.difference(a.convert('RGB'),b.convert('RGB')).getbbox()is None
   images.add(image['sha256']);refs+=1
  ids.append(int(ident));prompts.append(q['prompt']);fps.append(fp)
 materials.append({'number':n,'folder':folder.name,'questions':100,'new':40,'shared':60,'exact_database_content_matches':100,'csv_sha256':digest,'question_ids':receipt['question_ids'],'alignment':ALIGNMENT[n]})
assert len(ids)==len(set(ids))==len(set(prompts))==len(set(fps))==800
assert len(set(new_ids))==320 and len(set(shared_ids))==480
assert not set(ids)&{int(q['id'])for q in old['questions']}
assert len(live['questions'])==len(by_scope)==4322
active=len({int(q['id'])for q in live['questions']if q['status']=='published'})
assert active==4275 and sum(q['status']=='draft'for q in live['questions'])==47
assert len(images)==11 and refs==17
old_counts={q['code']:int(q['published'])for q in old['grade_counts']}
counts={q['code']:int(q['published'])for q in live['grade_counts']}
for grade,count in old_counts.items():assert counts[grade]==count+(800 if grade=='sd_5'else 0)
audit={'date':'2026-11-21','status':'complete','scope':'Kelas 5 tahap 3: Pendidikan Pancasila','active_materials':8,'verified_questions':800,
 'unique_question_ids':800,'unique_prompts':800,'new_question_ids':320,'shared_foundation_ids':480,'exact_database_content_matches':800,
 'difficulty':{'mudah':240,'sedang':240,'sulit':320},'new_advanced_contexts':64,
 'media':{'distinct_images':11,'new_distinct_images':8,'question_image_references':17,'source_and_stored_pixels_match':True},
 'prior_grade5_scopes_and_content_preserved':3522,'grade3_scopes_and_content_preserved':11200,'grade4_scopes_and_content_preserved':11200,
 'grade5_total_active_unique_questions':active,'grade5_prior_drafts_preserved':47,'published_grade_counts':counts,
 'errors':[],'materials':materials,'limits':['Bukan 800 butir baru: 480 dasar memakai ID bersama tanpa mengubah isi.',
 'Kesulitan belum dikalibrasi pada peserta atau dinyatakan kisi-kisi olimpiade tertentu.','Paket mengikuti delapan topik tahunan aplikasi, bukan klaim seluruh CP dua tahun Fase C tercakup.']}
(BASE/'AUDIT-TAHAP-3.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
(SUB/'AUDIT-IMPOR.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
(SUB/'VERIFIKASI.json').write_text((HERE/'PANCASILA-REVIEW.json').read_text())

progress_file=ROOT/'docs/kurikulum/bank-soal-progres.csv';before=progress_file.read_bytes()
with progress_file.open(encoding='utf-8-sig',newline='')as f:
 reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
selected=[r for r in rows if r['jalur']=='inti'and r['kelas']=='kelas-05-sd'and r['mapel']==SUBJECT]
assert len(selected)==8
for row in selected:
 row['status']='aktif';folder=ROOT/row['folder'];review=json.loads((folder/'review.json').read_text())
 review.update(import_status='published',readback_exact_matches=100)
 (folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
 (folder/'README.md').write_text(f"""# {row['materi']} — Pendidikan Pancasila kelas 5 SD

1. Materi {row['nomor_materi']}, semester {row['semester']}; [rancangan tahunan](../../../pendidikan-pancasila.md).
2. **100 soal aktif:** 30 mudah, 30 sedang, 40 sulit, lengkap dengan empat opsi, satu kunci dan pembahasan.
3. **Komposisi:** 60 butir dasar terkurasi dengan ID bersama serta 40 soal penalaran baru kelas 5 dalam delapan kasus. Isi sumber lama tetap; tidak dibuat salinan untuk dasar yang sama.
4. [Soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [CSV impor](impor.csv), [checksum](impor.csv.sha256). Gambar ada pada naskah dan folder gambar.
5. [Data penulisan](AUTHORING.json), [asal butir](ASAL-BUTIR.json), [kurasi](KURASI.json), [review](review.json), [bukti impor](import-receipt.json).
6. [Riset dan batas cakupan](../RESEARCH.md), [pemeriksaan](../VERIFIKASI.json), [audit impor](../AUDIT-IMPOR.json). Seluruh 100 butir cocok dengan bank setelah impor.
7. Paket terbit dibekukan; koreksi berikutnya harus memakai revisi tercatat yang mempertahankan ID dan memperhatikan kelas lain pada butir bersama.
""")
tmp=progress_file.with_suffix('.csv.sd5-pancasila.tmp')
with tmp.open('w',encoding='utf-8',newline='')as f:
 writer=csv.DictWriter(f,fieldnames=headers);writer.writeheader();writer.writerows(rows)
assert progress_file.read_bytes()==before,'Concurrent progress update; reread before writing.'
os.replace(tmp,progress_file)
lines=['# Pendidikan Pancasila — bank soal kelas 5 SD','',
 '1. **Delapan materi / 800 soal, diimpor dan aktif.** Tiap materi 30 mudah, 30 sedang, 40 sulit dengan kunci dan pembahasan.',
 '2. **320 butir baru dan 480 butir dasar terkurasi yang dipakai bersama.** ID dan isi dasar tetap; asal serta alasan pemetaan dicatat per butir. Semua 800 ID berbeda dalam paket kelas 5 ini.',
 '3. [Rancangan tahunan](../../pendidikan-pancasila.md), [riset dan kurasi](RESEARCH.md), [pemeriksaan](VERIFIKASI.json), [audit impor](AUDIT-IMPOR.json).',
 '4. Enam puluh empat konteks penalaran baru; sebelas gambar berbeda digunakan pada tujuh belas soal.',
 '5. Butir sulit menilai alasan, batas simpulan, hak, norma, inklusi dan tanggung jawab dalam kasus. Label kesulitan editorial belum kalibrasi empiris atau kisi-kisi lomba tertentu.','', '## Materi','']
for row in sorted(selected,key=lambda r:int(r['nomor_materi'])):
 folder=ROOT/row['folder'];lines.append(f"{row['nomor_materi']}. **{row['materi']}**, semester {row['semester']}: [soal dan pembahasan]({folder.name}/SOAL-DAN-PEMBAHASAN.md), [CSV]({folder.name}/impor.csv), [rincian]({folder.name}/README.md).")
(SUB/'README.md').write_text('\n'.join(lines)+'\n')
draft=HERE/'STATUS-DRAF.json'
if not(BACKUP/'STATUS-DRAF-before.json').exists():(BACKUP/'STATUS-DRAF-before.json').write_text(draft.read_text())
draft.write_text(json.dumps({'date':'2026-11-21','status':'published','scope':'Pendidikan Pancasila kelas 5: delapan materi','questions':800,'new_advanced_questions':320,'shared_foundation_questions':480,'readback_exact_matches':800,'remaining':['PJOK kelas 5 belum dikerjakan pada tahap ini.'],'audit':str((BASE/'AUDIT-TAHAP-3.json').relative_to(ROOT))},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in audit.items()if k not in['materials','limits']},ensure_ascii=False,indent=2))
