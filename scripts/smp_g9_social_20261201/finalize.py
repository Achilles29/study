"""Compare the private after-snapshot with every current packet and old baseline."""
from core import *
from collections import Counter
from PIL import Image,ImageChops
import re

baseline=json.loads((BACK/'before.json').read_text());current=json.loads((BACK/'after.json').read_text())
before={int(q['id']):q for q in baseline['questions']};after={int(q['id']):q for q in current['questions']}
assert baseline['grades']==current['grades']
ids=set();pictures=set();image_refs=0;materials=[];normalizations=Counter()
copyedit=json.loads((HERE/'COPYEDIT-RECEIPT.json').read_text());assert copyedit['status']=='complete'and copyedit['option_ids_and_key_preserved']
for r in SCOPE:
 s=r['mapel'];n=int(r['nomor_materi']);p=destination(s,n)
 receipt=json.loads((p/'import-receipt.json').read_text());review=json.loads((p/'review.json').read_text());author=json.loads((p/'AUTHORING.json').read_text())
 rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')))
 assert len(rows)==len(author)==len(receipt['question_ids'])==100
 assert author==read_draft(s,n)
 assert receipt['status']==review['import_status']=='published'and receipt['readback_exact_matches']==100
 assert digest(p/'impor.csv')==receipt['sha256_csv']==review['sha256_csv']
 assert Counter(row['kesulitan']for row in rows)=={'mudah':30,'sedang':30,'sulit':40}
 original_receipt=json.loads((ROOT/r['folder']/'import-receipt.json').read_text())
 assert original_receipt['new']==100 and original_receipt['reused']==0
 assert original_receipt['question_ids']==receipt['question_ids']
 for item,row,ident,fp in zip(author,rows,receipt['question_ids'],receipt['fingerprints']):
  ident=int(ident);assert ident not in ids and ident not in before;ids.add(ident);q=after[ident]
  assert q['status']=='published'and q['fingerprint']==fp and q['explanation']==row['bahasan'].strip()
  assert q['question_difficulty']=={'mudah':'easy','sedang':'medium','sulit':'hard'}[row['kesulitan']]
  expected_version=2 if ident==copyedit['question_id']else 1;assert int(q['content_version'])==expected_version
  scopes=[x for x in q['scopes']if x['grade']=='smp_9'and x['subject']==('ppkn'if s=='pendidikan-pancasila'else s)and x['difficulty']==row['tingkat']]
  assert len(scopes)==len(q['scopes'])==1 and scopes[0]['subject_status']=='active'
  names=list(filter(None,row['gambar'].split('|')))
  def native(t):return re.sub(r'\[GAMBAR:\s*([^]]+)\]',lambda m:'[GAMBAR:'+str(names.index(m[1].strip())+1)+']',t).strip()
  assert q['prompt']==native(row['soal'])and len(q['options'])==4
  assert row[row['kunci'].lower()]==item['answer']
  for letter,option in zip('abcd',q['options']):
   assert option['option_text']==native(row[letter])and int(option['is_correct'])==int(letter.upper()==row['kunci'])
  im=json.loads(q['image_json'])if q['image_json']else None;attachments=[im]+im.get('additional_images',[])if im else[]
  assert len(attachments)==len(names)
  for name,attachment in zip(names,attachments):
   src=p/'gambar'/name;stored=Path('/www/study-private/lesson-images')/attachment['storage_key']
   assert digest(src)==review['sha256_images'][name]and digest(stored)==attachment['sha256']
   with Image.open(src)as a,Image.open(stored)as b:
    assert a.size==b.size and ImageChops.difference(a.convert('RGB'),b.convert('RGB')).getbbox()is None
   pictures.add(attachment['sha256']);image_refs+=1
  for text in[row['soal'],row['bahasan'],*[row[c]for c in'abcd']]:
   if text!=text.strip():normalizations['outer_whitespace']+=1
 materials.append(dict(subject=s,material=n,semester=r['semester'],topic=r['materi'],folder=str(p.relative_to(ROOT)),questions=100,initial_import_new=100,readback_exact_matches=100,sha256_csv=receipt['sha256_csv'],copyedited=1 if(s,n)==('bahasa-inggris',8)else 0))
assert len(ids)==2400 and set(before)<=set(after)
assert set(after)-set(before)==ids,'Unexpected concurrent additions require inspection'
for ident,old in before.items():assert old==after[ident],(ident,'Preexisting question changed; inspect concurrent work without reverting it')
assert len(before)==69580 and len(after)==71980
for s in SUBJECTS:
 subject='ppkn'if s=='pendidikan-pancasila'else s
 found={i for i,q in after.items()if q['status']=='published'and any(x['grade']=='smp_9'and x['subject']==subject for x in q['scopes'])}
 assert len(found)==800 and found<=ids
 assert Counter(after[i]['question_difficulty']for i in found)=={'easy':240,'medium':240,'hard':320}
counts=Counter()
for q in after.values():
 if q['status']=='published':
  for grade in{x['grade']for x in q['scopes']}:counts[grade]+=1
assert counts['smp_8']==16800 and counts['smp_9']==4800
numerics=[json.loads((HERE/name).read_text())for name in['NUMERIC-VERIFICATION.json','ADDITIONAL-NUMERIC-VERIFICATION.json']]
assert all(x['status']=='passed'for x in numerics)
assert sum(x['checks']for x in numerics)==93
report=dict(status='complete',date='2026-12-01',subjects=SUBJECTS,materials=materials,completed_materials=24,questions_new=2400,questions_reused_from_other_grades=0,difficulty={'mudah':720,'sedang':720,'sulit':960},exact_export_database_matches=2400,independent_selected_numeric_checks=93,old_question_rows_preserved=len(before),old_question_versions_changed=0,question_ids_deleted=0,bank_rows_before=len(before),bank_rows_after=len(after),grade8_active_questions=counts['smp_8'],grade9_active_questions=counts['smp_9'],grade9_completed_subjects_total=6,grade9_completed_materials_total=48,copyedits=dict(count=1,question_id=copyedit['question_id'],versions=[1,2],option_ids_and_key_preserved=True,historical_files_preserved=True),images=dict(distinct=len(pictures),references=image_refs,hash_and_pixels_match=True,visual_review='Both owned charts inspected at full size'),standard_import_normalizations=dict(normalizations),limits=json.loads((HERE/'RESEARCH.json').read_text())['limits'])
save(HERE/'AUDIT-FINAL.json',report)
print(json.dumps({k:report[k]for k in['status','completed_materials','questions_new','exact_export_database_matches','independent_selected_numeric_checks','old_question_rows_preserved','grade9_active_questions','images']},ensure_ascii=False))
