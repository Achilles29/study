"""Selected finite cases; not a substitute for the actual question reading."""
from itertools import product,combinations,permutations
from collections import deque
checked=[]
def ok(n,condition):
 assert condition,n
 checked.append(n)
# 61: all binary color strings, exact inventory and reflection.
worlds=[s for s in product('rb',repeat=9) if s.count('r')==5 and s==s[::-1]]
ok(61,len(worlds)==6 and {s[4] for s in worlds}=={'r'})
# 62: all recolorings which agree with a rotation of the reference.
P=tuple('obob');R=tuple('obbo');rotations={P[k:]+P[:k] for k in range(4)}
solutions=[]
for s in rotations:
 changed=tuple(i for i,(a,b) in enumerate(zip(R,s)) if a!=b)
 solutions.append(changed)
ok(62,min(map(len,solutions))==2 and set(solutions)=={(2,3),(0,1)})
# 69: source assignments; retain the no-reuse condition.
worlds=[(a,b) for a in 'XY' for b in 'XZ' if a!=b]
ok(69,len(worlds)==3 and not set.intersection(*(set(w) for w in worlds)))
# 70: track heading and dot as separate vectors under two operation orders.
def cw(v):x,y=v;return(y,-x)
def mirror(v):x,y=v;return(-x,y)
initial=((0,1),(1,0))
I=tuple(mirror(cw(v)) for v in initial);II=tuple(cw(mirror(v)) for v in initial)
ok(70,I==((-1,0),(0,-1)) and II==((1,0),(0,1)))
# 73: enumerate every recoloring, minimize changed positions, then count minimizers.
initial='rrbrbrr';sol=[]
for s in product('rb',repeat=7):
 if s.count('r')!=3:continue
 if any(s[i]==s[(i+1)%7]=='r' for i in range(7)):continue
 diff=tuple(i+1 for i,(a,b) in enumerate(zip(initial,s)) if a!=b);sol.append(diff)
m=min(map(len,sol));plans={d for d in sol if len(d)==m}
ok(73,m==2 and plans=={(1,6),(1,7),(2,7)})
# 74: normalized quarter-turns of a whole-cell L, all placements and colored tilings.
board=set(product(range(3),range(2)));base={(0,0),(1,0),(0,1)};shapes=set()
for k in range(4):
 minx=min(x for x,y in base);miny=min(y for x,y in base)
 shapes.add(frozenset((x-minx,y-miny) for x,y in base))
 base={(-y,x) for x,y in base}
placements=set()
for shape in shapes:
 for dx in range(3):
  for dy in range(2):
   cells=frozenset((x+dx,y+dy) for x,y in shape)
   if cells<=board:placements.add(cells)
ways=[(orange,blue) for orange in placements for blue in placements if not orange&blue and orange|blue==board]
ok(74,len(ways)==4)
# 76: a single uncovered location must give three distinct observations.
choices=('DBTD','DTDB','BDTD');locations=[i+1 for i in range(4) if len({s[i] for s in choices})==3]
ok(76,locations==[2])
# 78: quotient the first two known photo pairs, exhaust all legal identities of E/F.
worlds=[len({0,1,e,f}) for e,f in product(range(1,4),repeat=2) if e!=f]
ok(78,min(worlds)==3 and max(worlds)==4)
# 79: both candidate repeat rules initially fit; full inventory removes P.
def repeat(s,n):return(s*((n+len(s)-1)//len(s)))[:n]
p,q=repeat('DBB',8),repeat('DBBD',8)
ok(79,p[:4]==q[:4]=='DBBD' and p.count('D')==3 and q.count('D')==4 and q[4:6]=='DB')
# 88: exact prefix/suffix overlap; empty overlap is allowed but not minimal.
left='DBTDB';right='TDBTD';overlaps=[k for k in range(6) if (not k or left[-k:]==right[:k])]
ok(88,max(overlaps)==3 and len(left)+len(right)-max(overlaps)==7)
# 90: all orders, paired leaf/flower and shell away from either end.
worlds=[p for p in permutations('DBCA') if abs(p.index('D')-p.index('B'))==1 and p.index('C') in (1,2)]
ok(90,len(worlds)==4)
# 92: enumerate physically possible color inventories in a draw of each size.
def guaranteed(n):
 worlds=[(r,b,y) for r in range(6) for b in range(5) for y in range(3) if r+b+y==n]
 return bool(worlds) and all(all(v>0 for v in w) for w in worlds)
ok(92,min(n for n in range(1,12) if guaranteed(n))==10)
# 94: quotient all two-orange placements by the four quarter-turns.
raw=[s for s in product('ob',repeat=4) if s.count('o')==2]
orbits={min(s[k:]+s[:k] for k in range(4)) for s in raw}
ok(94,len(raw)==6 and len(orbits)==2)
# 95: exactly three flowers, two distinct types, fifteen petals.
worlds=[s for s in product((4,5,6),repeat=3) if len(set(s))==2 and sum(s)==15]
ok(95,not worlds)
# 96: erase any subset, preserve order; enumerate all minimum deletion sets.
source='DDBBDBD';plans=[]
for k in range(8):
 for erased in combinations(range(7),k):
  s=''.join(c for i,c in enumerate(source) if i not in erased)
  if s and s[0]==s[-1]=='D' and all(a!=b for a,b in zip(s,s[1:])):plans.append(erased)
minimum=min(map(len,plans));best={tuple(i+1 for i in p) for p in plans if len(p)==minimum}
ok(96,minimum==2 and best=={(1,3),(1,4),(2,3),(2,4)})
# 100: BFS through all pair swaps, independent of the written example sequence.
start=tuple('BCAEDF');goal=tuple('ABCDEF');q=deque([(start,0)]);seen={start};distance=None
while q:
 s,d=q.popleft()
 if s==goal:distance=d;break
 for i,j in combinations(range(6),2):
  t=list(s);t[i],t[j]=t[j],t[i];t=tuple(t)
  if t not in seen:seen.add(t);q.append((t,d+1))
ok(100,distance==3)
print('PASS',len(checked),'finite checks:',','.join(map(str,checked)))
