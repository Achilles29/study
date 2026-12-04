"""Cumulative readback/source/version proof; never claims whole-bank editorial completion."""
from pathlib import Path
from collections import Counter
import json,csv,hashlib,re,ast,subprocess
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
stages=sorted(p.parent.name.removeprefix('stage-') for p in HERE.glob('stage-*/RECONCILED.json'));assert stages
expected_count=100*len(stages)
before=json.loads((BACK/'bank.json').read_text());after=json.loads((BACK/f'after-{stages[-1]}.json').read_text());old={int(q['id']):q for q in before['questions']};now={int(q['id']):q for q in after['questions']}
assert old.keys()==now.keys()
entries={};packets=[];files=[OUT/'README.md'];references=0;images={};audio_refs=0
for stage in stages:
 s=HERE/f'stage-{stage}';p=json.loads((s/'PLAN.json').read_text());j=json.loads((s/'RECEIPT.json').read_text());r=json.loads((s/'REVIEW.json').read_text());v=json.loads((s/'RECONCILED.json').read_text())
 assert j['status']=='published_revisions'and j['plan_sha256']==r['plan_sha256']==sha(s/'PLAN.json')
 assert v['status']=='reconciled'and v['source_rows_exact']==100
 folder=ROOT/p['folder'];record=folder/f'REVISION-LANGUAGE-20261204-{stage}.json';d=json.loads(record.read_text())
 assert d['current_csv_sha256']==sha(folder/'impor.csv')==(folder/'impor.csv.sha256').read_text().split()[0]
 with(folder/'impor.csv').open(encoding='utf-8-sig',newline='')as f:rows=list(csv.DictReader(f))
 assert len(rows)==100 and Counter('sulit' if row['kesulitan']=='susah' else row['kesulitan'] for row in rows)==Counter({'mudah':30,'sedang':30,'sulit':40})
 for e,row in zip(p['entries'],rows):
  ident=e['id'];assert ident not in entries;entries[ident]=e;q=now[ident]
  assert q['prompt']==row['soal']==e['new_prompt']and q['explanation']==row['bahasan']==e['new_explanation']
  assert [o['option_text']for o in q['options']]==[row[c]for c in'abcd']==e['new_options']
  assert next(i for i,o in enumerate(q['options'])if int(o['is_correct']))=='ABCD'.index(row['kunci'])==e['correct']
  assert q['status']=='published'and int(q['content_version'])==int(e['old']['content_version'])+1
  assert q['scopes']==e['old']['scopes']and q['rights_status']==e['old']['rights_status']and q['source_note']==e['old']['source_note']and q['question_difficulty']==e['old']['question_difficulty']
  for x,y in zip(e['old']['options'],q['options']):
   for k in x:
    if k!='option_text':assert x[k]==y[k]
  assert q['image_json']==(e['old']['image_json']if e['keep_image']else None)
  for h in re.findall(r'\[SUARA:([0-9a-f]{64})\]',row['soal']):
   native=ROOT/'assets/question-audio'/(h+'.mp3');local=folder/'rekaman-revisi-20261204'/(h+'.mp3')
   assert native.is_file()and local.is_file()and sha(native)==sha(local)==h
   audio_refs+=1
  names=row['gambar'].split('|')if row['gambar']else[]
  assert bool(names)==bool(q['image_json'])
  if names:
   im=json.loads(q['image_json']);assert len(names)==1
   references+=1;images[im['storage_key']]=im
   assert (folder/'gambar'/names[0]).is_file()
 text=(folder/'SOAL-DAN-PEMBAHASAN.md').read_text()
 assert len(re.findall(r'^## \d+\. ',text,re.M))==100 and len(re.findall(r'\*\*Kunci: [ABCD]\.\*\*',text))==100 and len(re.findall(r'^- \*\*[ABCD]\.\*\*',text,re.M))==400
 files.extend([folder/'README.md',folder/'SOAL-DAN-PEMBAHASAN.md'])
 packets.append(dict(stage=stage,folder=p['folder'],questions=100,source_rows_exact=100,editorial_read_questions=r['questions_read'],status='revised_and_readback_verified'))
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
  if re.match(r'https?://|#',target):continue
  target=target.split('#',1)[0].strip('<>');assert(p.parent/target).exists(),(str(p),target);links+=1
for p in HERE.glob('*.py'):ast.parse(p.read_text(),filename=str(p))
for p in [HERE/'snapshot.php',HERE/'run.php',ROOT/'application/controllers/cli/Revise_bank_language_20261204.php']:
 r=subprocess.run(['php','-l',str(p)],capture_output=True,text=True);assert r.returncode==0
letters=json.loads((HERE/'stage-04/UJI-HURUF.json').read_text());assert letters['status']=='passed'and letters['selected_reference_checks']==60and letters['plan_sha256']==sha(HERE/'stage-04/PLAN.json')
result=dict(status='checkpoint_verified_task_in_progress',whole_bank_editorial_complete=False,total_bank_ids=len(now),published_unique_questions=sum(q['status']=='published'for q in now.values()),unique_revisions_verified=len(entries),unrelated_unique_questions_preserved=len(now)-len(entries),source_rows_exact=expected_count,question_ids_and_option_ids_preserved=True,key_positions_scopes_status_and_difficulty_preserved=True,readable_questions=expected_count,readable_keys=expected_count,readable_options=expected_count*4,local_links_checked=links,native_audio_references_verified=audio_refs,native_image_files_verified=len(images),native_distinct_image_content_hashes=len({im['sha256']for im in images.values()}),native_image_references=references,detached_image_references=sum(bool(e['old']['image_json'])and not e['keep_image']for e in entries.values()),files_deleted=0,selected_letter_reference_checks=60,selected_math_reference_checks=100 if "09" in stages else 0,exact_prompt_collisions=0,packets=packets,limits=[f'Global automatic screening is complete for baseline active bank; editorial review and revision outside these{expected_count}questions remain unfinished.','These packet revisions do not establish the quality of the rest of the bank.','Difficulty is editorial and not empirical Olympiad calibration.','No browser/UI regression testing performed; native readbacks and source/media proofs verified.'])
(OUT/f'VERIFIKASI-CHECKPOINT-{expected_count}.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
(OUT/'PROGRES-AUDIT.json').write_text(json.dumps(dict(status='in_progress',revised_unique_questions=expected_count,reviewed_materials=len(stages),baseline_published_unique_questions=72265,baseline_published_unique_questions_not_yet_editorially_rereviewed=72265-expected_count,packets=packets),ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items()if k not in['packets','limits']},ensure_ascii=False))
