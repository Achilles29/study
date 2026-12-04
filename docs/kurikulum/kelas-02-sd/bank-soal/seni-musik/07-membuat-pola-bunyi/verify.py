"""Finite checks of stated rhythm-card models; these do not certify pedagogical difficulty."""
from itertools import product,permutations,combinations
from collections import deque
checks=0
def check(n,got,want):
 global checks
 assert got==want,(n,got,want)
 checks+=1

def moves(start,target,blocked=None):
 q=deque([(tuple(start),0)]);seen={tuple(start)}
 while q:
  state,d=q.popleft()
  if state==tuple(target):return d
  for i in range(len(state)):
   if not state[i] or i==blocked:continue
   for j in(i-1,i+1):
    if j<0 or j>=len(state):continue
    v=list(state);v[i]-=1;v[j]+=1;t=tuple(v)
    if t not in seen:seen.add(t);q.append((t,d+1))
 return None
check(61,{x for x in product((1,2),repeat=4)if sum(x)==6 and x[0]>x[-1]}, {(2,1,2,1),(2,2,1,1)})
check(62,[x for x in product(range(3),repeat=3)if sum(x)==3 and list(x)==sorted(x)and x[-1]>x[0]],[(0,1,2)])
check(63,sum(abs(v-1)for v in(2,0,2,1)),3)
check(64,[x for x in combinations(range(4),2)if len(set(x)&{0,1})>len(set(x)&{2,3})],[(0,1)])
check(65,[x for x in combinations(range(4),2)if x[1]-x[0]>1],[(0,2),(0,3),(1,3)])
check(66,moves((2,0,1,1),(0,1,1,2)),4)
a=(0,2,1,0);swapped=(a[1],a[0],a[3],a[2]);check(67,tuple(1 if v==0 else v for v in swapped),(2,1,1,1))
check(68,{x for x in set(permutations((0,1,1,2)))if x.index(0)not in(0,3)and x.index(2)==x.index(0)+1},{(1,0,2,1),(1,1,0,2)})
rows=[(1,1,1,1),(1,2,1,1),(2,2,0,1)]
targets=[(1,a,b,1)for a,b in product(range(3),repeat=2)if a+b==2]
cost={x:sum(abs(a-b)for row in rows for a,b in zip(row,x))for x in targets}
check(69,{x for x,v in cost.items()if v==min(cost.values())},{(1,1,1,1),(1,2,0,1)})
check(70,{0,0.5,2,2.5}&{0,1,2,3},{0,2})
check(71,[x for x in product(range(3),repeat=2)if sum(x)+4==7 and x[0]!=x[1]],[(1,2),(2,1)])
parts={'A':(2,0),'B':(1,1),'C':(0,2)}
valid=[]
for order in permutations(parts):
 seq=sum((parts[k]for k in order),())
 if seq[0]>0 and seq[-1]>0 and all(a or b for a,b in zip(seq,seq[1:])):valid.append(''.join(order))
check(73,valid,['ABC'])
s=(2,1)
for _ in range(2):s=sum(((1,1)if v==2 else(2,)for v in s),())
check(74,(s,len(s),sum(s)),((2,2,1,1),4,6))
check(75,[(sum(x),x.count(0))for x in((0,1,2,1),(1,1,1,1))],[(4,1),(4,0)])
parts={'A':(1,2),'B':(2,1),'C':(1,0)}
check(76,[''.join(o)for o in permutations(parts)if o[-1]!='A'and parts[o[-1]][-1]==0 and parts[o[o.index('A')+1]][0]==1],['BAC'])
check(77,{x for x in product((1,2),repeat=4)if sum(x)==6 and x[0]==x[1]},{(1,1,2,2),(2,2,1,1)})
check(78,[(sum(x[:3]),sum(x[3:]),x[0],x[3],x[:3]==x[3:])for x in((1,0,2,1,0,2),(1,0,2,1,2,0))],[(3,3,1,1,True),(3,3,1,1,False)])
check(79,[x for x in permutations((0,1,2))if sum(x[:2])==2 and x[2]>x[0]],[(0,2,1)])
check(80,[x for x in product(range(3),repeat=2)if sum(x)==2 and x[0]!=x[1]],[(0,2),(2,0)])
check(81,len([x for x in permutations((0,1,2))if x[-1]!=2]),4)
s=(1,2,0)
for _ in range(3):s=tuple((v+1)%3 for v in s)
check(82,s,(1,2,0))
possible=[(1,2,0,1),(1,0,2,1),(2,1,0,1)];possible=[x for x in possible if x[0]==1]
check(83,{(x[1],x.index(0)+1)for x in possible},{(2,3),(0,2)})
check(84,[sum(x[::-1][:2])for x in((1,2,1,0),(1,1,2,0))],[1,2])
check(85,[i+1 for i in range(4)if moves((0,2,0,2),(1,1,1,1),i)is None],[2,4])
check(86,len([x for x in permutations('TH0')if x.index('T')<x.index('H')]),3)
decoded=[''.join(legend[s]for s in signs)for legend,signs in [({'L':'T','G':'H'},'LGL'),({'B':'T','K':'H'},'KBK'),({'B':'H','K':'T'},'KBK')]]
check(87,decoded,['THT','HTH','THT'])
check(88,[x for x in combinations((2,3,4),2)if x[1]-x[0]>1],[(2,4)])
check(89,[x for x in product('AB',repeat=3)if 'A'in x and'B'in x and sum(3 if k=='A'else 1 for k in x)==7],[('A','A','B'),('A','B','A'),('B','A','A')])
check(90,[x for x in product(range(2),repeat=5)if sum(x)==3 and(x.index(1)+1)<5 and [i for i,v in enumerate(x)if v][1]-[i for i,v in enumerate(x)if v][0]==1 and [i for i,v in enumerate(x)if v][2]-[i for i,v in enumerate(x)if v][1]>1],[(0,1,1,0,1),(1,1,0,0,1),(1,1,0,1,0)])
a=(2,0,1,1);p=a[-1:]+a[:-1];q=a[-2:]+a[:-2];check(91,[i+1 for i,(v,w)in enumerate(zip(p,q))if v==w==1],[1])
check(92,[(int(a!=b),int(a!=a))for a,b in((0,1),(1,0))],[(1,0),(1,0)])
xs=[x for x in product((1,2),repeat=6)if sum(x)==9 and x[0]==x[5]and x[1]!=x[4]]
check(93,{(x[2],x[3])for x in xs},{(1,1),(2,2)})
check(94,len([x for x in product(range(3),repeat=4)if sum(x)==4 and x.count(0)==1 and x.count(2)==1 and x.index(2)+1==x.index(0)]),3)
check(95,{x.count('C')for x in product('CT',repeat=4)if 2*x.count('C')==2*x.count('T')==4},{2})
check(96,{x for x in product((0,2),repeat=4)if sum(x)==4 and x!=x[::-1]and all(a or b for a,b in zip(x,x[1:]))},{(0,2,0,2),(2,0,2,0)})
check(97,[i+1 for i in range(4)if i!=1 and abs(i-1)>1],[4])
parts={'A':(1,0),'B':(1,2),'C':(2,1)}
check(98,[''.join(o)for o in permutations(parts)if sum(parts[o[0]])<sum(parts[o[-1]])and parts[o[1]][-1]==parts[o[2]][0]==2],['ABC'])
a=[2,1,0,1];qp=a.copy();qp[0]+=1;qp[0],qp[2]=qp[2],qp[0];pq=a.copy();pq[0],pq[2]=pq[2],pq[0];pq[0]+=1
check(99,(qp,pq),([0,1,3,1],[1,1,2,1]))
check(100,[x for x in product(range(3),repeat=4)if x[0]==0 and sum(x)==6 and sum(x[:2])==sum(x[2:])],[])
print(f'{checks}/{checks} finite model checks passed')
