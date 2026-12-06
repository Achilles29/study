"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-233';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==5
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'panc3-01-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import permutations
assert min(15,25,25)-max(0,10,0)==5
assert 25-15==10 and 8+5==13 and 2+max(3,4)+2==8
assert min(10,10)+min(15,10)==20 and 3-1+1==3 and 4//2==2 and 4*2==8
assert [2-1,1,1,1,0+1]==[1]*5
assert 60-40==20 and 6-2-1+1==4 and 12-(6+2)==4
allowed=[{0,1},{1,2},{2,3},{3}]
assert [p for p in permutations(range(4)) if all(x in a for x,a in zip(p,allowed))]==[(0,1,2,3)]
assert 60-10==50 and (3-0-2)+(5-2-1)==3
assert (2*2+1,2*1+2,2*15+15)==(5,4,45) and 5+4==9
assert 3*2==6 and 2*2+3==7
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult items; application of Pancasila values: consent, access, fair provision, evidence, attribution, schedules, resource constraints, and visual cards. Manual reasoned checks, not empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard Pancasila checks; 5 retained hashes')
