"""Aspek terhingga soal08; bukan uji empiris kesulitan, penilaian karakter, atau audit hukum."""
from itertools import combinations,permutations,product
from collections import deque,Counter
import json
checks=[]
def check(n,label,condition):
 assert condition,(n,label)
 checks.append({'number':n,'aspect':label})
# 61 Track identities and classes; a card in the shelf is not a returned book.
books={f'A{i}'for i in range(1,5)};shelf=books-{'A1','A3'};shelf.add('A3');shelf.add('B2')
check(61,'jumlah benda berbeda dari buku yang kembali',len(shelf)==4 and shelf&books=={'A2','A3','A4'} and books-shelf=={'A1'})
# 62 Matrix transformations of a learning card, not physical handling of a flag.
original=(('R','R','R'),('W','W','W'))
def rotate(m):return tuple(tuple(reversed(row)) for row in reversed(m))
def mirror(m):return tuple(tuple(reversed(row))for row in m)
current=mirror(rotate(original))
check(62,'putar180 lalu cermin mendatar dan pemulihan vertikal',current==(('W','W','W'),('R','R','R')) and tuple(reversed(current))==original and mirror(current)!=original)
# 64 Each authorized action solves only its own access condition.
worlds={s:(('box' in s),('card'in s)) for k in range(3)for s in combinations(['box','card'],k)}
check(64,'satu tindakan belum memenuhi dua hambatan',all(not all(v)for s,v in worlds.items() if len(s)<2) and all(worlds[('box','card')]))
# 65 Offered placements as (unobscured, clear corridor, size condition met).
plans=[(True,True,True),(True,False,True),(False,True,True),(True,True,False)]
check(65,'penempatan dengan dua tujuan dan syarat ukuran',[all(p)for p in plans]==[True,False,False,False])
# 67 Rows all have same width and height; color counts represent areas.
patterns={'P':('R','R','R','W'),'Q':('R','R','W','W'),'R':('W','W','R','R')}
def valid_flag(rows):return rows.count('R')==rows.count('W') and rows[0]=='R' and rows[-1]=='W' and rows==tuple(sorted(rows,key=lambda x:0 if x=='R'else 1))
check(67,'kesamaan luas dan urutan bidang',[n for n,r in patterns.items()if valid_flag(r)]==['Q'])
# 68 Exhaust possible integer installation starts after both drying and side work.
finishes=[start+1 for start in range(12)if start>=5 and start>=3+2]
check(68,'pengeringan paralel dengan dua pekerjaan berurutan',min(finishes)==6)
initial={1,2,3};worlds=[initial|{3,x} for x in [4,5]]
check(69,'dua buku berbeda dengan satu nomor belum terbaca',all(len(s&{4,5})==1 for s in worlds) and set.intersection(*worlds)=={1,2,3} and set.union(*worlds)==set(range(1,6)))
# 70 Version-specific evidence for three aspects.
records={('judul','old'),('gantungan','new'),('izin','old'),('izin','new')}
needed={(a,'new')for a in ['judul','gantungan','izin']}
check(70,'bukti lama untuk kartu yang diganti',needed-records=={('judul','new')})
# 74 Cards retain code identity across location updates.
locations={'B1':'pinjam','B2':'pinjam','B3':'B'};locations.update(B1='B',B2='A')
check(74,'pengembalian dan perpindahan ke rak lain',{k for k,v in locations.items()if v=='B'}=={'B1','B3'} and locations['B2']=='A')
# 75 Same width permits vertical assembly; Q red area two, white area one.
red=2;white=1;extra_options=[0,1,2]
valid=[x for x in extra_options if red==white+x]
check(75,'tambahan putih membuat luas sama',valid==[1] and 2+1==3)
# 76 Availability depends on possession AND permission, with separate updates.
possessed={'S1','S2','S3','P'};permitted={'S1','S2','S3'}
initial_ready=possessed&permitted;possessed.remove('S3');permitted.add('P')
check(76,'keluar satu barang dan masuk satu izin',len(initial_ready)==3 and possessed&permitted=={'S1','S2','P'} and len(possessed&permitted)<4)
# 77 Copy is a new object with an existing content ID.
physical=[(i,i)for i in range(1,6)];physical.remove((3,3));physical.append(('copy',3));physical.append((3,3))
check(77,'enam kartu fisik lima isi',len(physical)==6 and len({content for object_id,content in physical})==5)
# 78 Counterexample when waiting=true: old duty still applies, revised one not.
worlds=[(waiting,True,not waiting)for waiting in [False,True]]
check(78,'syarat tambahan mempersempit keadaan pengembalian',worlds==[(False,True,True),(True,True,False)])
# 79 Compare all allowed return starts; no examination before card arrangement.
finishes={s:max(4+2,s+3)for s in range(7)}
check(79,'pengembalian bebas dapat paralel pada jalur kritis',min(finishes.values())==6 and finishes[0]==6 and finishes[4]==7 and finishes[6]==9)
# 85 Labels stay on boxes while positions are swapped.
positions={'left':'C1','right':'C2'};positions['left'],positions['right']=positions['right'],positions['left']
permission={'C1':'common_allowed','C2':'private_needs_owner'}
check(85,'izin ikut identitas kotak bukan posisi',positions['left']=='C2' and permission[positions['left']]=='private_needs_owner')
needed=set(product(range(1,7),['front','back']))
known={(n,'front')for n in [1,2,3]}|{(n,'back')for n in [3,4,5,6]}
missing=needed-known
check(86,'cakupan pasangan kartu dan sisi',missing=={(1,'back'),(2,'back'),(4,'front'),(5,'front'),(6,'front')} and len(known)==7)
# 88 Bin capacities and object-specific permissions, enumerate all assignments.
allowed=[{'A'},{'A','B'},{'B'}];sol=[]
for xs in product('AB',repeat=3):
 if all(x in a for x,a in zip(xs,allowed)) and xs.count('A')<=1 and xs.count('B')<=2:sol.append(xs)
check(88,'tempat terbatas bagi satu kotak tidak ditutup kotak fleksibel',sol==[('A','B','B')])
# 90 (permission, clear path, quiet) for the four offered situations in source order.
worlds=[(True,True,False),(True,False,True),(False,True,True),(True,True,True)]
counter=[permit and not quiet and permit and clear for permit,clear,quiet in worlds]
check(90,'satu keadaan memisahkan dua kelompok syarat',counter==[True,False,False,False])
# 93 Two separate changes can each suffice; rack movement not necessary.
observed=[(False,False,False),(True,False,True),(False,True,True)]
check(93,'contoh membantah rak wajib dan dua perubahan wajib',any(clear and not rack and table for table,rack,clear in observed) and any(clear and not(table and rack)for table,rack,clear in observed))
# 94 Worst case count unknown between 3 and 4; choose minimum prepared seats.
feasible=[extra for extra in range(3)if all(2+extra>=users for users in [3,4])]
check(94,'tambahan minimum menjamin dua kemungkinan kebutuhan',min(feasible)==2)
# 95 BFS all two-label swaps, with three-cycle initial permutation.
start=('lagu','lambang','bendera');goal=('bendera','lagu','lambang');q=deque([(start,0)]);seen={start};distance=None
while q:
 state,d=q.popleft()
 if state==goal:distance=d;break
 for i,j in combinations(range(3),2):
  t=list(state);t[i],t[j]=t[j],t[i];t=tuple(t)
  if t not in seen:seen.add(t);q.append((t,d+1))
t=list(start);t[0],t[2]=t[2],t[0];t[1],t[2]=t[2],t[1]
check(95,'permutasi tiga label minimum dua pertukaran',distance==2 and tuple(t)==goal)
# 96 Equal durations two minutes allow exact discrete rounds. Each person stage0 -> table -> rack -> done.
start=(0,0,0,0);goal=(2,2,2,2);q=deque([(start,0)]);seen={start};answer=None
while q:
 state,rounds=q.popleft()
 if state==goal:answer=2*rounds;break
 table=[i for i,s in enumerate(state)if s==0];rack=[i for i,s in enumerate(state)if s==1]
 for nt in range(min(2,len(table))+1):
  for ts in combinations(table,nt):
   for nr in range(min(1,len(rack))+1):
    for rs in combinations(rack,nr):
     if not ts and not rs:continue
     t=list(state)
     for i in ts:t[i]=1
     for i in rs:t[i]=2
     t=tuple(t)
     if t not in seen:seen.add(t);q.append((t,rounds+1))
check(96,'empat anak dua stasiun urutan per anak dan kapasitas2/1',answer==10)
# 99 Knowledge matrix. Answers not used remain wrong even if chosen final fields are correct.
correct={'flag':'MerahPutih','anthem':'IndonesiaRaya','emblem':'GarudaPancasila'}
answers={'Rina':{'flag':'MerahPutih','anthem':'GarudaPancasila','emblem':'IndonesiaRaya'},'Beni':{'flag':'GarudaPancasila','anthem':'IndonesiaRaya','emblem':'MerahPutih'},'Cici':correct.copy()}
combined={'flag':answers['Rina']['flag'],'anthem':answers['Beni']['anthem'],'emblem':answers['Cici']['emblem']}
check(99,'bagian benar dari tiga sumber tidak membenarkan seluruh sumber',combined==correct and answers['Rina']!=correct and answers['Beni']!=correct)
print(json.dumps({'bounded_aspects':len(checks),'checks':checks},ensure_ascii=False,indent=2))
