"""Pemeriksaan terbatas untuk kasus kombinatorial; tidak menilai bahasa/mutu."""
from itertools import permutations, combinations, product
from collections import deque
checks=[]
def check(name, actual, expected):
 assert actual==expected,(name,actual,expected)
 checks.append(name)
blocks={(1,1),(2,1),(1,2),(2,2)}
start=(0,3)
stops={(0,0):1,(3,1):2,(4,3):4}
def walk(extra=frozenset(), tour=True, gate=False):
 initial=(*start,0);dist={initial:0};ways={initial:1};q=deque([initial]);goals=[]
 while q:
  x,y,m=q.popleft();s=(x,y,m);d=dist[s]
  if ((tour and (x,y)==start and m==7) or (not tour and (x,y)==(3,1))):
   goals.append(s);continue
  for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
   p=(x+dx,y+dy)
   if not(0<=p[0]<5 and 0<=p[1]<4) or p in blocks or p in extra:continue
   if gate and p==(3,1) and m&5!=5:continue
   v=(*p,m|stops.get(p,0))
   if v not in dist:dist[v]=d+1;ways[v]=ways[s];q.append(v)
   elif dist[v]==d+1:ways[v]+=ways[s]
 best=min(dist[s] for s in goals)
 return best,sum(ways[s] for s in goals if dist[s]==best)
check('61 tour',walk(),(14,6))
check('62 A3 closed',walk({(0,2)}),(20,8))
check('84 Q after P/R',walk(gate=True)[0],18)
check('88 D3 closed',walk({(3,2)},tour=False),(7,2))
# Role schedules: rows assign door/guide/label to Arin/Bayu/Citra.
schedules=[(r,s) for r in permutations(range(3)) for s in permutations(range(3)) if all(len({i,r[i],s[i]})==3 for i in range(3))]
check('67 schedules',(len(schedules),{s.index(2) for _,s in schedules}),(2,{0,1}))
w=[2,3,4,2];c=[1,2,3,3]
feasible=[(sum(w[i] for i in p),p) for p in combinations(range(4),2) if sum(w[i] for i in p)+1<=8 and sum(c[i] for i in p)<=4]
check('68 best pair',max(feasible),(6,(0,2)))
check('69 global label matching',[p for p in permutations((2,4,6,8)) if all(abs(a-b)==1 for a,b in zip((1,3,5,7),p))],[(2,4,6,8)])
check('75 prerequisite orders',[p for p in permutations('GBKLP') if p.index('B')<p.index('K')<p.index('L')<p.index('P') and p.index('G')<p.index('L')],[tuple(x) for x in ('GBKLP','BGKLP','BKGLP')])
check('76 board groups',len([s for s in combinations('CDEF',2) if len(set(s)&set('CD'))==1]),4)
# Enumerate all cuts between successive word groups; preserve order and group integrity.
lengths=(3,2,3,2,2);lines=[]
for cuts in product((False,True),repeat=4):
 chunks=[];n=lengths[0]
 for i,cut in enumerate(cuts):
  if cut:chunks.append(n);n=0
  n+=lengths[i+1]
 chunks.append(n)
 if max(chunks)<=6:lines.append(len(chunks))
check('77 minimum rows',min(lines),3)
# Same six people, successful sets of sizes 4 and 5.
check('79 newly successful',{len(set(b)-set(a)) for a in combinations(range(6),4) for b in combinations(range(6),5)},{1,2})
pairs=list(map(set,combinations(range(6),2)))
check('82 author totals',{len(a|b|c) for a in pairs for b in pairs for c in pairs if len(a&b)==len(a&c)==len(b&c)==1},{3,4})
placements=[]
for n in range(7):
 for s in combinations(product(range(2),range(3)),n):
  if all(abs(a[0]-b[0])+abs(a[1]-b[1])!=1 for a,b in combinations(s,2)):placements.append(s)
m=max(map(len,placements));check('83 independent cells',(m,sum(len(s)==m for s in placements)),(3,2))
edges=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(0,2)]
chromatic=min(k for k in range(1,7) if any(all(p[a]!=p[b] for a,b in edges) for p in product(range(k),repeat=6)))
check('87 minimum boards',chromatic,3)
choices=[('S1','S2'),('NM',),('RF','RM'),('BF','BM')]
check('90 chosen portfolios',sum(1 for p in product(*choices) if sum(x.endswith('M') for x in p)==2),4)
# Axis-aligned integer placements for all rotation combinations of P/Q.
def placements_rect(w,h):
 return [{(x+i,y+j) for i in range(w) for j in range(h)} for x in range(7-w) for y in range(5-h)]
rot=[]
for a,b in product((0,1),repeat=2):
 p=(4,3) if a==0 else (3,4);q=(3,2) if b==0 else (2,3)
 if any(not(x&y) for x in placements_rect(*p) for y in placements_rect(*q)):rot.append((a,b))
check('98 minimum rotations',[x for x in rot if sum(x)==min(map(sum,rot))],[(0,1),(1,0)])
# For each fixed catalogue assignment, readable pairs constrain all possible permutations.
worlds=list(permutations(range(4)))
def robust(k):
 labelled=tuple(range(k))
 for real in worlds:
  for lost in labelled:
   observed={i:real[i] for i in labelled if i!=lost}
   possible=[p for p in worlds if all(p[i]==v for i,v in observed.items())]
   if len(possible)!=1:return False
 return k>0
check('100 robust labels',[k for k in range(1,5) if robust(k)],[4])
print(f'{len(checks)} finite checks passed: '+', '.join(checks))
