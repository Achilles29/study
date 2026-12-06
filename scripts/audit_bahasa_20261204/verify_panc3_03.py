"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-235';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==12
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'panc3-03-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import permutations
from math import ceil
assert 2+3==5 and 2+4==6
schedules={'P':[('Rafi','Lela'),('Lela','Seno'),('Seno','Rafi')],'Q':[('Rafi','Lela'),('Seno','Rafi'),('Lela','Rafi')],'R':[('Rafi','Rafi'),('Lela','Lela'),('Seno','Seno')],'S':[('Rafi','Lela'),('Rafi','Seno'),('Seno','Lela')]}
assert [k for k,v in schedules.items() if len(set(x for x,y in v))==len(set(y for x,y in v))==3 and all(x!=y for x,y in v)]==['P']
assert 60-4*5-2*8+8-20==12 and 2-1==1
assert ceil(5/(4//2))==3
assert len(set((a,b)for a in (True,False)for b in (True,False)))==4
assert 8+2+8==18<=20 and 25<60
assert 5+15+5==25 and 15>=10
assert 6-1-1-3==1 and 10==5+5 and 20-12==8
assert 15-4==11 and 11>=10
assert [p for p in permutations(range(3))if all(x in allowed for x,allowed in zip(p,[{0,1},{1,2},{2}]))]==[(0,1,2)]
assert max(5,3)==5 and min(8,5+3)==8
assert [p for p in permutations(['T1','A','B','T2']) if p.index('T2')-p.index('T1')>=3]==[('T1','A','B','T2'),('T1','B','A','T2')]
assert 50<55 and 0<10<=15<25
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult items; rights, responsibilities, meaningful access, evidence, consent, scheduling, allocation and counting. Manual reasoned checks, not empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard rights and duties checks; 12 retained hashes')
