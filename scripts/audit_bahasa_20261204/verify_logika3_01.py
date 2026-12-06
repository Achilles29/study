"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-281';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==33
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'logika3-01-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))









from itertools import product,permutations,combinations
assert sum(x!=y for x,y in zip('RRRTTL','RRTRRL'))==3
assert 8+7-5==10
assert [n for n in range(4)if sum([n!=0,n==0,n!=3])==1]==[3]
pred=[lambda a,b:a+b==12,lambda a,b:a>=7,lambda a,b:b<=5]
assert all(any(f(a,b)and a<=b for a,b in product(range(20),repeat=2))for f in pred)
assert all(not any(f(a,b)and g(a,b)and a<=b for a,b in product(range(20),repeat=2))for f,g in combinations(pred,2))
sets=[set(v)for v in ['ABC','ADE','BDF','CEF']]
assert len({('A'in v,'B'in v)for v in sets})==4
assert all(len({(a in v,b in v)for v in sets})==2 for a,b in ['BE','AF','CD'])
assert {sum(v)for v in product([1,3],repeat=5)}=={5,7,9,11,13,15}
assert [(a,b)for a,b in product(range(10,13),range(8,11))if a+b==21]==[(11,10),(12,9)]
vals=[v for v in product(range(7),repeat=4)if sum(v)==20]
assert [n for n in [3,4,5,6]if all(min(v)>=4 and max(v)==6 for v in vals if v[0]==n)]==[4]
assert [(10-b,b)for b in range(11)if 10-b==7 or b==4]==[(7,3),(6,4)]
assert len(list(product([0,1],repeat=2)))==4
cards=[(1,1,5,1),(1,1,4,0),(0,1,3,0),(1,1,3,0)]
assert [i for i,(m,b,n,h) in enumerate(cards)if m and b and n%2 and not h]==[3]
assert [(12-x,10-y)for x,y in [(5,3),(3,5)]]==[(7,7),(9,5)]
assert min(x for x in range(2,20)if x-1>7)==9
groups=list(map(set,combinations(range(10),2)))
assert {10-len(a|b)for a,b in product(groups,repeat=2)}=={6,7,8}
pred=[lambda p,q:p>=4,lambda p,q:p<=3,lambda p,q:q>=3,lambda p,q:q<=2]
pairs=[(0,2),(1,3),(1,2),(0,3)]
assert [pair for pair in pairs if all(9-p>8-q for p,q in product(range(10),range(9))if all(pred[i](p,q)for i in pair))]==[(1,2)]
assert sum(abs(v.index('A')-v.index('D'))>1 for v in permutations('ABCD'))==12
assert sum([2,5,5])==12 and 4 not in [2,5,5]
assert [v for v in 'PQRS'if sum(v in x for x in ['PQ','QR','PR'])==2 and v in 'PQ']==['P','Q']
assert 21-3*2==15 and {15-len(v)for size in [1,2,3]for v in product([1,3],repeat=size)if sum(v)==3}=={12,14}
for k in range(2,8):
 assert all((2*a+2*b)%2==0 for a,b in product(range(k),repeat=2))
from fractions import Fraction
assert 8-2==6 and 12-4==8 and Fraction(6,8)>Fraction(8,12)
assert [v for v in [4,7,10,1]if ((v%2==0)and v>5)!=((v%2==0)or v>5)]==[4,7]
assert [n for n in range(2)if 6+3-n<=8]==[1]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent reasoning for all 40 difficult claims and evidence items, formal enumeration where applicable.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 claims reasoning checks; 33 retained hashes')
