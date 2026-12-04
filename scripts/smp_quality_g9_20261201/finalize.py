from core import *
from collections import Counter,defaultdict
from PIL import Image,ImageChops
import re
after_json=json.loads((BACK/'after.json').read_text());after={int(q['id']):q for q in after_json['questions']};before=LIVE;plan={int(e['id']):e for e in json.loads((HERE/'REPLACEMENT-PLAN.json').read_text())};retire=json.loads((HERE/'RETIRE-RECEIPT.json').read_text());assert retire['status']=='complete'and retire['revisions']==770
newids=set();exported={8:set(),9:set()};added=defaultdict(list);materials=[];media=set();references=0;normalizations=Counter()
for e in json.loads((HERE/'BUILD.json').read_text()):
 g,s,n=e['grade'],e['subject'],e['material'];p=destination(g,s,n);receipt=json.loads((p/'import-receipt.json').read_text());review=json.loads((p/'review.json').read_text());author=json.loads((p/'AUTHORING.json').read_text());rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')))
 assert len(rows)==len(author)==len(receipt['question_ids'])==100 and receipt['status']=='published'and receipt['readback_exact_matches']==100
 assert digest(p/'impor.csv')==receipt['sha256_csv']==review['sha256_csv']
 for item,row,ident,fp in zip(author,rows,receipt['question_ids'],receipt['fingerprints']):
  ident=int(ident);q=after[ident];assert ident not in exported[g];exported[g].add(ident)
  assert q['status']=='published'and q['fingerprint']==fp and q['explanation']==row['bahasan'].strip()
  assert q['question_difficulty']=={'mudah':'easy','sedang':'medium','sulit':'hard'}[row['kesulitan']]
  scopes=[x for x in q['scopes']if x['grade']==f'smp_{g}'and x['subject']==s and x['difficulty']==row['tingkat']];assert len(scopes)==1 and scopes[0]['subject_status']=='active'
  names=[name for name in row['gambar'].split('|')if name]
  def canonical(text):return re.sub(r'\[GAMBAR:\s*([^]]+)\]',lambda m:'[GAMBAR:'+str(names.index(m[1].strip())+1)+']',text).strip()
  assert q['prompt']==canonical(row['soal'])and len(q['options'])==4
  for c,o in zip('abcd',q['options']):assert o['option_text']==canonical(row[c])and int(o['is_correct'])==int(c.upper()==row['kunci'])
  if 'existing'in item:
   assert ident==item['source']['question_id']and int(q['content_version'])==item['source']['content_version']
   if g==9:added[ident].append((f'smp_{g}',s,row['tingkat']))
  else:assert ident not in before and int(q['content_version'])==1;newids.add(ident)
  im=json.loads(q['image_json'])if q['image_json']else None;images=[im]+im.get('additional_images',[])if im else[];assert len(images)==len(names)
  for name,attachment in zip(names,images):
   source=p/'gambar'/name;stored=Path('/www/study-private/lesson-images')/attachment['storage_key'];assert digest(source)==review['sha256_images'][name]and digest(stored)==attachment['sha256']
   with Image.open(source)as a,Image.open(stored)as b:assert a.size==b.size and ImageChops.difference(a.convert('RGB'),b.convert('RGB')).getbbox()is None
   media.add(attachment['sha256']);references+=1
  for text in[row['soal'],row['bahasan'],*[row[c]for c in'abcd']]:
   if text!=text.strip():normalizations['outer_whitespace']+=1
 review.update(import_status='published',readback_exact_matches=100);save(p/'review.json',review);materials.append({**e,'readback_exact_matches':100,'sha256_csv':receipt['sha256_csv']})
assert len(newids)==2822 and len(exported[8])==len(exported[9])==2400
assert set(before)<=set(after);external=set(after)-set(before)-newids;assert not external,('Concurrent additions need inspection',external)
for ident,q in before.items():
 current=after[ident];entry=plan.get(ident)
 for field,value in q.items():
  if field=='scopes':
   expected=[x for x in value if not(entry and entry['action']=='remove_scope'and x==entry['scope'])]
   assert all(x in current['scopes']for x in expected),(ident,'old scope changed')
   additions=[x for x in current['scopes']if x not in expected]
   assert sorted((x['grade'],x['subject'],x['difficulty'])for x in additions)==sorted(added.get(ident,[])),(ident,'unexpected scopes')
  elif entry and field=='content_version':assert int(current[field])==int(value)+1
  elif entry and field=='updated_at':assert current[field]>=value
  elif entry and entry['action']=='archive'and field=='status':assert current[field]=='archived'
  elif entry and entry['action']=='archive'and field=='reviewed_by_user_id':assert current[field]is None
  else:assert current[field]==value,(ident,field,'unexpected content/metadata change')
assert json.loads((BACK/'before.json').read_text())['grades']==after_json['grades']
counts=Counter()
for q in after.values():
 if q['status']=='published':
  for grade in {x['grade']for x in q['scopes']}:counts[grade]+=1
assert counts['smp_8']==16800 and counts['smp_9']==2400
for g in[8,9]:
 for s in SUBJECTS:
  ids={int(q['id'])for q in after.values()if q['status']=='published'and any(x['grade']==f'smp_{g}'and x['subject']==s for x in q['scopes'])};assert len(ids)==800,(g,s,len(ids))
  d=Counter(after[i]['question_difficulty']for i in ids);assert d=={'easy':240,'medium':240,'hard':320},(g,s,d)
content=json.loads((HERE/'CONTENT-VERIFICATION.json').read_text());report=dict(status='complete',date='2026-12-01',screened_grade8_questions=16800,semantic_priority_subjects=SUBJECTS,grade8_priority_materials=24,grade8_replacement_questions=770,archived_grade8_only=352,shared_grade8_scopes_removed=418,grade8_active_questions=16800,grade8_content_and_option_ids_preserved=770,grade9_completed_subjects=3,grade9_completed_materials=24,grade9_active_questions=2400,grade9_new_questions=2052,grade9_reused_prerequisites=348,new_questions_total=2822,exact_export_database_matches=4800,independent_selected_numeric_checks=content['selected_independent_checks'],editorial_constant_bindings=content['constant_bindings_editorial'],old_rows_without_content_or_version_edits=len(before)-len(plan),old_rows_without_any_field_or_scope_change=len(before)-len(plan)-len(added),old_question_contents_preserved=len(before),question_ids_deleted=0,old_question_versions_incremented=len(plan),old_question_rows_before=len(before),bank_question_rows_after=len(after),images=dict(distinct=len(media),references=references,hash_and_pixels_match=True),standard_import_normalizations=dict(normalizations),materials=materials,limits=json.loads((HERE/'RESEARCH.json').read_text())['limits'],scope_note='Audit semantik terarah pada tiga prioritas kelas8; kelas9 baru tiga prioritas, bukan seluruh mapel. Pemeriksaan struktur kelas8 mencakup16.800soal.')
save(HERE/'AUDIT-FINAL.json',report);print(json.dumps({k:report[k]for k in ['status','grade8_replacement_questions','grade8_active_questions','grade9_active_questions','new_questions_total','exact_export_database_matches','old_question_contents_preserved','images']},ensure_ascii=False))
