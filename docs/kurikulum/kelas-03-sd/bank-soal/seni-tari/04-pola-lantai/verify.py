"""Finite paper-model checks. These are not guarantees for motion of real bodies."""
from itertools import permutations,product,combinations
from collections import deque
import json
checks={}
start=(2,3,8);targets=(1,6,7)
costs={t:sum(abs(a-b) for a,b in zip(start,t)) for t in permutations(targets)}
checks[61]=min(costs.values())==5 and [t for t,c in costs.items() if c==5]==[(1,6,7)]
checks[62]=len(set([('centre',0)]+[(line,k) for line in range(3) for k in range(3)]))==10
points={(0,0),(2,0),(1,1),(0,2),(1,2)};closed=points.copy()
while True:
 nxt=closed|{(2-x,y) for x,y in closed}|{(x,2-y) for x,y in closed}
 if nxt==closed:break
 closed=nxt
checks[63]=closed-points=={(1,0),(2,2)}
checks[64]=max(d for d in range(1,12) if 3*d+1+2<=11 and 2*d+2+1<=9)==2
origin=tuple('NOLR');goal=origin[::-1];q=deque([(origin,0)]);seen={origin};distance=None
while q:
 state,n=q.popleft()
 if state==goal:distance=n;break
 for i in range(3):
  t=list(state);t[i],t[i+1]=t[i+1],t[i];t=tuple(t)
  if t not in seen:seen.add(t);q.append((t,n+1))
checks[65]=distance==6
# Nia=0,Lala=1,Rafi=2,Oki=3,Mira=4,Tono=5.
arrangements=[(0,)+s for s in permutations((1,2,3,4,5)) if all(((0,)+s)[i] in {0,1,2} if i%2==0 else ((0,)+s)[i] in {3,4,5} for i in range(6))]
checks[66]=len(arrangements)==12
starts=[s for s in range(5) if s+1 not in {1,2} and s+2<=4]
checks[67]=starts==[2]
origin=('N','O','');goal=('O','N','');q=deque([(origin,0)]);seen={origin};distance=None
while q:
 state,n=q.popleft()
 if state==goal:distance=n;break
 empty=state.index('')
 for i in range(3):
  if i==empty:continue
  t=list(state);t[empty],t[i]=t[i],t[empty];t=tuple(t)
  if t not in seen:seen.add(t);q.append((t,n+1))
checks[68]=distance==3
pairs=[x for x in combinations(range(1,5),2) if sum(x)==5]
checks[69]=[(l,r) for l,r in product(pairs,repeat=2) if l[0]<r[0]]==[((1,4),(2,3))]
start=(0,0);goal=(3,0);must=(1,2);blocked={(1,0),(2,0)};q=deque([(start,False,0)]);seen=set();distance=None
while q:
 pos,visited,n=q.popleft()
 if (pos,visited) in seen:continue
 seen.add((pos,visited))
 if pos==goal and visited:distance=n;break
 for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
  nxt=(pos[0]+dx,pos[1]+dy)
  if 0<=nxt[0]<4 and 0<=nxt[1]<3 and nxt not in blocked:q.append((nxt,visited or nxt==must,n+1))
checks[70]=distance==7
sets=[set(c) for c in combinations(range(5),3)]
visible=[len(a|b) for a,b in product(sets,repeat=2)]
checks[71]=(min(visible),max(visible))==(3,5)
edges=[('A','B'),('B','C'),('C','D'),('D','A'),('A','C')];ends=set()
def trails(node,used):
 if len(used)==len(edges):ends.add(node);return
 for i,(a,b) in enumerate(edges):
  if i in used:continue
  if node==a:trails(b,used|{i})
  elif node==b:trails(a,used|{i})
trails('A',set());checks[72]=ends=={'C'}
reachable={(0,0)};levels={0:reachable.copy()}
for n in range(1,7):
 reachable={(x+dx,y+dy) for x,y in reachable for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)] if 0<=x+dx<3 and 0<=y+dy<3};levels[n]=reachable
checks[73]=(2,2) not in levels[5] and (2,2) in levels[4] and (2,2) in levels[6]
graph={'A':('B','C'),'B':('C',),'C':('A',)};q=deque([('A',False,0)]);seen=set();distance=None
while q:
 node,hadB,n=q.popleft()
 if (node,hadB,n) in seen:continue
 seen.add((node,hadB,n))
 if node=='A' and hadB:distance=n;break
 if n>=10:continue
 for nxt in graph[node]:
  if nxt=='B' and n+1<3:continue
  q.append((nxt,hadB or nxt=='B',n+1))
checks[74]=distance==5
# Rows/columns are 1-based. Mirror first, then quarter-turn clockwise.
original=((1,2),(3,1),(4,4));mirrored=[(r,5-c) for r,c in original];rotated=[(c,5-r) for r,c in mirrored]
checks[75]=rotated==[(3,4),(4,2),(1,1)]
plans=[]
for cells in combinations(range(1,6),3):
 if any(b-a<2 for a,b in zip(cells,cells[1:])):continue
 for names in permutations('NOR'):
  if names.index('N')<names.index('O'):plans.append((cells,names))
checks[76]=len(plans)==3 and {c for c,_ in plans}=={(1,3,5)}
def pairings(free):
 if not free:return 1
 a=min(free);return sum(pairings(free-{a,b}) for b in free-{a} if abs(a[0]-b[0])+abs(a[1]-b[1])==1)
checks[77]=pairings({(x,y) for x in range(3) for y in range(2)})==3
checks[78]=len(list(permutations(range(3))))==6
def edges_for_grid(w,h):
 edges=set()
 for x,y in product(range(w),range(h)):
  pts=[(x,y),(x+1,y),(x+1,y+1),(x,y+1)]
  for a,b in zip(pts,pts[1:]+pts[:1]):edges.add(tuple(sorted((a,b))))
 return edges
checks[79]=(len(edges_for_grid(6,1)),len(edges_for_grid(3,2)))==(19,17)
# Six discrete circle slots support constructive shifts without passing.
initial=('A','','B','','C','');q=deque([initial]);seen={initial};orders=set()
while q:
 state=q.popleft()
 if all(state[i] for i in (0,2,4)):orders.add(tuple(state[i] for i in (0,2,4)))
 for i,name in enumerate(state):
  if not name:continue
  for nxt in ((i-1)%6,(i+1)%6):
   if state[nxt]:continue
   t=list(state);t[nxt],t[i]=t[i],'';t=tuple(t)
   if t not in seen:seen.add(t);q.append(t)
checks[80]=orders=={tuple('ABC'),tuple('BCA'),tuple('CAB')} and tuple('ACB') not in orders

plans={'P':(3,0,1,0),'Q':(0,3,0,1),'R':(2,2,0,1),'S':(1,1,2,2)}
valid={}
for pair in combinations(plans,2):
 totals=tuple(a+b for a,b in zip(plans[pair[0]],plans[pair[1]]))
 if all(1<=n<=3 for n in totals):valid[pair]=sum(totals)
checks[81]=valid=={('P','Q'):8,('R','S'):11} and min(valid,key=valid.get)==('P','Q')
# State includes previous direction so turns, rather than distance, are optimized.
q=deque([((0,0),None,False,0)]);best={};endturns=[]
while q:
 pos,direction,visited,turns=q.popleft()
 key=(pos,direction,visited)
 if turns>=best.get(key,999):continue
 best[key]=turns
 if pos==(3,3) and visited:endturns.append(turns);continue
 for nxtdir,(dx,dy) in enumerate([(1,0),(0,1)]):
  nxt=(pos[0]+dx,pos[1]+dy)
  if nxt[0]<4 and nxt[1]<4:q.append((nxt,nxtdir,visited or nxt==(2,1),turns+(direction is not None and direction!=nxtdir)))
checks[82]=min(endturns)==2
same=[]
for blue in combinations(range(6),2):
 colours=[i in blue for i in range(6)];same.append(sum(colours[i]==colours[(i+1)%6] for i in range(6)))
checks[83]=min(same)==2
inside={(r,c) for r in range(1,4) for c in range(1,4)}-{(2,2)}
valid84=[]
for chosen in combinations(inside,4):
 cells=set(chosen)
 if {(r,4-c) for r,c in cells}==cells and any(r==1 for r,c in cells) and any(r==3 for r,c in cells):valid84.append(cells)
checks[84]=len(valid84)==4
zones={'A':(2,2),'B':(3,2),'C':(4,1)};fits=[]
for turn in (None,'A','B','C'):
 dims={k:(v[::-1] if k==turn else v) for k,v in zones.items()}
 if sum(v[0] for v in dims.values())+2<=10 and max(v[1] for v in dims.values())<=3:fits.append(turn)
checks[85]=fits==['B']
lengths={'A':1,'B':2,'C':3};costs={o:2*sum(lengths.values())-lengths[o[-1]] for o in permutations(lengths)}
checks[86]=min(costs.values())==9 and {o[-1] for o,n in costs.items() if n==9}=={'C'}
gaps={pair:min(pair[0],pair[1]-pair[0],10-pair[1]) for pair in combinations(range(1,10),2)}
checks[87]=max(gaps.values())==3 and [pair for pair,v in gaps.items() if v==3]==[(3,6),(3,7),(4,7)]
patterns=[]
for occupied in combinations(range(9),5):
 s=set(occupied)
 if [sum(r*3+c in s for c in range(3)) for r in range(3)]==[2,1,2] and [sum(r*3+c in s for r in range(3)) for c in range(3)]==[1,3,1]:patterns.append(s)
checks[88]=len(patterns)==2 and len({0 in s for s in patterns})==2 and all(len({i in s for s in patterns})==1 for i in (1,4,7))
def recoverable(initial):
 if min(initial)<=0:return False
 for lost in range(3):
  state=list(initial);state[lost]-=1
  if min(state)>0:continue
  possibilities=[]
  for i,j in [(0,1),(1,0),(1,2),(2,1)]:
   if state[i]<=0:continue
   t=state[:];t[i]-=1;t[j]+=1;possibilities.append(t)
  if not any(min(t)>0 for t in possibilities):return False
 return True
choices=[(1,2,1),(2,1,1),(1,1,2),(2,2,0)]
checks[89]=[x for x in choices if recoverable(x)]==[(1,2,1)]
edges=[('A','B'),('B','C'),('C','D'),('D','A'),('A','C')]
def connected(removed):
 reach={'A'}
 while True:
  new=reach.copy()
  for i,(a,b) in enumerate(edges):
   if i in removed:continue
   if a in reach:new.add(b)
   if b in reach:new.add(a)
  if new==reach:return 'C' in reach
  reach=new
cuts=[set(s) for n in range(6) for s in combinations(range(5),n) if not connected(set(s))]
checks[90]=min(map(len,cuts))==3 and not connected({0,3,4})

valid=[k for k in range(1,11) if all(1<=p<=10 and p not in {4,8} for p in (k,k+2,k+5))]
checks[91]=valid==[1,5]
remaining={(x,y) for x in range(4) for y in range(4)};orbits=[]
while remaining:
 x,y=next(iter(remaining));orbit={(x,y),(3-x,y),(x,3-y),(3-x,3-y)};orbits.append(orbit);remaining-=orbit
possible={sum(len(orbits[i]) for i in range(len(orbits)) if mask>>i&1) for mask in range(1<<len(orbits))}
checks[92]=[n for n in (8,6,10,14) if n in possible]==[8]
costs={p:sum(abs(s-p) for s in (1,3,7,9)) for p in range(1,10)}
checks[93]=min(costs.values())==12 and [p for p,c in costs.items() if c==12]==[3,4,5,6,7]
ways={}
for y in range(4):
 for x in range(4):
  if (x,y)==(0,0):ways[x,y]=1
  elif (x,y)==(1,1):ways[x,y]=0
  else:ways[x,y]=ways.get((x-1,y),0)+ways.get((x,y-1),0)
checks[94]=ways[3,3]==8
points={'B1':(1,0),'A1':(0,0),'A3':(0,2),'B2':(1,1)}
def outcomes95(r,c):return {(r,c),(2-r,2-c),(c,r),(2-c,2-r)}
checks[95]=[k for k,(r,c) in points.items() if len(outcomes95(r,c))==4]==['B1'] and outcomes95(1,0)=={(1,0),(1,2),(0,1),(2,1)}
def legal_cycle_step(before,after):
 return len(set(after))==4 and not any(before[i]==after[j] and before[j]==after[i] for i,j in combinations(range(4),2))
start=(0,1,2,3);target=(2,3,0,1);paths=[(start,)];minimum=None;count=None
for n in range(1,4):
 nxt=[]
 for path in paths:
  state=path[-1]
  for moves in product((-1,0,1),repeat=4):
   after=tuple((p+d)%4 for p,d in zip(state,moves))
   if legal_cycle_step(state,after):nxt.append(path+(after,))
 paths=nxt;arrivals=[p for p in paths if p[-1]==target]
 if arrivals:minimum=n;count=len(arrivals);break
checks[96]=(minimum,count)==(2,2)
# At each time, retain the least number of moves for each reachable cell.
current={(0,1):0};earliest=None;fewest=None
for time in range(1,9):
 nxt={}
 for (x,y),moves in current.items():
  for dx,dy in [(0,0),(1,0),(-1,0),(0,1),(0,-1)]:
   cell=(x+dx,y+dy)
   if not (0<=cell[0]<4 and 0<=cell[1]<3):continue
   if cell==(1,1) and time<3:continue
   score=moves+bool(dx or dy);nxt[cell]=min(nxt.get(cell,999),score)
 current=nxt
 if (3,1) in current:earliest=time;fewest=current[3,1];break
checks[97]=(earliest,fewest)==(5,3)
directions=[(1,0),(-1,0),(0,1),(0,-1)]
checks[98]=sum(sum(dx for dx,dy in seq)==sum(dy for dx,dy in seq)==0 for seq in product(directions,repeat=4))==36
corners={'A1':(0,0),'A3':(0,2),'C1':(2,0),'C3':(2,2)}
checks[99]=[k for k,(r,c) in corners.items() if sum((r==0,c==0,r==0 or c==0))==2]==['A3','C1']
routeN=[(0,0),(1,0),(2,0),(2,1),(2,2)];routeR=[(2,0),(2,1),(2,2),(1,2),(0,2)];routeO=[(1,0),(1,1),(1,2)];valid=[]
for ticks in combinations(range(1,5),2):
 states=[];position=0
 for t in range(5):
  if t in ticks:position+=1
  states.append((routeN[t],routeO[position],routeR[t]))
 unique=all(len(set(s))==3 for s in states)
 swaps=any(before[i]==after[j] and before[j]==after[i] for before,after in zip(states,states[1:]) for i,j in combinations(range(3),2))
 if unique and not swaps:valid.append(ticks)
checks[100]=valid==[(1,4)]

assert all(checks.values()),[n for n,v in checks.items() if not v]
print(json.dumps({'models':len(checks),'passed':len(checks),'questions':sorted(checks),'scope':'Explicit finite scenarios, not empirical difficulty or real-body safety.'}))
