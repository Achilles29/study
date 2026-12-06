"""Cumulative readback/source/version proof; never claims whole-bank editorial completion."""
from pathlib import Path
from shared_sources import read_csv,matches,known_source_hash,image_items
from collections import Counter
import json,csv,hashlib,re,ast,subprocess
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
stages=sorted((p.parent.name.removeprefix('stage-') for p in HERE.glob('stage-*/RECONCILED.json')),key=int);assert stages==[f'{i:02}' for i in range(1,len(stages)+1)]
expected_count=sum(json.loads((HERE/f"stage-{s}"/"PLAN.json").read_text())["questions"]for s in stages)
before=json.loads((BACK/'bank.json').read_text());after=json.loads((BACK/f'after-{stages[-1]}.json').read_text());old={int(q['id']):q for q in before['questions']};now={int(q['id']):q for q in after['questions']}
assert old.keys()==now.keys()
entries={};packets=[];files=[OUT/'README.md'];references=0;images={};audio_refs=0
for stage in stages:
 s=HERE/f'stage-{stage}';p=json.loads((s/'PLAN.json').read_text());j=json.loads((s/'RECEIPT.json').read_text());r=json.loads((s/'REVIEW.json').read_text());v=json.loads((s/'RECONCILED.json').read_text())
 assert j['status']=='published_revisions'and j['plan_sha256']==r['plan_sha256']==sha(s/'PLAN.json')
 assert v['status']=='reconciled'and v['source_rows_exact']==p['questions']==len(p['entries'])==r['questions_read']
 folder=ROOT/p['folder'];record=folder/f'REVISION-LANGUAGE-20261204-{stage}.json';d=json.loads(record.read_text())
 assert d['current_csv_sha256']==sha(folder/'impor.csv')==(folder/'impor.csv.sha256').read_text().split()[0]
 with(folder/'impor.csv').open(encoding='utf-8-sig',newline='')as f:rows=list(csv.DictReader(f))
 assert len(rows)==100 and Counter('sulit' if row['kesulitan']=='susah' else row['kesulitan'] for row in rows)==Counter({'mudah':30,'sedang':30,'sulit':40})
 if p['questions']!=len(rows):
  assert p['source_row_count']==len(rows)==100 and v['packet_rows_exact']==len(rows)
  prior=p['prior_reviewed'];assert len(prior)==v['previously_reviewed_rows_preserved']==len(rows)-p['questions']
  proof=s/'PRIOR-REVIEWED.json';assert sha(proof)==p['prior_proof_sha256']==v['prior_proof_sha256'] and json.loads(proof.read_text())['records']==prior
  assert len(set(p['source_row_ids']))==len(rows) and {e['number']for e in p['entries']}|{e['number']for e in prior}==set(range(1,101))
  assert not ({e['number']for e in p['entries']}&{e['number']for e in prior})
  _,previous_csv=read_csv(BACK/f'stage-{stage}-files'/p['folder']/'impor.csv')
  assert len(previous_csv)==len(rows)
  for x in prior:
   n,i=x['number'],x['id'];assert i==p['source_row_ids'][n-1] and i in entries
   priorplan=HERE/f"stage-{x['stage']}"/'PLAN.json';assert sha(priorplan)==x['plan_sha256']
   assert sha(folder/f"SHARED-LANGUAGE-20261204-{x['stage']}.json")==x['shared_receipt_sha256']
   assert rows[n-1]==previous_csv[n-1] and matches(rows[n-1],now[i])
   assert int(now[i]['content_version'])==int(x['version']) and now[i]['fingerprint']==x['fingerprint']
  for e in p['entries']:assert e['id']==p['source_row_ids'][e['number']-1]
 else:assert [e['number']for e in p['entries']]==list(range(1,101))
 for e in p['entries']:
  row=rows[e['number']-1]
  ident=e['id'];assert ident not in entries;entries[ident]=e;q=now[ident]
  assert q['prompt']==row['soal']==e['new_prompt']and q['explanation']==row['bahasan']==e['new_explanation']
  assert [o['option_text']for o in q['options']]==[row[c]for c in'abcd']==e['new_options']
  assert next(i for i,o in enumerate(q['options'])if int(o['is_correct']))=='ABCD'.index(row['kunci'])==e['correct']
  action=e.get('action','revise');assert action in {'revise','retain'}
  assert q['status']=='published'and int(q['content_version'])==int(e['old']['content_version'])+(action=='revise')
  if action=='retain':assert q==e['old'],('Retained question drift',ident)
  assert q['scopes']==e['old']['scopes']and q['rights_status']==e['old']['rights_status']and q['source_note']==e['old']['source_note']and q['question_difficulty']==e['old']['question_difficulty']
  for x,y in zip(e['old']['options'],q['options']):
   for k in x:
    if k!='option_text':assert x[k]==y[k]
  assert (json.loads(q['image_json']) if q['image_json'] else None)==(e.get('new_image') or (json.loads(e['old']['image_json']) if e['keep_image'] and e['old']['image_json'] else None))
  for h in re.findall(r'\[SUARA:([0-9a-f]{64})\]',row['soal']):
   native=ROOT/'assets/question-audio'/(h+'.mp3');local=folder/'rekaman-revisi-20261204'/(h+'.mp3')
   assert native.is_file()and local.is_file()and sha(native)==sha(local)==h
   audio_refs+=1
  names=row['gambar'].split('|')if row['gambar']else[]
  assert bool(names)==bool(q['image_json'])
  if names:
   items=image_items(q['image_json']);assert len(names)==len(items)
   if e.get('new_image'):assert len(items)==1
   for name,im in zip(names,items):
    references+=1;images[im['storage_key']]=im
    source=folder/'gambar'/name;native=Path('/www/study-private/lesson-images')/im['storage_key']
    assert source.is_file()
    if e.get('new_image') or len(items)>1:
     from PIL import Image,ImageChops
     assert name==im['original_name']
     if e.get('new_image'):assert sha(source)==e['new_image_source_sha256']
     x=Image.open(source).convert('RGB');y=Image.open(native).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None

 text=(folder/'SOAL-DAN-PEMBAHASAN.md').read_text()
 assert len(re.findall(r'^## \d+\. ',text,re.M))==100 and len(re.findall(r'\*\*Kunci: [ABCD]\.\*\*',text))==100 and len(re.findall(r'^- \*\*[ABCD]\.\*\*',text,re.M))==400
 files.extend([folder/'README.md',folder/'SOAL-DAN-PEMBAHASAN.md'])
 n_revised=sum(e.get('action','revise')=='revise'for e in p['entries']);n_retained=p['questions']-n_revised
 assert j.get('questions_revised',p['questions'])==n_revised and j.get('questions_retained',0)==n_retained and v.get('questions_revised',p['questions'])==n_revised and v.get('questions_retained',0)==n_retained
 packets.append(dict(stage=stage,folder=p['folder'],questions=p['questions'],questions_revised=n_revised,questions_retained=n_retained,source_rows_exact=p['questions'],packet_rows_exact=len(rows),previously_reviewed_rows_preserved=len(rows)-p['questions'],editorial_read_questions=r['questions_read'],status='reviewed_and_readback_verified' if n_retained else 'revised_and_readback_verified'))
# Repeated source exports must match the same reviewed IDs without inflating
# unique-question or native-image reference totals. Later stages may update
# other rows in the same alias packet; validate the current digest and each
# shared row rather than requiring an old receipt's whole-file digest forever.
shared_refs=set(); shared_folders=set()
packet_index={p['csv']:p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())}
for stage in stages:
 s=HERE/f'stage-{stage}';p=json.loads((s/'PLAN.json').read_text())
 for a in p.get('alias_sources',[]):
  folder=ROOT/a['folder'];shared_folders.add(a['folder'])
  packet=packet_index[a['folder']+'/impor.csv']
  assert known_source_hash(packet)==sha(folder/'impor.csv')==(folder/'impor.csv.sha256').read_text().split()[0]
  _,rows=read_csv(folder/'impor.csv');assert len(rows)==a['rows']
  rec=json.loads((folder/f'SHARED-LANGUAGE-20261204-{stage}.json').read_text())
  assert rec['plan_sha256']==sha(s/'PLAN.json') and rec['shared_rows']==len(a['hits'])
  historical=a.get('historical_unmapped_rows',{})
  if historical:
   assert rec['historical_unmapped_rows_preserved']==historical
   backup=BACK/f'stage-{stage}-alias-files'/a['folder']/'impor.csv'
   _,archived=read_csv(backup);assert len(archived)==len(rows)
   original_receipt=json.loads((backup.parent/'import-receipt.json').read_text())
   active_receipt=json.loads((folder/'import-receipt.json').read_text())
   for number,ident in historical.items():
    n=int(number);assert a['row_ids'][n-1] is None and packet['ids'][n-1] is None and rows[n-1]==archived[n-1]
    assert int(original_receipt['question_ids'][n-1])==int(active_receipt['question_ids'][n-1])==ident
    assert active_receipt['fingerprints'][n-1]==original_receipt['fingerprints'][n-1]
  for h in a['hits']:
   n,i=h['number'],h['id'];assert i in entries and i==a['row_ids'][n-1]
   assert matches(rows[n-1],now[i]);shared_refs.add((a['folder'],n,i))
   if rows[n-1]['gambar']:
    names=rows[n-1]['gambar'].split('|');items=image_items(now[i]['image_json'])
    assert names==[im['original_name'] for im in items]
    from PIL import Image,ImageChops
    for name,im in zip(names,items):
     local=folder/'gambar'/name;native=Path('/www/study-private/lesson-images')/im['storage_key']
     x=Image.open(local).convert('RGB');y=Image.open(native).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
  files.extend([folder/'README.md',folder/'SOAL-DAN-PEMBAHASAN.md'])
allowed={'prompt','explanation','content_version','updated_at','reviewed_by_user_id','fingerprint','options','image_json'}
for ident,a in old.items():
 b=now[ident]
 if ident not in entries:assert a==b,('Unrelated question drift',ident)
 else:
  for k in a:
   if k not in allowed:assert a[k]==b[k],(ident,k)
assert len(entries)==expected_count
for key,im in images.items():
 p=Path('/www/study-private/lesson-images')/key
 assert p.is_file()and sha(p)==im['sha256'],('Native image unreadable',key)
norm=lambda t:' '.join(t.casefold().split())
prior_prompts={norm(q['prompt'])for i,q in old.items()if i not in entries and q['status']=='published'}
new_prompts=[norm(now[i]['prompt'])for i in entries]
assert len(set(new_prompts))==expected_count
collisions=[i for i in entries if norm(now[i]['prompt'])in prior_prompts]
assert not collisions,('Exact prompt collision',collisions)
links=0
for p in files:
 for target in re.findall(r'!?\[[^\]]*\]\(([^\n)]+)\)',p.read_text()):
  target=target.strip().strip('<>')
  if re.match(r'https?://|#',target):continue
  target=target.split('#',1)[0];assert(p.parent/target).exists(),(str(p),target);links+=1
for p in HERE.glob('*.py'):ast.parse(p.read_text(),filename=str(p))
for p in [HERE/'snapshot.php',HERE/'run.php',ROOT/'application/controllers/cli/Revise_bank_language_20261204.php']:
 r=subprocess.run(['php','-l',str(p)],capture_output=True,text=True);assert r.returncode==0
letters=json.loads((HERE/'stage-04/UJI-HURUF.json').read_text());assert letters['status']=='passed'and letters['selected_reference_checks']==60and letters['plan_sha256']==sha(HERE/'stage-04/PLAN.json')
math_checks=0
for stage in stages:
 s=HERE/f'stage-{stage}';f=s/'UJI-MATEMATIKA.json'
 if f.exists():
  m=json.loads(f.read_text());assert m['status']=='passed'and m['plan_sha256']==sha(s/'PLAN.json')and m['count']==len(m['checks'])
  math_checks+=m['count']
revised_count=sum(e.get('action','revise')=='revise'for e in entries.values());retained_count=len(entries)-revised_count
result=dict(status='checkpoint_verified_task_in_progress',whole_bank_editorial_complete=False,total_bank_ids=len(now),published_unique_questions=sum(q['status']=='published'for q in now.values()),unique_questions_reviewed_verified=len(entries),unique_revisions_verified=revised_count,unique_reviewed_without_mutation=retained_count,unrelated_unique_questions_preserved=len(now)-len(entries),source_rows_exact=expected_count,shared_source_rows_exact=len(shared_refs),shared_source_packets=len(shared_folders),question_ids_and_option_ids_preserved=True,key_positions_scopes_status_and_difficulty_preserved=True,readable_questions=expected_count,readable_keys=expected_count,readable_options=expected_count*4,local_links_checked=links,native_audio_references_verified=audio_refs,native_image_files_verified=len(images),native_distinct_image_content_hashes=len({im['sha256']for im in images.values()}),native_image_references=references,detached_image_references=sum(bool(e['old']['image_json'])and not e['keep_image']for e in entries.values()),files_deleted=0,selected_letter_reference_checks=60,selected_math_reference_checks=math_checks,exact_prompt_collisions=0,packets=packets,limits=[f'Global automatic screening is complete for baseline active bank; editorial review and revision outside these{expected_count}questions remain unfinished.','These packet revisions do not establish the quality of the rest of the bank.','Difficulty is editorial and not empirical Olympiad calibration.','No browser/UI regression testing performed; native readbacks and source/media proofs verified.'])
(OUT/f'VERIFIKASI-CHECKPOINT-{expected_count}.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
(OUT/'PROGRES-AUDIT.json').write_text(json.dumps(dict(status='in_progress',reviewed_unique_questions=expected_count,revised_unique_questions=revised_count,retained_unique_questions=retained_count,reviewed_materials=len(stages),baseline_published_unique_questions=72265,baseline_published_unique_questions_not_yet_editorially_rereviewed=72265-expected_count,packets=packets),ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items()if k not in['packets','limits']},ensure_ascii=False))
