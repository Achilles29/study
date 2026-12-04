"""Targeted finite checks. These do not certify unmodelled semantics."""
from itertools import product,combinations
from collections import deque
checks=[]
def ok(n,v):
 assert v,n
 checks.append(n)
ok(61,all(not all(output==truth for truth in ('ball','book'))for output in ('ball','book')))
ok(62,len('BOLA')==len('BUKU')==4 and 'BOLA'!='BUKU')
ok(63,[m for m,total,important in [('P',8,1),('Q',7,2)]if important==2]==['Q'])
edges=[('photo','text','X'),('text','sound','Y'),('sound','text','Z')];queue=deque([('photo',[])]);found=None
while queue:
 state,path=queue.popleft()
 if state=='sound':found=path;break
 if len(path)>3:continue
 queue.extend((b,path+[label])for a,b,label in edges if a==state)
ok(66,found==['X','Y'])
ok(67,set(('ball','book')).isdisjoint({'spoon'}))
ok(72,2+1==3 and 2!=3)
ok(74,[n for n in range(6)if n>=2 and 5-n>=2]==[2,3])
ok(75,3+1==4 and 3+2==5)
ok(78,[n for n in range(4)if sum((n==3,n==0,n==1))==1]==[0,1,3])
queries=[(2+3==6),(1+1==2),(3+1==4),(1+2==3)];ok(80,[i for i,x in enumerate(queries)if x!=True]==[0])
ok(81,sum(a and b for a,b in [(1,0),(0,1),(1,1),(0,0)])==1)
ok(82,[bright for bright,success in product((False,True),repeat=2)if (not bright or success)and success]==[False,True])
ok(84,set('PQRS')&set('RSTU')==set('RS'))
ok(90,set('PQR')-set('PQS')=={'R'}and set('PQS')-set('PQR')=={'S'})
ok(92,len({1,2,3})==3 and 4 not in {1,2,3})
cover={'P':{'empty','dark'},'Q':{'dark','cropped'},'R':{'cropped','flipped'}};need={'empty','dark','cropped','flipped'};good=[x for n in (1,2)for x in combinations(cover,n)if set.union(*(cover[k]for k in x))==need];ok(96,good==[('P','R')])
ok(99,[x for x in product((False,True),repeat=3)if sum(not z for z in x)==1 and x[0]and x[1]]==[(True,True,False)])
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))
