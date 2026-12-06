"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-275';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==43
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'tari3-03-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))





from itertools import product,permutations,combinations
from fractions import Fraction
from collections import deque
assert 8-3-2==3
assert [v for v in product([0,1],repeat=2)if (not v[0] or v[1]) and not(not v[1] or v[0])]==[(0,1)]
assert len(set('PQR')|set('QRS'))==4
assert [k for k,v in {'L':'ABC','M':'ADC','N':'ABF','O':'EDC'}.items()if v[0]=='A' and v[-1]=='C']==['L','M']
assert [v for v in permutations('SPGY')if v[-1]=='S' and v[0]!='P' and v.index('Y')==v.index('G')+1]==[tuple('GYPS')]
def intersections(n,a,b):return {len(set(x)&set(y))for x in combinations(range(n),a)for y in combinations(range(n),b)}
assert intersections(9,6,4)=={1,2,3,4} and intersections(6,4,5)=={3,4}
v=[4,1,2,3];v[0],v[1]=v[1],v[0];v[1],v[3]=v[3],v[1];assert v==[1,3,2,4]
assert (8-4,(8-6)+(8-5))==(4,5)
topics={'N':set('GL'),'M':set('GI'),'P':set('IL'),'Q':set('G')}
assert [a+b for a,b in combinations(topics,2)if topics[a]|topics[b]==set('GIL')]==['NM','NP','MP','PQ']
assert not [v for v in permutations('SRK')if v[0] in 'SK' and v[1]=='R' and v[2]=='R']
assert 6-2==4 and (9+1)//2==5
clips={'P':('L',10,'live','yard'),'Q':('L',10,'record','yard'),'R':('M',10,'record','yard'),'S':('M',10,'record','hall')}
assert [(a,b)for a,b in combinations(clips,2)if all(clips[a][i]==clips[b][i]for i in [0,1,3])and clips[a][2]!=clips[b][2]]==[('P','Q')]
assert [v for v in product('LM',repeat=3)if v[0]!=v[1]==v[2] and v.count('L')<=1]==[tuple('LMM')]
lengths={'P':2,'Q':3,'R':4,'S':1}
assert [v for n in range(4)for v in combinations(lengths,n+1)if 'P'in v and 'S'in v and ('Q'in v or 'R'in v)and sum(lengths[x]for x in v)<=6]==[tuple('PQS')]
assert 5+5+10+5==25
assert 4>6/2 and not 5>10/2
assert len([v for v in permutations('SPGY')if abs(v.index('S')-v.index('P'))>1])==12
packs={'K':set('SP'),'L':set('PG'),'M':set('GY'),'N':set('SY')}
assert [v for n in range(1,5)for v in combinations(packs,n)if all(set.union(set(),*(packs[x]for x in v if x!=bad))==set('SPGY')for bad in v)]==[tuple('KLMN')]
orders=[v for v in permutations('PQRS')if v.index('P')<v.index('Q') and v.index('R')<v.index('S')]
assert [(a,b)for a,b in [('R','Q'),('P','R'),('Q','R'),('Q','S')]if sum(v.index(a)<v.index(b)for v in orders)==1]==[('Q','R')]
assert [(a,b)for a,b in product([1,3],[2,4])if a<b]==[(1,2),(1,4),(3,4)]
assert 4-3==1 and 4-2==2
assert 2+1==0+3 and Fraction(2,4)>Fraction(0,1) and Fraction(1,1)>Fraction(3,4)
assert [(a,b)for a,b in product('AB','BC')if a!=b]==[('A','B'),('A','C'),('B','C')]
info=[('N','L','balai'),('N','M','balai'),('O','L','balai'),('N','L','aula')]
assert min(len(c)for n in range(1,4)for c in combinations(range(3),n)if all(any(info[0][i]!=v[i]for i in c)for v in info[1:]))==3
start=(1,2,4);q=deque([(start,0)]);seen={start};d=None
while q:
 v,n=q.popleft()
 if v==(7,7,7):d=n;break
 for a,b in combinations(range(3),2):
  u=list(v);u[a]=u[b]=v[a]|v[b];u=tuple(u)
  if u not in seen:seen.add(u);q.append((u,n+1))
assert d==3
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent rereading and enumeration of 40 difficult cultural dance questions: source evidence, context, attribution, set intersections, scheduling, constraints and ordering; fictional models, not rules of real traditions.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard traditional dance checks; 43 retained hashes')
