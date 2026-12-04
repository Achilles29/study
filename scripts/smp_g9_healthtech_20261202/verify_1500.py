"""Audit completed materials; never labels the unfinished 24-material task complete."""
from core import *
from collections import Counter
from PIL import Image,ImageChops
import re,ast,subprocess

before_data=json.loads((BACK/'before.json').read_text());after_data=json.loads((BACK/'checkpoint-1500.json').read_text())
before={int(q['id']):q for q in before_data['questions']};after={int(q['id']):q for q in after_data['questions']}
assert before_data['grades']==after_data['grades']
assert set(before)<=set(after)
for ident,old in before.items():assert old==after[ident],(ident,'Old question changed; inspect rather than reverting concurrent work')
published=[];pending=[];ids=set();images=set();image_refs=0;prompts=set();questions=[]
subject_codes={'pjok':'penjaskes','informatika':'tik','koding-dan-kecerdasan-artifisial':'koding-ka'}
for r in SCOPE:
 s=r['mapel'];n=int(r['nomor_materi']);p=destination(s,n)
 if not(p/'import-receipt.json').exists():pending.append(r);continue
 receipt=json.loads((p/'import-receipt.json').read_text());review=json.loads((p/'review.json').read_text());kurasi=json.loads((p/'KURASI.json').read_text());author=json.loads((p/'AUTHORING.json').read_text())
 rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')))
 assert len(rows)==len(author)==len(receipt['question_ids'])==100
 assert author==read_draft(s,n)
 assert receipt['new']==100 and receipt['reused']==0 and receipt['readback_exact_matches']==100
 assert receipt['status']==review['import_status']=='published'and kurasi['status']=='passed'
 assert digest(p/'impor.csv')==receipt['sha256_csv']==review['sha256_csv']==kurasi['sha256_csv']
 assert digest(draft_path(s,n))==kurasi['source_sha256']
 assert Counter(row['kesulitan']for row in rows)=={'mudah':30,'sedang':30,'sulit':40}
 assert Counter(row['kunci']for row in rows)==dict.fromkeys('ABCD',25)
 origin=json.loads((p/'ASAL-BUTIR.json').read_text())
 for number,(item,row,ident,fp,source)in enumerate(zip(author,rows,receipt['question_ids'],receipt['fingerprints'],origin),1):
  ident=int(ident);assert ident not in ids and ident not in before;ids.add(ident);q=after[ident]
  assert q['status']=='published'and q['fingerprint']==fp and q['explanation']==row['bahasan'].strip()
  assert int(q['content_version'])==1
  assert q['question_difficulty']=={'mudah':'easy','sedang':'medium','sulit':'hard'}[row['kesulitan']]
  scopes=[x for x in q['scopes']if x['grade']=='smp_9'and x['subject']==subject_codes[s]and x['difficulty']==row['tingkat']]
  assert len(scopes)==len(q['scopes'])==1 and scopes[0]['subject_status']=='active'
  names=list(filter(None,row['gambar'].split('|')))
  def native(t):return re.sub(r'\[GAMBAR:\s*([^]]+)\]',lambda m:'[GAMBAR:'+str(names.index(m[1].strip())+1)+']',t).strip()
  assert q['prompt']==native(row['soal'])and len(q['options'])==4
  assert row[row['kunci'].lower()]==item['answer']
  for letter,option in zip('abcd',q['options']):
   assert option['option_text']==native(row[letter])and int(option['is_correct'])==int(letter.upper()==row['kunci'])
  assert source['number']==number and source['source_sha256']==digest(draft_path(s,n))and source['source_line']==item['source_line']
  assert source['source_file']==str(draft_path(s,n).relative_to(ROOT))and source['kind']=='original'
  normalized=re.sub(r'\s+',' ',row['soal']).strip().casefold();assert normalized not in prompts;prompts.add(normalized)
  questions.append(dict(subject=s,material=n,number=number,id=ident))
  im=json.loads(q['image_json'])if q['image_json']else None;attachments=[im]+im.get('additional_images',[])if im else[]
  assert len(attachments)==len(names)
  for name,attachment in zip(names,attachments):
   src=p/'gambar'/name;stored=Path('/www/study-private/lesson-images')/attachment['storage_key']
   assert digest(src)==review['sha256_images'][name]==receipt['sha256_images'][name]and digest(stored)==attachment['sha256']
   with Image.open(src)as a,Image.open(stored)as b:
    assert a.size==b.size and ImageChops.difference(a.convert('RGB'),b.convert('RGB')).getbbox()is None
   images.add(name);image_refs+=1
 published.append(dict(subject=s,material=n,topic=r['materi'],semester=r['semester'],folder=r['folder'],questions=100,sha256_csv=receipt['sha256_csv']))
assert len(ids)==1500 and len(published)==15 and len(pending)==9
assert set(after)-set(before)==ids,'Unexpected concurrent changes require reconciliation'
# Protect the immediately preceding 1200-question checkpoint as well as the original baseline.
immediate=json.loads((BACK/'before-stage05.json').read_text())
immediate_rows={int(q['id']):q for q in immediate['questions']}
assert len(immediate_rows)==73180 and immediate['grades']==after_data['grades']
for ident,old in immediate_rows.items():assert old==after[ident],(ident,'Pre-stage05 row changed')
fifth_ids={r['id']for r in questions if r['material']==5}
assert len(fifth_ids)==300 and set(after)-set(immediate_rows)==fifth_ids
pre_progress=list(csv.DictReader((BACK/'progress-before-stage05.csv').open(encoding='utf-8-sig')))

assert len(before)==71980 and len(after)==73480
# Check all progress rows; only fifteen status fields in our scope may differ.
old_progress=list(csv.DictReader((BACK/'bank-soal-progres.csv').open(encoding='utf-8-sig')))
new_progress=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
assert len(old_progress)==len(new_progress)
completed_folders={r['folder']for r in published};changed=[]
for old,new in zip(old_progress,new_progress):
 expected=old.copy()
 if old['folder']in completed_folders:expected['status']='aktif'
 assert expected==new,('Unrelated progress row changed',old,new)
 if old!=new:changed.append(new['folder'])
assert len(changed)==15
assert len(pre_progress)==len(new_progress)
fifth_folders={r['folder']for r in published if r['material']==5}
for old,new in zip(pre_progress,new_progress):
 expected=old.copy()
 if old['folder']in fifth_folders:expected['status']='aktif'
 assert expected==new,('Unrelated stage05 progress change',old,new)

for r in pending:
 assert next(x for x in new_progress if x['folder']==r['folder'])['status']=='belum_dibuat'
# Verify publication guards before any database access/staging on duplicate apply.
freeze=[]
for r in published:
 run=subprocess.run(['php','scripts/import_smp_g9_healthtech_20261202.php','kelas-09-smp',r['subject'],Path(r['folder']).name,'apply'],cwd=ROOT,capture_output=True,text=True)
 assert run.returncode!=0 and 'Published material is frozen'in(run.stdout+run.stderr),(r,run.returncode)
 freeze.append(dict(subject=r['subject'],material=r['material'],rejected=True))
# Source syntax checks; no unrelated application tests or edits.
python_files=list(HERE.glob('*.py'))
for p in python_files:ast.parse(p.read_text(),filename=str(p))
php_files=[ROOT/'scripts/import_smp_g9_healthtech_20261202.php',ROOT/'application/controllers/cli/Import_smp_g9_healthtech_20261202.php',HERE/'snapshot.php']
for p in php_files:
 run=subprocess.run(['php','-l',str(p)],capture_output=True,text=True);assert run.returncode==0,run.stdout+run.stderr
nums=[json.loads((HERE/x).read_text())for x in ['NUMERIC-VERIFICATION.json','SECOND-NUMERIC-VERIFICATION.json','THIRD-NUMERIC-VERIFICATION.json','FOURTH-NUMERIC-VERIFICATION.json','FIFTH-NUMERIC-VERIFICATION.json']]
assert all(x['status']=='passed'and x['checks']==len(x['records'])for x in nums)
for group in nums:
 for x in group['records']:assert x['source_sha256']==digest(draft_path(x['subject'],x['material']))
counts=Counter();subject_counts=Counter()
for q in after.values():
 if q['status']!='published':continue
 for grade in{x['grade']for x in q['scopes']}:counts[grade]+=1
 for s in{x['subject']for x in q['scopes']if x['grade']=='smp_9'}:subject_counts[s]+=1
assert counts['smp_8']==16800 and counts['smp_9']==6300
for s in subject_codes.values():assert subject_counts[s]==500
report=dict(status='in_progress',checkpoint='fifteen published materials',date='2026-12-04',target_materials=24,target_questions=2400,completed_materials=15,pending_materials=9,questions_new=1500,questions_reused=0,exact_readback_matches=1500,difficulty={'mudah':450,'sedang':450,'sulit':600},independent_selected_checks=sum(x['checks']for x in nums),old_rows_preserved=len(before),old_versions_changed=0,ids_deleted=0,scoped_bank_rows_before=len(before),scoped_bank_rows_after=len(after),grade9_active_questions=counts['smp_9'],grade8_active_questions=counts['smp_8'],grade9_subject_counts=dict(subject_counts),published=published,pending=pending,images=dict(distinct=len(images),references=image_refs,source_and_native_hashes_verified=True,native_pixels_match=True,visual_review='Fourteen original diagrams inspected across five stages; the three stage05 diagrams inspected at full size'),progress_rows_changed=changed,python_syntax_files=len(python_files),php_lint_files=len(php_files),freeze_guards=freeze,limits=json.loads((HERE/'RESEARCH.json').read_text())['limits'],ui_browser_test=False,stage05=dict(new_questions=300,preexisting_rows_preserved=73180,selected_checks=90,material_numbers=[5],old_packet_files_frozen=True))
save(HERE/'CHECKPOINT-1500.json',report);save(HERE/'PUBLISHED-ITEMS-1500.json',questions)
print(json.dumps({k:report[k]for k in ['status','completed_materials','pending_materials','questions_new','exact_readback_matches','independent_selected_checks','old_rows_preserved','grade9_active_questions','images']},ensure_ascii=False))
