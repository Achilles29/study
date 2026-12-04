from pathlib import Path
from collections import Counter
import csv,json,hashlib,re,os
from PIL import Image,ImageChops
from core import destination,ROOT,HERE,SUBJECTS,SCOPE,CODES
HERE=Path(__file__).resolve().parent;BASE=ROOT/'docs/kurikulum/kelas-08-smp/bank-soal';BACK=Path('/root/backups/smp8-remaining-20261201')
old=json.loads((BACK/'before.json').read_text());new=json.loads((BACK/'after.json').read_text());before={int(q['id']):q for q in old['questions']};after={int(q['id']):q for q in new['questions']}
assert len(before)==64041,(len(before),len(after))
shared=set();newids=set();ids=[];fingerprints=[];unique_media=set();refs=0;materials=[]
for s in SUBJECTS:
 for n in range(1,9):
  p=destination(s,n);rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));receipt=json.loads((p/'import-receipt.json').read_text());review=json.loads((p/'review.json').read_text());origin=json.loads((p/'ASAL-BUTIR.json').read_text());assert receipt['status']=='published'and receipt['readback_exact_matches']==100
  digest=hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest();assert digest==receipt['sha256_csv']==review['sha256_csv']
  for row,ident,fp,source in zip(rows,receipt['question_ids'],receipt['fingerprints'],origin):
   ident=int(ident);q=after[ident];assert q['status']=='published'and q['fingerprint']==fp and q['explanation']==row['bahasan'].strip()
   assert q['question_difficulty']=={'mudah':'easy','sedang':'medium','sulit':'hard'}[row['kesulitan']]
   scopes=[a for a in q['scopes']if a['grade']=='smp_8'and a['subject']==CODES.get(s,s)];assert len(scopes)==1 and scopes[0]['difficulty']==row['tingkat']and scopes[0]['subject_status']=='active'
   names=[x for x in row['gambar'].split('|')if x]
   def canonical(txt):return re.sub(r'\[GAMBAR:\s*([^]]+)\]',lambda m:'[GAMBAR:'+str(names.index(m[1].strip())+1)+']',txt).strip()
   assert q['prompt']==canonical(row['soal'])and len(q['options'])==4
   for letter,o in zip('abcd',q['options']):assert o['option_text']==canonical(row[letter])and int(o['is_correct'])==int(letter.upper()==row['kunci'])
   if source['kind']=='shared_reviewed_foundation':
    assert ident==source['question_id']and int(q['content_version'])==source['content_version']and fp==source['fingerprint'];shared.add(ident)
   else:assert ident not in before and int(q['content_version'])==1;newids.add(ident)
   bundle=json.loads(q['image_json'])if q['image_json']else None;attachments=([bundle]+bundle.get('additional_images',[]))if bundle else[];assert len(attachments)==len(names)
   for name,im in zip(names,attachments):
    src=p/'gambar'/name;stored=Path('/www/study-private/lesson-images')/im['storage_key'];assert hashlib.sha256(src.read_bytes()).hexdigest()==review['sha256_images'][name];assert hashlib.sha256(stored.read_bytes()).hexdigest()==im['sha256']
    with Image.open(src)as a,Image.open(stored)as b:assert a.size==b.size and ImageChops.difference(a.convert('RGB'),b.convert('RGB')).getbbox()is None
    unique_media.add(im['sha256']);refs+=1
   ids.append(ident);fingerprints.append(fp)
  materials.append({'subject':s,'number':n,'folder':str(p.relative_to(ROOT)),'questions':100,'new':receipt['new'],'shared':receipt['reused'],'exact_matches':100,'sha256_csv':digest})
  review.update(import_status='published',readback_exact_matches=100);(p/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
assert len(ids)==len(set(ids))==len(set(fingerprints))==15200
assert len(newids)==2717 and len(shared)==12483 and not(newids&shared)
external=set(after)-set(before)-newids
assert len(external)==0,'Concurrent additions require inspection before classification'
assert set(after)-set(before)==newids|external
# Every old question, all ordered options, all prior scopes and metadata must remain exact.
for ident,q in before.items():
 current=after[ident]
 for k,v in q.items():
  if k=='scopes':
   # Existing grade7 stage1 scopes are part of the immutable baseline too.
   assert all(x in current[k] for x in v),(ident,k,'old scope removed or modified')
   additions=[x for x in current[k] if x not in v]
   assert bool(additions)==(ident in shared),(ident,k,'unexpected scope addition')
   assert len(additions)==(1 if ident in shared else 0),(ident,k)
   assert all(x['grade']=='smp_8' and x['subject'] in [CODES.get(s,s)for s in SUBJECTS] for x in additions),(ident,k)

  else:assert current[k]==v,(ident,k,'baseline content or metadata changed')
assert old['grades']==new['grades'],'Learning grade master changed'
grade7=[(int(q['id']),s['subject'])for q in new['questions']for s in q['scopes']if s['grade']=='smp_8'];assert len(grade7)==16800 and len(set(grade7))==16800
assert len({ident for ident,subject in grade7})==16800
preserved=Counter()
for q in before.values():
 for grade in {s['grade']for s in q['scopes']}:preserved[grade]+=1
content=json.loads((HERE/'CONTENT-VERIFICATION.json').read_text())
report={'status':'complete','date':'2026-12-01','grade':'smp_8','active_materials':152,'completed_subjects_this_stage':19,'exact_database_content_matches':15200,'cumulative_grade8_active_questions':16800,'cumulative_grade8_completed_subjects':21,'cumulative_grade8_active_materials':168,'approved_scope_materials':168,'remaining_materials':0,'full_grade8_authorized_scope_complete':True,'new_questions':len(newids),'shared_foundation_questions':len(shared),'difficulty':{'mudah':4560,'sedang':4560,'sulit':6080},'new_difficulty':content['new_difficulty'],'shared_difficulty':content['shared_difficulty'],'source_questions_preserved_exactly':len(before),'prior_grade_unique_counts_preserved':dict(preserved),'images':{'distinct':len(unique_media),'references':refs,'pixels_match':True},'import_text_normalization':'Bank_model trims outer whitespace; image basenames are converted to numeric markers. Readback compares exactly after these existing importer operations.','selected_calculation_checks':content['published_candidate_calculations_checked'],'candidate_calculation_checks':content['candidate_calculation_checks'],'materials':materials,'limitations':['Sebagian besar paket menggunakan ID soal prasyarat bersama; bukan 15.200 soal baru atau ide independen.','Sumber prasyarat termasuk SD dan SMP7; isi serta versi dipertahankan.','Soal baru memakai kasus, testlet, serta varian yang dicatat.','Label sulit editorial belum dikalibrasi pada peserta olimpiade.','Pemeriksaan semantik sumber lama memakai pemetaan dan sampel; tidak mengklaim membaca manual ulang seluruh 12.483 butir.','Pilihan ganda tidak menggantikan praktik, performa atau proses kreatif.','Antarmuka keseluruhan tidak diuji ulang pada pekerjaan konten ini.']}

BASE.mkdir(parents=True,exist_ok=True);(BASE/'AUDIT-SISA-19.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
(BASE/'VERIFIKASI-ISI-SISA-19.json').write_text((HERE/'CONTENT-VERIFICATION.json').read_text())
progress=ROOT/'docs/kurikulum/bank-soal-progres.csv';raw=progress.read_bytes()
with progress.open(encoding='utf-8-sig',newline='')as f:r=csv.DictReader(f);headers=r.fieldnames;allrows=list(r)
folders={r['folder']for r in SCOPE};selected=[r for r in allrows if r['folder']in folders];assert len(selected)==152
for row in selected:assert (ROOT/row['folder']/'import-receipt.json').exists();row['status']='aktif'
tmp=progress.with_suffix('.csv.smp8-remaining.tmp')
with tmp.open('w',encoding='utf-8',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(allrows)
assert progress.read_bytes()==raw,'Concurrent change: reread first';os.replace(tmp,progress)
print(json.dumps({k:report[k]for k in['status','exact_database_content_matches','new_questions','shared_foundation_questions','source_questions_preserved_exactly','images']},ensure_ascii=False))
