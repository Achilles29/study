"""Independent finite case models; linguistic/scope/difficulty review remains necessary."""
from itertools import product, combinations, combinations_with_replacement
from collections import deque,Counter
from functools import lru_cache
checks=[]
def ck(n,test):
 assert test,f'Question {n}'
 checks.append(n)
# Independent attributes from the inspected original SVG: red, round, big.
cards={k:(i<4,i%4<2,i%2==1) for i,k in enumerate('ABCDEFGH')}
def matchings(xs):
 if not xs:return [()]
 a,*tail=xs;out=[]
 for b in tail:
  if sum(x!=y for x,y in zip(cards[a],cards[b]))==1:
   out.extend(((a,b),)+r for r in matchings([c for c in tail if c!=b]))
 return out
ck(61,len(matchings(list(cards)))==9 and len(matchings(list('CDEFGH')))==3)
# 62. Optimize all allowed decision trees independently of original prose derivation.
profiles=list(product([False,True],repeat=2));label=lambda p:0 if p[0] else (1 if p[1] else 2)
def optimal(weights):
 @lru_cache(None)
 def rec(ids):
  if len({label(profiles[j]) for j in ids})<=1:return 0
  total=sum(weights[j] for j in ids);choices=[]
  for bit,cost in [(0,1),(1,2)]:
   branches=[tuple(j for j in ids if profiles[j][bit]==b) for b in [False,True]]
   if any(not b for b in branches):continue
   choices.append(total*cost+sum(rec(b) for b in branches))
  return min(choices)
 return rec(tuple(j for j in range(4) if weights[j]))
ck(62,all(optimal((2,2,r,4-r))==16 for r in range(5)))
# 63. Return first true priority, not the whole set of matching predicates.
def priority(bits,order):
 for j in order:
  if bits[j]:return j
 return None
ck(63,[k for k,v in cards.items() if priority(v,[0,2,1])!=priority(v,[1,2,0])]==list('ABDF'))
# 64. Book/story/animal-story implications; minimum Hamming repairs for each record.
allowed=[p for p in product([0,1],repeat=3) if (not p[2] or p[1]) and (not p[1] or p[0])]
def closest(x):
 ds=[sum(a!=b for a,b in zip(x,p)) for p in allowed];m=min(ds)
 return m,[p for p,d in zip(allowed,ds) if d==m]
x,y=closest((0,1,0)),closest((1,0,1))
ck(64,x[0]+y[0]==2 and len(x[1])*len(y[1])==4)
# 65. Test every one-number repair, retaining trusted whole total.
old=(6,4,4,3);fixes=[]
for j in range(4):
 for v in range(11):
  new=list(old);new[j]=v
  if v!=old[j] and new[0]+new[1]==10 and new[2]+new[3]==new[0]:fixes.append((j,v))
ck(65,fixes==[(2,3),(3,2)])
# 66. Exact ordering and ties; intervals must remain nonempty.
lengths=[1,2,2,2,3,4,5,6,7]
worlds=[]
for a,b in combinations(range(1,8),2):
 c=[sum(x<=a for x in lengths),sum(a<x<=b for x in lengths),sum(x>b for x in lengths)]
 if all(c):worlds.append(max(c))
ck(66,min(worlds)==4)
# 67. Restrict both partitions to each possible comparison subset; ignore empty blocks.
P=[set('ABC'),set('DE'),set('FG')];Q=[set('AB'),set('CD'),set('EFG')];U=set('ABCDEFG')
def restricted(groups,keep):return frozenset(frozenset(g&keep) for g in groups if g&keep)
repairs=[]
for n in range(8):
 for removed in combinations('ABCDEFG',n):
  keep=U-set(removed)
  if restricted(P,keep)==restricted(Q,keep):repairs.append(removed)
 if repairs:break
ck(67,repairs==[('C','E')])
# 68. Coverage + relative difference excludes the alleged record.
w=[(p,q,r) for p,q,r in product([False,True],repeat=3) if (p or q) and r==(p and not q) and not q and not r]
ck(68,w==[])
# 69. Enumerate global criterion-name reversals, not modifications of physical cards.
old={k for k,v in cards.items() if sum(v)>=2};good=[]
for mask in product([0,1],repeat=3):
 new={k for k,v in cards.items() if sum(a!=b for a,b in zip(v,mask))<=1}
 if new==old:good.append(mask)
ck(69,good==[(1,1,1)])
# 70. Allowed signatures, not assumed occupied categories.
w=[v for v in product([0,1],repeat=3) if (not v[0] or v[1]) and (not v[2] or not v[0])]
ck(70,len(w)==5)
# 71. Enumerate physical subsets, not orders of selecting them.
w=[ss for ss in combinations(cards,3) if sum(cards[k][0] for k in ss)==1 and all(len({cards[k][j] for k in ss})==2 for j in range(3))]
ck(71,len(w)==16)
# 72. Forced same-category closure is one connected component; pair requirement then fails.
parent={k:k for k in cards}
def root(a):
 while parent[a]!=a:a=parent[a]
 return a
for a,b in combinations(cards,2):
 if sum(x==y for x,y in zip(cards[a],cards[b]))>=2:parent[root(a)]=root(b)
ck(72,len({root(k) for k in cards})==1 and sum(x==y for x,y in zip(cards['A'],cards['D']))==1)
# 73. Finest common refinement / coarsest common coarsening.
p=[set('AB'),set('CD'),set('EF')];q=[set('ABC'),set('DEF')]
ref=[a&b for a,b in product(p,q) if a&b];parent={k:k for k in 'ABCDEF'}
for group in p+q:
 for a,b in combinations(group,2):parent[root(a)]=root(b)
ck(73,len(ref)==4 and len({root(k) for k in parent})==1)
# 74. Use exact joint total as well as each interval.
w=[v for v in product(range(4,7),range(5,8),range(7,10)) if sum(v)==18]
ck(74,{sum(x>=6 for x in v) for v in w}=={1,2} and all(v[2]>=6 for v in w))
# 75. Shortest path on all four-cell count states, one color/shape flip per edge.
start=(5,1,1,1);target=(2,2,2,2);dist={start:0};queue=deque([start])
while queue:
 u=queue.popleft()
 if u==target:break
 for src,n in enumerate(u):
  if not n:continue
  for mask in [1,2]:
   dst=src^mask;v=list(u);v[src]-=1;v[dst]+=1;v=tuple(v)
   if v not in dist:dist[v]=dist[u]+1;queue.append(v)
ck(75,dist[target]==4)
# 76. Every leaf explicitly nonempty; order L/M/N/O.
w=[v for v in product(range(1,6),repeat=4) if sum(v)==8 and v[0]+v[1]==5 and v[0]+v[2]==5]
ck(76,w==[(3,2,2,1),(4,1,1,2)])
# 77. Joint parent/child choices, honoring every identity and exclusion constraint.
worlds=[]
for outer in combinations('ABCDEF',4):
 Q=set(outer)
 if 'B' in Q or 'C' not in Q or set('DE')<=Q:continue
 for inner in combinations(sorted(Q),2):
  P=set(inner)
  if 'A' in P and 'C' not in P:worlds.append((''.join(inner),''.join(outer)))
ck(77,set(worlds)=={('AD','ACDF'),('AF','ACDF'),('AE','ACEF'),('AF','ACEF')})
# 78. Exact one erroneous training label under an exhaustive hypothesis list.
samples=[((False,False),False),((True,True),True),((False,True),True)]
rules=[lambda b,h:h,lambda b,h:b,lambda b,h:b or h]
possible=[j for j,fn in enumerate(rules) if sum(fn(*v)!=a for v,a in samples)==1]
ck(78,possible==[1] and rules[1](True,False) and not rules[1](False,True))
# 79. Composition of two filtering plans, same original identities.
red=set('ABC');round=set('BCD');big=set('CDE');whole=set('ABCDEF')
P=(red|round)-(red&big);Q=(whole-big)&(red|round)
ck(79,P==set('ABD') and Q==set('AB') and P-Q=={'D'})
# 80. Canonical unlabeled groups by fixing A to the first side.
labeled=[v for v in product([0,1],repeat=4) if 0<sum(v)<4];canonical={v if v[0]==0 else tuple(1-x for x in v) for v in labeled}
ck(80,len(labeled)==14 and len(canonical)==7)
# 81. Independent disjoint-region solutions preserving each club's six members.
solutions=[]
for ab,ac,bc in product(range(5),repeat=3):
 a,b,c=4-ab-ac,4-ab-bc,4-ac-bc
 if min(a,b,c)>=0 and a+b+c+ab+ac+bc+2==12:solutions.append((a+b+c,ab+ac+bc))
ck(81,solutions and set(solutions)=={(8,2)})
# 82. Reverse inference from sizes after one ignored attribute.
sizes=[]
for omitted in range(3):
 groups=Counter(tuple(v[j] for j in range(3) if j!=omitted) for k,v in cards.items() if k not in 'AB')
 sizes.append(sorted(groups.values()))
ck(82,sizes==[[1,1,2,2],[1,1,2,2],[2,2,2]])
# 83. Two successive exclusive-or predicates; second isn't automatically a child.
p={k for k,(r,o,b) in cards.items() if r!=o};q={k for k,(r,o,b) in cards.items() if (k in p)!=b}
ck(83,q==set('BCEH') and q&p==set('CE') and q-p==set('BH'))
# 84. Parse all legal concatenations, retaining exact three-book condition.
codes={'P':'0','Q':'01','R':'10','S':'11'}
ws=[''.join(ss) for ss in product(codes,repeat=3) if ''.join(codes[x] for x in ss)=='01010']
ck(84,set(ws)=={'PRR','QPR','QQP'})
# 85. Robust coverage checked after deleting each chosen person.
tags={'A':set('MG'),'B':set('MO'),'C':set('GO'),'D':set('MGO'),'E':set('M'),'F':set('G'),'G':set('O')}
valid=[]
for n in range(1,8):
 for ss in combinations(tags,n):
  if all(set.union(set(),*(tags[k] for k in ss if k!=absent))==set('MGO') for absent in ss):valid.append(ss)
minimum=min(map(len,valid));best=[''.join(ss) for ss in valid if len(ss)==minimum]
ck(85,minimum==3 and len(best)==7 and set(best)=={'ABC','ABD','ACD','BCD','ADG','BDF','CDE'})
# 86. Necessary and sufficient condition is compared on every possible member type.
ck(86,all(((p and not q)==(not q)) == (p or q) for p,q in product([False,True],repeat=2)))
# 87. Enumerate merge/split neighbors of canonical partitions (Bell(6)=203 states).
def canon(groups):return tuple(sorted(tuple(sorted(g)) for g in groups))
start=canon(['AB','CD','EF']);target=canon(['AC','BE','DF']);dist={start:0};queue=deque([start])
while queue:
 state=queue.popleft()
 if state==target:break
 neighbors=[]
 for i,j in combinations(range(len(state)),2):neighbors.append(canon([g for k,g in enumerate(state) if k not in (i,j)]+[state[i]+state[j]]))
 for i,g in enumerate(state):
  # Choose a subset containing first member to avoid duplicate splits.
  for n in range(1,len(g)):
   for subset in combinations(g,n):
    if g[0] not in subset:continue
    other=tuple(k for k in g if k not in subset)
    neighbors.append(canon([h for k,h in enumerate(state) if k!=i]+[subset,other]))
 for nxt in neighbors:
  if nxt not in dist:dist[nxt]=dist[state]+1;queue.append(nxt)
ck(87,dist[target]==4)
# 88. Each owner has exactly three, so 0<stories<3 identifies a mixed owner.
w=[v for v in product(range(4),repeat=3) if sum(v)==5]
ck(88,{sum(0<x<3 for x in v) for v in w}=={1,2,3})
# 89. Enumerate original interval bins and the exact total before reclassification.
counts=[]
for low,mid,high in product(list(product(range(1,4),repeat=2)),list(product(range(4,7),repeat=4)),list(product(range(7,10),repeat=3))):
 v=low+mid+high
 if sum(v)==45:counts.append(sum(x<=5 for x in v))
ck(89,min(counts)==3 and max(counts)==6)
# 90. Exactly one false report on correlated membership predicates.
leaves={(True,True):'L',(False,True):'M',(True,False):'N',(False,False):'O'}
possible={leaves[r,h] for r,h in product([False,True],repeat=2) if sum([r,h,r!=h])==2}
ck(90,possible==set('LMN'))
# 91. Explicit admissible per-object types and witness coverage.
profiles=[]
for p,q,r,recipe,science in product([False,True],repeat=5):
 if (p and not q) or (q and not r):continue
 if recipe and (not r or q):continue
 if science and (not r or q):continue
 if recipe and science:continue
 cover=(p,q and not p,recipe,science,not r)
 profiles.append(cover)
mins=[]
for n in range(1,7):
 for ss in combinations(profiles,n):
  if all(any(v[j] for v in ss) for j in range(5)):mins.append(n)
 if mins:break
ck(91,min(mins)==5)
# 92. All admissible club memberships, minimum pairwise coverage.
clubs=set('ABCD');wanted=set(combinations('ABCD',2));poss=[set(s) for n in range(1,4) for s in combinations('ABCD',n)]
covered=lambda s:set(combinations(sorted(s),2))
minimum=None
for n in range(1,4):
 if any(set.union(set(),*(covered(s) for s in ss))==wanted for ss in combinations_with_replacement(poss,n)):
  minimum=n;break
ck(92,minimum==3)
# 93. End equal cardinalities force intermediate inclusion equality; intersect S.
P=set(range(6));R=set(range(6));outside=set(range(6,10));ss=[]
for inside,out in product(list(combinations(R,4)),list(combinations(outside,2))):
 S=set(inside)|set(out);ss.append((len(S&R),S<=R,R<=S))
ck(93,set(ss)=={(4,False,False)} and all(len(P|set(extra))>6 for extra in combinations(outside,1)))
# 94. Correlated three-attribute signatures; every single test distinguishes both types.
w=[(m,c,r) for m,c,r in product([False,True],repeat=3) if (not m or c) and (m or r) and (not r or not c)]
ck(94,w==[(False,False,True),(True,True,False)] and all(len({v[j] for v in w})==2 for j in range(3)))
# 95. Recursively generate all ordered full binary classifications.
@lru_cache(None)
def trees(xs):
 if len(xs)==1:return (xs,)
 return tuple((left,right) for i in range(1,len(xs)) for left in trees(xs[:i]) for right in trees(xs[i:]))
ck(95,len(trees('ABCD'))==5)
# 96. Laminar-family criterion for subtrees in a unique-leaf hierarchy.
groups={'P':{1,2,3},'Q':{3,4,5},'R':{1,2},'S':{4,5}}
def laminar(names):return all(not(a&b) or a<=b or b<=a for a,b in combinations([groups[k] for k in names],2))
fix=[]
for n in range(5):
 for removed in combinations(groups,n):
  if laminar([k for k in groups if k not in removed]):fix.append(removed)
 if fix:break
ck(96,set(fix)=={('P',),('Q',)})
# 97. Exactly one erroneous aggregate; disjoint exhaustive leaves remain positive.
w=[(p,q,r) for p,q,r in product(range(1,9),repeat=3) if p+q+r==9 and sum([p+q==6,q+r==7,q==5])==2]
ck(97,set(w)=={(2,4,3),(1,5,3),(2,5,2)} and all(q>p and q>r for p,q,r in w))
# 98. Negated cycles on a nonempty universe, checked per possible object.
def negcycle(n):return [v for v in product([False,True],repeat=n) if all(v[j]==(not v[(j+1)%n]) for j in range(n))]
ck(98,negcycle(3)==[] and negcycle(4)==[(False,True,False,True),(True,False,True,False)])
# 99. Robust matching, not merely coverage: physical books cannot fill two roles.
eligible={'A':set('CI'),'B':set('CI'),'C':set('P'),'D':set('P'),'E':set('CIP')}
def fills(books,roles='CIP'):
 if not roles:return True
 return any(roles[0] in eligible[b] and fills([x for x in books if x!=b],roles[1:]) for b in books)
valid=[]
for n in range(1,6):
 for ss in combinations(eligible,n):
  if all(fills([x for x in ss if x!=absent]) for absent in ss):valid.append(ss)
minimum=min(map(len,valid));best={''.join(ss) for ss in valid if len(ss)==minimum}
ck(99,minimum==4 and best=={'ABCE','ABDE'})
# 100. Prefix nodes in each occupied category, every final profile distinct.
nums=set()
for ss in combinations(list(product([0,1],repeat=3)),5):nums.add(sum(len({v[:d] for v in ss}) for d in range(4)))
ck(100,nums=={11,12})
print(f'{len(checks)} independent finite models passed: '+', '.join(map(str,checks)))
print('Models cover formal parts only; all source wording, diagrams, alternatives, scope and difficulty require manual reading.')
