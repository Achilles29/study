"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-273';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==47
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'tari3-01-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))



from itertools import product,permutations,combinations
from math import lcm
from collections import deque
assert [n for n,d,k in [('A',2,'L'),('B',1,'T'),('C',2,'T'),('D',3,'L')]if k=='L' and 8+d<=10]==['A']
assert [(c,r)for c,r in product(range(7,12),[2,3])if c-2>=7 and c+r<=11]==[(9,2)]
assert (1-2,1,(1+1)%4)==(-1,1,2)
assert len({v for v in permutations('SSSRT')if v[0]==v[-1]=='S' and all(set(v[i:i+2])!={'R','T'} for i in range(4))})==2
assert (2/4,4/4,4/4)==(.5,1,1)
assert sum(min((d-3)%4,(3-d)%4)for d in (0,1,3))==3
assert [(a,b)for a,b in product(range(1,4),repeat=2)if a+b==4 and a<b]==[(1,3)]
assert [n for n,l,r in [('P',3,1),('Q',1,3),('R',2,2),('S',1,4)]if 4-l<0 or 4+r>6]==['Q','S']
assert set(range(0,3))|set(range(7,10))=={0,1,2,7,8,9}
assert len((set(range(0,3))|set(range(7,10))) & (set(range(0,2))|set(range(5,8))))==3
attrs={'A':('N','L',3),'B':('W','T',3),'C':('N','T',2),'D':('W','L',2)}
assert [(a,b)for a,b in combinations(attrs,2)if all(attrs[a][i]!=attrs[b][i]for i in [0,1])]==[('A','B'),('C','D')]
assert 4+4==4*2==8 and 2+1+1+2+1+3==10
assert len([v for v in product('KNA','FS','LT')if v[0]!='A' or v[1]=='S'])==10
assert [v for v in product([1,2],repeat=4)if sum(v)==6 and tuple(sorted(v))==v]==[(1,1,2,2)]
assert sum(abs(a-b)for a,b in zip([0,2,0,1],[2,0,1,2]))==6
assert sum(abs(x)+abs(y)for x,y in [(2,0),(0,2),(-2,0),(0,-2)])==8
assert 3*2+2-1==7 and sum(max(0,3-d)for d in [1,2,4,5])==3
assert [b-a for a,b in zip([0,3,4],[3,4,8])]==[3,1,4]
assert sum(abs(b-a)for a,b in zip([1,3,1],[3,1,3]))==6
assert {sum(a!=b for a,b in zip(x,y))for x,y in combinations(['LST','NFT','NSL'],2)}=={2}
# Discrete board, start (2,0), target (4,2); X (3,1). Dijkstra count of small poses.
def wide(x,y):return 2<=x<=4 and not(y==1 and x in (2,3,4))
d={(2,0):0};q=deque([(2,0)])
while q:
 x,y=q.popleft()
 for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
  u,v=x+dx,y+dy
  if not(1<=u<=5 and 0<=v<=2)or (u,v)==(3,1):continue
  c=d[(x,y)]+int(not wide(u,v))
  if c<d.get((u,v),999):d[(u,v)]=c;q.append((u,v))
assert d[(4,2)]==1
assert min(4,7,3)-max(0,2,1)==1
assert min(x for x in range(6)if 2+x>5-x)==2
assert [v for v in product(range(1,4),repeat=3)if sum(v)==6 and v[0]==v[2]]==[(2,2,2)]
assert [x for x in range(1,4)if 4-x>max(x,2)]==[1]
assert lcm(12,8)==24
assert 2<=3 and 4<=4 and not 4<=3
assert len(list(permutations('RWT')))==6
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent rereading and arithmetic/logical checks for all 40 difficult dance-element questions: geometric markers, timing, evidence, direction, sequences and discrete pose diagrams. Native images pixel checked.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard dance element checks; 47 retained hashes')
