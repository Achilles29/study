"""Targeted finite checks of room-layout challenges; no empirical difficulty calibration."""
from itertools import product,combinations,permutations
from collections import deque
from functools import lru_cache
checks=0
def check(n,got,want):
 global checks
 assert got==want,(n,got,want)
 checks+=1
board=frozenset(product(range(4),range(3)))
def name(p):return chr(65+p[0])+str(p[1]+1)
def near(a,b):return abs(a[0]-b[0])+abs(a[1]-b[1])==1
def rect(x,y,w,h):return frozenset((x+i,y+j)for i in range(w)for j in range(h))
def placements(w,h,space=board):
 return {rect(x,y,w,h)for x,y in space if rect(x,y,w,h)<=space}
def distance(start,end,blocked):
 q=deque([(start,0)]);seen={start}
 while q:
  a,d=q.popleft()
  if a==end:return d
  for b in board-blocked-seen:
   if near(a,b):seen.add(b);q.append((b,d+1))
 return None
check(65,distance((1,2),(1,0),{(0,1),(1,1),(2,1)}),6)
ls={frozenset(s)for square in placements(2,2)for s in combinations(square,3)if not set(s)&{(1,1),(1,2)}}
check(68,len(ls),10)
anchors=[(x,y)for x in range(3)for y in range(2)if not rect(x,y,2,2)&{(1,2),(3,0)}]
pairs=[tuple(name(p)for p in sorted((a,b)))for a,b in combinations(anchors,2)if not rect(*a,2,2)&rect(*b,2,2)]
check(70,pairs,[('A1','C2')])
check(72,{(p,q)for p,q in product((0,1),repeat=2)if p+q+int(p!=q)==2},{(0,1),(1,0),(1,1)})
space=frozenset(product(range(3),range(2)))-{(1,0)}
threes=placements(3,1,space)|placements(1,3,space);twos=placements(2,1,space)|placements(1,2,space)
check(73,any(not a&b and a|b==space for a in threes for b in twos),False)
for k in range(1,5):
 levels=[a for a in product(range(k),repeat=4)if a[0]>a[1]>a[2]and a[0]>a[3]>a[2]]
 if levels:break
check(74,(k,levels),(3,[(2,1,0,1)]))
check(78,len([cs for cs in product(range(4),repeat=3)if len(set(cs))==3 and cs[0]!=0 and cs[2]!=1]),14)
states={(0,2)}
for step in(1,-1):
 nxt=set()
 for s in states:
  for i in range(2):
   v=list(s);v[i]+=step
   if all(0<=x<4 for x in v)and len(set(v))==2:nxt.add(tuple(sorted(v)))
 states=nxt
check(82,states,{(0,2)})
v=placements(1,3);h=placements(3,1)
check(83,[pieces for vs in combinations(v,2)for hs in combinations(h,2)if len(set().union(*vs,*hs))==12 for pieces in[(vs,hs)]],[])
valid=[]
for order in set(permutations('RRUU')):
 p=(1,2);points=[p]
 for k in order:p=(p[0]+(k=='R'),p[1]-(k=='U'));points.append(p)
 if (2,1)not in points:valid.append(''.join(order))
check(88,set(valid),{'RRUU','UURR'})
allowed={'F':{1,2},'H':{1,3},'B':{2,3},'P':{3,4}}
check(93,{''.join(s)for s in permutations('FHBP')if all(i in allowed[c]for i,c in enumerate(s,1))},{'FBHP','HFBP'})
# The 2x2 sliding game has only twelve reachable states, not all 24 permutations.
start=('M','J','_','R');goal=('J','M','_','R');adj={0:(1,2),1:(0,3),2:(0,3),3:(1,2)}
seen={start};q=deque([start])
while q:
 s=q.popleft();z=s.index('_')
 for i in adj[z]:
  a=list(s);a[z],a[i]=a[i],a[z];a=tuple(a)
  if a not in seen:seen.add(a);q.append(a)
check(95,(len(seen),goal in seen),(12,False))
@lru_cache(None)
def domino_cover(space):
 if not space:return True
 a=min(space)
 return any(domino_cover(space-{a,b})for b in space if near(a,b))
space=board-{(0,0),(2,2)}
check(96,(sum((x+y)%2==0 for x,y in space),sum((x+y)%2==1 for x,y in space),domino_cover(space)),(4,6,False))
fixed={(0,0),(3,0),(0,2)};empty=board-fixed-{(3,2)}
check(98,{frozenset(name(p)for p in add)for add in combinations(empty,2)if all(not near(a,b)for a,b in combinations(fixed|set(add),2))},{frozenset(('B2','C3'))})
space=list(board-{(0,0),(1,2)})
maximum=max(len(s)for mask in range(1<<len(space))for s in[{space[i]for i in range(len(space))if mask>>i&1}]if all(not near(a,b)for a,b in combinations(s,2)))
check(99,maximum,5)
check(100,[pieces for pieces in combinations(placements(2,2),3)if len(set().union(*pieces))==12],[])
print(f'{checks}/{checks} targeted finite checks passed')
