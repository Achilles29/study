from pathlib import Path
from shared_sources import read_csv,write_csv,matches,known_source_hash,prepare_aliases
import json,hashlib,shutil
from collections import Counter
H=Path(__file__).resolve().parent;ROOT=H.parents[1];OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';BACK=Path('/root/backups/audit-bahasa-20261204');S=H/'stage-346';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-04-sd/bank-soal/pjok/08-kesehatan-tubuh-serta-pencegahan-cedera';F=ROOT/folder
packets=json.loads((OUT/'ANTRIAN-PAKET.json').read_text());packet=next(p for p in packets if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers']and len(set(packet['ids']))==100
headers,rows=read_csv(F/'impor.csv');source_hash=known_source_hash(packet)
assert source_hash==sha(F/'impor.csv')==(F/'impor.csv.sha256').read_text().split()[0]
baseline={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
current={int(q['id']):q for q in json.loads((BACK/'after-345.json').read_text())['questions']}
previous={}
for p in H.glob('stage-*/PLAN.json'):
 if not(p.parent/'RECONCILED.json').is_file():continue
 for e in json.loads(p.read_text())['entries']:
  assert e['id']not in previous;previous[e['id']]=(p,e)
draft={}
for l in(H/'pjok4-08-partial.txt').read_text().splitlines():
 n,skill,q,a,w,why=l.split('|');n=int(n);assert n not in draft
 assert len(w.split('~'))==3 and len(set([a,*w.split('~')]))==4
 draft[n]=(skill,q,a,w.split('~'),why)
assert set(draft)==set(range(25,31))|set(range(55,61))|set(range(93,101))
entries=[];prior=[];newrows=[r.copy()for r in rows]
sharedids={}
for st in ('255','256'):
 sf=F/f'SHARED-LANGUAGE-20261204-{st}.json';sd=json.loads(sf.read_text());assert len(sd['records'])==40
 for x in sd['records']:
  assert x['number']not in sharedids;sharedids[x['number']]=(st,sf,sd,x)
assert len(sharedids)==80
for n,(r,i)in enumerate(zip(rows,packet['ids']),1):
 q=current[i];assert matches(r,q)and q['status']=='published'
 if n not in draft:
  st,sharedfile,shared,sr=sharedids[n];p,e=previous[i];assert p.parent.name=='stage-'+st and sr['id']==i and shared['plan_sha256']==sha(p)
  assert q['prompt']==e['new_prompt']and q['explanation']==e['new_explanation']and [x['option_text']for x in q['options']]==e['new_options']
  assert int(q['content_version'])==sr['version']and q['fingerprint']==sr['fingerprint']
  prior.append(dict(number=n,id=i,stage=st,plan_sha256=sha(p),shared_receipt_sha256=sha(sharedfile),version=q['content_version'],fingerprint=q['fingerprint']))
  continue
 assert i not in previous and n not in sharedids and q==baseline[i]and not r['gambar']and not q['image_json']and q['rights_status']=='owned'
 assert {(s['grade'],s['subject'])for s in q['scopes']}=={('sd_4','penjaskes')}
 skill,prompt,a,w,why=draft[n];correct='ABCD'.index(r['kunci']);options=w.copy();options.insert(correct,a)
 e=dict(id=i,number=n,action='revise',competency=skill,old=q,new_prompt=prompt,new_options=options,new_explanation=why,correct=correct,keep_image=False,reason='Health and injury prevention, safe help-seeking and factual reports, equipment readiness, explicit fictional checklist and evidence constraints; original ID and tier preserved.')
 entries.append(e);newrows[n-1].update(soal=prompt,bahasan=why,**dict(zip('abcd',options)))
assert len(entries)==20 and len(prior)==80 and Counter(rows[e['number']-1]['kesulitan']for e in entries)=={'mudah':6,'sedang':6,'sulit':8}
assert len({r['soal']for r in newrows})==100
for p in F.iterdir():
 if not p.is_file():continue
 dest=BACK/'stage-346-files'/p.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(p)
 else:shutil.copyfile(p,dest);dest.chmod(0o600)
save(S/'PRIOR-REVIEWED.json',dict(status='already_reviewed_preserve_no_new_count',records=prior,count=80))
plan=dict(stage='346',folder=folder,headers=headers,source_csv_sha256=source_hash,source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'pjok4-08-partial.txt'),questions=len(entries),source_row_count=100,source_row_ids=packet['ids'],prior_reviewed=prior,prior_proof_sha256=sha(S/'PRIOR-REVIEWED.json'),entries=entries)
aliases=prepare_aliases(S,plan,newrows);assert not aliases
save(S/'PLAN.json',plan);write_csv(S/'impor.csv',headers,newrows)
save(S/'REVIEW.json',dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=20,questions_reauthored=20,questions_retained=0,original_questions_read=20,editorial_passes=2,content_and_editorial_readings=True,previously_reviewed_rows_preserved=80,findings='Read 20 originals and revised questions, prior80 scanned. Rewritten six easy, six medium and eight difficult on equipment readiness, appropriate adult assistance, clean personal equipment and safe water, new conditions, factual reports, privacy, checklist coverage, updates and order. No diagnosis, medication, movement for injured person or actual emergency scheduling. Prior40+40 stage255/256 preserved exactly. No image or alias among new20.',research={'curriculum_path':'docs/kurikulum/kelas-04-sd/pjok.md','source':'Local Fase B semester2 topic4 and RESEARCH. Kemenkes injury prevention and school sanitation checked, no practical medical procedures provided.','support_sources':['https://keslan.kemkes.go.id/view_artikel/3786/mengenal-cedera-olahraga-dan-cara-pencegahannya','https://keslan.kemkes.go.id/view_artikel/4413/kenali-tangani-dengan-tepat-dan-cegah-sejak-dini-cidera-olahraga','https://www.cdc.gov/clean-hands/prevention/about-hand-hygiene-in-schools-and-early-care-and-education-settings.html','https://repositori.kemendikdasmen.go.id/18985/1/Buku_Pedoman-Pengembangan-Sanitasi-Sekolah-Dasar.pdf#page=23']},limits=['20 newly reviewed unique IDs; previously reviewed 80 preserved exactly.','Editorial difficulty, not empirically calibrated competition items.','Fictional checklist and reporting models; no individual diagnosis, medication, first-aid procedures or personal exercise prescription.']))
print('20 entries,80 already reviewed',sha(S/'PLAN.json'))
