"""Ten finite diagnostics: minimal repairs, coverage, and intermediate states."""
from itertools import product,combinations
from collections import deque
checks=[]
def ok(n,v):
 assert v,n
 checks.append(n)
def route(commands):
 r,c=2,0;places=[7]
 for cmd in commands:
  dr,dc={'U':(-1,0),'R':(0,1),'D':(1,0),'L':(0,-1)}[cmd];r+=dr;c+=dc
  if not(0<=r<3 and 0<=c<3):return None
  places.append(r*3+c+1)
 return places
valid=[x for x in product('URDL',repeat=4)if (p:=route(x))and p[-1]==3];ok(61,min(sum(a!=b for a,b in zip('RDUL',x))for x in valid)==2)
start=tuple('RBY');target=tuple('YBR');queue=deque([(start,0)]);seen={start};distance=None
while queue:
 x,d=queue.popleft()
 if x==target:distance=d;break
 for i in range(2):
  y=list(x);y[i],y[i+1]=y[i+1],y[i];y=tuple(y)
  if y not in seen:seen.add(y);queue.append((y,d+1))
ok(71,distance==3)
original='RRUULR';solutions=[]
for count in range(7):
 for deleted in combinations(range(6),count):
  x=''.join(v for i,v in enumerate(original)if i not in deleted)
  if len(x)<=4 and (p:=route(x))and p[-1]==3:solutions.append(count)
ok(72,min(solutions)==2)
coverage={'red':{'pre','red'},'blue':{'pre','blue'}};needed={'pre','red','blue'};sizes=[len(x)for n in range(1,3)for x in combinations(coverage,n)if needed<=set().union(*(coverage[z]for z in x))];ok(79,min(sizes)==2)
ends=[]
for moves in product([-1,1],repeat=3):
 p=1;valid=True
 for mv in moves:
  p+=mv
  if p<1:valid=False;break
 if valid:ends.append(p)
ok(81,set(ends)=={2,4} and 3 not in ends)
n=2
if n>1:n-=1
if n>1:n-=1
ok(86,n==1)
x=list('URUR');good=[]
for i in range(3):
 y=x.copy();y[i],y[i+1]=y[i+1],y[i]
 p=route(y)
 if p and p[-1]==3 and 5 not in p:good.append(i)
ok(93,good==[1])
inputs=[(True,False),(True,True),(False,False)];ok(94,[x for x in inputs if x[0]!=x[1]]==[(True,False)])
plans={'P':(1,2),'Q':(0,3)};ok(95,[k for k,(initial,add)in plans.items()if initial==1 and initial+add==3]==['P'])
letters=['A','B'];good=[]
for deleted in range(2):
 final=''
 for i,label in enumerate(letters):
  if i!=deleted:final=label
 if final=='A':good.append(deleted)
ok(96,good==[1])
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))
