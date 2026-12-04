"""Aspek terarah; bukan pemeriksaan semua makna soal."""
from itertools import product,permutations,combinations
from collections import deque
checks=[]
def check(n,a,b):
 assert a==b,(n,a,b)
 checks.append(n)
# 61: empat keadaan, satu ciri berubah, semua wajib dilalui.
states={'A':(0,0),'B':(1,0),'C':(0,1),'D':(1,1)}
queue=deque([('A',frozenset('A'),1)]);seen=set();answer=None
while queue:
 k,visited,n=queue.popleft()
 if (k,visited) in seen:continue
 seen.add((k,visited))
 if k=='D' and len(visited)==4:answer=n;break
 for q in states:
  if sum(a!=b for a,b in zip(states[k],states[q]))==1:queue.append((q,visited|{q},n+1))
check(61,answer,5)
check(62,(12>10,12/3<10/2),(True,True))
check(69,[n for n in range(12) if 9/3<n/2<12/3],[7])
orders=[]
for order in permutations('PQR'):
 rank={x:i for i,x in enumerate(order)}
 true=[rank['P']<rank['Q'],rank['P']<rank['R'],rank['Q']<rank['R']]
 if sum(true)==2:orders.append(''.join(order))
check(71,set(orders),{'PRQ','QPR'})
check(74,[t for t in range(10) if all(b-a in (2,3) for a,b in zip([0,2,t,7],[2,t,7,9]))],[4,5])
alat={'P':('tinggi','pelan'),'Q':('rendah','pelan'),'R':('tinggi','pelan'),'S':('rendah','pelan'),'T':('tinggi','keras')}
pairs=[frozenset((a,b)) for a,b in combinations(alat,2) if alat[a][0]!=alat[b][0] and alat[a][1]==alat[b][1]=='pelan' and {a,b}!={'P','Q'}]
check(75,set(pairs),{frozenset('PS'),frozenset('RQ'),frozenset('RS')})
a=[1,1,0]*2;b=[1,0]*3
check(77,[i+1 for i in range(6) if not(a[i] or b[i])],[6])
start=('X','Z','Y');goal=('Y','X','Z');queue=deque([(start,0)]);seen=set()
while queue:
 order,n=queue.popleft()
 if order in seen:continue
 seen.add(order)
 if order==goal:answer=n;break
 for i,j in combinations(range(3),2):
  nxt=list(order);nxt[i],nxt[j]=nxt[j],nxt[i];queue.append((tuple(nxt),n+1))
check(82,answer,2)
C=(4,1)
def T(x):return (x[0]*2,x[1])
def R(x):return (x[0],0)
check(86,(R(T(C)),R(C),T(C)),((8,0),(4,0),(8,1)))
counts=[]
for start in range(4):counts.append(sum(start<=4*k and 4*k+4<=start+13 for k in range(8)))
check(89,set(counts),{2,3})
check(94,[6/2,12/4,9/2],[3,3,4.5])
pattern=[1,1,0];phases=[phase for phase in range(3) if sum(pattern[(phase+i)%3] for i in range(5))==4]
check(95,(phases,[sum(pattern[(phase+i)%3] for i in range(5,9)) for phase in phases]),([0],[2]))
print(f'{len(checks)}/{len(checks)} pemeriksaan aspek lulus:',','.join(map(str,checks)))
