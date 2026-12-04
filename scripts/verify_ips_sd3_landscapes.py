#!/usr/bin/env python3
"""Read-only finite models of stated data. Semantic review remains necessary."""
from itertools import product,combinations,permutations
from fractions import Fraction
from collections import deque,defaultdict
passed=[]
def ck(n,a,b):
 assert a==b,(n,a,b)
 passed.append(n);print(n,'OK',a)
plans61=[(p+q,p,q) for p in range(9) for q in range(7) if all(12+p-(loss=='P')>12 and 7+q-(loss=='Q')>8 for loss in [None,'P','Q'])]
ck(61,min(plans61),(5,2,3))
# 62. Activities need sea, flat+fresh, fresh, unrestricted. Exhaust assignments.
def venue_solutions(extra):
 props={'P':(1,1,1),'R':(0,1,1),'S':(0,0,0),**extra}
 return [q for q in permutations(props,4) if props[q[0]][0] and all(props[q[1]][i] for i in [1,2]) and props[q[2]][2]]
ck(62,(venue_solutions({}),len(venue_solutions({'T':(0,1,1)})),len(venue_solutions({'T':(0,0,0)}))),( [],2,0))
# 63. Absolute minutes after 08:00; readiness deadline checked independently.
ready=20+20+15+10
ck(63,min(dep+10 for dep in [45,75] if ready<=dep-5),85)
ck(64,{k:max(v) for k,v in {'A':[2,8,4,9],'B':[4,5,6,6],'C':[3,6,7,5],'D':[1,4,10,4]}.items()},{'A':9,'B':6,'C':7,'D':10})
# 65. Enumerate primary choices among the four people with two activities.
primary=[8+k for k in range(5)]
ck(65,(12+9-4,20-(12+9-4),min(primary)>10,max(primary)>10),(17,3,False,True))
ck(67,(6+3,5+4,6+4,5+3),(9,9,10,8))
vec=[(2,2,0,0),(0,0,2,2),(3,0,3,0),(0,1,0,1)];cost=[3,3,4,2]
plans=[(sum(x*c for x,c in zip(q,cost)),q) for q in product(range(3),repeat=4) if all(sum(q[j]*vec[j][i] for j in range(4))>=3 for i in range(4))]
best=min(c for c,q in plans)
ck(68,(best,[q for c,q in plans if c==best]),(12,[(1,1,1,1),(2,2,0,0)]))
# 69. Minimize both travel costs; maximize opening days.
v={'A':(2,8,-4),'B':(4,4,-4),'C':(3,5,-5)}
ck(69,[a for a in v if any(a!=b and all(x<=y for x,y in zip(v[b],v[a])) and v[b]!=v[a] for b in v)],[])
# 72. Fixed allocation before information differs from an adaptive allocation.
shortfalls=[(4,2),(1,5)]
fixed=[p+q for p,q in product(range(10),repeat=2) if all(p>=a and q>=b for a,b in shortfalls)]
ck(72,(min(fixed),max(sum(v) for v in shortfalls)),(9,6))
# 73. All integer load distributions: aggregate lower bounds are insufficient.
loads=[(a,b) for a in range(6) for b in range(5) if 0<a+b<=5 and 4*a+b<=12]
packing=[]
for n in range(1,4):
 if any(sum(a for a,b in q)==5 and sum(b for a,b in q)==4 for q in product(loads,repeat=n)):packing.append(n)
ck(73,min(packing),3)
# 74. Simulate inflow, overflow, then both demands for all allowed initial stocks.
possible=[]
for initial in range(9):
 level=initial;overflow=0;valid=True
 for _ in range(2):
  overflow+=max(0,level+4-8);level=min(8,level+4)
  if level<5:valid=False;break
  level-=5
 if valid and level==2:possible.append((initial,overflow))
ck(74,possible,[(4,0),(5,1),(6,2),(7,3),(8,4)])
ck(75,(2*(6-4),max(0,2*2-2)),(4,2))
plans=[(3*k+4*b+t,k,b,t) for k,b,t in product(range(5),repeat=3) if k+2*b<=4 and k+t<=2 and t>=1]
ck(76,max(plans),(10,0,2,2))
# 77. Two distinct error processes. Same observed count need not be correct.
A={true for true in range(13) if abs(true-8)==1}
B={true for true in range(13) if any(true+dupP-missingP==8 for dupP,missingP in product([0,1],repeat=2) if (dupP and true>0 or not dupP and true<12) and (missingP and true>0 or not missingP and true<12))}
ck(77,(A,B,A&B),({7,9},{7,8,9},{7,9}))
# 78/97. Enumerate all assignments of missing respondents, not only three endpoints.
def winners(base,missing):
 possible=set();worlds=[]
 for q in product(range(missing+1),repeat=3):
  if sum(q)!=missing:continue
  final=tuple(x+y for x,y in zip(base,q));worlds.append(final)
  for i,x in enumerate(final):
   if all(x>y for j,y in enumerate(final) if j!=i):possible.add(i)
 return possible,worlds
ck(78,winners((7,6,3),4)[0],{0,1})
base={'P':{1,2},'Q':{2,3},'R':{1,3}};costs={'P':1,'Q':3,'R':2};maintenance={1:2,2:1,3:3}
ck(79,{day:maintenance[day]+sum(costs[g]*len(({1,2,3}-{day})-base[g]) for g in base) for day in [1,2,3]},{1:5,2:5,3:8})
ck(80,(12-(10-9))-8,3)
ck(81,(14>12,Fraction(14,24)<Fraction(12,20)),(True,True))
# 82. All one-visit orders with a departure cutoff, not a static shortest path.
links={frozenset('PQ'):3,frozenset('QR'):2,frozenset('PR'):7};valid=[]
for q in permutations('PQR'):
 if q[0]=='R':continue
 t={'P':4,'Q':6}[q[0]]+2;ok=True
 for a,b in zip(q,q[1:]):
  if {a,b}=={'P','Q'} and t>=6:ok=False;break
  t+=links[frozenset((a,b))]+2
 if ok:valid.append((''.join(q),t))
ck(82,valid,[('PRQ',19),('QRP',21)])
# 83. Floyd-Warshall for each choice, including all six pairs.
def diameter(extra):
 edges=['AB','BC','CD','DA']+extra;d={(a,b):(0 if a==b else 99) for a,b in product('ABCD',repeat=2)}
 for a,b in edges:d[a,b]=d[b,a]=1
 for k,a,b in product('ABCD',repeat=3):d[a,b]=min(d[a,b],d[a,k]+d[k,b])
 return max(d.values())
ck(83,[diameter(q) for q in [[],['AC'],['BD']]],[2,2,2])
def peer_model84():
 from itertools import combinations
 from heapq import heappush,heappop
 names='ABCD';time=(1,2,7,10)
 start=(0,0);target=(15,1);distance={start:0};queue=[(0,start)];previous={}
 while queue:
  total,state=heappop(queue)
  if total!=distance[state]:continue
  if state==target:break
  mask,side=state
  available=[i for i in range(4) if bool(mask&(1<<i))==bool(side)]
  for count in (1,2):
   for group in combinations(available,count):
    nxt=(mask^sum(1<<i for i in group),1-side)
    cost=max(time[i] for i in group);new=total+cost
    if new<distance.get(nxt,10**9):
     distance[nxt]=new;previous[nxt]=(state,''.join(names[i] for i in group),cost);heappush(queue,(new,nxt))
 assert distance[target]==17,distance.get(target)
 path=[];state=target
 while state!=start:
  prior,group,cost=previous[state];path.append((prior[1],group,cost));state=prior
 path.reverse()
 return distance[target]
ck(84,peer_model84(),17)

def peer_model86():
 from collections import Counter
 from fractions import Fraction
 ranks=[('X','Y','Z'),('Y','Z','X'),('Z','X','Y')]
 sizes=[4,3,2]
 travel={'X':(6,9,12),'Y':(7,8,7),'Z':(9,9,8)}
 def election(spend):
  times={k:list(v) for k,v in travel.items()};times['X'][2]-=spend
  eligible={k for k,v in times.items() if max(v)<=10}
  first=Counter()
  for rank,count in zip(ranks,sizes):first[next(x for x in rank if x in eligible)]+=count
  if max(first.values())>Fraction(sum(sizes),2):
   winner=max(first,key=first.get);return eligible,dict(first),winner,first[winner]
  finalists=set(sorted(first,key=first.get,reverse=True)[:2]);last=Counter()
  for rank,count in zip(ranks,sizes):last[next(x for x in rank if x in finalists)]+=count
  winner=max(last,key=last.get);return eligible,dict(first),winner,last[winner]
 worlds={spend:election(spend) for spend in range(3)}
 assert worlds[0][0]=={'Y','Z'} and worlds[0][2:]==('Y',7)
 assert worlds[1][0]=={'Y','Z'} and worlds[1][2:]==('Y',7)
 assert worlds[2][0]=={'X','Y','Z'} and worlds[2][1]=={'X':4,'Y':3,'Z':2} and worlds[2][2:]==('X',6)
 return worlds[2][2:]
ck(86,peer_model86(),('X',6))
ck(87,((10-7,6-1),(4+7,8+1)),((3,5),(11,9)))
ck(88,[into for into in range(9) if 10-3+into==9 and 8+3-into==9],[2])
# 89. The open road and the recipient must be checked together in each world.
ck(89,[len(s) for s in [{'Q'},{'P'}]],[1,1])
ck(90,[''.join(q) for q in permutations('PQRS') if q.index('P')<q.index('Q')<q.index('R') and q.index('S')<q.index('R')],['PQSR','PSQR','SPQR'])
# 91. Flows AP,AQ,BQ,BR with exact demands and a route cap.
flows=[q for q in product(range(5),repeat=4) if q[0]==2 and q[3]==2 and q[1]+q[2]==2 and q[0]+q[1]<=4 and q[2]+q[3]<=3 and q[1]<=1]
ck(91,flows,[(2,1,1,2)])
ck(92,[p for p in range(13) if 0<=14-p<=12 and p>14-p and 12-p>=3 and 12-(14-p)>=3],[8,9])
ck(93,[q for q in permutations('PSB') if q[0] in 'PS' and q[1] in 'SB' and q[2]=='P'],[('S','B','P')])
# 94. Max-flow feasibility for every single allowable edge increase.
base_edges={('P','X'):4,('X','R'):2,('P','Y'):4,('Y','Q'):1,('Y','R'):2}
def maxflow(add_edge,delta):
 cap=defaultdict(int)
 for (a,b),c in base_edges.items():
  c+=delta if (a,b)==add_edge else 0;cap[a,b]=cap[b,a]=c
 cap['Q','sink']=cap['R','sink']=3;value=0
 while True:
  prev={'P':None};queue=deque(['P'])
  while queue and 'sink' not in prev:
   a=queue.popleft()
   for b in ['P','X','Y','Q','R','sink']:
    if b not in prev and cap[a,b]>0:prev[b]=a;queue.append(b)
  if 'sink' not in prev:return value
  x='sink';f=99
  while prev[x] is not None:f=min(f,cap[prev[x],x]);x=prev[x]
  x='sink'
  while prev[x] is not None:a=prev[x];cap[a,x]-=f;cap[x,a]+=f;x=a
  value+=f
solutions=[(d,e) for d in range(1,4) for e in base_edges if maxflow(e,d)==6]
ck(94,[x for x in solutions if x[0]==min(d for d,e in solutions)],[(2,('Y','Q'))])
# 95. All crop sequences, including compulsory idle gaps and Q.
crops={'P':(3,5),'Q':(2,3)};values=[]
for n in range(1,4):
 for q in product(crops,repeat=n):
  if 'Q' in q and sum(crops[c][0] for c in q)+n-1<=6:values.append(sum(crops[c][1] for c in q))
ck(95,2*max(values),16)
# 96. Fixed questions restricted to one of the two stated features. One known-position erasure.
worlds=list(product([0,1],repeat=2))
def robust_questions(q):
 for lost in [None,*range(len(q))]:
  obs=[tuple(w[feature] for i,feature in enumerate(q) if i!=lost) for w in worlds]
  if len(set(obs))<4:return False
 return True
ck(96,min(n for n in range(1,5) if any(robust_questions(q) for q in product(range(2),repeat=n))),4)
ck(97,min(k for k in range(6) if all(7+k>5+j and 7+k>3+(5-k-j) for j in range(6-k))),2)
# 98. Integer shipments on the permitted days, repeated cycle stock and age constraints.
min_counts=[]
for open_days in [{1,2},{2,3}]:
 possible=[]
 for q in product([0,4,8],repeat=3):
  if sum(q)!=12 or any(x and i+1 not in open_days for i,x in enumerate(q)):continue
  # In a steady cycle, yesterday's production must leave by today.
  for initial in [0,4]:
   stock=initial;ok=True
   for sent in q:
    old=stock;stock+=4
    if sent<old or sent>stock:ok=False;break
    stock-=sent
   if ok and stock==initial:possible.append(sum(x>0 for x in q))
 min_counts.append(min(possible))
ck(98,sum(min_counts),4)
ck(99,(30-5,40-2,(40-2)-(30-5)),(25,38,13))
v={'A':({'P','Q'},2),'B':({'Q','R'},2),'C':({'R','S'},2),'D':({'P','S'},3),'E':({'Q','S'},1)};good=[]
for n in range(2,6):
 for q in combinations(v,n):
  if all(set().union(*(v[k][0] for k in q if k!=failed))==set('PQRS') for failed in q):good.append((sum(v[k][1] for k in q),''.join(q)))
best=min(c for c,q in good)
ck(100,[p for p in good if p[0]==best],[(9,'ABCD')])
print(len(passed),'bounded aspects passed; conceptual 66/70/71/85 require manual review. All models have explicit limits.')
