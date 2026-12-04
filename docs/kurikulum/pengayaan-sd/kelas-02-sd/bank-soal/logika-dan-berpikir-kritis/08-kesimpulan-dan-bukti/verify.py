"""Finite supplementary checks; scope and language are reviewed separately."""
from itertools import combinations,product
from collections import Counter,defaultdict
from functools import lru_cache
checks=[]
def ok(n,v):
 assert v,n
 checks.append(n)
def pairs(n,a,b):
 u=range(n)
 return[(set(x),set(y))for x in combinations(u,a)for y in combinations(u,b)]
ok(61,min(len(a&b)for a,b in pairs(7,5,4))==2)
ok(62,{len(a&b)for a,b in pairs(8,5,4)if len(a|b)==8}=={1})
ok(63,{8-len(a|b)for a,b in pairs(8,5,4)if len(a&b)==3}=={2})
v={len(a&b)for a,b in pairs(6,4,3)};ok(64,min(v)==1 and max(v)==3)
ok(65,[n for n in range(1,7)if sum([n>=2,n<=4,n%2==0])==2]==[3,6])
ok(66,[n for n in range(1,7)if n%2==1 and sum([n>2,n<5])==1]==[1,5])
def worst_questions(candidates,labels):
 @lru_cache(None)
 def walk(ids,unused):
  if len({labels[i]for i in ids})==1:return 0
  choices=[]
  for q in unused:
   groups=defaultdict(list)
   for i in ids:groups[candidates[i][q]].append(i)
   nxt=tuple(j for j in unused if j!=q)
   choices.append(1+max(walk(tuple(g),nxt)for g in groups.values()))
  return min(choices)
 return walk(tuple(range(len(candidates))),tuple(range(len(candidates[0]))))
c=list(product([0,1],repeat=3));ok(67,worst_questions(c,[all(x)for x in c])==3)
c=list(product([0,1],repeat=2));ok(68,worst_questions(c,[3+sum(x)==4 for x in c])==2)
# Four unknown reverse faces: P shape,Q shape,R colour,S colour.
worlds=list(product([False,True],repeat=4));labels=[w[0] and not w[3]for w in worlds]
def deciding(queries):
 groups=defaultdict(set)
 for w,label in zip(worlds,labels):groups[tuple(w[q]for q in queries)].add(label)
 return all(len(v)==1 for v in groups.values())
valid=[s for k in range(5)for s in combinations(range(4),k)if deciding(s)];m=min(map(len,valid));ok(69,m==2 and[s for s in valid if len(s)==m]==[(0,3)])
u={'Ari','Bela'};states=[(p,u)for p in[{'Ari'},u]];ok(70,all('Ari'in q and p for p,q in states)and{('Bela'in p)for p,q in states}=={False,True})
cards={1:('red','triangle'),2:('red','circle'),3:('blue','triangle'),4:('blue','circle'),5:('red','triangle'),6:('red','circle')}
ok(71,all(cards[i][0]=='red'for i in[1,2,5,6])and not all(c=='red'for c,s in cards.values()))
valid=[gone for k in range(7)for gone in combinations(cards,k)if all(c!='red'or s=='triangle'for i,(c,s)in cards.items()if i not in gone)];m=min(map(len,valid));ok(72,m==2 and[g for g in valid if len(g)==m]==[(2,6)])
c=list(product([0,1],repeat=3));ok(73,worst_questions(c,[5+sum(x)>5 for x in c])==3)
lists=[{'Ari','Bela'},{'Bela','Cici','Danu'},{'Ari','Danu'}];ok(74,len(set.union(*lists))==4 and sum(map(len,lists))==7)
ok(75,(3-1,1+1)==(2,2))
candidates=[(1,2),(1,1),(2,3),(0,2)];ok(76,[(a,b)for a,b in candidates if a!=b and 1<=a<=5 and 1<=b<=5 and a+b<5]==[(1,2)])
validpair=lambda a,b:a!=b and 1<=a<=5 and 1<=b<=5
ok(77,validpair(1,5)and validpair(1,2)and 1+5==6 and 1+2!=6)
ok(78,all(n+2>n for n in range(101)))
ok(79,[4>=3,4==3]==[True,False])
contents=[0,0,1,1,1,2,2];ok(80,not all(n>=1 for n in contents)and sum(n>0 for n in contents)==5)
pens=set(range(5));ok(81,pens<=set(range(5))and not pens<=set())
ok(82,not any(not(a&b)for a,b in pairs(10,6,6)))
ok(83,[n for n in range(10)if n>=4 and n<=6 and n%2]==[5])
ok(84,4<5 and not 4>9/2)
c=Counter({'P':3,'Q':3,'R':2});ok(85,{k for k in c if c[k]==max(c.values())}=={'P','Q'})
ok(86,{sum(v)for v in product([0,1],repeat=2)}=={0,1,2})
counts=[1+int(last==2)for last in[1,2]];ok(87,all(n>=1 for n in counts)and{n==1 for n in counts}=={False,True})
ok(88,not any(red>=3 and red<=total for total in[2]for red in range(6)))
ok(89,max(len(a&b)for a,b in pairs(8,5,5))==5)
ok(90,{6-len(a|b)for a,b in pairs(6,4,3)if len(a&b)==2}=={1})
ok(91,all([True,True])and not all([True,True,False]))
ok(92,[n for n in range(1,7)if sum([n%2==0,n>3,n<6])==2]==[2,5,6])
c=Counter('AB'+'BC'+'CD'+'DA');ok(93,sum(n==2 for n in c.values())==4)
ok(94,{6-1+hidden for hidden in[0,1]}=={5,6})
possible=[colour for colour in['red','blue']if colour!='red'];ok(95,possible==['blue'])
ok(96,not any(n>=5 and n<5 for n in range(11)))
numbers=[2,4,6,8];ok(97,all(n%2==0 for n in numbers)and not all(n<8 for n in numbers))
ok(98,{len(a^b)for a,b in pairs(6,4,3)if len(a&b)==2}=={3})
cards=[('red',5),('red',3),('blue',5),('red',6)];ok(99,[(c,n)for c,n in cards if c=='red'and n>3 and n%2!=0]==[('red',5)])
ok(100,not any(red>=4 and 6-red>=3 for red in range(7)))
print(f'{len(checks)} finite aspects PASS')
