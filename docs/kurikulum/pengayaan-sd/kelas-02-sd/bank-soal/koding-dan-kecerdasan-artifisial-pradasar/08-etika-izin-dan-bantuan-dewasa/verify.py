"""Finite checks for permission scopes, sequence, and limited-data puzzles."""
from itertools import combinations,permutations,product
from collections import deque
checks=[]
def ok(n,v):
 assert v,n
 checks.append(n)
permissions={'P':(True,False),'Q':(True,True),'R':(None,None),'S':(False,False)}
ok(35,[k for k,v in permissions.items()if v[0]is True and v[1]is True]==['Q'])
ok(51,[k for k,v in permissions.items()if v[0]is True]==['P','Q'])
flags={'P':(1,1,1),'Q':(1,1,0),'R':(0,1,1),'S':(1,0,1)};ok(61,[k for k,v in flags.items()if all(v)]==['P'])
ok(63,not(10<9))
ok(65,len([k for k,v in permissions.items()if v[0]is True])==2<3)
valid=[x for n in range(5)for x in combinations('ABCD',n)if {'B','C'}<=set(x)and not({'A','D'}&set(x))];ok(66,min(map(len,valid))==2 and valid==[('B','C')])
ok(68,set('GPQR')-set('GPQ')=={'R'})
def valid_order(steps):
 pos={label:i for i,label in enumerate(steps)}
 return all(label in pos for label in ('permission','edit','review','send')) and pos['permission']<pos['edit']<pos['review']<pos['send']
ok(71,valid_order(['permission','edit','review','send']) and not valid_order(['edit','send','permission']))
flags={'P':(1,0),'Q':(0,1),'R':(1,1),'S':(0,0)};ok(75,[k for k,v in flags.items()if not any(v)]==['S'])
claims=[permissions['P'][1]is True,permissions['Q'][0]is True,permissions['R'][0]is False,permissions['S'][0]is None];ok(80,claims==[False,True,False,False])
ok(82,{'teacher','family'}&{'teacher','class'}=={'teacher'})
ok(83,len(set(['Ani','Bimo','Ani']))==2)
ok(84,[t for t,reviewed in [(7,False),(8,False),(9,True),(10,True)]if reviewed and t<10]==[9])
ok(86,not any(all(x)for x in [(1,1,0),(1,0,1),(0,1,1)]))
ok(88,sum((1,2,1,1))==5)
name={0,1,2};contact={2,3};ok(94,len(name|contact)==4)
columns={'red','blue','name','address','permission'};need={'red','blue','permission'};ok(96,[set(c)for c in combinations(columns,2)if need<=columns-set(c)]==[{'name','address'}])
start=tuple('IKET');target=tuple('IETK');queue=deque([(start,0)]);seen={start};distance=None
while queue:
 x,d=queue.popleft()
 if x==target:distance=d;break
 for i in range(3):
  y=list(x);y[i],y[i+1]=y[i+1],y[i];y=tuple(y)
  if y not in seen:seen.add(y);queue.append((y,d+1))
ok(97,distance==2)
ok(99,[x for x in product((0,1),repeat=3)if sum(1-v for v in x)==1 and x[0]and x[2]]==[(1,0,1)])
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))
