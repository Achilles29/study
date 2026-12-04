"""Finite checks only for selected nontrivial observation cases; no pedagogical calibration."""
from itertools import product,permutations,combinations
from collections import deque
checks=0
def check(n,got,want):
 global checks
 assert got==want,(n,got,want)
 checks+=1
check(65,list(product('RB',repeat=2)),[('R','R'),('R','B'),('B','R'),('B','B')])
# A whole-image quarter turn changes body pose and both stripe directions.
# Local stripe changes do not change body pose; all reachable 16 states are examined.
def repairs(start):
 q=deque([(start,0)]);seen={start}
 while q:
  (body,a,b),d=q.popleft()
  if(body,a,b)==(0,0,0):return d
  nxt=[((body+v)%4,a^1,b^1)for v in(-1,1)]+[(body,a^1,b),(body,a,b^1)]
  for s in nxt:
   if s not in seen:seen.add(s);q.append((s,d+1))
check(66,(repairs((1,1,1)),repairs((0,1,1))),(1,2))
# Swap locations while object identity and its back mark travel together.
a=list('ABC');a[0],a[1]=a[1],a[0];a[1],a[2]=a[2],a[1]
check(71,(''.join(a),{'A':'star','B':'round','C':'line'}[a[1]]),('BCA','line'))
# Four stacks: LF, LB, RF, RB. Heights are positive, equal-sized cube units.
worlds=[x for x in product((1,2),repeat=4)if max(x[:2])==max(x[2:])==2]
check(73,min(map(sum,worlds)),6)
# Front, back, left, right, top, bottom: full visible-side constraints.
worlds=[x for x in product((0,1),repeat=6)if sum(x)==2 and x[0]==1 and x[3]==x[4]==0]
check(74,{tuple(i for i,v in enumerate(w)if v and i!=0)for w in worlds},{(1,),(2,),(5,)})
# Every original mark belongs to exactly one of the three pair-of-view classes.
pairs=[(ab,ac,bc)for ab,ac,bc in product(range(5),repeat=3)if ab+ac==ab+bc==ac+bc==4]
check(76,pairs,[(2,2,2)])
leaves={'A':(True,False),'B':(False,False),'C':(True,True),'D':(False,True)}
check(77,{name for name,(point,saw)in leaves.items()if int(point)+int(not saw)==1},{'B','C'})
check(80,[n for n in range(5)if int(n==2)+int(n==4)==1],[2,4])
check(87,{a+b for a,b in combinations(leaves,2)if all(x!=y for x,y in zip(leaves[a],leaves[b]))},{'AD','BC'})
check(88,[left for left in range(6)if left==5-left],[])
check(91,{''.join(x)for x in product('RB',repeat=4)if x[0]==x[3]and x[1]!=x[2]and x.count('R')==1},{'BBRB','BRBB'})
# Each tick: one child may use the single magnifier; drawing is automatic and parallel.
# A partially completed two-minute observation continues before another child uses it.
def finish_time():
 q=deque([((0,0,0),0)]);seen={(0,0,0)}
 while q:
  state,t=q.popleft()
  if state==(3,3,3):return t
  active=[i for i,v in enumerate(state)if v==1]
  choices=active if active else[i for i,v in enumerate(state)if v==0]
  if not choices:choices=[None]
  for i in choices:
   nxt=[3 if v==2 else v for v in state]
   if i is not None:nxt[i]+=1
   x=tuple(nxt)
   if x not in seen:seen.add(x);q.append((x,t+1))
check(95,finish_time(),7)
# Shape labels: A round, B star, C square, D triangle, E heart.
relations=[('A','B'),('B','E'),('C','D'),('D','E'),('B','C')]
check(97,[''.join(x)for x in permutations('ABCDE')if all(x.index(a)<x.index(b)for a,b in relations)],['ABCDE'])
worlds=[x for x in product((1,2),repeat=4)if sum(x)==6 and x[0]==1 and max(x[:2])==max(x[2:])==2]
check(99,worlds,[(1,2,1,2),(1,2,2,1)])
print(f'{checks}/{checks} targeted finite checks passed')
