"""Pemeriksaan terbatas data/kemungkinan. Tidak menilai seluruh bahasa atau kalibrasi empiris."""
from itertools import product, permutations, combinations
from collections import Counter, deque
from fractions import Fraction
checks=[]
def check(n,ok):
 assert ok,n
 checks.append(n)
menu={'A':('bread','water'),'B':('rice','milk'),'C':('bread','juice'),'D':('rice','water')}
check(61,menu['D']==('rice',menu['A'][1]) and menu['B']==(menu['D'][0],'milk'))
check(64,[(f,d)for f,d in product(['egg','fish'],['milk','water'])if f!='fish'and d!='milk']==[('egg','water')])
likes={'Arga':(1,1),'Beni':(0,1),'Cila':(1,0)}
check(65,[n for n,vs in likes.items()if sum(vs)==1]==['Beni','Cila'])
#66 delete/replace one token per action; whole-menu replacement is not an action.
start=frozenset(['bread','egg','milk']);target=frozenset(['bread','water']);alphabet=['bread','egg','milk','water']
def menu_steps(start,target):
 q=deque([(start,0)]);seen={start}
 while q:
  s,d=q.popleft()
  if s==target:return d
  ns=[]
  for x in s:
   ns.append(s-{x})
   ns += [(s-{x})|{y}for y in alphabet if y not in s]
  ns +=[s|{y}for y in alphabet if y not in s]
  for t in ns:
   if t not in seen:seen.add(t);q.append((t,d+1))
check(66,menu_steps(start,target)==2)
stock=Counter(bread=2,rice=1,milk=1,water=2)
stock.subtract(['bread','water','rice','milk']);check(67,stock==Counter(bread=1,water=1))
worlds=[(p,q)for p,q in product(['milk','water'],repeat=2)if p!=q and sum([p=='milk',q=='milk',p!='water'])==2]
check(68,worlds==[('milk','water')])
orders=list(product(['bread','rice'],['milk','water']))
questions=[lambda x:x[0]=='bread',lambda x:x[0]=='rice',lambda x:x[1]=='milk',lambda x:x[1]=='water']
check(70,all(len({f(x)for x in orders})==2 and all(sum(f(x)==v for x in orders)==2 for v in [False,True])for f in questions)and len({(x[0]=='bread',x[1]=='milk')for x in orders})==4)
survey=[v for v in product([(1,0),(0,1),(1,1)],repeat=4)if sum(x[0]for x in v)==3 and sum(x[1]for x in v)==2]
check(72,len(survey)>0 and {sum(x==(1,1)for x in v)for v in survey}=={1})
#73 all two-tray swaps by one category, find shortest path.
def swaps(s):
 for i,j in combinations(range(len(s)),2):
  for k in [0,1]:
   t=[list(x)for x in s];t[i][k],t[j][k]=t[j][k],t[i][k];yield tuple(tuple(x)for x in t)
def swap_distance(start,target):
 q=deque([(start,0)]);seen={start}
 while q:
  s,d=q.popleft()
  if s==target:return d
  for t in swaps(s):
   if t not in seen:seen.add(t);q.append((t,d+1))
s=(('rice','water'),('rice','water'),('bread','milk'));t=(('rice','water'),('bread','milk'),('rice','water'))
check(73,swap_distance(s,t)==2)
check(74,menu_steps(frozenset(['bread','milk','water']),frozenset(['bread','water']))==1)
p=('bread','egg');q=(p[0],'fish');r=('rice',q[1]);check(75,set(p)&set(r)==set())
milk={'Nita','Oki'};juice={'Oki','Prita'};check(76,len(milk)==len(juice)==2 and milk&juice=={'Oki'} and milk!=juice)
check(78,sum(a!=b for a,b in zip(menu['B'],menu['A']))==2 and menu['A'][0]=='bread'and menu['A'][1]==menu['D'][1])
w=[v for v in product(['milk','water'],repeat=3)if v[0]!=v[1]and v[1]!=v[2]and v[2]=='milk'];check(81,w==[('milk','water','milk')])
assignments=list(permutations(['Bima','Cici']));check(83,len(assignments)==2 and len([w for w in assignments if w[0]=='Bima'])==1)
prices={'bread':2,'rice':3,'milk':2,'water':1};opts=[((f,d),prices[f]+prices[d])for f,d in product(['bread','rice'],['milk','water'])if d!='milk'and prices[f]+prices[d]<=4];check(85,min(opts,key=lambda x:x[1])==( ('bread','water'),3))
unknown=[v for v in product([0,1],repeat=2)if v[0]!=v[1]];check(88,{3+sum(v)for v in unknown}=={4}and len(unknown)==2)
s=(('bread','milk'),('rice','water'));t=(('bread','water'),('rice','milk'));check(89,swap_distance(s,t)==1)
check(90,[k for k,v in menu.items()if v[1]not in['milk','juice']]==['A','D'])
rows=[('Mila','bread','water'),('Nino','rice','milk'),('Mila','bread','water')];check(91,len(set(rows))==2 and Counter(x[1]for x in set(rows))==Counter(bread=1,rice=1))
known=[(1,1),(1,1),(1,0),(0,1)];check(92,{sum(any(v)for v in known+[u])for u in product([0,1],repeat=2)}=={4,5})
fruitorders=set(permutations(['apple']*3+['banana']*2));check(94,max(next(i for i in range(1,6)if len(set(w[:i]))==2)for w in fruitorders)==4)
A=Fraction(1);B=Fraction(1,2);C=Fraction(0);moved=A/2;A-=moved;B+=moved;C+=A;A=Fraction(0);B/=2
check(96,(A,B,C)==(0,Fraction(1,2),Fraction(1,2))and sum(x==1 for x in [A,B,C])==0)
packs={'P':({'bread','milk'},3),'Q':({'bread','water'},2),'R':({'rice','water'},2),'S':({'rice','milk'},1)}
solutions=[]
for k in range(1,5):
 for cs in combinations(packs,k):
  if set.union(*(packs[c][0]for c in cs))=={'bread','rice','milk','water'}:solutions.append((sum(packs[c][1]for c in cs),cs))
check(98,min(solutions)==(3,('Q','S')))
check(100,[p for p in permutations('KLMN')if p.index('L')<p.index('M')<p.index('N')<p.index('K')]==[('L','M','N','K')])
print('PASS',len(checks),'bounded aspects',checks)
