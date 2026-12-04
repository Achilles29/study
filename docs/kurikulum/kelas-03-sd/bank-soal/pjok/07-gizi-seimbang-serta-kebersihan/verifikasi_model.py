"""Pemeriksaan model terpisah; tidak menggantikan pembacaan makna soal."""
from itertools import combinations, permutations, product
from collections import deque
from datetime import datetime,timedelta
checks=[]
def ck(n,actual,expected):
 assert actual==expected,(n,actual,expected)
 checks.append(n)
ck(62,[(a,b,c,d) for a,b,c,d in product(range(13),repeat=4) if a+b==6 and c+d==6 and a==2*b and c==2*d],[(4,2,4,2)])
ck(63,sum(max(0,t-s) for s,t in zip((4,2,0,0),(2,1,1,2))),3)
# Q64: touch transmits a mark in either direction; cleaning removes only that object's mark.
def simulate(steps,marked):
 marked=set(marked)
 for op,*args in steps:
  if op=='clean':marked.discard(args[0])
  else:
   x,y=args
   if x in marked or y in marked:marked.update((x,y))
 return marked
ck(64,('spoon' in simulate([('clean','hand'),('touch','hand','handle'),('touch','hand','spoon')],{'hand','handle'}),'spoon' in simulate([('touch','hand','handle'),('clean','hand'),('touch','hand','spoon')],{'hand','handle'})),(True,False))
ready=[1,1,2,2,3,3];end=0
for t in ready:end=max(end,t)+1
ck(65,end,7)
base=datetime(2026,11,9)
limits=[min(base+timedelta(hours=o+d),base+timedelta(hours=24+g)) for o,d,g in [(8,24,18),(12,18,10),(10,24,7)]]
ck(66,sorted(range(3),key=limits.__getitem__),[1,2,0])
ck(67,[s for s in combinations('ABC',2) if {'A','B'}<=set(s) and sum({'A':2,'B':1,'C':1}[x] for x in s)<=3],[('A','B')])
ck(68,12-(7+9-6),2)
ck(70,[p for p in permutations(['tahu','ikan','telur']) if p[0]=='tahu' and p[1]!='ikan'],[('tahu','telur','ikan')])
def swapdistance(start,predicate,adjacent=False):
 q=deque([(tuple(start),0)]);seen={tuple(start)}
 while q:
  s,d=q.popleft()
  if predicate(s):return d
  pairs=[(i,i+1) for i in range(len(s)-1)] if adjacent else combinations(range(len(s)),2)
  for i,j in pairs:
   t=list(s);t[i],t[j]=t[j],t[i];t=tuple(t)
   if t not in seen:seen.add(t);q.append((t,d+1))
ck(71,swapdistance('DCBA',lambda s:s.index('A')<s.index('C') and s.index('B')<s.index('C')<s.index('D'),True),5)
ck(73,((3-1)+(2-1),4-(3+2-1)),(3,0))
ck(74,(3*3,4*2),(9,8))
ck(75,min(a+b for a in range(2) for b in range(8) if 1000*a+600*b>=2400),4)
ck(76,swapdistance(('wortel','telur','pisang'),lambda s:s==('pisang','wortel','telur')),2)
ck(78,[8+2,9+1],[10,10])
# Half-hour slots 10.00–10.30, 10.30–11.00, 11.00–11.30.
ck(79,[max(0,n-2) for n in (2,3,1)],[0,1,0])
fruit=[{'j','p'},{'p','a'},{'a','j'},{'j','p','a'}]
ck(80,[pair for pair in combinations(range(4),2) if not (fruit[pair[0]]&fruit[pair[1]]) and len(fruit[pair[0]]|fruit[pair[1]])==3],[])
cards=[({'pokok','lauk'},4),({'sayur','buah'},4),({'pokok','sayur'},3),({'lauk','buah'},3)]
ck(81,min(cards[i][1]+cards[j][1] for i,j in combinations(range(4),2) if len(cards[i][0]|cards[j][0])==4),6)
ck(82,max(min(10-2*t,6+t,8,7) for t in range(6)),7)
ck(83,[b for b in range(20) if 4*b==2*6],[3])
steps=[('touch','A','tray'),('clean','A'),('touch','A','tray'),('touch','B','tray'),('clean','B'),('touch','B','tray')]
valid=[]
for k in range(4):
 for gaps in combinations(range(7),k):
  state={'A','B'};a_ok=True
  for t in range(7):
   if t in gaps:state.discard('tray')
   if t<6:
    state=simulate([steps[t]],state)
    if t==2:a_ok='A' not in state
  if a_ok and 'B' not in state:valid.append(k)
ck(84,min(valid),2)
ck(85,[b for b in range(7) if 7+6-b<=10 and b<=6],[3,4,5,6])
ck(87,[(h,t) for h,t in product((False,True),repeat=2) if (h and t)!=t],[(False,True)])
ck(88,([min(o+3,11) for o in (8,9)],min(9+2,12)),([11,11],11))
ck(89,min(b for b in range(6) if 6+5-b<=8),3)
# Enumerate category counts of six menu cards, not medical quantities.
vals=[]
for masks in product(range(8),repeat=6):
 if sum(bool(m&1) for m in masks)==4 and sum(bool(m&2) for m in masks)==4 and sum(bool(m&4) for m in masks)==5:
  vals.append(masks.count(7))
ck(90,(min(vals),max(vals)),(1,4))
ck(91,max(2,3)+1+1,5)
ck(93,((4-2)+(3-2),6-(4+3-2)),(3,1))
ck(94,[s for s in permutations('NLBP') if s[0]=='N' and s.index('P')-s.index('B')>1],[('N','B','L','P')])
ck(97,[s for s in permutations('NJS') if all(x!=b for x,b in zip(s,'NJS'))],[('J','S','N'),('S','N','J')])
# Group one can consume x bananas and 4-x oranges, subject to stocks of three each.
ck(98,min((3-x)+(3-(4-x)) for x in range(4) if 0<=x<=3 and 0<=4-x<=3),2)
ck(99,((6-5)+(7-5)+1,10-(6+7-5)),(4,2))
needs={'A':(1,2),'B':(1,1),'C':(2,1)}
feasible=[s for k in range(4) for s in combinations('ABC',k) if sum(needs[x][0] for x in s)<=3 and sum(needs[x][1] for x in s)<=4]
ck(100,[s for s in feasible if len(s)==max(map(len,feasible))],[('A','B'),('A','C'),('B','C')])
print('PASS',len(checks),'model checks:',','.join(map(str,checks)))
