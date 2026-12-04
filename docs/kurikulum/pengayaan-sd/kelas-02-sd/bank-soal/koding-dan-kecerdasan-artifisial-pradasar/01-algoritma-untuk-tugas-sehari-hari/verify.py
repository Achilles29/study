"""Ten targeted finite checks; all other prose is reviewed by reading, not certified here."""
from itertools import permutations,product
checks=[]
def ok(n,v):
 assert v,n
 checks.append(n)
ok(54,[x for x in ['QPR','PRQ','PQR','RPQ']if x.index('P')>x.index('Q')]==['QPR'])
def route(start,commands):
 r,c=divmod(start-1,3);places=[start]
 for command in commands:
  dr,dc={'U':(-1,0),'R':(0,1),'L':(0,-1),'D':(1,0)}[command];r+=dr;c+=dc
  if not(0<=r<3 and 0<=c<3):return None
  places.append(r*3+c+1)
 return places
choices=['URUR','RRUU','UURR','RULU'];ok(61,[x for x in choices if (z:=route(7,x))and z[-1]==3 and 5 in z]==['URUR'])
stack=['B','R','Y'];top=stack.pop();stack.insert(0,top);ok(64,stack==['Y','B','R'])
worlds=[x for x in permutations('RBY',2)if (['R']+list(x))[:-1]==['R','B']];ok(69,set(worlds)=={('B','R'),('B','Y')})
paths=[route(7,x)for x in set(permutations('UURR'))];paths=[x for x in paths if x and x[-1]==3 and 5 not in x];ok(72,{tuple(x)for x in paths}=={(7,4,1,2,3),(7,8,9,6,3)})
orders=[x for x in permutations('PQRS')if x.index('P')<x.index('Q')<x.index('R')and x.index('S')<x.index('R')];ok(82,set(orders)=={tuple('PQSR'),tuple('PSQR'),tuple('SPQR')})
cards=list(product(['circle','triangle'],['red','blue']));answers=[(shape=='circle',color=='blue')for shape,color in cards];ok(91,len(set(answers))==4 and 2**1<4<=2**2)
endings=[]
for a in range(7):
 for moves in product([-1,1],repeat=4):
  aa=a;bb=6-a;valid=True
  for direction in moves:
   aa+=direction;bb-=direction
   if min(aa,bb)<0:valid=False;break
  if valid:endings.append(aa+bb)
ok(95,set(endings)=={6})
orders=[x for x in permutations('PQRS')if x[0]=='R'and x.index('Q')==x.index('P')+1 and x[0]!='S'];ok(97,set(orders)=={tuple('RPQS'),tuple('RSPQ')})
def swap_ends(x):
 x=x.copy();x[0],x[-1]=x[-1],x[0];return x
x=['R','B','Y'];pq=swap_ends(x)[:-1];qp=swap_ends(x[:-1]);ok(99,pq==['Y','B']and qp==['B','R'])
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))
