"""Finite checks of stated timing/card models, not semantic certification."""
from itertools import permutations, product, combinations
from collections import deque
checks=[]
def check(n,a,b):
 assert a==b,(n,a,b)
 checks.append(n)
check(63,[p for p in product((2,3),repeat=3) if sum(p)==8],[(2,3,3),(3,2,3),(3,3,2)])
check(69,[p for p in product(range(3),repeat=2) if sum(p)==2],[(0,2),(1,1),(2,0)])
# All integer starts with end <=8; each body-part cannot execute two gestures at once.
schedules=[]
for a,b,c in product(range(1,9),repeat=3):
 A=set(range(a,a+2));B=set(range(b,b+3));C=set(range(c,c+4))
 if not(A&B or B&C) and A|B|C==set(range(1,9)):schedules.append((a,b,c))
check(72,schedules,[(1,6,2),(4,1,5),(4,6,1),(7,1,4)])
check(74,(len(set(range(1,3))&set(range(2,5))),len(set(range(1,3))|set(range(2,5)))),(1,4))
check(78,[(a,b) for a,b in product((1,2),(3,4)) if not(set(range(a,a+3))&set(range(b,b+3))) and max(a+2,b+2)<=6],[(1,4)])
check(80,[t+s for t in (0,2,4,6) for s in (0,1)],list(range(8)))
check(81,len([p for p in permutations((1,2,3)) if p[0]+1==3]),2)
base='BTBT';res=[]
for i in range(1,4):
 s=base[:i]+'D'+base[i:]
 if i!=2:res.append(s)
check(84,res,['BDTBT','BTBDT'])
P={1,2}
check(85,[(r,q) for r,q in product(range(1,7),repeat=2) if q>2 and len(P&set(range(r,r+2)))==1 and len(set(range(q,q+2))&set(range(r,r+2)))==1],[(2,3)])
record='BHTBHTD';complete='BHTDBHTD'
check(86,[i+1 for i in range(8) if complete[:i]+complete[i+1:]==record],[4])
check(88,[(x,y) for x,y in product(range(1,9),repeat=2) if 2*x+y==8 and x+y==5],[(3,2)])
valid=[]
for p in permutations('ABC'):
 for gap in (1,2):
  t=1;start={}
  for i,name in enumerate(p):
   if i==gap:t+=1
   start[name]=t;t+={'A':1,'B':2,'C':3}[name]
  if start['C']==4:valid.append((p,gap))
check(91,valid,[(('B','C','A'),1)])
check(92,[p for p in product((1,3),repeat=4) if sum(p)==8 and all(not(a==b==3) for a,b in zip(p,p[1:]))],[(1,3,1,3),(3,1,1,3),(3,1,3,1)])
check(93,[''.join(p) for p in permutations('ABC') if p.index('B')>0 and p.index('C')<p.index('A')],['CAB','CBA'])
safe=[]
for p in set(permutations('BBBTTT')):
 balance=0
 for x in p:
  balance+=1 if x=='B' else -1
  if balance<0:break
 else:safe.append(''.join(p))
check(95,sorted(safe),['BBBTTT','BBTBTT','BBTTBT','BTBBTT','BTBTBT'])
# Unit-cost insertion/deletion model; swapping is not an operation.
q=deque([('ACB',0)]);seen={'ACB'};answer=None
while q:
 s,d=q.popleft()
 if s=='ABC':answer=d;break
 if d>=2:continue
 nxt={s[:i]+s[i+1:] for i in range(len(s))}
 nxt|={s[:i]+c+s[i:] for i in range(len(s)+1) for c in 'ABC'}
 for z in nxt-seen:seen.add(z);q.append((z,d+1))
check(97,answer,2)
check(100,min(set(range(3,31,3))&set(range(5,31,4))),9)
print(f'{len(checks)} finite checks passed; items '+','.join(map(str,checks)))
