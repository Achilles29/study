#!/usr/bin/env python3
"""Independent finite scenarios, not an empirical difficulty calibration. Read-only."""
from itertools import combinations,permutations,product
from collections import defaultdict
passed=[]
def check(n,actual,expected):
 assert actual==expected,(n,actual,expected)
 passed.append(n)
 print(f'{n}: PASS {actual}')
# 61. Enumerate pairs that can share one round without sharing a child.
edges=list(combinations('ABCD',2)); rounds=[frozenset(p) for p in combinations(edges,2) if len(set(sum((tuple(e) for e in p),())))==4]
cover=[q for q in combinations(rounds,3) if set().union(*q)==set(edges)]
check(61,len(cover),1)
# 62. Exhaust all matchings and synchronous information exchange.
matchings=[(('A','B'),('C','D')),(('A','C'),('B','D')),(('A','D'),('B','C'))]
def exchange(state,matching):
 new=state.copy()
 for x,y in matching:new[x]=new[y]=state[x]|state[y]
 return new
init={x:frozenset(x) for x in 'ABCD'}
check(62,(max(len(v) for m in matchings for v in exchange(init,m).values()),all(len(v)==4 for v in exchange(exchange(init,matchings[0]),matchings[1]).values())),(2,True))
# 63. Continuous time interval intersections, no inclusive integer mistake.
changes={'N':[(4,14),(2,12),(0,11)],'O':[(5,14),(2,13),(0,11)],'M':[(5,14),(2,12),(0,12)]}
check(63,[k for k,v in changes.items() if min(b for a,b in v)-max(a for a,b in v)>=7],['N','M'])
# 64. Direct-neighbor coverage, all two-leader pairs.
check(64,[p for p in combinations(range(1,6),2) if set().union(*({x for x in range(1,6) if abs(x-y)<=1} for y in p))==set(range(1,6))],[(1,4),(2,4),(2,5)])
# 65. Enumerate two directed single-ribbon transfers, ban N->O.
initial=(2,1,2,1);target=(1,2,1,2); moves=[(a,b) for a in range(4) for b in range(4) if a!=b and (a,b)!=(0,1)]
solutions=set()
for q in product(moves,repeat=2):
 state=list(initial);valid=True
 for a,b in q:
  if state[a]==0:valid=False;break
  state[a]-=1;state[b]+=1
 if valid and tuple(state)==target:solutions.add(frozenset(q))
check(65,solutions,{frozenset({(0,3),(2,1)})})
# 66. Assign whole blocks to observer colors, capacity5 and no common count.
blocks=[set(range(1,4)),set(range(3,7)),set(range(6,9))]
def observer_ok(colors):
 for c in set(colors):
  ids=[i for i,x in enumerate(colors) if x==c]
  if sum(len(blocks[i]) for i in ids)>5:return False
  if any(blocks[i]&blocks[j] for i,j in combinations(ids,2)):return False
 return True
check(66,min(k for k in range(1,4) if any(observer_ok(c) for c in product(range(k),repeat=3))),3)
check(67,[x-2 for x in [3,5,7]],[1,3,5])
# 68. Exactly one group's even-cue requirement may be relaxed.
results=[]
for relaxed in range(3):
 for t in range(20):
  cues=[t-d for d in (1,2,0)]
  if min(cues)>=0 and all(x%2==0 for i,x in enumerate(cues) if i!=relaxed):results.append((relaxed,t,cues));break
check(68,results,[(0,2,[1,0,2])])
# 69. Resolve dependencies, retaining others, and record finish time or deadlock.
deps={'A':'B','B':'C','C':'A','D':'B'};dur={'A':2,'B':1,'C':1,'D':2}
def finish(external):
 end={external:dur[external]}
 while True:
  additions={x:end[d]+dur[x] for x,d in deps.items() if x not in end and d in end}
  if not additions:break
  end.update(additions)
 return max(end.values()) if len(end)==4 else None
check(69,{x:finish(x) for x in 'ABCD'},{'A':6,'B':4,'C':4,'D':None})
# 70. Observable name labels after at most one loss, all permutations of scarves.
def identity_guaranteed(k):
 observations=defaultdict(set)
 for world in permutations(range(4)):
  for lost in [None,*range(k)]:
   obs=tuple(x if x<k and x!=lost else None for x in world)
   observations[obs].add(world)
 return all(len(worlds)==1 for worlds in observations.values())
check(70,[k for k in range(5) if identity_guaranteed(k)],[4])
# 73. Worst arrival for every possible delayed forwarder on a path.
def worst_arrival(source):
 worst=0
 for delayed in range(5):
  dist=[99]*5;dist[source]=0
  for _ in range(5):
   for u in range(5):
    for v in (u-1,u+1):
     if 0<=v<5:dist[v]=min(dist[v],dist[u]+1+(u==delayed))
  worst=max(worst,max(dist))
 return worst
check(73,[x for x in range(5) if worst_arrival(x)<=3],[2])
check(74,[tuple(v[i+1]-v[i] for i in range(2)) for v in [(1,3,4),(2,4,6),(0,3,4)]],[(2,1),(2,2),(3,1)])
# 75. Two hypotheses on color versus position.
check(75,[(c,p) for c,p in product('RB','FB') if (c=='R')!=(p=='F')],[('R','B'),('B','F')])
# 77. Permute tasks and evaluate all statements, not answer string matching.
valid=[]
for n,o,r in permutations('TJP'):
 if o=='P':continue
 if sum([n=='T',o=='J',r=='P',n=='J'])==2:valid.append((n,o,r))
check(77,valid,[('J','T','P')])
# 78. Exhaust integer task starts and two-person capacity.
def feasible78(starts):
 lens=(2,3,2,1);need=(1,1,2,1);P,Q,R,S=starts
 if R<max(P+2,Q+3) or S<P+2:return False
 return all(sum(need[i] for i,s in enumerate(starts) if s<=t<s+lens[i])<=2 for t in range(12))
schedules=[max(s+d for s,d in zip(q,(2,3,2,1))) for q in product(range(8),repeat=4) if feasible78(q)]
check(78,min(schedules),5)
# 79. Enumerate every triple of legal session orders.
orders=[''.join(q) for q in permutations('ABC') if q.index('A')<q.index('B')]
spreads=[]
for q in product(orders,repeat=3):
 totals=[sum(s.index(c)+1 for s in q) for c in 'ABC'];spreads.append(max(totals)-min(totals))
check(79,min(spreads),3)
# 80. Nonpreemptive one-observer schedule with one-minute personal reflection.
jobs=('a','b','c','A','B','C')
length={x:(2 if x.islower() else 1) for x in jobs}
def one_observer_schedule(q):
 end={};time=0
 for x in q:
  if x.isupper():
   if x.lower() not in end:return None
   time=max(time,end[x.lower()]+1)
  time+=length[x];end[x]=time
 return time
check(80,min(t for q in permutations(jobs) if (t:=one_observer_schedule(q)) is not None),9)
# 81. Sending uses snapshots, receiving replaces, rather than union.
state={'A':1,'B':0,'C':0,'D':0}
for sends in [[('A','B'),('B','C')],[('B','D'),('C','A')]]:
 before=state.copy()
 for source,target in sends:state[target]=before[source]
check(81,[x for x in state if not state[x]],['A','C'])
check(82,[(p,q) for p in [0,2] for q in [3,5] if p+4+1<=q or q+4+1<=p],[(0,5)])
# 83. Two-source path wave, last arrival launches a fresh wave one tick later.
arrival=[min(i,4-i) for i in range(5)];last=max(arrival);source=arrival.index(last)
check(83,last+1+max(abs(i-source) for i in range(5)),5)
# 84. Conflict coloring intervals extended by mandatory return time.
intervals=[(0,3),(2,5),(3,6),(5,8)]
def scarf_ok(colors):
 return all(colors[i]!=colors[j] or max(a,c)>=min(b,d) for (i,(a,b)),(j,(c,d)) in combinations(enumerate(intervals),2))
check(84,min(k for k in range(1,5) if any(scarf_ok(q) for q in product(range(k),repeat=4))),2)
# 85. A silent event can be either no sound intended or intended sound lost.
old_continue={('same',0),('same',1)};old_stop={('same',0)}
new_continue={('different1',0),('different1',1)};new_stop={('different2',0),('different2',1)}
check(85,(bool(old_continue&old_stop),bool(new_continue&new_stop)),(True,False))
# 86. All six total orders and exactly two directed precedence statements.
valid=[]
for q in permutations('ABC'):
 if sum([q.index('A')<q.index('B'),q.index('B')<q.index('C'),q.index('C')<q.index('A')])==2 and q[0]!='B':valid.append(''.join(q))
check(86,valid,['ABC','CAB'])
# 87. Every possible pair of three-tick clip starts covering both neighborhoods.
valid=[(a,b) for a,b in combinations(range(5),2) if all(any(s<=t-1 and s+3>=t+1 for s in (a,b)) for t in [2,5])]
check(87,valid,[(0,3),(0,4),(1,3),(1,4)])
# 88. Enumerate red/blue cue times, B's choice, timing gap and target relation.
valid=[]
for red,blue in product(range(8),repeat=2):
 if abs(red-blue)<2:continue
 for bcue in (red,blue):
  a,b,c=red+1,bcue+3,blue+1
  if a<b==c:valid.append((b,red,blue,bcue))
check(88,min(valid),(3,0,2,0))
# 89. All task bijections subject to individual eligibility.
allowed=[set('TJ'),set('JP'),set('PC'),set('CT')]
check(89,[q for q in permutations('TJPC') if all(q[i] in allowed[i] for i in range(4))],[('T','J','P','C'),('J','P','C','T')])
# 91. Verify all four absences; rule out every single possible added skill.
base=[set('T'),set('T'),set('J'),set('P')]
def robust(skills):
 return all(any(all(task in skills[child] for child,task in zip(people,assignment)) for assignment in permutations('TJP')) for missing in range(4) for people in [tuple(x for x in range(4) if x!=missing)])
new=[s.copy() for s in base];new[0].add('J');new[1].add('P')
one=[]
for who in range(4):
 for task in set('TJP')-base[who]:
  s=[x.copy() for x in base];s[who].add(task)
  if robust(s):one.append((who,task))
check(91,(robust(new),one),(True,[]))
check(92,[(t,[i for i,(a,d) in enumerate(zip((5,6,8,8),(1,2,3,4))) if a!=t+d]) for t in range(10) if sum(a==t+d for a,d in zip((5,6,8,8),(1,2,3,4)))==3],[(4,[2])])
# 94. Count occupancy distribution from total time and total group activities.
check(94,[(single,double,triple) for single,double,triple in product(range(9),repeat=3) if single==3 and single+double+triple==8 and single+2*double+3*triple==16],[(3,2,3)])
# 95. Enumerate target pairs, moving only signs not already at target.
old=[{2,5},{3,6},{2,3}];cost={p:sum(2-len(set(p)&q) for q in old) for p in combinations(range(1,7),2) if p[1]-p[0]>1}
best=min(cost.values());targets=[p for p,c in cost.items() if c==best]
check(95,(best,targets),(3,[(2,5),(2,6),(3,5),(3,6)]))
# 96. Position plus phase, not position alone.
pos=0;returns=[]
for n in range(1,17):
 pos=(pos+(1 if n%2 else -2))%4
 if pos==0 and n%2==0:returns.append(n)
check(96,min(returns),8)
# 98. Directed handoff trail, all edges once, constrained first edge.
edges=['AB','BA','AC','CA','BC','CB'];valid=[]
for q in permutations(edges):
 if q[0]!='AB':continue
 if all(q[i][1]==q[i+1][0] for i in range(5)) and q[-1][1]=='A':valid.append(q)
check(98,len(valid),3)
# 99. Unlabeled groups are canonically represented by the one containing A.
groups=[]
for q in combinations('ABCDEF',3):
 if 'A' not in q or 'B' not in q or 'C' in q:continue
 other=set('ABCDEF')-set(q)
 if {'D','E'}<=set(q) or {'D','E'}<=other:continue
 groups.append(''.join(q))
check(99,groups,['ABD','ABE'])
# 100. Distinct words of the specified multiset, not permutations of labeled duplicates.
valid={''.join(q) for q in permutations('AABBC') if q[2]=='C' and all(q[i]!=q[i+1] for i in range(4))}
check(100,valid,{'ABCAB','ABCBA','BACAB','BACBA'})
# 71. Missing observation targets, all six pairs with finite costs.
existing={'At','Bp'}; records={'P':({'Ap','Bt'},2),'Q':({'Ct','Cp'},2),'R':({'Ap','Ct'},1),'S':({'Bt','Cp'},3)}
plans=[(sum(records[k][1] for k in pair),pair) for pair in combinations(records,2) if existing|set().union(*(records[k][0] for k in pair))=={'At','Bt','Ct','Ap','Bp','Cp'}]
check(71,plans,[(4,('P','Q')),(4,('R','S'))])
# 72. Erasures preserve position; do not confuse with a flipped unreadable value.
def erasure_robust(words):
 return all(len({w[:i]+w[i+1:] for w in words})==len(words) for i in range(len(words[0])))
possible2=any(erasure_robust(q) for q in combinations([''.join(w) for w in product('01',repeat=2)],4))
check(72,(possible2,erasure_robust(['000','011','101','110']),erasure_robust(['000','001','010','011'])),(False,True,False))
# 90. Cancel the first edit and replay the two remaining positional edits.
state=list('ABCDE');state[1],state[3]=state[3],state[1];state=state[1:]+state[:1]
old=list('EABCD');old[1],old[3]=old[3],old[1];old=old[1:]+old[:1]
check(90,(''.join(state),''.join(old)),('DCBEA','CBADE'))
print(f'PASS {len(passed)} independent scenario models')
