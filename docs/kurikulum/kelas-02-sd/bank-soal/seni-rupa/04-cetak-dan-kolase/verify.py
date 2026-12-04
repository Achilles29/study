"""Finite checks for selected constraints; not a semantic-review substitute."""
from itertools import combinations,permutations,product
from collections import deque
checked=[]
def ok(n,condition):
 assert condition,n
 checked.append(n)
# 61: enumerate possible sets of translated fixed stamp pairs.
edges=[{i,i+2} for i in range(1,6)]
covers=[c for r in range(1,6) for c in combinations(edges,r) if set.union(*c)==set(range(1,8))]
ok(61,bool(covers) and all(sum(4 in e for e in c)>=2 for c in covers) and any(sum(3 in e for e in c)==1 for c in covers))
# 62: integer sheets assigned to circles or pairs of triangles.
sol=[c+t for c in range(8) for t in range(8) if 4+c>=5 and 5+2*t>=10]
ok(62,min(sol)==4)
# 64: each opaque operation overwrites the selected fixed places.
stamps={'P':({0,1},'r'),'Q':({1,2},'b'),'R':({0,2},'y')}
valid=[]
for seq in permutations('PQR'):
 state=['w']*3
 for s in seq:
  cells,col=stamps[s]
  for cell in cells:state[cell]=col
 if state==['r','r','b']:valid.append(''.join(seq))
ok(64,valid==['RQP'])
# 65: all assignments of each print to one of two tools; color changes cost one wash.
seq='rbrgb';plans=[]
for assignment in product(range(2),repeat=5):
 state=[None,None];cost=0;wash=[]
 for k,(col,tool) in enumerate(zip(seq,assignment),1):
  if state[tool] not in (None,col):cost+=1;wash.append((k,state[tool],col))
  state[tool]=col
 plans.append((cost,wash))
m=min(x[0] for x in plans)
ok(65,m==1 and all(w==[(4,'r','g')] for c,w in plans if c==m))
# 68: distinguish physical green/yellow pieces and enumerate final owners.
green_old=(0,0,2,3,3);yellow_old=(1,1,2,4);least=20
for chosen in permutations(range(5),4):
 newg=[4]*5
 for card,piece in enumerate(chosen):newg[piece]=card
 for yellow_owners in permutations(range(4)):
  moves=sum(x!=y for x,y in zip(green_old,newg))+sum(x!=y for x,y in zip(yellow_old,yellow_owners))
  least=min(least,moves)
ok(68,least==4)
# 71: start with Q, exhaust all additional uses of the remaining tools.
valid=[]
for count in range(3):
 for tail in permutations('PR',count):
  s=[None,'b','b',None]
  for op in tail:
   for i in ({0,1} if op=='P' else {2,3}):s[i]='r' if op=='P' else 'b'
  if s==['r','r','b','b']:valid.append(tail)
ok(71,set(valid)=={('P','R'),('R','P')})
# 74: all three labels wrong; the mixed-label bag yields blue.
worlds=[]
for contents in permutations(('red','blue','mixed')):
 if all(x!=label for x,label in zip(contents,('red','blue','mixed'))) and contents[2] in ('blue','mixed'):worlds.append(contents)
ok(74,worlds==[('mixed','red','blue')])
# 76: literal predictions on the four combinations.
observed=(1,1,1,0)
predictions=((1,1,0,0),(1,0,1,0),(1,0,0,0))
ok(76,[sum(a!=b for a,b in zip(observed,p)) for p in predictions]==[1,1,2])
# 78: four disjoint placements, with Q fixed at frame 3.
domains=({1,2},{2,3},{3,4},{1,4})
worlds=[w for w in product(*domains) if len(set(w))==4 and w[1]==3]
ok(78,worlds==[(2,3,4,1)])
# 79: folding maps i to 9-i. Two holes are at left-side stacks 2 and 4.
holes={2,7,4,5}
ok(79,set(range(1,9))-holes=={1,3,6,8})
# 81: all distinct color allocations with two reds; observations retain one world.
worlds={w for w in permutations('rrby') if (w[0]=='r')+(w[1]=='r')==1 and (w[1]=='r')+(w[2]=='r')==1 and w[0]=='b'}
ok(81,worlds=={('b','r','y','r')})
# 85: BFS over two connected groups; R/S can be split once, then groups moved.
start=(False,frozenset())
q=deque([(start,0)]);seen={start};answer=None
while q:
 (split,moved),d=q.popleft()
 if len(moved)==3:answer=d;break
 nxt=[]
 if not split:nxt.append((True,moved))
 groups=(frozenset('PQ'),frozenset('R'),frozenset('S')) if split else (frozenset('PQ'),frozenset('RS'))
 for group in groups:
  if not group&moved:nxt.append((split,moved|group))
 for t in nxt:
  if t not in seen:seen.add(t);q.append((t,d+1))
ok(85,answer==3)
# 87: all subsets meeting the observed total, count newly exposed leaves.
U=set(range(8));answers=set()
for bird in combinations(U,3):
 for cloud in combinations(U,4):
  b,c=set(bird),set(cloud)
  if len(U-(b|c))==2:answers.add((len(b-c),len(b&c)))
ok(87,answers=={(2,1)})
# 94: breadth-first partitions; each cut can split at most two stacked pieces.
start=(8,);goal=(1,)*8;q=deque([(start,0)]);seen={start};dist=None
while q:
 state,d=q.popleft()
 if state==goal:dist=d;break
 for count in (1,2):
  for ix in combinations(range(len(state)),count):
   for cut in range(1,min(state[i] for i in ix)):
    new=[v for i,v in enumerate(state) if i not in ix]
    for i in ix:new.extend((cut,state[i]-cut))
    t=tuple(sorted(new))
    if t not in seen:seen.add(t);q.append((t,d+1))
ok(94,dist==4)
# 96: enumerate all balanced alternating circles then exchange the named places.
worlds=[]
for s in product('rb',repeat=6):
 if s.count('r')!=3 or s[1]!='r':continue
 if any(s[i]=='r' and (s[(i-1)%6]!='b' or s[(i+1)%6]!='b') for i in range(6)):continue
 t=list(s);t[1],t[4]=t[4],t[1]
 worlds.append(sum(t[i]==t[(i+1)%6] for i in range(6)))
ok(96,worlds==[4])
# 100: exhaustive assignments of all four different stock counts.
worlds=[]
for A,B,C,D in permutations(range(1,5)):
 if A==2 and D>1 and sum((A>B,B>C,C>D))==2:worlds.append((A,B,C,D))
ok(100,worlds==[(2,1,4,3)])
print('PASS',len(checked),'finite checks:',','.join(map(str,checked)))
