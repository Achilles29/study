"""Bounded reasoning checks for selected puzzles; not full semantic certification."""
from itertools import combinations,product
from collections import Counter
checks=[]
def ok(n,v):
 assert v,n
 checks.append(n)
ok(61,min(k for k in range(7)if 6-k==2+k)==2)
cards={'P':('front','light'),'Q':('back','light'),'R':('side','dark'),'S':('front','dark')}
good=[set(x)for x in combinations(cards,3)if {cards[k][0]for k in x}=={'front','back','side'}and {cards[k][1]for k in x}=={'light','dark'}];ok(62,good==[set('PQR'),set('QRS')])
ok(63,[x for x,counts in [('P',[4,0]),('Q',[3,3])]if min(counts)>=2]==['Q'])
ok(66,min([2,2,2,0])==0 and min([1,1,1,1])==1 and sum([2,2,2,0])>sum([1,1,1,1]))
ok(68,(3+3)-(4+1)==1 and (3-4,3-1)==(-1,2))
new={'P':{'small'},'Q':{'color'},'R':{'small','color'}};ok(70,[k for k,v in new.items()if {'small','color'}<=v]==['R'])
choices=[(a+b,a,b)for a in range(7)for b in range(3)if 6-a==2-b];ok(71,min(choices)==(4,4,0))
ok(73,[x for x in product(range(4),repeat=3)if sum(x)==3 and len({a+b for a,b in zip((0,1,2),x)})==1]==[(2,1,0)])
ok(75,6*4==3*8)
allcomb=set(product(('red','blue'),('circle','triangle','square')));existing={('red','circle'),('blue','circle'),('red','triangle'),('blue','square')};ok(81,allcomb-existing=={('blue','triangle'),('red','square')})
conditions={'P':('front','light'),'Q':('front','dark'),'R':('back','light'),'S':('back','dark')};good=[x for x in combinations(conditions,2)if all(len({conditions[k][i]for k in x})==2 for i in (0,1))];ok(83,good==[('P','S'),('Q','R')])
options=['ABCDABCD','AABBCCDD','ABCDABCC','ABCDABDD'];ok(84,[x for x in options if Counter(x)==Counter('AABBCCDD')and all(a!=b for a,b in zip(x,x[1:]))]==['ABCDABCD'])
packs=[{'light','dark'},{'dark','cropped'},{'light','cropped'}];good=[x for k in (1,2)for x in combinations(range(3),k)if set.union(*(packs[i]for i in x))=={'light','dark','cropped'}];ok(86,good==[(0,1),(0,2),(1,2)])
ok(88,min((3,3))>min((4,2)))
possible={sum(2*v for v in x)for x in product((0,1),repeat=3)};ok(94,possible=={0,2,4,6}and 3 not in possible)
valid=[x for x in product(range(3),range(3),range(2))if sum(x)==5];ok(98,valid==[(2,2,1)])
valid=[x for x in product((0,1),repeat=5)if sum(x)==2 and x[:3]==(0,0,1)];ok(99,valid==[(0,0,1,0,1),(0,0,1,1,0)])
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))
