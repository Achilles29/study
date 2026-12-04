"""Bounded independent checks of selected spatial/constraint cases."""
from itertools import product,combinations,permutations
from collections import deque
checked=[]
def ok(n,condition):
 assert condition,n
 checked.append(n)
# 64: every newly made ring-chain edge must meet an opened ring.
edges=((0,1),(1,2),(2,3))
minimum=min(len(s) for k in range(5) for s in combinations(range(4),k) if all(a in s or b in s for a,b in edges))
ok(64,minimum==2)
# 65: all legal top-cube transfers across three bases.
start=(('g','b','r'),(),());target=(('r','b','g'),(),());q=deque([(start,0)]);seen={start};distance=None
while q:
 state,d=q.popleft()
 if state==target:distance=d;break
 for i,j in permutations(range(3),2):
  if not state[i]:continue
  v=[list(x) for x in state];cube=v[i].pop();v[j].append(cube);nxt=tuple(tuple(x) for x in v)
  if nxt not in seen:seen.add(nxt);q.append((nxt,d+1))
ok(65,distance==7)
# 66: exact four-view maxima and total; no hidden or zero-height columns.
worlds=[(A,B,C,D) for A,B,C,D in product(range(1,4),repeat=4) if max(A,C)==2 and max(B,D)==3 and max(A,B)==3 and max(C,D)==2 and A+B+C+D==8]
ok(66,set(worlds)=={(1,3,2,2),(2,3,1,2),(2,3,2,1)})
# 69: three hypotheses give distinct two-test signatures; no single binary test separates all.
signatures={'P':(1,0),'Q':(0,1),'R':(0,0)}
ok(69,len(set(signatures.values()))==3 and all(len({v[i] for v in signatures.values()})<3 for i in (0,1)))
# 71: fold the actual grid using face basis vectors, derive opposite normals.
pos={'A':(0,1),'B':(1,1),'C':(2,1),'D':(3,1),'E':(1,0),'F':(1,2)};at={v:k for k,v in pos.items()}
def neg(v):return tuple(-a for a in v)
orient={'B':((1,0,0),(0,1,0),(0,0,1))};todo=['B']
while todo:
 f=todo.pop();x,y=pos[f];u,v,n=orient[f]
 steps=(((1,0),(neg(n),v,u)),((-1,0),(n,v,neg(u))),((0,-1),(u,neg(n),v)),((0,1),(u,n,neg(v))))
 for (dx,dy),basis in steps:
  name=at.get((x+dx,y+dy))
  if name is not None and name not in orient:orient[name]=basis;todo.append(name)
ok(71,orient['B'][2]==neg(orient['D'][2]) and orient['E'][2]==neg(orient['F'][2]) and len({b[2] for b in orient.values()})==6)
# 74: exhaustive two-edge deletions from the explicitly described seven-part tree.
nodes=set('BH TLRXY'.replace(' ',''));edges=[('B','H'),('B','T'),('B','L'),('B','R'),('H','X'),('H','Y')]
valid=[]
for cuts in combinations(range(6),2):
 adj={v:set() for v in nodes}
 for i,(a,b) in enumerate(edges):
  if i not in cuts:adj[a].add(b);adj[b].add(a)
 unseen=set(nodes);sizes=[]
 while unseen:
  root=unseen.pop();component={root};front=[root]
  while front:
   a=front.pop()
   for b in adj[a]:
    if b not in component:component.add(b);unseen.discard(b);front.append(b)
  sizes.append(len(component))
 if sorted(sizes)==[1,3,3]:valid.append(cuts)
ok(74,len(valid)==3 and all(0 in c for c in valid))
# 77: every possible integer threshold consistent with each pair of tests.
bounds=[{t for t in range(7) if t>=p and t<f} for p,f in ((2,5),(3,4),(1,3))]
possible=[{3<=t for t in b} for b in bounds]
ok(77,possible==[{True,False},{True},{False}])
# 78: enumerate every allowed whole-unit overlap.
worlds=[o for o in product(range(1,4),repeat=3) if len({L-x for L,x in zip((9,10,11),o)})==1]
ok(78,worlds==[(1,2,3)] and 9-worlds[0][0]==8)
# 81: count exposed unit faces from actual cube coordinates.
dirs=((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))
full=set(product(range(2),repeat=3));remaining=full-{(0,0,0)}
def outer(cells):return sum(tuple(p[i]+d[i] for i in range(3)) not in cells for p in cells for d in dirs)
ok(81,outer(full)==24 and len(remaining)==7 and outer(remaining)==24)
# 87: enumerate assignments, adjacent faces are every pair except the three opposites.
adj=[(i,j) for i,j in combinations(range(6),2) if i//2!=j//2]
color_min=None
for c in range(1,4):
 if any(all(v[i]!=v[j] for i,j in adj) for v in product(range(c),repeat=6)):color_min=c;break
ok(87,color_min==3)
# Cube orientation operators are stated as physical direction permutations.
def tip(s):return dict(t=s['b'],d=s['f'],f=s['t'],b=s['d'],r=s['r'],l=s['l'])
def half(s):return dict(t=s['t'],d=s['d'],f=s['b'],b=s['f'],r=s['l'],l=s['r'])
def turn(s):return dict(t=s['t'],d=s['d'],f=s['l'],b=s['r'],r=s['f'],l=s['b'])
initial=dict(t='red',d='blue',f='yellow',b='green',r='white',l='black')
s=half(tip(initial));ok(88,s['t']=='green' and s['f']=='blue')
# 90: all positive original lengths that meet total, overlaps, equal circumference.
lengths=[(a,b) for a in range(1,20) for b in range(1,20) if a+b==20 and a>1 and b>3 and a-1==b-3]
ok(90,lengths==[(9,11)])
# 93: tile the whole four-by-four footprint with two 2x3 rectangles and one 1x4.
board=set(product(range(4),repeat=2))
def placements(w,h):
 out=set()
 for ww,hh in {(w,h),(h,w)}:
  for x in range(5-ww):
   for y in range(5-hh):out.add(frozenset((x+i,y+j) for i in range(ww) for j in range(hh)))
 return out
pq=placements(2,3);rs=placements(1,4);valid=set()
for p in pq:
 for q in pq:
  if p&q:continue
  for r in rs:
   if not (r&(p|q)) and p|q|r==board:valid.add(r)
edges={frozenset((x,y) for y in range(4)) for x in (0,3)}|{frozenset((x,y) for x in range(4)) for y in (0,3)}
ok(93,valid==edges)
# 95: test subsets of reports against every weak/strong assignment.
weak_worlds=list(product((False,True),repeat=3));reports=(True,False,True)
def result(w):return(w[0] or w[1],w[0] or w[2],w[1] or w[2])
identifiers=[]
for k in range(1,4):
 for selected in combinations(range(3),k):
  worlds=[w for w in weak_worlds if all(result(w)[i]==reports[i] for i in selected)]
  if worlds==[(False,True,False)]:identifiers.append(selected)
minimum=min(map(len,identifiers))
ok(95,minimum==2 and {s for s in identifiers if len(s)==2}=={(0,1),(1,2)})
s=tip(turn(initial));ok(98,s['t']=='white' and s['r']=='yellow')
# 100: all box assignments respecting capacity and forbidden fragile pair.
lengths=(7,6,4,3);minimum=None
for k in range(1,5):
 found=False
 for boxes in product(range(k),repeat=4):
  if boxes[0]==boxes[3]:continue
  if all(sum(lengths[i] for i in range(4) if boxes[i]==b)<=10 for b in range(k)):found=True;break
 if found:minimum=k;break
ok(100,minimum==3)
print('PASS',len(checked),'finite checks:',','.join(map(str,checked)))
