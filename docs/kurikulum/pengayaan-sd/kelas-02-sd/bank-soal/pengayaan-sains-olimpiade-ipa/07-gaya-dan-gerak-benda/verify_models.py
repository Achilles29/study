"""Aspek angka/aturan terarah; tidak menggantikan pembacaan semantik."""
from itertools import combinations,permutations,product
from collections import deque
checks=[]
def check(n,a,b):
 assert a==b,(n,a,b)
 checks.append(n)
strips={'P':set(range(2,5)),'Q':set(range(5,8)),'R':set(range(3,6)),'S':set(range(6,9))}
check(65,[a+b for a,b in combinations(strips,2) if set(range(3,7))<=strips[a]|strips[b]],['PQ','QR','RS'])
check(66,[turn for turn in range(13) if turn not in (4,8) and abs(turn-4)+abs(8-turn)==10],[1,11])
p=[n for n in range(1,9) if n>3 and n<=5];q=[n for n in range(1,9) if n>5 and n<=7]
check(67,(p,q,all(a<b for a,b in product(p,q))),([4,5],[6,7],True))
def distance(start,goal,neighbors):
 queue=deque([(start,0)]);seen=set()
 while queue:
  node,n=queue.popleft()
  if node in seen:continue
  seen.add(node)
  if node==goal:return n
  queue.extend((x,n+1) for x in neighbors(node))
 raise AssertionError('tujuan tidak tercapai')
def freeplaces(node):
 for i in range(2):
  for target in range(3):
   if target not in node:
    nxt=list(node);nxt[i]=target;yield tuple(nxt)
check(69,distance((0,2),(2,0),freeplaces),3)
# 70: waktu pertemuan jika diteruskan, perlu mengejar selisih empat dengan selisih laju satu.
check(70,(2+4/(3-2),2*(2+4/(3-2))),(6,12))
check(71,[(r,l) for r in (2,3,4) for l in (3,6) if (9-l)-(9-r)==1],[(4,3)])
check(72,[(left,right) for left in range(9) for right in range(9) if right-left==6 and left+right==8],[(1,7)])
trials={'A':[6,8,10],'B':[7,8,8],'C':[5,8,9]};scores={k:max(abs(x-8) for x in v) for k,v in trials.items()}
check(74,(scores,min(scores,key=scores.get)),({'A':2,'B':1,'C':3},'B'))
check(77,(9-6,6-4,9-4),(3,2,5))
steps={'P':2,'Q':1,'R':3};valid=[]
for order in permutations(steps):
 pos=0;stops=[]
 for name in order:pos+=steps[name];stops.append(pos)
 if pos==6 and not set(stops)&{2,4}:valid.append(''.join(order))
check(79,valid,['QPR','RPQ'])
rem={'A':1,'B':2};valid=[]
for initial,order in product({'P':8,'Q':6},product(rem,repeat=2)):
 if {'P':8,'Q':6}[initial]-sum(rem[k] for k in order)==5:valid.append(initial+''.join(order))
check(84,valid,['PAB','PBA'])
labels=list('PQR')
for a,b in [('P','Q'),('Q','R')]:
 i,j=labels.index(a),labels.index(b);labels[i],labels[j]=labels[j],labels[i]
def swaps(node):
 for i,j in combinations(range(3),2):
  nxt=list(node);nxt[i],nxt[j]=nxt[j],nxt[i];yield tuple(nxt)
check(85,(''.join(labels),distance(tuple(labels),tuple('PQR'),swaps)),('RPQ',2))
pos={'P':7,'Q':6,'R':5}
first={k for k,v in pos.items() if v>6};remaining=set(pos)-first
second={k for k in remaining if pos[k]>5}
check(95,(first,second,remaining-second),({'P'},{'Q'},{'R'}))
# 99: satu gerakan satu kendaraan ke petak kosong yang terhubung; S diberi indeks7.
graph={i:set() for i in range(8)}
for i in range(6):graph[i].add(i+1);graph[i+1].add(i)
graph[3].add(7);graph[7].add(3)
def motions(node):
 for i in range(2):
  for target in graph[node[i]]:
   if target!=node[1-i]:
    nxt=list(node);nxt[i]=target;yield tuple(nxt)
check(99,distance((0,6),(6,0),motions),14)
check(100,[(r,l) for r,l in product(range(1,6),repeat=2) if r-l==2],[(3,1),(4,2),(5,3)])
print(f'{len(checks)}/{len(checks)} pemeriksaan aspek lulus:',','.join(map(str,checks)))
