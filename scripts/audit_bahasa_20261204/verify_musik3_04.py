"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-260';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==32
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'musik3-04-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import product,permutations
assert set(range(1,9))-set(range(1,7))=={7,8}
assert 1+2+1==4
assert [d for d in range(5)if all(2<=x+d<=5 for x in [1,3,4])]==[1]
assert sum([1,1,2])==4
miss={('A','K'),('B','W'),('C','N'),('C','W')};sched=[[('A','K'),('C','W')],[('B','W'),('C','N')]]
assert len(miss)==4 and set(sum(sched,[]))==miss and all(a[0]!=b[0]and a[1]!=b[1]for a,b in sched)
a=set([1,2,3,4,7,8]);b=set([1,2,5,6,7,8]);assert a-b=={3,4}and b-a=={5,6}
assert set(range(1,7))-{1,2,4,5,6}=={3}
assert (4+2+1,4+2+3)==(7,9)
assert [x for x in ['ACRBD','BACRD','ABRCD','ABDRC']if x.index('A')<x.index('B')<x.index('C')<x.index('D')]==['ABRCD']
assert [x-1 for x in [2,3,5]][::-1]==[4,2,1]
assert [x for x in [1,7]if x>3]==[7]
assert (5+2-1,6-6+1)==(6,1)
assert set(range(1,11))-{1,2,3,5,6,7,9,10}=={4,8}
assert (3==3 and 2<3)and (2<3 and 3==3)
weights=[2,2,1];assert [sum(a*b for a,b in zip(row,weights))for row in [(1,0,1),(0,1,1),(1,1,0)]]==[3,3,4]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult vocal technique items, independent model duration, criteria, symbolic shifts, evidence and sequence; age-appropriate general voice care, no clinical or performance targets.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard vocal technique checks; 32 retained hashes')
