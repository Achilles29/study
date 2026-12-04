#!/usr/bin/env python3
"""Finite checks for this fictional supply-chain unit. Not a prose/difficulty certificate."""
from itertools import product,permutations,combinations
from functools import lru_cache
checks=[]
def ck(n,actual,expected):
 assert actual==expected,(n,actual,expected)
 checks.append(n)
#61. All bounded production plans, preserving both intermediate resources.
plans=[(p,q,r) for p,q,r in product(range(1,2),range(1,3),range(1,3)) if 2*p+q<=4 and q+2*r<=5]
best=max(map(sum,plans))
ck(61,(best,{x for x in plans if sum(x)==best}),(4,{(1,1,2),(1,2,1)}))
#62. Every nonpreemptive cut/pack task order; independent drying releases packs.
finishes=[]
for order in permutations(('C0','C1','P0','P1')):
 t=0;cuts={};valid=True
 for task in order:
  j=task[1]
  if task[0]=='C':t+=2;cuts[j]=t
  else:
   if j not in cuts:valid=False;break
   t=max(t,cuts[j]+3)+1
 if valid:finishes.append(t)
ck(62,min(finishes),8)
#63. One failed pos, exactly one incorrect route-status report.
route={'X':set('AB'),'Y':set('BC'),'Z':set('AC')};reported={'X':True,'Y':False,'Z':False}
worlds={bad:{k:bad in v for k,v in route.items()} for bad in 'ABC'}
worlds={k:v for k,v in worlds.items() if sum(v[x]!=reported[x] for x in route)==1}
ck(63,(set(worlds),{r for r in route if len({w[r] for w in worlds.values()})>1}),({'A','B'},{'Y','Z'}))
#64. Ingredient provenance survives mixing; destination is not an ingredient.
ad={'X':set('AB'),'Y':set('BC'),'Z':set('C')}
contents={'P':ad['X'],'Q':ad['Y'],'R':ad['X']|ad['Y'],'S':ad['Z']}
ck(64,{k for k,v in contents.items() if 'A' in v},{'P','R'})
#65. Exhaust bin patterns for intact pieces of lengths4/3 on boards6.
patterns=[(a,b) for a,b in product(range(2),range(3)) if 0<4*a+3*b<=6]
possible=[]
for count in range(1,7):
 if any(sum(x[0] for x in ps)>=3 and sum(x[1] for x in ps)>=3 for ps in product(patterns,repeat=count)):
  possible.append(count)
ck(65,min(possible),5)
#66. Canonical partitions of six indivisible crates; glass crate0 travels alone.
weights=[3,3,2,2,2,2]
def partitions(at,bins):
 if at==len(weights):yield tuple(tuple(q) for q in bins);return
 for j in range(len(bins)+1):
  if j==len(bins):yield from partitions(at+1,bins+[[at]])
  elif at!=0 and 0 not in bins[j] and sum(weights[k] for k in bins[j])+weights[at]<=5:
   yield from partitions(at+1,[q+[at] if i==j else q for i,q in enumerate(bins)])
ck(66,min(len(q) for q in partitions(0,[])),4)
#67. All booked-offer subsets; any zero or one booked offer can fail.
offers={'P':3,'Q':2,'R':2};safe=[]
for k in range(4):
 for subset in combinations(offers,k):
  guarantee=min(1+sum(offers[x] for x in subset if x!=bad) for bad in (None,*subset))
  if guarantee>=5:safe.append(subset)
ck(67,safe,[('P','Q','R')])
#68. Both inspection orders and all assignments of packing to two available tables.
finals=[]
for seq in permutations('XY'):
 t=0;release={}
 for j in seq:t+=dict(X=2,Y=4)[j];release[j]=t
 for pack_order in permutations('XY'):
  for workers in product(range(2),repeat=2):
   clocks=[0,0]
   for j,w in zip(pack_order,workers):clocks[w]=max(clocks[w],release[j])+3
   finals.append((seq,max(clocks)))
ck(68,{seq:min(t for s,t in finals if s==seq) for seq in permutations('XY')},{('X','Y'):9,('Y','X'):9})
#69 semantic; do not turn temporal coincidence into a universal cause.
#70. Process sequential replacement events before counting current destinations.
active={1:('East',1),2:('East',1),3:('West',1),4:('West',1)}
for old,new,dest,boxes in [(2,5,'West',2),(5,6,'East',2)]:
 del active[old];active[new]=(dest,boxes)
ck(70,(set(active),[(sum(d==dest for d,n in active.values()),sum(n for d,n in active.values() if d==dest)) for dest in ['East','West']]),({1,3,4,6},[(2,3),(2,2)]))
#71. All origin compositions of shipment, then all possible sales by origin.
new_left=set()
for old_sent in range(3):
 new_sent=6-old_sent
 if new_sent>6:continue
 for old_sold in range(4):
  new_sold=3-old_sold
  if old_sold<=3+old_sent and new_sold<=new_sent:new_left.add(new_sent-new_sold)
ck(71,new_left,set(range(1,7)))
#72. Existing colored stock bypasses earlier stages; compare one-slot upgrades.
def output(cut,color,pack):return min(pack,2+min(color,1+cut))
ck(72,(output(2,2,5),[output(2+(j==0),2+(j==1),5+(j==2)) for j in range(3)]),(4,[4,5,4]))
#73. Shared departure waits for both goods and truck, not summed per-item waits.
p_ready,q_ready,scheduled,actual,trip,promise=(0,40,30,50,20,60)
hypothetical=max(p_ready,q_ready,scheduled)+trip
real=max(p_ready,q_ready,actual)+trip
ck(73,(hypothetical,real,real-promise,actual-scheduled),(60,70,10,20))
#74. Enumerate all packing starts and every scheduled connection.
starts=[]
for start in range(13):
 trips=[boat+4 for car in (4,7,10) for boat in (5,8,12) if start+2<=car and car+3<=boat]
 if trips and min(trips)<=12:starts.append(start)
ck(74,max(starts),2)
#75 semantic provenance and unknown quality of an unexamined subdivision.
#76. Every assignment of five successive fills to reusable molds; no idle helps identical jobs.
best={}
for molds in range(1,6):
 finish=[]
 for assign in product(range(molds),repeat=5):
  free=[0]*molds;worker=0
  for m in assign:
   start=max(worker,free[m]);worker=start+1;free[m]=worker+2
  finish.append(max(free))
 best[molds]=min(finish)
assert best=={1:15,2:9,3:7,4:7,5:7},best
ck(76,best,{1:15,2:9,3:7,4:7,5:7})
#77. Enumerate all plans under two resource constraints and mandatory types.
plans=[(p,q,r) for p,q,r in product(range(1,6),range(1,6),range(6)) if 2*p+q+r<=5 and p+2*q+r<=5]
maxr=max(x[2] for x in plans)
ck(77,(maxr,[x for x in plans if x[2]==maxr]),(2,[(1,1,2)]))
#78. Every stage permutation, earliest completion respecting prior-stage releases.
times=[]
for sequences in product(list(permutations(range(3))),repeat=3):
 finish={};durations=(2,3,1)
 for stage,seq in enumerate(sequences):
  t=0
  for job in seq:
   t=max(t,finish.get((stage-1,job),0))+durations[stage];finish[stage,job]=t
 times.append(max(finish[2,j] for j in range(3)))
ck(78,min(times),12)
#79. Finished P does not consume new material; postpone whole orders with fewest customers.
feasible=[]
for p,q in product(range(6),repeat=2):
 need=2*max(5-p-1,0)+(5-q)
 if need<=8:feasible.append((p+q,p,q))
minimum=min(x[0] for x in feasible)
assert minimum==3 and {(p,q) for k,p,q in feasible if k==minimum}=={(3,0),(2,1)}
ck(79,(minimum,{(p,q) for k,p,q in feasible if k==minimum}),(3,{(3,0),(2,1)}))
#80. Factory output, transfer, and dispatch capacities all constrain full shipment.
plans80=[]
for made,transfer in product(range(5),range(5)):
 if transfer>made:continue
 p=made-transfer;g=3+transfer
 if p<=3 and g<=4 and p+g==7:plans80.append((transfer,made,p,g))
ck(80,min(plans80),(1,4,3,4))
#81. Returns occur at END of day, so intervals include their return date.
intervals=[(1,3),(1,4),(2,3),(3,4),(3,5),(4,5)]
active=[sum(a<=day<=b for a,b in intervals) for day in range(1,6)]
ck(81,(active,max(active)-2),([2,3,5,4,2],3))
#82. Enumerate unsplit orders into physically feasible vehicle/departure slots.
orders={'X':(3,4),'Y':(2,6),'Z':(1,4)}
def deliverable(slots):
 for alloc in product(range(len(slots)),repeat=3):
  if any(sum(orders[k][0] for k,j in zip(orders,alloc) if j==i)>cap for i,(start,cap) in enumerate(slots)):continue
  if all(slots[j][0]+2<=orders[k][1] for k,j in zip(orders,alloc)):return True
 return False
base=[(0,3),(4,3)]
ck(82,(deliverable(base),deliverable(base+[(0,1),(4,1)]),deliverable([(0,4),(4,4)])),(False,True,True))
#83. Pure-crate permutation plus an asymmetrically mixed bag; two conditions act.
solutions=[]
for p,q,r in permutations((6,5,4)):
 totals=(p+1,q+2,r+3)
 if totals[0]==totals[1] and totals[2]>=totals[0]+2:solutions.append(((p,q,r),totals))
ck(83,solutions,[((5,4,6),(6,6,9))])
#84. Every order satisfying required precedence, charging only color changes.
plans84=[]
for seq in permutations(('R1','R2','B1','B2')):
 if not seq.index('R1')<seq.index('B1')<seq.index('R2'):continue
 cost=4+2*sum(a[0]!=b[0] for a,b in zip(seq,seq[1:]));plans84.append((cost,seq))
ck(84,(min(c for c,s in plans84),{s for c,s in plans84 if c==8}),(8,{('R1','B1','B2','R2'),('R1','B2','B1','R2')}))
#85. All interleavings of original processing, scrap exchange, and small-sheet processing.
def paper_states85(original):
 start=(original,0,0,0);seen={start};stack=[start]
 while stack:
  large,small,scrap,cards=stack.pop();following=[]
  if large:following.append((large-1,small,scrap+1,cards+2))
  if small:following.append((large,small-1,scrap+1,cards+1))
  if scrap>=3:following.append((large,small+1,scrap-3,cards))
  for state in following:
   if state not in seen:seen.add(state);stack.append(state)
 return seen
maxima85={n:max(q[3] for q in paper_states85(n)) for n in range(1,11)}
ck(85,(maxima85[7],maxima85[8],min(n for n,m in maxima85.items() if m>=18),any(q[3]==18 for q in paper_states85(8))),(17,19,8,True))
#86. Alternative complete routes, inclusive choice, one failed production stage.
routes={'P':('AB','C'),'Q':('AB','AC'),'R':('AC','BC')}
ck(86,{k for k,rs in routes.items() if all(any(bad not in r for r in rs) for bad in 'ABC')},{'P'})
#87. Test order may stop on a defect or infer third defect after two good tests.
repair={'P':2,'Q':4,'R':3};worst={}
for seq in permutations('PQR'):
 worst[seq]=max(min(seq.index(bad)+1,2)+repair[bad] for bad in 'PQR')
ck(87,(min(worst.values()),{s[0] for s,t in worst.items() if t==min(worst.values())}),(5,{'Q'}))
#88. Unknown attributes, both global totals and known individual statuses.
worlds88=[]
for qgood in (0,1):
 for packed in combinations(range(3),2):
  worlds88.append((qgood,1-qgood,*(int(i in packed) for i in range(3))))
target=lambda w:(1,w[0]&w[2],w[1]&w[3],0)
@lru_cache(None)
def depth(ids):
 if len({target(worlds88[i]) for i in ids})<=1:return 0
 choices=[]
 for field in range(5):
  groups=[tuple(i for i in ids if worlds88[i][field]==v) for v in (0,1)]
  if not all(groups):continue
  choices.append(1+max(depth(g) for g in groups))
 return min(choices)
assert depth(tuple(range(6)))==2
for qvalue in (0,1):
 subgroup=[w for w in worlds88 if w[0]==qvalue]
 field=2 if qvalue else 3
 for packvalue in (0,1):assert len({target(w) for w in subgroup if w[field]==packvalue})==1
assert any(len({target(w) for w in worlds88 if w[2:4]==v})>1 for v in product((0,1),repeat=2))
ck(88,depth(tuple(range(6))),2)
#89. Single improvements affect different constraints; do not combine all three.
def one_trip(readyP,readyQ,departures,dueP,dueQ):
 return any(max(readyP,readyQ)<=d and d+2<=min(dueP,dueQ) for d in departures)
ck(89,[one_trip(2,4,(3,6),6,8),one_trip(2,4,(3,4,6),6,8),one_trip(2,3,(3,6),6,8),one_trip(2,4,(3,6),8,8)],[False,True,True,True])
#90. Packing and inspection both concern the same eight already-finished goods.
intersections90={len(set(a)&set(b)) for a,b in product(combinations(range(8),5),combinations(range(8),6))}
ck(90,intersections90,{3,4,5})
#91. Account for every physical unit, including unusable and not-yet-shipped groups.
ck(91,(3*3+3+3+3,4*3-3*3),(18,3))
#92. Load after every delivery AND compulsory empty-box pickup.
feasible=[]
for seq in permutations('AB'):
 load=3;valid=True
 for stop in seq:
  load-=dict(A=2,B=1)[stop];load+=dict(A=3,B=0)[stop]
  if load>3:valid=False
 if valid:feasible.append(seq)
ck(92,feasible,[('B','A')])
#93 semantic inspection coverage changes when new unchecked goods are added.
#94. Count all production mixes; the two parts totals alone are not independent.
plans94=[(p,q,r) for p,q,r in product(range(5),repeat=3) if p+q+r==4 and 2*p+q+3*r==8 and p+2*q==4]
ck(94,(set(plans94),[x for x in plans94 if x[0]>=1 and x[1]>=1]),({(4,0,0),(2,1,1),(0,2,2)},[(2,1,1)]))
#95. Departure data split elapsed time; both full hypotheses can fail simultaneously.
wait=10-0;travel=40-10
assert (wait,travel)==(10,30) and travel!=20 and wait!=0
ck(95,(wait,travel,travel==20,wait==0),(10,30,False,False))
#96. Integer edge flows with B->C closed; enforce conservation at both depots.
def flowmax(caps):
 best=0
 for sb,sc,bt,ct in product(*(range(c+1) for c in caps)):
  if sb==bt and sc==ct:best=max(best,bt+ct)
 return best
base=[3,3,2,4];improved=[]
for j in range(4):
 cap=base.copy();cap[j]+=1;improved.append(flowmax(cap))
ck(96,(flowmax(base),improved),(5,[5,6,6,5]))
#97. Coordinate maxima over zero/one/two repair requirements chosen after stocking.
needs={'X':(3,1),'Y':(1,3),'Z':(2,2)};worlds97=[]
for k in range(3):
 for bad in combinations(needs,k):worlds97.append(tuple(sum(needs[x][j] for x in bad) for j in range(2)))
ck(97,tuple(max(w[j] for w in worlds97) for j in range(2)),(5,5))
#98. Remove five named loose books, then fill vacancies in the same original boxes.
origin={f'{box}{i}':box for box in 'ABCD' for i in range(5)}
loose={'A0','B0','D0','D1','D2'}
remaining=set(origin)-loose
minimum=20
for fillA in combinations(remaining,5):
 afterA=remaining-set(fillA)
 for fillB in combinations(afterA,5):
  fillC=afterA-set(fillB)
  moved=len(loose)+sum(origin[x]!='A' for x in fillA)+sum(origin[x]!='B' for x in fillB)+sum(origin[x]!='C' for x in fillC)
  minimum=min(minimum,moved)
ck(98,minimum,7)
#99. Day assignments honor non-splittable B and mandatory Monday A.
plans99=[]
for b,c in product([(2,0),(0,2)],[(2,0),(1,1),(0,2)]):
 a=(3,0)
 if a[0]+b[0]+c[0]<=4 and a[1]+b[1]+c[1]<=3:plans99.append((a,b,c))
ck(99,plans99,[((3,0),(0,2),(1,1))])
#100. Receipt minus allowed lag; one completion per day excludes a tie at3.
worlds100=[(a,b,c) for a,b,c in product((6-2,6-3),(5-0,5-3),(7-4,)) if len({a,b,c})==3]
orders={''.join(x for x,t in sorted(zip('ABC',w),key=lambda z:z[1])) for w in worlds100}
assert set(worlds100)=={(4,2,3),(4,5,3)} and orders=={'BCA','CAB'}
ck(100,(set(worlds100),orders),({(4,2,3),(4,5,3)},{'BCA','CAB'}))
print(f'{len(checks)} bounded aspects passed: '+', '.join(map(str,checks)))
print('Manual-only hard: 69,75,93. Every item also needs wording/options review.')
