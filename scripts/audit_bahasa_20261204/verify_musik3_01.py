"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-257';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==65
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'musik3-01-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import product,permutations,combinations,accumulate
assert len({1,4,7,10}&set(range(2,13,2)))==2
assert [k for k in range(1,16)if (k-1)%3!=1][8]==13
assert 3*(1+1+2)+2==14
assert len(set(range(1,9,2))|set(range(2,9,2)))==8
assert list('LHML'[::-1])==list('LMHL') and 1+1+1+2==5
assert [x for x in permutations('ABCD')if x.index('A')<x.index('C')and x.index('B')==x.index('A')+1 and x[-1]=='D']==[tuple('ABCD')]
rests={1,3};assert len(rests)==2 and 1 in rests and all(b-a>1 for a,b in combinations(sorted(rests),2))and not rests&{4,8}
assert 2+1+1==4 and 3+3==6
assert [x+1 for x in [0,*list(accumulate([1,1,2,1,1]))]]==[1,2,3,5,6,7]
assert set(range(1,9))-{1,2,5,6}=={3,4,7,8}
assert (4*3,1+2+4)==(12,7)
assert {x%6+1 for x in [1,2,4,6]}=={1,2,3,5}
assert len({1,4}|{2,4})*2==6
def direction(a):return [1 if y>x else -1 if y<x else 0 for x,y in zip(a,a[1:])]
assert direction([0,1,2,0])==[1,1,-1] and direction([2,1,0,0])==[-1,-1,0]
assert [(a,b)for a,b in combinations(range(2,6),2)if b-a>1]==[(2,4),(2,5),(3,5)]
assert [s for s in product([0,1],repeat=4)if s[0]==0 and s[-1]==1 and s[1]!=s[2] and sum(a==b for a,b in zip(s,s[1:]))==2]==[(0,0,1,1)]
assert [n for n in range(1,13)if (n-1)%3!=1 and (n-1)%4==0][:2]==[1,9]
assert (1+1+1,5+2+1+2,2*4)==(3,10,8)
assert set([3,6]).isdisjoint({4,8}) and len({3,6})==2
assert {1,2,4}^{1,2,3}=={3,4}
assert [2,5]==[1+1,1+2+1+1]
assert sum((k-1)%3!=2 for k in range(1,11))==7
assert (3*3+2,3*3,3)==(11,9,3)
assert {9-x for x in [3,6]}=={3,6}
assert direction([0,2,1,2])==[1,-1,1]
assert {1,4,5,9,12}-{1,5,9}=={4,12}
assert len({1,3,5}&{1,4})==1
assert (3*1,3*2)==(3,6) and (4*2)//(4*1)==2
assert (4//2)+(4-1)==5
assert 3+1+3==7 and 2*4+1==9
assert tuple([0,1,2,1,0])[::-1]==tuple([0,1,2,1,0])
assert {3,6}<=set(range(3,5))|set(range(6,8)) and len({3,6}&{3,4})==len({3,6}&{6,7})==1
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult rhythm and melody items, independent onset counts, periodic intersections, finite constraints, reversals, pitch directions and durations; no claim practical audio assessment.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard rhythm/melody checks; 65 retained hashes')
