"""Model terpisah untuk hitungan dan relasi; bukan audit makna otomatis."""
from itertools import combinations, combinations_with_replacement, permutations, product
from collections import Counter,deque
from fractions import Fraction
checks=[]
def ck(n,actual,expected):
 assert actual==expected,(n,actual,expected)
 checks.append(n)
schedule=['AB','CD','AE','BC','DE']
ck(61,(Counter(''.join(schedule)),all(not set(a)&set(b) for a,b in zip(schedule,schedule[1:])),(5*2+1)//2),(Counter({x:2 for x in 'ABCDE'}),True,5))
results=[]
for outcomes in product((-1,0,1),repeat=3):
 score=[0,0,0]
 for (i,j),v in zip([(0,1),(0,2),(1,2)],outcomes):
  if v==0:score[i]+=1;score[j]+=1
  elif v==1:score[i]+=3
  else:score[j]+=3
 if score==[4,3,1]:results.append(outcomes)
ck(62,results,[(1,0,1)])
finish=[]
for order in permutations('AB'):
 t=1
 for i,j in enumerate(order):
  t=max(t,{'A':1,'B':2}[j])+{'A':2,'B':3}[j]
  if i==0:t+=1
 finish.append(t-1)
ck(63,finish,[6,7])
ck(64,sorted({3+sum(x) for x in product((0,1),repeat=2)}),[3,4,5])
roles=[('A','B'),('A','C'),('D','B'),('C','D')]
valid=[]
for i in range(4):
 a=roles.copy();a[i]=a[i][::-1]
 if Counter(x[0] for x in a)==Counter('ABCD') and Counter(x[1] for x in a)==Counter('ABCD'):valid.append(i+1)
ck(65,valid,[1])
# A bounded independent check accompanies the invariant proof in the explanation.
ck(66,[(a,b) for a,b in product(range(101),repeat=2) if 2+a==4+b and 8+2*a==8+2*b],[])
ck(67,4+sum(2 for t,inside in [(3,True),(6,True),(9,False),(10,True)] if (t<5 or t>=8) and inside),8)
graph={'A':'BC','B':'AD','C':'A','D':'B'}
q=deque([('A',frozenset(),0)]);seen=set();found=None
while q:
 node,visited,n=q.popleft()
 if node=='A' and visited==frozenset('ABCD'):found=n;break
 for nxt in graph[node]:
  state=(nxt,visited|{nxt})
  if state not in seen:seen.add(state);q.append((*state,n+1))
ck(68,found,6)
actions={'P':({'entry','throw'},3),'Q':({'wet'},2),'R':({'entry','wet'},4),'S':({'throw'},1)}
plans=[]
for k in range(1,5):
 for s in combinations(actions,k):
  if set().union(*(actions[x][0] for x in s))=={'entry','throw','wet'}:plans.append((sum(actions[x][1] for x in s),s))
ck(69,sorted(x for x in plans if x[0]==min(y[0] for y in plans)),[(5,('P','Q')),(5,('R','S'))])
ck(70,(set([1,3,4]+[3,4,5]+[5])-{4,5},2*len(set([1,3,4]+[3,4,5]+[5])-{4,5})),({1,3},4))
valid=[]
for s in permutations('ABCD'):
 pos={x:s.index(x) for x in s}
 claims=[pos['A']<pos['B'],pos['B']<pos['C'],pos['C']<pos['A'],pos['B']<pos['D']<pos['C']]
 if s[0]=='A' and claims.count(False)==1:valid.append(''.join(s))
ck(71,valid,['ABDC'])
ck(72,(Fraction(4,6),Fraction(6,9)),(Fraction(2,3),Fraction(2,3)))
ck(73,{''.join(x) for x in combinations('ABCD',2)}-{'AB','CD','AC','BD'},{'AD','BC'})
regions=[{1,2},{2,3},{3,4},{4,1}]
ck(74,min(k for k in range(5) for s in combinations(range(4),k) if all(sum(r in regions[i] for i in s)>=2 for r in range(1,5))),4)
ck(75,Counter(x[0] for x in set('A1 A2 A3 B1 B2 B3 C1 C1 D1 D1 C2 D2'.split())),Counter(A=3,B=3,C=2,D=2))
ck(76,[(w,d,l) for w,d,l in product(range(5),repeat=3) if w+d+l==4 and 3*w+d==7],[(2,1,1)])
avail=set(range(2,8))&set(range(4,10))&({5,6}|set(range(8,11)))
ck(77,[s for s in range(1,11) if s in avail and s+1 in avail],[5])
ck(78,[sum(1 if t<4 else 2 for t in a) for a in [[1,3,5],[2,4]]],[4,3])
ck(79,[s for s in permutations('ABC') if all(t in {'A':{2,3},'B':{1,2},'C':{1}}[x] for t,x in enumerate(s,1))],[('C','B','A')])
waits=[(a,b) for a,b in product((0,1),repeat=2) if a+2!=b+2]
ck(80,min(max(a+3,b+3) for a,b in waits),4)
# Q82: every candidate threshold is uniquely identified by the adaptive strategy.
traces={b:((3>=b,) if 3>=b else (False,4>=b)) for b in (3,4,5)}
ck(82,(len(set(traces.values())),max(map(len,traces.values()))),(3,2))
leaders=[];last=-1
for turn in range(1,8):
 for k in range(1,5):
  idx=(last+k)%4;name='ABCD'[idx]
  if not(name=='B' and 3<=turn<=6):leaders.append(name);last=idx;break
ck(83,leaders[-2:],['C','D'])
ck(84,len({'Rani','Nia','Tio','Rani','Beni'}),4)
edges={'Beni':['Rani'],'Rani':['Nia','Sari'],'Nia':[],'Sari':[]}
q=deque([('Beni',frozenset({'Rani','Nia','Tio','Beni'}),0)])
while q:
 node,visited,n=q.popleft()
 if len(visited)>=5:break
 for nxt in edges[node]:q.append((nxt,visited|{nxt},n+1))
ck(84,n,2)
ck(85,(7-3,10-7),(4,3))
ck(86,[x for x in 'ABC' if sum([x=='B',x=='C',x!='B'])==1],['A','B'])
vals=[]
for order in permutations(('plus2','plus1','minus2')):
 s=1
 for x in order:s=s+2 if x=='plus2' else s+1 if x=='plus1' else max(0,s-2)
 if s==3:vals.append(order)
ck(87,vals,[('minus2','plus2','plus1'),('minus2','plus1','plus2')])
colours='RRRBBBB'
ck(88,min(k for k in range(8) if all(sum(colours[i]=='R' for i in s)>=2 and sum(colours[i]=='B' for i in s)>=2 for s in combinations(range(7),k))),6)
ck(89,[s for s in permutations('DEF') if all(x!=bad for x,bad in zip(s,'DEF'))],[('E','F','D'),('F','D','E')])
allowed=[['P','Q',None],['P','Q',None],['P','Q',None],['R',None],['R',None]]
cap={'P':2,'Q':2,'R':1,'S':1}
feasible=[s for s in product(*allowed) if all(s.count(k)<=v for k,v in cap.items())]
ck(90,max(sum(x is not None for x in s) for s in feasible),4)
ck(91,(all(p<=q and p<r for p,q,r in product(range(11,14),range(13,16),range(14,17))),any(p==q for p,q in product(range(11,14),range(13,16)))),(True,True))
source={'A':None,'B':'A','C':'B','D':None,'E':'D'}
def root(x):return x if source[x] is None else root(source[x])
ck(92,{root(x) for x in source},{'A','D'})
ck(93,2*sum(t-2<10 for t in [11,12,13]),2)
choices=[('B','C'),('B','D'),('C','D')];need=Counter(B=1,C=2,D=3)
ck(94,[s for s in combinations_with_replacement(choices,3) if Counter(x for pair in s for x in pair)==need],[(('B','D'),('C','D'),('C','D'))])
ck(95,1+2*2+1,6)
cardsets=[set(s) for s in combinations(range(1,5),3)]
ck(96,(sorted({2*len(a&b) for a,b in product(cardsets,repeat=2)}),{2*len(a&b) for a,b in product(cardsets,repeat=2) if 4 not in a and 4 not in b}),([4,6],{6}))
vals=[]
for order in set(permutations('AAD')):
 s=1
 for x in order:s=s+2 if x=='A' else s*2
 vals.append(s)
ck(97,sorted(vals),[6,8,10])
ck(98,tuple(2*a-b for a,b in zip((2,2,1),(3,3,2))),(1,1,0))
fixtures=[('A','B',1,0),('A','C',0,3),('A','D',7,3),('B','C',4,1),('B','D',3,1),('C','D',0,1)]
points=Counter();difference=Counter();head={}
for a,b,x,y in fixtures:
 difference[a]+=x-y;difference[b]+=y-x
 if x>y:points[a]+=3;head[frozenset((a,b))]=a
 elif y>x:points[b]+=3;head[frozenset((a,b))]=b
 else:points[a]+=1;points[b]+=1;head[frozenset((a,b))]=None
first=[x for x in 'ABCD' if points[x]==max(points.values())]
winner=head[frozenset(first)] or max(first,key=difference.__getitem__)
ck(99,(dict(points),difference['A'],difference['B'],winner),({'A':6,'C':3,'B':6,'D':3},2,4,'A'))
ck(100,(6-(2+2),2*1+2*2,sum(a!=b for a,b in zip((4,3,5),(4,2,6)))),(2,6,2))
print('PASS',len(checks),'model checks on',len(set(checks)),'questions:',','.join(map(str,checks)))
