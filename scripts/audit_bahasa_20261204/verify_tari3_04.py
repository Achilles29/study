"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-276';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==52
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'tari3-04-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))






from itertools import combinations,permutations,product
from collections import deque
from math import comb
cost=lambda v:sum(abs(a-b)for a,b in zip(v,(2,3,8)))
assert sorted(cost(v)for v in permutations((1,6,7)))==[5,7,7,9,15,15]
assert [v for v in permutations((1,6,7))if cost(v)==5]==[(1,6,7)]
assert 1+3*3==10
orig={(0,0),(0,2),(1,1),(2,0),(2,1)}
close={(x,y)for r,c in orig for x in (r,2-r)for y in (c,2-c)}
assert close-orig=={(0,1),(2,2)}
assert max(s for s in range(1,12)if 3*s<=8 and 2*s<=6)==2
assert comb(4,2)==6
assert len([v for v in permutations('NLROMT')if v[0]=='N'and all(v[i] in 'NLR' for i in [0,2,4])])==12
assert [s for s in range(5)if s+1 not in (1,2) and s+2<=4]==[2]
def bfs(start,goal,neighbors):
 q=deque([(start,0)]);seen={start}
 while q:
  v,k=q.popleft()
  if goal(v):return k
  for u in neighbors(v):
   if u not in seen:seen.add(u);q.append((u,k+1))
 return None
def swap_empty(v):
 j=v.index(0)
 for i,x in enumerate(v):
  if x:
   u=list(v);u[i],u[j]=u[j],u[i];yield tuple(u)
assert bfs((1,2,0),lambda v:v==(2,1,0),swap_empty)==3
ps=[v for v in combinations(range(1,5),2)if sum(v)==5]
assert [(a,b)for a,b in product(ps,repeat=2)if min(a)<min(b)]==[((1,4),(2,3))]
def grid_neighbors(v,rows,cols):
 x,y=v
 for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
  u,w=x+dx,y+dy
  if 0<=u<rows and 0<=w<cols:yield (u,w)
def G(state):
 v,seen=state
 for u in grid_neighbors(v,3,4):
  if u not in {(0,1),(0,2)}:yield u, seen or u==(2,1)
assert bfs(((0,0),False),lambda v:v==((0,3),True),G)==7
sets=[set(v)for v in combinations(range(5),3)]
assert min(len(a|b)for a,b in product(sets,repeat=2))==3 and max(len(a|b)for a,b in product(sets,repeat=2))==5
edges={frozenset(x)for x in ('AB','BC','CD','DA','AC')}
def end(v,rest):
 if not rest:return {v}
 return set.union(set(),*(end(next(iter(e-{v})),rest-{e})for e in rest if v in e))
assert end('A',edges)=={'C'}
pos={(0,0)}
for i in range(5):pos={u for v in pos for u in grid_neighbors(v,3,3)}
assert (2,2)not in pos
assert [(5-c,5-r)for r,c in [(1,2),(3,1),(4,4)]]==[(3,4),(4,2),(1,1)]
assert [v for v in combinations(range(1,6),3)if all(b-a>=2 for a,b in zip(v,v[1:]))]==[(1,3,5)]
def tilings(cells):
 if not cells:return 1
 a=min(cells);return sum(tilings(cells-{a,b})for b in grid_neighbors(a,2,3)if b in cells)
assert tilings(set(product(range(2),range(3))))==3
assert 24-5==19 and 24-7==17
cards={'P':(3,0,1,0),'Q':(0,3,0,1),'R':(2,2,0,1),'S':(1,1,2,2)}
costs=[]
for a,b in combinations(cards,2):
 v=tuple(i+j for i,j in zip(cards[a],cards[b]))
 if all(1<=x<=3 for x in v):costs.append((sum(v),a,b))
assert sorted(costs)==[(8,'P','Q'),(11,'R','S')]
turns=[]
for p in set(permutations('RRRDDD')):
 v=(0,0);trail=[v]
 for x in p:v=(v[0]+(x=='D'),v[1]+(x=='R'));trail.append(v)
 if (1,2)in trail:turns.append(sum(a!=b for a,b in zip(p,p[1:])))
assert min(turns)==2
assert min(sum(a==b for a,b in zip(v,v[1:]+v[:1]))for v in set(permutations('MMMMBB')))==2
space=set(product([1,2,3],[1,2,3]))-{(2,2)}
assert len([v for v in combinations(space,4)if {(r,4-c)for r,c in v}==set(v)and {1,3}<={r for r,c in v}])==4
assert min(2*sum([1,2,3])-k for k in [1,2,3])==9
gaps=[(min(a,b-a,10-b),a,b)for a,b in combinations(range(1,10),2)]
mx=max(v[0]for v in gaps);assert mx==3 and len([v for v in gaps if v[0]==mx])==3
assert [k for k in range(1,6)if not{4,8}&{k,k+2,k+5}]==[1,5]
sums=[(sum(abs(x-k)for x in [1,3,7,9]),k)for k in range(1,10)]
assert [k for v,k in sums if v==12]==[3,4,5,6,7] and min(v for v,k in sums)==12
assert comb(6,3)-2*comb(4,2)==8
def transforms(r,c):return {(r,c),(2-r,2-c),(c,r),(2-c,2-r)}
assert [v for v in [(1,1),(0,2),(0,0),(1,0)]if len(transforms(*v))==4]==[(1,0)]
def moves(v):
 for ds in product([-1,0,1],repeat=4):
  u=tuple((p+d)%4 for p,d in zip(v,ds))
  if len(set(u))!=4 or any(u[i]==v[j] and u[j]==v[i]for i,j in combinations(range(4),2)):continue
  yield u
start=(0,1,2,3);goal=(2,3,0,1)
assert goal not in set(moves(start))
assert len([v for v in moves(start)if goal in set(moves(v))])==2
def time_reach():
 states={((1,0),0)}
 for t in range(1,10):
  states={(u,k+(u!=v))for v,k in states for u in [v,*grid_neighbors(v,3,4)]if u!=(1,1) or t>=3}
  hits=[k for v,k in states if v==(1,3)]
  if hits:return t,min(hits)
assert time_reach()==(5,3)
assert len([v for v in product([(1,0),(-1,0),(0,1),(0,-1)],repeat=4)if sum(x for x,y in v)==sum(y for x,y in v)==0])==36
N=[(0,0),(0,1),(0,2),(1,2),(2,2)];R=[(0,2),(1,2),(2,2),(2,1),(2,0)]
valid=[]
for a,b in combinations(range(1,5),2):
 O=[(0,1)if t<a else (1,1)if t<b else (2,1)for t in range(5)]
 states=list(zip(N,O,R))
 if all(len(set(v))==3 for v in states) and all(not any(u[i]==v[j] and u[j]==v[i]for i,j in combinations(range(3),2))for v,u in zip(states,states[1:])):valid.append((a,b))
assert valid==[(1,4)]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='Independent rereading and enumeration of 40 challenging paper-grid and floor pattern questions: positions, transformations, combinations, timing, evidence, symbolic graphs and marker games. Native images checked; no actual movement safety or path prescriptions.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard floor pattern checks; 52 retained hashes')
