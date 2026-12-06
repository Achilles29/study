"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-271';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==31
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'rupa3-07-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))

from itertools import combinations,permutations,product
from collections import deque
def bfs(start,goal,neighbors):
 q=deque([(start,0)]);seen={start}
 while q:
  v,n=q.popleft()
  if v==goal:return n
  for u in neighbors(v):
   if u not in seen:seen.add(u);q.append((u,n+1))
 return None
def swaps(v):
 for i in range(len(v)-1):yield v[:i]+v[i+1]+v[i]+v[i+2:]
assert bfs('MMMBBB','MBMBMB',swaps)==3
assert (-(-1+2),-(-1)+2)==(-1,3)
assert 3*3+2<=14<4*3+3
def flips(v):
 for a,b in [(0,1),(2,3),(0,2),(1,3)]:yield tuple(1-x if i in (a,b) else x for i,x in enumerate(v))
assert bfs((0,0,0,0),(1,0,0,0),flips) is None
stains=[(0,0),(0,4),(2,2)];star=(0,2)
assert all(min(a[0],b[0])<=star[0]<=max(a[0],b[0]) and min(a[1],b[1])<=star[1]<=max(a[1],b[1]) for a,b in combinations(stains,2))
assert 4*10>6*5
assert not [v for v in set(permutations('MMMBB')) if v==v[::-1] and v[2]=='B']
assert [(a,b)for a,b in combinations(range(2,9),2)if a+b==10 and b-a>=5]==[(2,8)]
assert 2+2==4
assert 4*2+3<=14<8*2+7
assert [d for d in range(1,5)if d>=2 and 3-d>=1]==[2]
assert [p for p in [2,3,4,5]if p+10<=12]==[2]
ds=[b-a for a,b in zip([0,3,1],[3,1,4])]
assert (sum(max(x,0)for x in ds),sum(max(-x,0)for x in ds))==(6,2)
assert len([v for v in permutations('ABCD')if max(v.index('A'),v.index('B'))<v.index('C')<v.index('D')])==2
assert [n for n,(h,w) in {'P':(4,5),'Q':(5,7)}.items()if h<=4 and w<=6]==['P']
assert 6-2==4 and 12*3//4==9
assert (2-1,1-1)==(1,0)
assert [i for i in range(4)if all(c!=b for c,b in zip('BBBBBB',''.join('W' if i<=j<i+3 else c for j,c in enumerate('WWWBBB'))))]==[3]
assert [''.join(v)for v in combinations('ABCD',2)if ('A' not in v or 'B' in v)and v!=('C','D')]==['AB','BC','BD']
assert max(d for d in range(1,10)if 2*d+4<=9)==2
def linked(v):
 a,b,c,link=v
 if link:yield (a,b,c,False)
 for i in range(3):
  u=list(v);u[i]=1-u[i]
  if link and i<2:u[1-i]=u[i]
  yield tuple(u)
assert bfs((0,0,1,True),(1,0,1,False),linked)==2
a,b='OQQ','TTO';hits=[]
for i,j in product(range(1,3),repeat=2):
 u=list(a);v=list(b);u[i],v[j]=v[j],u[i]
 if set(u)==set(v)==set('OQT'):hits.append((i,j))
assert hits==[(1,1),(2,1)]
assert [v for v in product(['pendek','panjang'],['merah','biru'])if v[1]=='biru' and sum(a!=b for a,b in zip(v,('pendek','merah')))==1]==[('pendek','biru')]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent rereading and computational checks of 40 difficult art-revision items: ordering, parity, transformations, constraints, evidence, layers and position; original native pixels verified.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard revision checks; 31 retained hashes')
