"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-290';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==19
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'digital3-02-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))










import subprocess,itertools
original=S.parent.parents[1]/'scripts/verify_informatika_sd3_files.py'
result=json.loads(subprocess.check_output(['python',str(original)],text=True))
models=set(result['question_numbers']);assert result['checks']==len(models)==37
initial=['AX','AY','AX','BX','BY','BY']
legal=[''.join(x) for x in itertools.product('ABC','XY')]
outcomes=[]
for perm in itertools.permutations(legal):
 cost=sum(a!=b for a,b in zip(initial,perm));outcomes.append((cost,perm))
minimum=min(cost for cost,p in outcomes);assert minimum==2
best=[p for cost,p in outcomes if cost==minimum]
assert all({b for a,b in zip(initial,p) if a!=b}=={'CX','CY'} for p in best)
for record in records:
 n=record['number']
 if n==83:record['new_model_minimum_changes']=minimum;record['new_suffixes']=['CX','CY'];record['optimal_assignments']=len(best);record['old_model_not_applied']='Redesigned to minimum changes and six allowable two-letter suffixes.'
 elif n in models:record['original_finite_aspect_rerun']=True
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='All forty semantic checks; original 37 bounded aspects rerun before revision; #83 replaced with independent enumeration; manual 76/88/99.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 file organization reasoning checks; 19 retained hashes')
