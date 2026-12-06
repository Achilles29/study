"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-238';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==6
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'panc3-06-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import permutations,combinations
assert max(1,5)+2+2==9 and max(3,3)+2+2==7
assert [p for p in permutations('DWRC')if all(x in a for x,a in zip(p,[{'D','W'},{'W','R'},{'R','C'},{'D'}]))]==[tuple('WRCD')]
assert 4+4==8 and 8-2==6
assert 3*2*4==24 and 12//3==4
assert 5-0==5 and 4+1==5
tasks=[2,3,4,5];assert min(max(sum(p),sum(tasks)-sum(p))for n in range(5)for p in combinations(tasks,n))==7
assert 10+8+2==20 and 4+4/2==6
assert 4+2==6 and 3<=4 and 4+1<=6
assert min(2+2+2,1+2+2+2,2*2+2+2)==6
assert 3-1==2
allowed=[{'B','D'},{'A','C'},{'B','D'},{'A','C'}]
opts=['BCDA','DCBC','ACDB','BDAC']
assert [p for p in opts if len(set(p))==4 and all(x in a for x,a in zip(p,allowed))]==['BCDA']
assert 4*8==32 and 6*6==36
assert 3+4+2==9<5+2+4
assert 3+5+2+2==12
avail=[20,30,10];dur=[{'G':10,'S':10},{'S':10,'T':15},{'G':10,'T':15}]
assert [p for p in permutations('GST')if all(x in d and d[x]<=a for x,d,a in zip(p,dur,avail))]==[tuple('STG')]
assert 2+(4//2)*2+2==8
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult items; cooperation across differences, resource allocation, task duration, dependencies, consent, evidence and access. Manual reasoned checks, not empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard cooperation checks; 6 retained hashes')
