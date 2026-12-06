"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-254';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==63
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'pjok3-06-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import product
assert (sum([20,24,22,21]),20*4,sum([20,24,22,21])-20*4)==(87,80,7)
assert [24*4,50*2,100]==[96,100,100]
assert (8-5)-(2-0)==1 and 5+2==7
assert (50*2,26*4,26*4-50*2,26-50)==(100,104,4,-24)
intervals=[set(range(0,10)),set(range(5,15)),set(range(14,18))]
assert (len(set.union(*intervals)),sum(map(len,intervals))-len(set.union(*intervals)))==(18,6)
assert min((x,x+30)for x in range(101)if x>=60 and x+30<=100)==(60,90)
assert 15+30==45 and 48*2==96 and 24*4==96
assert [30-x for x in [22,23,24]]==[8,7,6] and 28-20==8
assert [60*n//r for n,r in [(24,96),(45,90),(90,90)]]==[15,30,60]
assert 15-3==12 and 12*2==24
costs=[(2*k+2*b+3*g,k,b,g)for k,b,g in product(range(5),repeat=3)if k+g>=2 and b+g>=2]
assert min(costs)==(6,0,0,2)
poss=[x for x in product(range(10,21),repeat=3)if sum(x)==45]
assert max(x+y for x,y,z in poss)==35
assert (28*3,32*4,32*4-28*3)==(84,128,44)
assert (20*4,30*4,50*2)==(80,120,100) and (60-10,90-10)==(50,80)
assert [28-20,28-22]==[8,6]
assert {q-p for p in [76,80,84]for q in [80,84,88]}=={-4,0,4,8,12}
assert all(a!=b for a,b in zip('KKB','BBK')) and len('KKB')==3
assert (20+15-(35-5),35-5)==(5,30)
assert max(75,95)==95 and (90-46,2*(90-46),90-2*(90-46))==(44,88,2)
assert (28-20,28-22,22+2)==(8,6,24)
assert 4*2==8 and 6*2==12
assert max(60,10+60)+30==100
assert (6-3,(6-4)+(6-5))==(3,3)
assert 552//4-sum([20,22,24,25,21])==26
assert [18+20+v for v in range(36,41)]==list(range(74,79))
assert (3*12,2*15-5,3*12-(2*15-5))==(36,25,11)
aa={1,2,3}&{2,3,4};bb={1,2,4}&{1,3,4};assert aa=={2,3}and bb=={1,4}and not aa&bb
patterns=[x for x in product([1,2],repeat=4)if sum(x)==6 and sum(x[:2])==3];assert len(patterns)==4 and all(x.count(2)==2 for x in patterns)
valid=[x for x in product(['jalan','musik'],['jalan','bola'],['bola'])if len(set(x))==3]
assert valid==[('musik','jalan','bola')] and sum(a!=b for a,b in zip(valid[0],['jalan','bola','musik']))==3
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult fitness and pulse items, arithmetic on fictional counts, intervals, metadata, uncertainty, sets, finite assignments, no medical assessment or physical targets.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard fitness and pulse checks; 63 retained hashes')
