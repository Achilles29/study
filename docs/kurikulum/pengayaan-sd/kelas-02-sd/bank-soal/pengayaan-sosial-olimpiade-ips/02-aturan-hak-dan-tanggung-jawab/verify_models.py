"""13 aspek terarah, bukan penilaian otomatis100semantik."""
from pathlib import Path
from itertools import product,permutations,combinations
from collections import deque
import json,csv
p=Path(__file__).resolve().parent;r=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));out=[]
def check(n,ok,result,fragment):
 assert ok,(n,result)
 assert fragment in r[n-1][r[n-1]['kunci'].lower()],n
 out.append({'nomor':n,'hasil':result,'status':'lulus'})
capacities=[1]+[2]*5
minimum=next(i for i in range(1,7)if sum(capacities[:i])>=6)
check(61,minimum==4,minimum,'Empat giliran')
# Smallest swaps for exact relocation of A/C/E; fixed other names need no move.
start=('A','C','E');goal=('E','A','C');q=deque([(start,0)]);seen={start}
while q:
 s,d=q.popleft()
 if s==goal:break
 for i,j in combinations(range(3),2):
  a=list(s);a[i],a[j]=a[j],a[i];a=tuple(a)
  if a not in seen:seen.add(a);q.append((a,d+1))
check(62,d==2,d,'Dua tindakan')
valid=[a for a in permutations('ABCD')if a.index('A')<a.index('B')<a.index('C')and abs(a.index('A')-a.index('D'))==1]
check(64,len(valid)==2,valid,'Dua urutan')
plans=[]
for read in (1,2):
 for music in range(1,5):
  for tidy in range(1,5):
   occupied=[read,read+1,music,tidy]
   if len(set(occupied))==4 and tidy>read+1 and tidy>music:plans.append((read,music,tidy))
check(65,plans==[(1,3,4),(2,1,4)],plans,'1–2 atau 2–3')
# Swap one item between two of3groups, retaining inventory exactly.
start=((3,0,0),(0,3,0),(0,0,3));goal=((1,1,1),)*3
q=deque([(start,0)]);seen={start}
while q:
 s,d=q.popleft()
 if s==goal:break
 for a,b in combinations(range(3),2):
  for x,y in product(range(3),repeat=2):
   if x==y or not s[a][x]or not s[b][y]:continue
   t=[list(g)for g in s];t[a][x]-=1;t[b][y]-=1;t[a][y]+=1;t[b][x]+=1;t=tuple(tuple(g)for g in t)
   if t not in seen:seen.add(t);q.append((t,d+1))
check(68,d==3,d,'Tiga pertukaran')
usul={'A':(3,6),'B':(2,4),'C':(4,6),'D':(1,2)}
opt=min((max(0,tools-2),name)for name,(tools,seats)in usul.items()if seats>=6)
check(71,opt==(1,'A'),opt,'Usul A, menambah satu alat')
plans=[(a,b)for a,b in product(range(3),repeat=2)if a+b==3and a*2<=4and b*2<=4]
check(74,max(plans)==(2,1),plans,'Dua pasangan pada giliran 1')
# Assign each of6names to1of3turns; capacity2 and A/Dsame.
initial=(1,1,2,2,3,3);changes=[]
for slots in product(range(1,4),repeat=6):
 if all(slots.count(k)==2for k in range(1,4))and slots[0]==slots[3]:changes.append(sum(a!=b for a,b in zip(slots,initial)))
check(76,min(changes)==2,min(changes),'Dua anak')
initial=('sore','pagi','pagi');choices=[('pagi',),('pagi','sore'),('sore',)]
plans=[s for s in product(*choices)if s.count('pagi')==2and s.count('sore')==1]
changes=[sum(a!=b for a,b in zip(s,initial))for s in plans]
check(79,min(changes)==2,{'plans':plans,'changes':changes},'Dua nama')
first=('buku','kertas','alat');second=('kertas','alat','buku')
valid=[last for last in permutations(first)if all(len({a,b,c})==3for a,b,c in zip(first,second,last))]
check(91,valid==[('alat','buku','kertas')],valid,'Ani alat, Budi buku, Cici kertas')
weights=(2,2,1,1,1,1)
valid=[]
for allocation in product(range(3),repeat=6):
 loads=[sum(w for w,g in zip(weights,allocation)if g==i)for i in range(3)]
 if len(set(loads))==1:valid.append(allocation)
check(93,not valid,{'total':sum(weights),'equal_allocations':len(valid)},'tidak dapat dipenuhi')
# All pairings of4children modulo tabletop labels.
pairings=[]
for x in ('S','T','U'):
 group1={'R',x};group2=set('RSTU')-group1
 if {'T','U'}in(group1,group2)and {'R','S'}not in(group1,group2):pairings.append((sorted(group1),sorted(group2)))
check(94,not pairings,pairings,'Tidak; pasangan Tono–Umi')
slots={'Ani':1,'Budi':1,'Cici':2,'Dodi':2,'Evi':3,'Fajar':3};visited={slots['Ani'],slots['Cici']}
for a,b in [('Ani','Cici'),('Cici','Evi')]:
 slots[a],slots[b]=slots[b],slots[a];visited|={slots['Ani'],slots['Cici']}
check(97,visited=={1,2,3},sorted(visited),'Ketiga giliran')
report={'status':'lulus','aspek':len(out),'scope':'13aspek formal terarah pada13butir; seluruh semantik100soal ditinjau dengan pembacaan actual, bukan diasumsikan dari model.','results':out}
(p/'hasil-pemeriksaan-terarah.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'lulus','aspek':len(out)},ensure_ascii=False))
