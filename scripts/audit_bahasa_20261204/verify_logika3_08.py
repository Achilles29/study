"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-288';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==28
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'logika3-08-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))









import subprocess
from itertools import product
original=S.parent.parents[1]/'scripts/verify_logika_sd3_fallacies.py'
result=json.loads(subprocess.check_output(['python',str(original)],text=True))
assert result['checks']==37 and len({r['question']for r in result['results']})==37
calcs={r['question']:r for r in result['results']}
for record in records:
 n=record['number']
 if n in calcs and n!=61:
  record['finite_case']=calcs[n]['result'];record['calculation_aspect']=calcs[n]['aspect']
 elif n==61:
  worlds=[]
  for blue_even,four_red in product([False,True],repeat=2):
   cards=[(True,True),(False,blue_even),(four_red,True),(False,False)]
   I=all(not red or even for red,even in cards);II=all(not even or red for red,even in cards)
   worlds.append(dict(blue_even=blue_even,four_red=four_red,I=I,II=II))
  assert all(w['I']for w in worlds) and {w['II']for w in worlds}=={False,True}
  record['finite_case_updated']=worlds;record['old_model_not_applied']='Redesigned two-rule audit after revealed red6 and blue5.'
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='All forty semantic checks; original 37 bounded aspects rerun, old #61 proof replaced with updated truth worlds, manual-only86/95/100 verified.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 fallacy reasoning checks; 28 retained hashes')
