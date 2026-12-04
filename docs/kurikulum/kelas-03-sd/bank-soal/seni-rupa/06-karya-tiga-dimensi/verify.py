"""Independent finite checks of views, folds, joints, packing, quantities and orientations."""
from itertools import product,combinations,permutations
from fractions import Fraction
from collections import deque
import json
checks={}
valid=[h for h in product([1,2],repeat=4) if max(h[0:2])==max(h[2:4])==max(h[0::2])==max(h[1::2])==2]
checks[61]=sorted({sum(h) for h in valid})==[6,7,8]
# Fold the net using independent 3D face bases (right, up, outward-normal).
net={'A':(-1,0),'B':(0,0),'C':(1,0),'D':(2,0),'E':(0,1),'F':(0,-1)}
lookup={v:k for k,v in net.items()};basis={'B':((1,0,0),(0,1,0),(0,0,1))};todo=['B']
def neg(v):return tuple(-x for x in v)
while todo:
 a=todo.pop();x,y=net[a];r,u,n=basis[a]
 for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
  b=lookup.get((x+dx,y+dy))
  if b is None:continue
  out={(1,0):(neg(n),u,r),(-1,0):(n,u,neg(r)),(0,1):(r,neg(n),u),(0,-1):(r,n,neg(u))}[(dx,dy)]
  if b in basis:assert basis[b]==out
  else:basis[b]=out;todo.append(b)
checks[62]=basis['A'][2]==neg(basis['C'][2]) and basis['E'][2]==neg(basis['F'][2]) and len({q[2] for q in basis.values()})==6
adj=sum(sum(abs(x-y) for x,y in zip(a,b))==1 for a,b in combinations(net.values(),2))
checks[63]=adj==5 and (6*4-2*adj)//2==7
per_model=3+1+Fraction(1,2);checks[64]=18//per_model==4 and 18%per_model==0
parts=['body','neck','head','leg1','leg2','leg3','leg4','tail'];parent={x:x for x in parts}
def find(x):
 while parent[x]!=x:x=parent[x]
 return x
for a,b in [('body','neck'),('neck','head'),('body','leg1'),('body','leg2')]:parent[find(a)]=find(b)
checks[65]=len({find(x) for x in parts})-1==3
checks[66]=[(t,12-t,8+t) for t in range(13) if 12-t==8+t]==[(2,10,10)]
checks[67]=21-1-2==18
checks[68]=[q for q in combinations([1,3,4],2) if sum(q)+2==3+4]==[(1,4)]
directions=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
def surface(cubes,exclude_bottom=False):
 total=0
 for c in cubes:
  for d in directions:
   other=tuple(x+y for x,y in zip(c,d))
   if other not in cubes and not(exclude_bottom and other[2]<0):total+=1
 return total
p={(x,y,0) for x,y in product(range(2),repeat=2)};q={(x,0,0) for x in range(4)}
checks[69]=(surface(p,True),surface(q,True))==(12,14)
profiles={'cube':('square','square'),'tube':('square','circle'),'cone':('triangle','circle')}
checks[70]=len({v[0] for v in profiles.values()})==2 and len({v[1] for v in profiles.values()})==2 and len(set(profiles.values()))==3
checks[71]=(10,10+2-3,10)==(10,9,10)
checks[72]=not any((0+r)%4==1 and (1+r)%4==0 for r in range(4))
def minpads(short):
 pads=[{p} for p in short]+[{a,b} for a,b in combinations(short,2) if sum(abs(x-y) for x,y in zip(a,b))==1]
 return min(n for n in range(1,len(short)+1) if any(set.union(*q)==short for q in combinations(pads,n)))
checks[73]=(minpads({(0,1),(1,1)}),minpads({(0,1),(1,0)}))==(1,2)
def tetra(vertices):return {frozenset(q) for q in combinations(vertices,2)}
dry_times={'left':4,'right':2};schedules=[]
for order in permutations(dry_times):
 t=0;ready={}
 for wing in order:t+=1;ready[wing]=t+dry_times[wing]
 schedules.append((max(ready.values()),order))
checks[74]=min(schedules)==(5,('left','right'))
checks[75]=(len(tetra('PQRS')|tetra('TQRS')),len(set('PQRS')|set('TQRS')))==(9,5)
# Opposite faces form a perfect matching; a photographed corner contains no opposite pair.
def matchings(xs):
 if not xs:yield [];return
 a,*rest=xs
 for b in rest:
  for tail in matchings([x for x in rest if x!=b]):yield [frozenset((a,b)),*tail]
corners=[set('MBK'),set('MBH'),set('MKU')]
legal=[m for m in matchings(list('MBKHUJ')) if all(not pair<=corner for pair in m for corner in corners)]
checks[76]=len(legal)==1 and frozenset('BU') in legal[0] and frozenset('JM') in legal[0]
checks[77]=(1+2)%4==3 and (1-1)%4==0
orders=[p for p in permutations('ABCD') if max(p.index('A'),p.index('C'))<min(p.index('B'),p.index('D'))]
checks[78]=len(orders)==4
wanted={frozenset('AB'),frozenset('BC')}
star={x:{frozenset((x,y)) for y in 'ABC' if y!=x} for x in 'ABC'}
checks[79]=[x for x in star if star[x]==wanted]==['B']
checks[80]=[b for b in range(1,20) if 2*b+b+3==21]==[6]
block=set(product(range(2),repeat=3));reduced=block-{(0,0,0)}
checks[81]=(surface(block),surface(reduced))==(24,24)
a_initial=7;offcut=2;b_fresh=8;reused=1;untouched=20-a_initial-b_fresh
checks[83]=(b_fresh+reused,untouched+offcut-reused)==(9,6) and a_initial-offcut+b_fresh+reused+untouched+offcut-reused==20
checks[84]=6>=4 and 2<4 and 3<4
boxes=[(6,4,3),(5,5,4),(7,3,2),(6,4,2)]
checks[85]=[all(a>=b for a,b in zip(box,(5+1,4,3))) for box in boxes]==[True,False,False,False]
final_mass=3+2
checks[90]=final_mass==5 and 4<=final_mass<=6
queue=deque([(6,2,2,0,0,0)]);answer=[];seen=set()
while queue:
 groups,ys,ls,used,ny,nl=queue.popleft()
 if (groups,ys,ls) in seen:continue
 seen.add((groups,ys,ls))
 if groups==1:answer.append((used,ny,nl));continue
 if ys and groups>=3:queue.append((groups-2,ys-1,ls,used+1,ny+1,nl))
 if ls and groups>=2:queue.append((groups-1,ys,ls-1,used+1,ny,nl+1))
checks[91]=min(answer)==(3,2,1)
checks[93]=[w>=3 and h>=2 for w,h in [(4,2),(2,3),(3,1),(3,2)]]==[True,False,False,True]
orientations=list(permutations((2,3,4)))
fitsP={o for o in orientations if all(x<=y for x,y in zip(o,(3,4,3)))}
fitsQ={o for o in orientations if all(x<=y for x,y in zip(o,(4,3,3)))}
checks[94]=len(fitsP)==len(fitsQ)==2 and not(fitsP&fitsQ)
windows={'front':{'A'},'back':{'B'},'right':set()}
cover=[q for n in range(1,4) for q in combinations(windows,n) if set.union(*(windows[x] for x in q))==set('AB')]
checks[96]=min(map(len,cover))==2 and [set(q) for q in cover if len(q)==2]==[{'front','back'}]
checks[97]=1+6*(2-1)-2==5
checks[98]=2+8+4-1==13
checks[99]=((0+1+2)%4,(2+1+2)%4)==(3,1)
arrangements=[]
for p in permutations(['house','bird','tree','pond']):
 h=p.index('house');b=p.index('bird')
 if h not in [0,3] or abs(h-b)!=1:continue
 for facing in ['left','right']:
  if facing!=('left' if h<b else 'right'):continue
  for color in ['green','brown']:arrangements.append((p,facing,color))
checks[100]=len(arrangements)==8
assert all(checks.values()),{k:v for k,v in checks.items() if not v}
print(json.dumps({'passed':len(checks),'question_numbers':list(checks)}))
