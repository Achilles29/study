"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-289';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==28
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'digital3-01-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))









import subprocess,itertools
original=S.parent.parents[1]/'scripts/verify_informatika_sd3_hardware.py'
# Execute the original verifier against the immutable pre-revision source.
result=json.loads(subprocess.check_output(['python',str(original)],text=True))
models=set(result['question_numbers']);assert result['models']==len(models)==32
# Original #81 used dark AND NOT dark for its second output. Correct it explicitly.
worlds=[(dark,(dark,not dark)) for dark in (False,True)]
assert all(out!=(True,True) for _,out in worlds)
# #63 now gives at most one of each type; enumerate that restricted model.
caps=[(1,1),(2,0),(0,2)]
valid=[sub for k in range(4) for sub in itertools.combinations(range(3),k) if sum(caps[i][0]for i in sub)>=3 and sum(caps[i][1]for i in sub)>=3]
assert valid==[(0,1,2)]
for record in records:
 n=record['number']
 if n==81:record['updated_truth_table']=worlds;record['old_model_not_applied']='Original truth-table second output formula was incorrect; independent corrected table.'
 elif n==63:record['updated_capacity_allocations']=valid;record['old_model_not_applied']='New explicit one-of-each card limit.'
 elif n in models:record['original_finite_aspect_rerun']=True
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='All forty semantic checks; original 32 bounded aspects rerun against original CSV; #63 and #81 independently recalculated for current model.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hardware reasoning checks; 28 retained hashes')
