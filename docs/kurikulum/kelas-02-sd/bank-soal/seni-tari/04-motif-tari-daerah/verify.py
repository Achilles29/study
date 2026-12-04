"""Finite checks for explicit classroom models; no cultural identity inferred from code."""
from itertools import combinations,permutations,product,groupby
from collections import deque,Counter
checks=[]
def check(n,a,b):
 assert a==b,(n,a,b)
 checks.append(n)
# Each named group receives a pair; each title appears on exactly two groups.
pairs=list(combinations('PMG',2));valid=[]
for p in product(pairs,repeat=3):
 if Counter(x for pair in p for x in pair)!=Counter({'P':2,'M':2,'G':2}):continue
 if 'P' in p[0] and 'M' in p[1]:valid.append(p)
check(61,(len(valid),all('G' in p[2] for p in valid)),(3,False))
seq={'A':'OTW','B':'OWT','C':'WTO'};target='TOW'
check(64,[k for k,s in seq.items() if target in s*3],['B','C'])
check(65,[''.join(p) for p in permutations(seq) if seq[p[0]][0]=='O' and all(seq[a][-1]==seq[b][0] for a,b in zip(p,p[1:]))],['ACB'])
interval={'A':set(range(1,5)),'B':set(range(3,7)),'C':set(range(5,9)),'D':{4,5}}
edges=[(a,b) for a,b in combinations(interval,2) if interval[a]&interval[b]]
colours=min(k for k in range(1,5) if any(all(c['ABCD'.index(a)]!=c['ABCD'.index(b)] for a,b in edges) for c in product(range(k),repeat=4)))
check(68,2*colours,6)
# Rotate first symbol to back, or reverse; BFS over the entire six-word orbit.
q=deque([('OTW','')]);seen={'OTW'};found=[]
while q:
 s,path=q.popleft()
 if s=='OWT':found.append(path);break
 for label,nxt in [('L',s[1:]+s[:1]),('V',s[::-1])]:
  if nxt not in seen:seen.add(nxt);q.append((nxt,path+label))
check(71,found,['LV'])
s='RRL';s=''.join({'R':'L','L':'R'}[x] for x in s);s='R'+s;i=s.rindex('L');s=s[:i]+s[i+1:]
check(73,s,'RLR')
# Explore complete finite state graphs, rather than assuming many repetitions prove impossibility.
def head_hand(allow_skip):
 initial=(0,0,False);dist={initial:0};q=deque([initial])
 while q:
  facing,hand,used=q.popleft();d=dist[(facing,hand,used)]
  if facing==0 and hand==1:return d
  candidates=[((facing+1)%4,1-hand,used)]
  if allow_skip and not used:candidates.append(((facing+1)%4,hand,True))
  for v in candidates:
   if v not in dist:dist[v]=d+1;q.append(v)
 return None
check(85,(head_hand(False),head_hand(True)),(None,4))
P='OOTW';Q='OTTW';check(86,(Q in {P,P[::-1]},sum(a!=b for a,b in zip(P,Q))),(False,1))
check(92,[''.join(p) for p in permutations('XYZ') if p.index('X')<p.index('Z') and p[0]!='Y'],['XYZ','XZY'])
check(93,sorted(''.join(p) for p in product('ABC',repeat=4) if set(p)==set('ABC') and p[-1]=='C' and all(a!=b for a,b in zip(p,p[1:]))),['ABAC','ACBC','BABC','BCAC','CABC','CBAC'])
choices={'P':(('P1',3),('P2',4)),'M':(('M1',2),('M2',4)),'G':(('G1',3),('G2',5))}
check(94,[tuple(x[0] for x in p) for p in product(*choices.values()) if sum(x[1] for x in p)==10],[('P1','M1','G2'),('P1','M2','G1')])
parts={'P':'OOT','Q':'TWW','R':'WO'}
def collapse(order):return ''.join(k for k,g in groupby(''.join(parts[x] for x in order)))
check(95,(collapse('PQR'),collapse('QPR')),('OTWO','TWOTWO'))
# A balanced six-card witness and all seven-card assignments.
check(96,(max(Counter('PPMMGG').values()),min(max(Counter(p).values()) for p in product('PMG',repeat=7))),(2,3))
pairs3=list(combinations(range(3),2));totals=[]
for n in range(1,4):
 count=0
 for schedule in product(pairs3,repeat=n):
  state=[1,2,4]
  for a,b in schedule:state[a]=state[b]=state[a]|state[b]
  count+=state==[7,7,7]
 totals.append(count)
check(97,totals,[0,0,12])
people=set(range(8));cases=set()
for a in map(set,combinations(people,5)):
 for b in map(set,combinations(people,4)):
  if len(people-(a|b))==2:cases.add((len(a&b),len(a-b)))
check(98,cases,{(3,2)})
# Integer non-preemptive jobs, any worker may take a job, capacity is two.
jobs={'P':1,'R':2,'S':2,'T':1};timings=[]
for starts in product(range(1,6),repeat=4):
 start=dict(zip(jobs,starts));end={x:start[x]+jobs[x]-1 for x in jobs}
 if not(start['R']>end['P'] and start['S']>end['P'] and start['T']>max(end['R'],end['S'])):continue
 if any(sum(start[x]<=t<=end[x] for x in jobs)>2 for t in range(1,8)):continue
 timings.append((max(end.values()),start))
best=min(t for t,s in timings);check(99,(best,[(s['P'],s['R'],s['S'],s['T']) for t,s in timings if t==best]),(4,[(1,2,2,4)]))
# Titles were G/M/P, province labels imply M/P/G.
worlds=[p for p in permutations('PMG') if all(a!=b for a,b in zip(p,'GMP'))]
check(100,({sum(a==b for a,b in zip(p,'MPG')) for p in worlds},len(worlds)),({0,3},2))
print(f'{len(checks)} finite checks passed; items '+','.join(map(str,checks)))
