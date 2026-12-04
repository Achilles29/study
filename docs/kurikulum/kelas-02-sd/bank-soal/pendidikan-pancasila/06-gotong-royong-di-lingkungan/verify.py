"""Model terbatas asli untuk 26 aspek soal; bukan pengganti penilaian bahasa/sikap."""
from itertools import permutations,combinations,product
from collections import deque
import json
passed=[]
def check(n,what,condition):
    assert condition,(n,what)
    passed.append({'number':n,'aspect':what})
# 61: catatan spesifik dan tanda anonim tidak menetapkan pot atau label yang hilang.
need={'P1','P2','P3','P4','L1','L2','L3'};done=need-{'P4','L3'}
check(61,'dua kekurangan sebelum tanda anonim',need-done=={'P4','L3'} and all(len(need-(done|{x}))==1 for x in ['P4','L3']))
# 62: penempatan orang ke tiga tahap berurutan.
avail={'Lina':{0},'Banu':{1,2},'Nisa':{2}}
solutions=[p for p in permutations(avail) if all(i in avail[x] for i,x in enumerate(p))]
check(62,'ketersediaan tiga tahap',solutions==[('Lina','Banu','Nisa')])
known={1,2}|{2,3}; worlds=[known|{x} for x in range(1,5)]
check(64,'tanda tambahan bisa mengulang pot',known=={1,2,3} and any(4 not in s for s in worlds) and any(4 in s for s in worlds))
# 65: enumerate integer start times under two prerequisite chains.
ends=[s+1 for s in range(12) if s>=4+2 and s>=3]
check(65,'jalur tulisan-pemeriksaan dan persiapan paralel',min(ends)==7)
help={'A':{'wadah','petunjuk'},'B':{'pot','wadah'},'C':{'pot','jalan'}}
sol=[p for p in combinations(help,2) if {'petunjuk','pot','jalan'}<=set.union(*(help[x] for x in p))]
check(67,'dua bantuan menutup semua kebutuhan',sol==[('A','C')])
inside={'K1','K2'};inside.remove('K2');inside.add('K3')
check(68,'arus masuk keluar lima kertas',inside=={'K1','K3'} and set('K'+str(n) for n in range(1,6))-inside=={'K2','K4','K5'})
skills={'Rini':{'tulis'},'Seno':{'tulis','tata'},'Nala':{'tata'},'Bima':{'tata'}}
feasible=[pair for pair in combinations(skills,2) if all('tulis' in skills[x] for x in pair) and all('tata' in skills[x] for x in skills if x not in pair)]
check(70,'dua penulis harus tetap pada penulisan',feasible==[('Rini','Seno')])
repaired=[(11,12),(15,14),(13,12),(15,9)]
check(71,'satu koreksi waktu mengikuti dua prasyarat',[10<a<b for a,b in repaired]==[True,False,False,False])
check(72,'giliran C dipindah keluar batas A/B',3+1+2==6 and 3+1+1+2>6)
initial={1,2,3}|{3,4}|{5};damaged={2,5};remaining=set(range(1,7))-(initial-damaged)
check(75,'kesiapan setelah kerusakan dan satu belum dibuat',remaining=={2,5,6})
first={'P1','P3'};second={'P2','P3'}
changes=[]
for old in second:
 for new in {'P1','P2','P3','P4'}-second:
  revised=(second-{old})|{new}
  if not first&revised and first|revised=={'P1','P2','P3','P4'}:changes.append((old,new))
check(77,'perbaikan satu kode pot tanpa tumpang tindih',changes==[('P3','P4')])
avail={'Santi':{1,2},'Iwan':{2,3},'Rara':{1}}
sol=[dict(zip(p,range(1,4))) for p in permutations(avail) if all(i in avail[n] for i,n in enumerate(p,1))]
check(79,'penataan ulang tiga waktu',sol==[{'Rara':1,'Santi':2,'Iwan':3}])
morning={'Ani','Bayu','Cici'};names=morning|{'Danu','Eka','Fira'}
unions=[morning|{'Danu'}|set(p) for p in combinations(names-{'Danu'},2)]
check(82,'rentang nama gabungan dengan dua nama hilang',(min(map(len,unions)),max(map(len,unions)))==(4,6))
writing=[max(k,5-k) for k in range(6)]
check(83,'pembagian lima label utuh ke dua penulis',min(writing)+2==5)
# 85: forward closure under dependent starts; adult example breaks only the start cycle.
def closure(seed):
 s=set(seed)
 while True:
  t=s.copy()
  if 'contoh' in s:t.add('tulisan')
  if 'tulisan' in s:t.update({'contoh','diperiksa'})
  if 'diperiksa' in s:t.add('terpasang')
  if t==s:return s
  s=t
check(85,'awal luar memutus saling tunggu tanpa menghapus pemeriksaan','terpasang' not in closure(set()) and {'tulisan','diperiksa','terpasang'}<=closure({'contoh'}))
# 86: all orders of three separate tasks, same owner for two writing tasks.
tasks=[('W1','W',2),('W2','W',2),('D','D',3)]
costs=[]
for p in permutations(tasks):
 switches=sum(a[1]!=b[1] for a,b in zip(p,p[1:]))
 costs.append((sum(x[2] for x in p)+switches,p))
check(86,'urutan mengurangi pergantian pemakai',min(x[0] for x in costs)==8 and all(p[0][1]==p[1][1] or p[1][1]==p[2][1] for c,p in costs if c==8))
check(88,'sisa benda dan kapasitas wadah',(4-2)+(3-1)==4 and 1*3<4<=2*3)
people=['Rina','Beni','Sari','Tono'];original={'Rina':'Beni','Beni':'Rina','Sari':'Tono','Tono':'Rina'}
repairs=[]
for who in people:
 for target in people:
  d=original|{who:target}
  if len(set(d.values()))==4 and all(k!=v for k,v in d.items()):repairs.append((who,target))
offered=[('Tono','Sari'),('Tono','Beni'),('Sari','Rina'),('Beni','Beni')]
check(89,'dua perubahan sah secara umum, satu tercantum pada empat opsi',set(repairs)=={('Beni','Sari'),('Tono','Sari')} and [x in repairs for x in offered]==[True,False,False,False])
contributions={'Banu':{1,2},'Nara':{3},'Cici':{4}}
check(91,'atribusi penataan setelah dua perubahan',set.union(*contributions.values())=={1,2,3,4} and [len(contributions[x]) for x in ['Banu','Nara','Cici']]==[2,1,1])
places=['pintu','rak','wadah','meja'];allow=[{'pintu','rak'},{'rak'},{'pintu','meja'},{'wadah','meja'}]
sol=[p for p in permutations(places) if all(x in a for x,a in zip(p,allow))]
check(92,'empat tempat dengan tiga hubungan paksaan',sol==[('pintu','rak','meja','wadah')])
items={'P':({'petunjuk','pot'},4),'Q':({'pot','jalan'},3),'R':({'petunjuk'},2),'S':({'jalan'},2)}
plans=[]
for k in range(1,5):
 for p in combinations(items,k):
  if {'petunjuk','pot','jalan'}<=set.union(*(items[x][0] for x in p)):plans.append((sum(items[x][1] for x in p),p))
check(93,'optimasi cakupan dan waktu',sorted(plans)[0]==(5,('Q','R')) and sum(c==5 for c,p in plans)==1)
borrow=set(range(5));returned=set(range(3))|{99}
check(94,'nama pengembali luar daftar mengurangi kecocokan',len(borrow-returned)==2)
check(96,'dua tahap tugas utuh dan pemeriksaan akhir',min(max(k,3-k) for k in range(4))*2+min(max(k,2-k) for k in range(3))*2+1==7)
# 97: BFS all pairwise swaps of a 3/2 split, retaining sizes.
start=frozenset({'R1','T1','T2'});goal=frozenset({'R1','R2','R3'});alltools=goal|{'T1','T2'}
q=deque([(start,0)]);seen={start};answer=None
while q:
 s,d=q.popleft()
 if s==goal:answer=d;break
 for x in s:
  for y in alltools-s:
   t=(s-{x})|{y}
   if t not in seen:seen.add(t);q.append((t,d+1))
check(97,'semua pertukaran satu-satu minimum dua',answer==2)
worlds=[p for p in product('WT',repeat=4) if p[0]=='W' and 0<p.count('T')<p.count('W')]
check(98,'empat anak kedua jenis dan penulis lebih banyak',len(worlds)==3 and {p.count('W') for p in worlds}=={3} and len({p.index('T') for p in worlds})==3)
promise={'P1','P2','P3','P4','L1','L2','L3'};done={'P1','P2','P3','P4','L1','L2','K1','K2'}
check(99,'cakupan janji bukan jumlah sembarang benda',promise-done=={'L3'} and len(done-promise)==2)
print(json.dumps({'bounded_aspects':len(passed),'checks':passed},ensure_ascii=False,indent=2))
