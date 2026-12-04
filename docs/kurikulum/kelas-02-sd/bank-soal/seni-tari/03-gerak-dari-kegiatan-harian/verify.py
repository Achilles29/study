"""Finite models for fictional gesture cards, not validation of artistic meaning."""
from itertools import combinations,permutations,product
checks=[]
def check(n,a,b):
 assert a==b,(n,a,b)
 checks.append(n)
parts={'P':{'open','close'},'Q':{'put','tidy'},'R':{'open','tidy'},'S':{'put','close'}}
check(62,[p for p in combinations(parts,2) if len(parts[p[0]]|parts[p[1]])==4],[('P','Q'),('R','S')])
check(63,[''.join(p) for p in permutations('ABCD') if p.index('A')<p.index('B')<p.index('C') and p.index('A')<p.index('D')],['ABCD','ABDC','ADBC'])
sets=list(map(set,combinations(range(8),5)))
possible={(len(a&b),len(a|b)) for a in sets for b in sets}
check(68,(min(x for x,y in possible),any(y==8 for x,y in possible)),(2,True))
check(69,[''.join(p) for p in permutations('ABCD') if p.index('A')<p.index('B')<min(p.index('C'),p.index('D'))],['ABCD','ABDC'])
results=[]
for p in set(permutations('MMT')):
 s=['M']+list(p);last=max(i for i,c in enumerate(s) if c=='M');s[last]='T';results.append(''.join(s))
check(71,({(s.count('M'),s.count('T')) for s in results},len(set(results))),({(2,2)},2))
traits={'P':('sweep','wide','fast'),'Q':('sweep','narrow','slow'),'R':('hang','wide','slow'),'S':('hang','narrow','fast')}
check(77,[p for p in combinations(traits,2) if all(traits[p[0]][i]!=traits[p[1]][i] for i in range(3))],[])
allowed=[set('RB'),set('BS'),set('R')]
check(79,[p for p in permutations('RBS') if all(v in a for v,a in zip(p,allowed))],[('B','S','R')])
check(81,[''.join(p) for p in set(permutations('ABCDD')) if p.index('A')<p.index('B')<p.index('C') and [i for i,c in enumerate(p) if c=='D'][0] in range(p.index('B')+1,p.index('C')) and [i for i,c in enumerate(p) if c=='D'][1]>p.index('C')],['ABDCD'])
check(87,[(m,n) for m,n in product(range(4),repeat=2) if m+n==3 and m+2*n==5 and 2*m+n==4],[(1,2)])
acts={'P':set('AB'),'Q':set('BC'),'R':set('AC')};cost={'P':2,'Q':2,'R':3}
valid=[(sum(cost[x] for x in p),p) for p in combinations(acts,2) if set.union(*(acts[x] for x in p))==set('ABC') and sum('B' in acts[x] for x in p)==1]
check(90,valid,[(5,('P','R')),(5,('Q','R'))])
duration={'P':2,'Q':3,'R':2,'S':1}
schedules=[p for p in permutations('PQRS') if p[-1]=='S' and abs(p.index('P')-p.index('R'))==2]
check(94,(len(schedules),{1+sum(duration[x] for x in p[:p.index('Q')]) for p in schedules}),(2,{3}))
check(96,[''.join(p) for p in permutations('ABCD') if p[-1]=='D' and p.index('A')<p.index('B') and p[-2]!='C'],['ACBD','CABD'])
valid=[]
for p in permutations('ABCD',3):
 if 'B' in p and ('A' not in p or p.index('A')>p.index('B')):continue
 if 'C' in p and ('B' not in p or p.index('B')>p.index('C')):continue
 valid.append(''.join(p))
check(98,sorted(valid),['ABC','ABD','ADB','DAB'])
cue={'P':set('M'),'Q':set('J'),'R':set('MJ'),'S':set('M')}
robust=[]
for n in range(1,5):
 for p in combinations(cue,n):
  if all(set().union(*(cue[x] for x in p if x!=lost))==set('MJ') for lost in p):robust.append(p)
best=min(map(len,robust));check(99,(best,[p for p in robust if len(p)==best]),(3,[('P','Q','R'),('Q','R','S')]))
check(100,[''.join(p) for p in permutations('ABCDE') if ''.join(p).find('ABC')>=0 and p.index('D')<p.index('E')],['ABCDE','DABCE','DEABC'])
print(f'{len(checks)} finite checks passed; items '+','.join(map(str,checks)))
