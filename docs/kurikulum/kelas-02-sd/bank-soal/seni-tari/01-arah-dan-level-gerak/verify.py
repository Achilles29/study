"""Model terbatas untuk kartu latihan; bukan pengganti kurasi bahasa."""
from itertools import product,permutations,combinations
checks=[]
def check(n,actual,expected):
 assert actual==expected,(n,actual,expected)
 checks.append(n)
check(62,[''.join(x) for x in product('RT',repeat=4) if x[0]=='R' and x[-1]=='T' and x.count('R')==2 and sum(a!=b for a,b in zip(x,x[1:]))==1],['RRTT'])
x=[p for p in permutations(range(3)) if p[0]!=2 and p[1]<p[2]]
check(66,(len(x),{p[1] for p in x}),(2,{0,1}))
check(75,sorted(''.join(x) for x in set(permutations('RRTT')) if x[0]==x[-1] and sum(a!=b for a,b in zip(x,x[1:]))==2),['RTTR','TRRT'])
check(77,[p for p in product(range(3),repeat=5) if p[0]==0 and p[-1]==2 and all(abs(a-b)==1 for a,b in zip(p,p[1:]))],[(0,1,0,1,2),(0,1,2,1,2)])
seq=[(2,3,2,2),(2,2,3,2),(2,3,3,2)]
check(79,[idx for idx in [(1,),(2,),(1,2)] if len({tuple(p[i] for i in idx) for p in seq})==3],[(1,2)])
valid=[p for p in permutations(range(3)) if sum([p[0]!=0,p[1]<p[0],p[2]==2])==2]
check(81,(len(valid),{p[0] for p in valid}),(2,{2}))
check(87,[p for p in permutations(range(3)) if p[0]<p[1] and p[2]!=0 and p[1]!=2],[(0,1,2)])
check(89,[d for d in range(4) if sum([d==0,d==1,d!=0])==2],[1])
v=[1,-1,1,2,-1]
check(91,[tuple(i+1 for i in p) for p in combinations(range(5),2) if sum(x for i,x in enumerate(v) if i not in p)%4==0],[(1,3),(2,5)])
check(92,[p for p in permutations(range(4)) if p[0]==0 and p[-1]==3 and all((a-b)%4 in (1,3) for a,b in zip(p,p[1:]))],[(0,1,2,3)])
edge={'A':(0,1),'B':(1,2),'C':(2,1),'D':(1,0)}
paths=[]
for p in permutations('ABCD'):
 state=1
 for t in p:
  if edge[t][0]!=state:break
  state=edge[t][1]
 else:
  if state==1:paths.append(''.join(p))
check(94,paths,['BCDA','DABC'])
# For missing instruction, simulate position and direction, treating omitted card as idle.
outs={}
for omitted in 'PQR':
 pos=3;direction=1
 for t in 'PQR':
  if t==omitted:continue
  if t=='Q':direction*=-1
  else:pos+=direction
 outs[omitted]=(pos,direction)
check(98,[k for k,v in outs.items() if v==(4,-1)],['R'])
# Same-side body vs room rule: front's body-right is room-right, rear's body-right is room-left.
observed=(1,1,-1);fronts=(1,-1,-1)
check(99,{rule:tuple(i for i,(o,p) in enumerate(zip(observed,pred),1) if o!=p) for rule,pred in [('body',fronts),('room',(1,1,1))]},{'body':(2,),'room':(3,)})
def run(seq):
 s=0
 for t in seq:
  if t=='A':s={0:1,1:0,2:2}[s]
  else:s={0:0,1:2,2:1}[s]
 return s
check(100,[x for x in product('AB',repeat=2) if run(x)==2],[('A','B')])
moves={'F':(0,1),'B':(0,-1),'K':(-1,0),'N':(1,0)}
valid=[]
for p in permutations('FBKN'):
 x=y=0;ok=True
 for i,t in enumerate(p,1):
  dx,dy=moves[t];x+=dx;y+=dy
  if i<4 and (x,y)==(0,0):ok=False
 if ok and (x,y)==(0,0):valid.append(p)
check(95,len(valid),16)
print(f'{len(checks)} finite checks passed; items '+','.join(map(str,checks)))
