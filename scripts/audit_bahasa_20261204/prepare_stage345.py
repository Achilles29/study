from pathlib import Path
from shared_sources import read_csv,write_csv,matches,known_source_hash,prepare_aliases
import json,hashlib,shutil
from collections import Counter
H=Path(__file__).resolve().parent;ROOT=H.parents[1];OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';BACK=Path('/root/backups/audit-bahasa-20261204');S=H/'stage-345';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-04-sd/bank-soal/pjok/07-kebugaran-dan-pemanasan';F=ROOT/folder
packets=json.loads((OUT/'ANTRIAN-PAKET.json').read_text());packet=next(p for p in packets if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers']and len(set(packet['ids']))==100
headers,rows=read_csv(F/'impor.csv');source_hash=known_source_hash(packet)
assert source_hash==sha(F/'impor.csv')==(F/'impor.csv.sha256').read_text().split()[0]
baseline={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
current={int(q['id']):q for q in json.loads((BACK/'after-344.json').read_text())['questions']}
previous={}
for p in H.glob('stage-*/PLAN.json'):
 if not(p.parent/'RECONCILED.json').is_file():continue
 for e in json.loads(p.read_text())['entries']:
  assert e['id']not in previous;previous[e['id']]=(p,e)
draft={}
for l in(H/'pjok4-07-partial.txt').read_text().splitlines():
 n,skill,q,a,w,why=l.split('|');n=int(n);assert n not in draft
 assert len(w.split('~'))==3 and len(set([a,*w.split('~')]))==4
 draft[n]=(skill,q,a,w.split('~'),why)
assert set(draft)==set(range(22,31))|set(range(52,61))|set(range(89,101))
entries=[];prior=[];newrows=[r.copy()for r in rows]
sharedfile=F/'SHARED-LANGUAGE-20261204-254.json';shared=json.loads(sharedfile.read_text());sharedids={x['number']:x for x in shared['records']};assert len(sharedids)==70
for n,(r,i)in enumerate(zip(rows,packet['ids']),1):
 q=current[i];assert matches(r,q)and q['status']=='published'
 if n not in draft:
  p,e=previous[i];assert p.parent.name=='stage-254'and sharedids[n]['id']==i and shared['plan_sha256']==sha(p)
  assert q['prompt']==e['new_prompt']and q['explanation']==e['new_explanation']and [x['option_text']for x in q['options']]==e['new_options']
  assert int(q['content_version'])==sharedids[n]['version']and q['fingerprint']==sharedids[n]['fingerprint']
  prior.append(dict(number=n,id=i,stage='254',plan_sha256=sha(p),shared_receipt_sha256=sha(sharedfile),version=q['content_version'],fingerprint=q['fingerprint']))
  continue
 assert i not in previous and n not in sharedids and q==baseline[i]and not r['gambar']and not q['image_json']and q['rights_status']=='owned'
 assert {(s['grade'],s['subject'])for s in q['scopes']}==({('sd_4','penjaskes'),('smp_7','penjaskes')}if n<=60 else {('sd_4','penjaskes')})
 skill,prompt,a,w,why=draft[n];correct='ABCD'.index(r['kunci']);options=w.copy();options.insert(correct,a)
 e=dict(id=i,number=n,action='revise',competency=skill,old=q,new_prompt=prompt,new_options=options,new_explanation=why,correct=correct,keep_image=False,reason='Warmup, safe preparation, accessible enjoyable movement, timing, order and evidence; no real target training or clinical judgement.; original ID and tier preserved.')
 entries.append(e);newrows[n-1].update(soal=prompt,bahasan=why,**dict(zip('abcd',options)))
assert len(entries)==30 and len(prior)==70 and Counter(rows[e['number']-1]['kesulitan']for e in entries)=={'mudah':9,'sedang':9,'sulit':12}
assert len({r['soal']for r in newrows})==100
for p in F.iterdir():
 if not p.is_file():continue
 dest=BACK/'stage-345-files'/p.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(p)
 else:shutil.copyfile(p,dest);dest.chmod(0o600)
save(S/'PRIOR-REVIEWED.json',dict(status='already_reviewed_preserve_no_new_count',records=prior,count=70))
plan=dict(stage='345',folder=folder,headers=headers,source_csv_sha256=source_hash,source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'pjok4-07-partial.txt'),questions=len(entries),source_row_count=100,source_row_ids=packet['ids'],prior_reviewed=prior,prior_proof_sha256=sha(S/'PRIOR-REVIEWED.json'),entries=entries)
aliases=prepare_aliases(S,plan,newrows);assert len(aliases)==1 and len(aliases[0]['hits'])==18 and aliases[0]['folder']=='docs/kurikulum/kelas-07-smp/bank-soal/pjok/01-pemanasan-serta-gerak-dasar'
save(S/'PLAN.json',plan);write_csv(S/'impor.csv',headers,newrows)
save(S/'REVIEW.json',dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=30,questions_reauthored=30,questions_retained=0,original_questions_read=30,editorial_passes=2,content_and_editorial_readings=True,previously_reviewed_rows_preserved=70,findings='Read 30 originals and revised questions, prior70 scanned. Rewritten nine easy, nine medium and twelve difficult with preparation, phase sequence, varied movement, safe space, observation, limits of inference, fictional schedule, capacity and information constraints. 18 easy and medium IDs also scoped SMP7 introductory warmup/gerak dasar; same foundational competency, 18 alias rows. No media among new30. Prior70 stage254 exactly preserved.',research={'curriculum_path':'docs/kurikulum/kelas-04-sd/pjok.md','source':'Local Fase B semester2 topic3 and RESEARCH; Kemdikdasmen PJOK guide and Kemenkes, WHO and CDC references consulted for preparation, general age-appropriate activity and safety; no exercise dosage, calorie restriction or clinical interpretation.','support_sources':['https://www.kemkes.go.id/id/kurang-aktivitas-fisik-berpotensi-alami-penyakit-tidak-menular','https://keslan.kemkes.go.id/view_artikel/1399/apa-saja-manfaat-melakukan-olahraga','https://iris.who.int/bitstream/handle/10665/336656/9789240015128-eng.pdf?sequence=#page=35','https://www.cdc.gov/physical-activity-basics/guidelines/children.html']},limits=['30 newly reviewed unique IDs; previously reviewed 70 preserved exactly.','Editorial difficulty, not empirically calibrated competition items.','Fictional schedule and observation models; no weight loss, personal exercise prescription, fitness diagnosis or requirement to continue in discomfort.']))
print('30 entries,70 already reviewed',sha(S/'PLAN.json'))
