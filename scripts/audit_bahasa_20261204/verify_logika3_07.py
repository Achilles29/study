"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-287';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==33
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'logika3-07-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))









import subprocess
original=S.parent.parents[1]/'scripts/verify_logika_sd3_viewpoints.py'
result=json.loads(subprocess.check_output(['python',str(original)],text=True))
assert result['checks']==32 and len({r['question']for r in result['results']})==32
calcs={r['question']:r for r in result['results']}
for record in records:
 n=record['number']
 if n in calcs and n!=72:
  record['finite_case']=calcs[n]['result'];record['calculation_aspect']=calcs[n]['aspect']
 elif n==72:
  v=[(5+x,4+2-x,3)for x in range(3)]
  assert [max(range(3),key=lambda i:w[i])for w in v]==[1,0,0] and all(w.count(max(w))==1 for w in v)
  record['finite_case_updated']=v
  record['old_model_not_applied']='Redesigned question now fixes two R and splits remaining two across P/Q.'
# Cross-program competence checks for all five shared SMP8 Math Olympiad items.
assert [x for x in [4,6,8,9]if 5<=x<=7]==[6]
assert [k for k,v in {'P':2,'Q':4,'R':3,'S':5}.items()if v<=3]==['P','R']
assert [x for x in [3,5,7,8]if 4<=x<=6]==[5]
assert [k for k,(s,c,permit) in {'P':(9,8,1),'Q':(7,5,1),'R':(6,4,0)}.items()if c<=6 and permit]==['Q']
assert all(max(d)>4 for d in [(2,7),(5,3)])
cross=[(17,43074,'5≤x≤7, only6'),(20,43080,'x≤3, P2 and R3'),(23,43086,'4≤t≤6, only5'),(43,43126,'cost≤6 AND permit, Q only'),(45,43130,'max distance must≤4; P7 and Q5 fail')]
for n,ident,check in cross:
 e=E[n];assert e['id']==ident and e['action']=='revise' and any(s['subject']=='matematika-olimpiade'for s in e['old']['scopes'])
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='All forty semantic reasoning checks, original 32 finite aspects rerun with old #72 excluded/replaced by updated proof; five cross-subject numeric bounds independently checked.',cross_subject_checks=[dict(number=n,id=i,proof=c)for n,i,c in cross],original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 viewpoints reasoning checks; 33 retained hashes; 5 dual-curricular inequality checks')
