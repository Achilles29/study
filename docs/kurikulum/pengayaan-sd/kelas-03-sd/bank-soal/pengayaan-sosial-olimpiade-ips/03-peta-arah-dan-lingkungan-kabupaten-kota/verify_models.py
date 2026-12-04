"""Aspek model berhingga untuk denah/aturan rekaan; bukan audit semantik atau kalibrasi tingkat sulit."""
from itertools import product,permutations,combinations
from collections import deque
from heapq import heappush,heappop
checks=[]
def ck(n,label,ok):
 assert ok,(n,label)
 checks.append((n,label))
def graph(edges,directed=False):
 out={}
 for a,b,w in edges:
  out.setdefault(a,[]).append((b,w));out.setdefault(b,[])
  if not directed:out[b].append((a,w))
 return out
def shortest(g,start,end):
 heap=[(0,start)];dist={start:0}
 while heap:
  d,u=heappop(heap)
  if d!=dist[u]:continue
  if u==end:return d
  for v,w in g[u]:
   nd=d+w
   if nd<dist.get(v,10**9):dist[v]=nd;heappush(heap,(nd,v))
 return float('inf')
def state_shortest(start,goal,nexts):
 heap=[(0,start)];dist={start:0}
 while heap:
  cost,state=heappop(heap)
  if cost!=dist[state]:continue
  if goal(state):return cost
  for nxt,w in nexts(state):
   nd=cost+w
   if nd<dist.get(nxt,10**9):dist[nxt]=nd;heappush(heap,(nd,nxt))
 return float('inf')
def manhattan(a,b):return abs(a[0]-b[0])+abs(a[1]-b[1])
# 61: all monotone five-edge paths, required waypoint and closed cell.
paths61=[]
for seq in set(permutations('EEENN')):
 pos=(0,0);visited=[pos]
 for ch in seq:
  pos=(pos[0]+(ch=='E'),pos[1]+(ch=='N'));visited.append(pos)
 if (1,1)in visited and (2,1)not in visited:paths61.append(''.join(seq))
ck(61,'all shortest routes via B2 avoiding C2',len(paths61)==2 and {len(p)*20 for p in paths61}=={100})
# Screen vectors: x right/y down. Physical vectors: east/north.
M62={(1,0):(0,-1),(0,1):(1,0),(-1,0):(0,1),(0,-1):(-1,0)}
N62={(0,-1):(0,-1),(-1,0):(1,0),(0,1):(0,1),(1,0):(-1,0)}
old62=[(1,0),(1,0),(0,1),(-1,0)];new62=[(0,-1),(0,-1),(-1,0),(0,1)]
ck(62,'whole ordered trace across differently oriented maps',[M62[v]for v in old62]==[N62[v]for v in new62])
ck(63,'calibrate from verified street before repairing stale scale label',400//8==50 and 2*50==100 and 5*50==250)
province64={'S':'P','R':'P','L':'Q','B':'Q'}
orders64=[]
for p in permutations('RLB'):
 seq=('S',)+p+('S',);cross=sum(province64[a]!=province64[b]for a,b in zip(seq,seq[1:]));orders64.append((cross,''.join(p)))
ck(64,'minimum boundary changes and all four visit orders',min(n for n,p in orders64)==2 and len([p for n,p in orders64 if n==2])==4)
edges65=[('G','A',3),('A','T',2),('G','B',4),('B','T',3),('A','B',5),('G','T',11)]
worlds65=[graph([e for e in edges65 if frozenset(e[:2])!=closed])for closed in (frozenset('AT'),frozenset('BT'))]
first_choices65=[11,3+max(shortest(g,'A','T')for g in worlds65),4+max(shortest(g,'B','T')for g in worlds65)]
ck(65,'minimax first move before bridge state is revealed',first_choices65==[11,11,11])
finishes66=[max(2+2*a if a else 0,1+3*(3-a)if a<3 else 0)for a in range(4)]
ck(66,'all queue allocations across two single-group bridges',finishes66==[10,7,6,8]and min(finishes66)==6)
origins67=(0,2,7,9,10);weights67=(1,1,1,2,1);ranks67=[]
for x in (5,7,8,9):
 ds=[abs(x-o)for o in origins67]
 if max(ds)<=8:ranks67.append((sum(a*b for a,b in zip(ds,weights67)),x))
ck(67,'capacity-independent weighted travel with each-origin distance cap',ranks67==[(23,5),(19,7),(19,8)])
# Position0NW/1NE/2SW/3SE. Permutations give library/terminal/clinic/market.
worlds68=[p for p in permutations(range(4))if p[0]==0 and p[1]%2>p[0]%2 and p[2]//2<p[3]//2]
ck(68,'row/column inequalities force two missing legend symbols',worlds68==[(0,3,1,2)])
g69=graph([(a,b,1)for a,b in [('H','A'),('A','B'),('B','C'),('C','A'),('A','D')]])
def next69(s):
 u,mask=s
 for v,w in g69[u]:yield(v,mask|({'B':1,'C':2,'D':4}.get(v,0))),w
ck(69,'minimum closed visit of three specified districts',state_shortest(('H',0),lambda s:s==('H',7),next69)==7)
g70=graph([('G','H',1),('H','A',1),('H','B',1),('A','T',2),('B','T',2),('G','C',3),('C','T',3),('A','C',2),('B','C',2)])
def simple_paths(g,start,end):
 out=[]
 def rec(u,path,cost):
  if u==end:out.append((path,cost));return
  for v,w in g[u]:
   if v not in path:rec(v,path+(v,),cost+w)
 rec(start,(start,),0);return out
paths70=simple_paths(g70,'G','T')
def edge_set(path):return{frozenset((a,b))for a,b in zip(path,path[1:])}
pairs70=[a[1]+b[1]for a,b in combinations(paths70,2)if not(edge_set(a[0])&edge_set(b[0]))]
ck(70,'minimum pair of routes with no shared road segment',min(pairs70)==10)
# 71: enumerate county labels, respecting two occupied counties in each province.
worlds71=[]
for v,w in product('AB',repeat=2):
 for y,z in product('CD',repeat=2):
  labels=dict(zip('UVWXYZ',('A',v,w,'C',y,z)))
  if 'B' not in(v,w)or'D'not in(y,z):continue
  crossings=lambda route:sum(labels[a]!=labels[b]for a,b in zip(route,route[1:]))
  if crossings('UVWXYZU')==4 and crossings('UVXYU')==3:worlds71.append((v,w,y,z))
ck(71,'two independent boundary logs constrain nested map labels',worlds71==[('A','B','D','D'),('B','B','C','D')])
choices72=[]
for x in (5,7,9):
 ds=[abs(x-a)for a in(0,4,12)]
 if all(d<=cap for d,cap in zip(ds,(9,5,7))):choices72.append((max(ds),sum(ds),x))
ck(72,'minimax then minimum total after three separate walking caps',min(choices72)==(7,13,5))
sheets73=[{(x,y)for x,y in product(xs,ys)}for xs,ys in product((range(1,4),range(3,6)),repeat=2)]
ck(73,'unique mapped cells versus repeated printed copies',len(set.union(*sheets73))==25 and len(set.intersection(*sheets73))==1 and sum(map(len,sheets73))==36)
worlds74=[p for p in product(range(5),repeat=2)if manhattan(p,(0,4))==4 and manhattan(p,(4,0))==4 and manhattan(p,(4,4))==2]
ck(74,'three landmark distances then clinic route',worlds74==[(3,3)]and manhattan(worlds74[0],(0,0))==6)
g75=graph([('G','A',2),('G','B',1),('A','B',2),('B','A',1),('A','T',4),('B','T',2),('T','A',1),('A','G',2),('T','G',5),('B','G',4)],True)
def next75(s):
 u,mask,seen=s
 for v,w in g75[u]:
  if v=='T'and mask!=3:continue
  yield(v,mask|{'A':1,'B':2}.get(v,0),int(seen or v=='T')),w
ck(75,'precedence before first T plus shortest directed return',state_shortest(('G',0,0),lambda s:s==('G',3,1),next75)==9)
def arrival76(leave,walk,departures,bus,final):
 possible=[dep+bus+final for dep in departures if leave+walk<=dep]
 return min(possible,default=999)
P76=[t for t in range(16)if arrival76(t,3,(5,10),4,3)<=15];Q76=[t for t in range(16)if arrival76(t,1,(2,8),6,2)<=15]
ck(76,'latest origin departure differs from earliest arrival metric',max(P76)==2 and max(Q76)==1 and arrival76(0,3,(5,10),4,3)==12 and arrival76(0,1,(2,8),6,2)==10)
# 77: reassign village records, then enumerate at most two new clinics at one site.
plans77=[]
for village,people,clinics in [('A',5000,1),('B',10000,2)]:
 pop=(10000+people,20000-people);base=(5+clinics,5-clinics)
 for addP,addQ in product(range(3),repeat=2):
  if addP+addQ>2 or(addP and addQ):continue
  if all(base[i]+(addP,addQ)[i]>=2*(pop[i]//5000)for i in range(2)):plans77.append((village,addP,addQ))
ck(77,'population and facility reassignment coupled to one-county additions',plans77==[('A',0,2)])
ck(78,'different scale units and one duplicated route interval',3*3+4*2-3==14)
costs79=((5,10,20),(5,40,35),(35,5,15));assign79=[(sum(costs79[i][v]for i,v in enumerate(p)),p)for p in permutations(range(3))]
ck(79,'all one-to-one direct transport assignments',min(v for v,p in assign79)==30 and {p for v,p in assign79 if v==30}=={(1,0,2),(2,0,1)})
x80=12-2-5;y80=11-2-3;g80=graph([('G','A',x80),('G','B',y80),('A','B',2),('B','T',5)])
ck(80,'recover two missing labels before respecting new closure',(x80,y80)==(5,6)and shortest(g80,'G','T')==11)
ck(81,'internal jurisdiction borders counted from both sides',(12+14+10-20)//2==8 and 2*(2+4)+2*(3+4)+2*(1+4)==36 and 2*(6+4)==20)
edges82=[('G','A',2),('A','T',2),('A','G',2),('G','B',4),('B','T',1),('T','B',1),('B','G',3),('T','A',8)]
def cost82(eligible):
 g=graph(edges82,True)
 def nexts(s):
  u,used,seen=s
  for v,w in g[u]:
   yield(v,used,int(seen or v=='T')),w
   if not used and (u,v)in eligible:yield(v,1,int(seen or v=='T')),0
 return state_shortest(('G',0,0),lambda s:s[0]=='G'and s[2],nexts)
ck(82,'one eligible fare voucher coupled across outward and return routes',cost82({('G','B'),('T','A')})==5 and cost82({('T','A')})==6 and cost82(set())==8)
base83={('A','B'),('B','A'),('C','D'),('D','C'),('E','F'),('F','E')}
def connected83(added):
 edges=base83|set(added)
 for start in 'ABCDEF':
  seen={start};queue=[start]
  while queue:
   u=queue.pop()
   for a,b in edges:
    if a==u and b not in seen:seen.add(b);queue.append(b)
  if len(seen)!=6:return False
 return True
possible83=[(a,b)for a,b in permutations('ABCDEF',2)if(a,b)not in base83]
ck(83,'minimum arrows joining three strongly connected road components',not any(connected83(ss)for n in range(3)for ss in combinations(possible83,n))and connected83([('B','C'),('D','E'),('F','A')])and not connected83([('B','C'),('D','A'),('F','D')]))
coord84={k:(j%3,j//3)for j,k in enumerate('ABCDEF')}
def connected_cells84(ss):
 seen={next(iter(ss))};queue=list(seen)
 while queue:
  u=queue.pop()
  for v in ss:
   if v not in seen and manhattan(coord84[u],coord84[v])==1:seen.add(v);queue.append(v)
 return seen==set(ss)
partitions84=[set(ss)for ss in combinations('ABCDE',3)if'A'in ss and connected_cells84(set(ss))and connected_cells84(set('ABCDEF')-set(ss))]
ck(84,'all connected named zone partitions with two anchors',partitions84==[set('ABC'),set('ABD'),set('ADE')])
posts85={'N':((1,0),2),'E':((2,1),2),'S':((1,2),2),'W':((0,1),1)};villages85=list(product((0,2),repeat=2));valid85=[]
for n in range(1,5):
 for ss in combinations(posts85,n):
  okay=False
  for assignment in product(ss,repeat=4):
   if all(assignment.count(p)<=posts85[p][1]for p in ss)and all(manhattan(v,posts85[p][0])<=1 for v,p in zip(villages85,assignment)):okay=True;break
  if okay:valid85.append(ss)
ck(85,'distance coverage plus one asymmetric post capacity',min(map(len,valid85))==2 and [ss for ss in valid85 if len(ss)==2]==[('N','S')])
directions86=((0,-1),(1,0),(0,1),(-1,0))
def next86(s):
 x,y,h=s
 for nh in(h,(h-1)%4):
  dx,dy=directions86[nh];xx,yy=x+dx,y+dy
  if 0<=xx<3 and 0<=yy<3:yield(xx,yy,nh),1
ck(86,'heading-aware shortest path with left turns only',state_shortest((1,1,0),lambda s:s[:2]==(2,1),next86)==5)
possible87=[(1,1),(2,1),(1,2),(2,2)];clinics87=[(0,1),(3,2)]
d87=[[manhattan(p,c)for c in clinics87]for p in possible87]
ck(87,'fixed destination versus destination selected after location is known',d87==[[1,3],[2,2],[2,2],[3,1]]and min(max(row[j]for row in d87)for j in range(2))==3 and max(min(row)for row in d87)==2)
# 88: one common unknown distortion state applies to all three routes.
lengths88={'P':(6,18),'Q':(18,6),'R':(12,12)}
worlds88={name:tuple((h//sx+v//sy)*50 for sx,sy in[(2,3),(3,2)])for name,(h,v)in lengths88.items()}
worst88={name:max(values)for name,values in worlds88.items()}
ck(88,'minimize worst route length over two possible axis corrections',worlds88=={'P':(450,550),'Q':(550,450),'R':(500,500)}and min(worst88,key=worst88.get)=='R')
walk89=graph([('G','L',5),('G','M',4),('L','M',3)])
def next89(s):
 u,bike,mask=s
 for v,w in walk89[u]:yield(v,bike,mask|{'L':1,'M':2}.get(v,0)),w
 if u==bike and u in'GL':
  v='L'if u=='G'else'G';yield(v,v,mask|{'L':1}.get(v,0)),2
ck(89,'visitor and parked bicycle positions both tracked',state_shortest(('G','G',0),lambda s:s==('G','G',3),next89)==10)
old90=((0,0),(2,0),(1,2),(3,2));new90=((1,1),(3,1),(2,3),(5,3));shifts90=[(b[0]-a[0],b[1]-a[1])for a,b in zip(old90,new90)]
valid90=[(dx,dy)for dx,dy in product(range(-5,6),repeat=2)if shifts90.count((dx,dy))==3]
ck(90,'one bad control point and inverse relabeling for an unseen point',valid90==[(1,1)]and tuple(a+b for a,b in zip(old90[3],valid90[0]))==(4,3)and tuple(a-b for a,b in zip((4,4),valid90[0]))==(3,3))
edges91=list(combinations('ABCD',2));g91={k:[]for k in'ABCD'}
for j,(a,b)in enumerate(edges91):g91[a].append((b,j));g91[b].append((a,j))
def next91(s):
 u,mask=s
 for v,j in g91[u]:yield(v,mask|1<<j),1
ck(91,'minimum closed inspection of every road rather than every place',state_shortest(('A',0),lambda s:s==('A',63),next91)==8)
ranks92=[]
for x in(4,6,8):
 meet=max(x,2+(12-x)//2);finish=max(meet+x,meet+(12-x)//2);ranks92.append((finish,x,meet))
ck(92,'meeting waits and both return trips',ranks92==[(10,4,6),(12,6,6),(16,8,8)])
def ring93(a,b):return min((a-b)%12,(b-a)%12)
locations93=[x for x in range(12)if ring93(x,0)==2 and ring93(x,6)==4 and ring93(x,3)<ring93(x,9)]
ck(93,'inverse position on walking ring then one-way vehicle return',locations93==[2]and(0-locations93[0])%12==10)
# 94: all 64 candidate road subsets; remove an entire hub and its incident roads.
base94={frozenset(e)for e in [('G','H'),('H','A'),('H','B'),('B','J'),('J','C'),('J','D')]}
extra94=[('G','C',2),('G','D',3),('A','B',1),('A','C',3),('C','D',1),('B','D',2)]
def resilient94(chosen):
 edges=base94|{frozenset(extra94[j][:2])for j in chosen}
 for closed in 'HJ':
  active=[tuple(e)for e in edges if closed not in e];seen={'G'};todo=['G']
  while todo:
   u=todo.pop()
   for a,b in active:
    if u not in(a,b):continue
    v=b if u==a else a
    if v not in seen:seen.add(v);todo.append(v)
  if not set('ABCD')<=seen:return False
 return True
valid94=[(sum(extra94[j][2]for j in ss),ss)for n in range(7)for ss in combinations(range(6),n)if resilient94(ss)]
ck(94,'minimum new-road budget robust to either hub closure',min(x[0]for x in valid94)==4 and [ss for cost,ss in valid94 if cost==4]==[(0,2,4)])
# 95: two walkers must both reach a meeting point before one scheduled departure.
walks95={'A':(2,5),'B':(4,3),'C':(1,6),'D':(2,3)};deps95={'A':(5,9),'B':(4,8),'C':(5,9),'D':(3,7)};ride95={'A':3,'B':3,'C':1,'D':1};fare95={'A':2,'B':2,'C':1,'D':3}
plans95=[]
for place,walks in walks95.items():
 for dep in deps95[place]:
  if max(walks)<=dep and fare95[place]<=2:plans95.append((dep+ride95[place],place,dep,fare95[place]))
ck(95,'earliest joint arrival with shared fare and departure timetable',min(plans95)==(7,'B',4,2)and min(x[0]for x in plans95 if x[1]=='A')==8 and min(x[0]for x in plans95 if x[1]=='C')==10 and not any(x[1]=='D'for x in plans95))
reachable96={(1,1,0)};history96={0:reachable96}
for step in range(1,8):
 out=set()
 for x,y,used in reachable96:
  for dx,dy in directions86:
   xx,yy=x+dx,y+dy
   if 0<=xx<3 and 0<=yy<3:out.add((xx,yy,used))
  if not used and(x,y)in((1,1),(2,2)):
   xx,yy=(2,2)if(x,y)==(1,1)else(1,1);out.add((xx,yy,1))
 reachable96=out;history96[step]=out
claims96=[(7,(1,1)),(6,(2,1)),(6,(1,1)),(7,(2,1))]
uses96=[{used for x,y,used in history96[n]if(x,y)==end}for n,end in claims96]
ck(96,'grid parity with one optional same-color diagonal',uses96==[{1},{1},{0},{0}])
delivery97=(2,2,5,6)
def partitions97(items):
 if not items:yield[];return
 a,*rest=items
 for groups in partitions97(rest):
  yield[[a]]+groups
  for i,g in enumerate(groups):
   if len(g)<3:yield groups[:i]+[[a]+g]+groups[i+1:]
lengths97=[sum(2*max(delivery97[i]for i in g)for g in groups)for groups in partitions97(list(range(4)))]
ck(97,'minimum delivery trips allowing a location demand to be split',min(lengths97)==16)
record98=[('A','B',2),('B','C',2),('A','D',2),('D','C',2),('A','C',5)];repairs98=[]
for j in range(5):
 for value in range(1,16):
  if value==record98[j][2]:continue
  records=list(record98);a,b,_=records[j];records[j]=(a,b,value);g=graph(records)
  if all(shortest(g,a,b)==w for a,b,w in records):repairs98.append((j,value))
ck(98,'unique bad shortest-distance record with all feasible repairs',repairs98==[(4,1),(4,2),(4,3),(4,4)])
paths99=list(product('ABC','DE','FH'));roundtrips99=[(a,b)for a,b in product(paths99,repeat=2)if all(x!=y for x,y in zip(a,b))]
ck(99,'all ordered outward/return checkpoint choices with no repeated post',len(paths99)==12 and len(roundtrips99)==24)
branches100={'A':(1,2),'B':(2,5),'C':(3,6)};visits100=[]
for n in range(1,4):
 for ss in combinations(branches100,n):
  length=2*(2+sum(branches100[k][0]for k in ss));books=sum(branches100[k][1]for k in ss)
  if length<=12:visits100.append((books,length,''.join(ss)))
ck(100,'shared trunk and maximum collection under round-trip distance budget',max(v[0]for v in visits100)==8 and[v for v in visits100 if v[0]==8]==[(8,12,'AC')])
if __name__=='__main__':
 for n,label in checks:print(f'{n}: OK — {label}')
 print(f'{len(checks)} aspek model berhingga lulus; seluruh bahasa, gambar, batas data, dan tingkat penalaran tetap memerlukan pembacaan manual.')
