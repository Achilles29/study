"""Finite checks for the explicit paper models of space, duration, headings and observations."""
from itertools import permutations,product
from collections import deque
import json,math
checks={}
# Heading indices clockwise: north,east,south,west. Coordinates east,north.
vectors=[(0,1),(1,0),(0,-1),(-1,0)]
right=lambda h:(h+1)%4
left=lambda h:(h-1)%4
add=lambda p,v,n=1:tuple(a+n*b for a,b in zip(p,v))
durations={'A':2,'B':1,'C':2,'D':3};qualities={'A':'soft','B':'firm','C':'firm','D':'soft'}
checks[61]=[k for k in durations if qualities[k]=='soft' and sum(durations.values())+durations[k]<=10]==['A']
def reachplan(centre,rightreach):
 low,high=centre-2,centre+rightreach
 return low-6>=1 and 0<=low<=high<=11
checks[62]=[(c,r) for c,r in [(9,2),(8,3),(9,3),(10,3)] if reachplan(c,r)]==[(9,2)]
p=(0,0);h=0;p=add(p,vectors[right(h)]);h=right(h);p=add(p,vectors[h],-2)
checks[63]=(p,h,vectors[right(h)])==((-1,0),1,(0,-1))
patterns=set(permutations('SSSRT'));valid=[s for s in patterns if s[0]==s[-1]=='S' and abs(s.index('R')-s.index('T'))>1]
checks[64]=set(valid)=={tuple('SRSTS'),tuple('STSRS')}
checks[65]=(4/2,4/4,4/4)==(2,1,1) # step counts ratio2; both displacement/time ratios1
h=right(0);base=(4,1)
endpoint=lambda n:add(base,vectors[right(h)],n)
checks[66]=endpoint(1)==(4,0) and endpoint(2)[1]<0
turncost=lambda a,b:min((b-a)%4,(a-b)%4)
checks[67]=sum(turncost(h,3) for h in [0,1,3])==3 and right(3)==0
checks[68]=[(a,b) for a,b in product(range(1,4),repeat=2) if a+b+3+2==9 and b>a]==[(1,3)]
reach={'P':(3,1),'Q':(1,3),'R':(2,2),'S':(1,4)}
checks[69]=[k for k,(l,r) in reach.items() if 4-l<0 or 4+r>6]==['Q','S']
checks[70]=12/2==6
initial=[1,3] # east,west
initialarms=[left(initial[0]),right(initial[1])];later=[(h+2)%4 for h in initial];laterarms=[right(later[0]),left(later[1])]
checks[71]=initialarms==laterarms==[0,0]
# A radius2 semicircle has extrema +/-2 relative to centre; bounds are -1 to+3 vertically.
checks[72]=(-1<=0 and 2<=3) and not (-1<=-2 and 0<=3)
# Two tokens on a one-dimensional discrete line; crossing between ticks is disallowed too.
start=(0,4);seen={start};q=deque([start])
while q:
 a,b=q.popleft()
 for da,db in product((-1,0,1),repeat=2):
  na,nb=a+da,b+db
  if 0<=na<=4 and 0<=nb<=4 and na!=nb and (a-b)*(na-nb)>0 and (na,nb) not in seen:
   seen.add((na,nb));q.append((na,nb))
checks[73]=(4,0) not in seen
lowA=set(range(0,3))|set(range(7,10));lowB=set(range(0,2))|set(range(5,8));checks[74]=lowA&lowB=={0,1,7}
checks[76]=(4*1+4,4*2)==(8,8) and 1<2
parts=[2,1,3];cutoff=4;time=0;complete=0
for length in parts:
 if time+length<=cutoff:complete+=1
 time+=length
checks[77]=(cutoff+sum(parts),complete+len(parts))==(10,5)
softtime=[2+2+2+x for x in (0,6)]
checks[78]=(min(softtime),max(softtime))==(6,12) and not all(t>12/2 for t in softtime)
choices=[(direction,tempo,effort) for direction,tempo,effort in product(('left','right','up'),('fast','slow'),('soft','firm')) if not (direction=='up' and tempo=='fast')]
checks[79]=len(choices)==10
valid=[x for x in product((1,2),repeat=4) if sum(x)==6 and all(a<=b for a,b in zip(x,x[1:]))]
checks[80]=valid==[(1,1,2,2)]
levels=[0,2,0,1,2];checks[81]=sum(abs(b-a) for a,b in zip(levels,levels[1:]))==6
p=(0,0);distance=0
for v in [(1,0),(0,1),(-1,0),(0,-1)]:p=add(p,v,2);distance+=2
checks[82]=p==(0,0) and distance==8
# Reverse the recorded state changes: undo turn, then undo forward movement.
p=(0,2);h=1;h=left(h);p=add(p,vectors[h],-2)
checks[83]=(p,h)==((0,0),0)
checks[84]=3*2+2*1==8 and sum([1,2,2])+2*1==7
start=(1,2,4,5);goal=(3,3,3,3);q=deque([(start,0)]);seen={start}
while q:
 s,n=q.popleft()
 if s==goal:break
 for a,b in permutations(range(4),2):
  if s[a]<=1:continue
  t=list(s);t[a]-=1;t[b]+=1;t=tuple(t)
  if t not in seen:seen.add(t);q.append((t,n+1))
checks[85]=n==3
endtimes=[0,3,4,8];lengths=[b-a for a,b in zip(endtimes,endtimes[1:])]
checks[86]=lengths==[3,1,4] and lengths.index(min(lengths))==1 and lengths.index(max(lengths))==2
positions=[0,2,4,6];checks[87]=(len(positions)-1,sum(abs(b-a) for a,b in zip(positions,positions[1:])),6-0)==(3,6,6)
observed=[1,3,1,3];minimum=sum(abs(b-a) for a,b in zip(observed,observed[1:]));longer=[1,2,1,3,1,3]
checks[88]=minimum==6 and sum(abs(b-a) for a,b in zip(longer,longer[1:]))>minimum
traits={'A':('wide','slow','firm'),'B':('small','fast','firm'),'C':('small','slow','soft')}
# Use explicit unordered pairs so this model has no dependency on a prose answer.
checks[89]=all(sum(x!=y for x,y in zip(a,b))==2 for a,b in [(traits['A'],traits['B']),(traits['A'],traits['C']),(traits['B'],traits['C'])])
poses=[('left','up'),('right','down')];opposite={'left':'right','right':'left'}
checks[91]=[(opposite[hand],level) for hand,level in reversed(poses)]==[('left','down'),('right','up')]
intervals=[set(range(0,4)),set(range(2,7)),set(range(1,3))];checks[92]=(len(set.union(*intervals)),len(set.intersection(*intervals)))==(7,1)
checks[93]=min(n for n in range(6) if 2+n>5-n)==2
checks[94]=[(a,b,c) for a,b,c in product(range(1,4),repeat=3) if a+b+c==6 and a==c]==[(2,2,2)]
constant=[(1,0)]*5;loop=[(1,0),(0,1),(-1,0),(0,-1),(1,0)]
checks[95]=constant[0]==loop[0] and constant[-1]==loop[-1] and constant!=loop
valid=[t for t in range(1,4) if (4-t)>t and (4-t)>(6-4)]
checks[96]=valid==[1]
together=[t for t in range(1,49) if t%3==t%2==0 and (t//3)%4==0 and (-(t//2))%4==0]
checks[97]=min(together)==24
sizes={0:(4,2),1:(2,4),2:(4,2),3:(2,4)}
checks[99]=[h for h,(width,depth) in sizes.items() if width<=3 and depth<=4]==[1,3]
# Enumerate monotone one-attribute changes, counting both the minimum transitions and paths.
start=(1,0,0);goal=(0,1,1);q=deque([(start,0)]);distance={start:0};ways={start:1}
while q:
 state,n=q.popleft()
 for i in range(3):
  if state[i]==goal[i]:continue
  nxt=list(state);nxt[i]=goal[i];nxt=tuple(nxt)
  if nxt not in distance:distance[nxt]=n+1;ways[nxt]=ways[state];q.append((nxt,n+1))
  elif distance[nxt]==n+1:ways[nxt]+=ways[state]
checks[100]=(distance[goal]+1,ways[goal])==(4,6)
# All three pair-partitions; each part must vary BOTH space and effort.
motions={'A':('small','soft',3),'B':('wide','firm',3),'C':('small','firm',2),'D':('wide','soft',2)}
partitions=[(('A','B'),('C','D')),(('A','C'),('B','D')),(('A','D'),('B','C'))];valid=[]
for partition in partitions:
 if all(motions[a][0]!=motions[b][0] and motions[a][1]!=motions[b][1] for a,b in partition):valid.append((partition,tuple(motions[a][2]+motions[b][2] for a,b in partition)))
checks[75]=valid==[(partitions[0],(6,4))]
# Minimum number of narrow poses on a grid route, using 0-1 breadth-first search.
blocked=(2,1);start=(1,0,'wide');goal=(3,2,'wide')
def fits(state):
 x,y,kind=state;xs=range(x-1,x+2) if kind=='wide' else [x]
 return 0<=y<3 and all(0<=xx<5 and (xx,y)!=blocked for xx in xs)
dist={start:0};queue=deque([start])
while queue:
 state=queue.popleft();x,y,kind=state
 for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
  for newkind in ('wide','small'):
   nxt=(x+dx,y+dy,newkind)
   if not fits(nxt):continue
   cost=int(newkind=='small');candidate=dist[state]+cost
   if candidate<dist.get(nxt,10**9):
    dist[nxt]=candidate
    if cost:queue.append(nxt)
    else:queue.appendleft(nxt)
checks[90]=dist[goal]==1 and all(not fits((x,1,'wide')) for x in range(5))
failed=[n for n,ok in checks.items() if not ok];assert not failed,failed
print(json.dumps({'models_passed':len(checks),'question_numbers':list(checks),'scope':'explicit paper scenarios only; not universal movement limits or psychometric proof'},ensure_ascii=False))
