"""Pemeriksaan terarah aspek formal; bukan pengganti pembacaan100set."""
from pathlib import Path
from itertools import permutations,combinations,product
import csv,json
p=Path(__file__).resolve().parent
rows=list(csv.DictReader((p/'impor.csv').open()))
results=[]
def check(n,ok,computed,fragment):
    assert ok,(n,computed)
    row=rows[n-1]; answer=row[row['kunci'].lower()]
    assert fragment in answer,(n,answer,fragment)
    results.append({'nomor':n,'hasil':computed,'status':'lulus'})
check(61,len(set(['Raka','Raka','Sari','Sari','Nani','Nani']))==3,3,'3 orang')
skills=[{'buku','air'},{'buku'},{'air','tamu'}]
valid=[a for a in permutations(['buku','air','tamu']) if all(t in s for t,s in zip(a,skills))]
check(63,valid==[('air','buku','tamu')],valid,'Yani menyiram, Tio menata buku, Mela menyambut')
# Independent conservation equations, allowed directed book transfers.
solutions=[(x,y) for x in range(9) for y in range(13) if (1+y,3+x-y,8-x)==(4,4,4)]
check(66,solutions==[(4,3)],min(x+y for x,y in solutions),'7 perpindahan')
ss=[{'buku','air'},{'air','tamu'},{'buku','tamu'}]
robust=[]
for k in range(1,4):
 for group in combinations(range(3),k):
  if all(set().union(*(ss[j] for j in group if j!=gone))=={'buku','air','tamu'} for gone in group):robust.append(group)
check(69,min(map(len,robust))==3,robust,'3 orang')
# Enumerate all one-task positive cuts and assignments to exactly2 each.
cuts=[]
for idx,w in enumerate([3,2,1]):
 for left in range(1,w):
  pieces=[3,2,1];pieces.pop(idx);pieces += [left,w-left]
  if any(all(sum(v for v,g in zip(pieces,assignment) if g==person)==2 for person in range(3)) for assignment in product(range(3),repeat=4)):
   cuts.append((w,left,w-left))
check(71,set(cuts)=={(3,1,2),(3,2,1)},cuts,'bagi tugas 3 menjadi 2 dan 1')
base=[{'permainan','tanaman'},{'tanaman','tulis'},{'permainan','tulis'}]
safe=[]
for pair in combinations(range(3),2):
 if all(set().union(*(base[j]-({'tulis'} if blocked and j==2 else set()) for j in pair))=={'permainan','tanaman','tulis'} for blocked in (False,True)):safe.append(pair)
check(74,safe==[(0,1),(1,2)],safe,'P dan Q, atau Q dan R')
children={'Raka':{'Danu','Lila'},'Sari':{'Tari'}}
pairs=[a for a in permutations(['Danu','Lila','Tari'],2) if a[0] not in children['Raka'] and a[1] not in children['Sari']]
check(77,len(pairs)==2,pairs,'2 pilihan')
name_orders=[(a,b,'Sari') for a in ['Bima','Nani'] for b in ['Bima','Nani'] if a!=b]
check(79,len(name_orders)==2,name_orders,'Dua:')
orders=[a for a in permutations(['Puri','Rena','Tami','Seno','Wira']) if a[2]=='Puri' and a.index('Rena')<2 and abs(a.index('Rena')-a.index('Tami'))==1 and abs(a.index('Seno')-a.index('Wira'))==1]
check(81,len(orders)==4,orders,'Empat urutan')
edges=[('Danu','Raka'),('Raka','Nani'),('Raka','Sari'),('Sari','Tari')]
valid=[]
for mask in product([False,True],repeat=4):
 reached={'Danu'}
 for _ in range(4):
  reached|={b for (a,b),used in zip(edges,mask) if used and a in reached}
 if {'Nani','Tari'}<=reached:valid.append(sum(mask))
check(85,min(valid)==4,min(valid),'Empat kiriman')
# TaskA mat, B books, Cstory,Dwelcome; skill and predecessor constrained.
schedules=[]
for starts in product(range(3),repeat=4):
 if not(starts[2]>max(starts[0],starts[1]) and starts[3]>starts[0]):continue
 for actors in product(*[('Arga',),('Beni','Cila'),('Cila',),('Beni',)]):
  if len(set(zip(starts,actors)))==4:schedules.append(max(starts)+1)
check(86,min(schedules)==2,min(schedules),'Dua giliran')
skills=[{'buku','air'},{'air','tamu'},{'tamu','buku'}]
valid=[a for a in permutations(['buku','air','tamu']) if all(t in s for t,s in zip(a,skills))]
check(90,len(valid)==2,valid,'Dua pembagian')
skills=[{'buku','air'},{'buku','tamu'},{'air','tamu'}];initial=('buku','air','tamu')
valid=[a for a in permutations(initial) if all(t in s for t,s in zip(a,skills))]
changes=[sum(a!=b for a,b in zip(x,initial)) for x in valid]
check(95,min(changes)==2,{'valid':valid,'changes':changes},'Dua orang')
avail=[{'Rab','Jum'},{'Rab','Kam'},{'Kam','Jum'}]
cover=[a for k in range(1,4) for a in combinations(['Rab','Kam','Jum'],k) if all(set(a)&s for s in avail)]
check(98,min(map(len,cover))==2,cover,'Dua hari;')
visits=[g for g in combinations(['Nila','Oki','Puri','Raka'],2) if 'Nila'in g and 'Puri'not in g]
check(100,len(visits)==2,visits,'Dua pembagian:')
report={'status':'lulus','aspek':len(results),'scope':'15 aspek formal terarah pada15butir; tidak menyatakan seluruh semantik100soal diverifikasi otomatis.','results':results}
(p/'hasil-pemeriksaan-terarah.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'lulus','aspek':len(results)},ensure_ascii=False))
