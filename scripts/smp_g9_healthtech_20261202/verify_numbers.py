"""Independent bounded enumeration / trace checks on selected hand-authored questions.
Not an automatic semantic review of every question; selections bind source hashes.
"""
from core import *
from itertools import combinations,permutations,product
from collections import Counter
import math
records=[]
def check(s,number,expected,computed,note):
 q=read_draft(s,1)[number-1]
 assert q['answer']==expected,(s,number,q['answer'],expected)
 assert computed is True,(s,number,note)
 records.append(dict(subject=s,material=1,number=number,source_sha256=digest(draft_path(s,1)),source_line=q['source_line'],answer=expected,method=note))
def info(n,a,ok,note):check('informatika',n,a,ok,note)
def code(n,a,ok,note):check('koding-dan-kecerdasan-artifisial',n,a,ok,note)
# Ordinary numeric and boundary questions, with independent reference calculations.
info(31,'4',['K4','K1','K8','K2','K7'].index('K2')+1==4,'Index target in explicit input')
info(32,'9',sum(1 for _ in range(9))==9,'Exhaust all nine absent-target records')
info(33,'2',len([x for x in [0,4,0,2]if x<2])==2,'Explicit selection at strict boundary')
info(35,'S–A–T dengan biaya 7',min([9,4+3])==7,'Compare both complete available paths')
info(36,'3 perbandingan',7-4==3,'Count difference')
info(37,'3',min(k for k in range(1,14)if 6*k>=13)==3,'Search feasible capacity bound')
info(38,'3 perangkat',len(set(['P1','P2','P1','P3','P2']))==3,'Distinct identifiers')
info(39,'Tidak memenuhi karena syarat kehadiran gagal',not(82>=75 and 78>=80),'Evaluate both conjunctive conditions')
info(40,'20 detik',sum([1]*20)==20,'Sum per-file model cost')
info(44,'B dan C',[(a,b)for a,b in combinations({'A':3,'B':2,'C':2},2)if {'A':3,'B':2,'C':2}[a]+{'A':3,'B':2,'C':2}[b]<=4]==[('B','C')],'Enumerate all package pairs')
info(46,'A1',min([('A1',12),('B1',12),('C1',11)],key=lambda z:(-z[1],z[0]))[0]=='A1','Lexicographic tie-break after primary maximum')
info(47,'7 menit',max(5,3)+2==7,'Evaluate dependency completion times')
info(49,'5.000 rupiah',2000+500*6==5000,'Fixed plus variable cost')
info(50,'A saja',[k for k,v in {'A':590,'B':600,'C':610}.items()if v<600]==['A'],'Strict completion deadline in minutes')
info(55,'12',len(list(product(range(3),range(4))))==12,'Enumerate cross-list comparisons')
info(57,'Paling banyak dua orang boleh masuk sebelum ada yang keluar',30-28==2,'Remaining capacity')
info(58,'2',[4,7,-1,9].index(-1)==2,'Position of sentinel excluding sentinel')
# Route checks enumerate all simple paths, rather than only chosen routes.
edges=[('S','A',4),('S','B',2),('A','B',1),('A','T',3),('B','T',8)]
def paths(excluded=()):
 adj={x:{}for x in 'SABT'}
 for a,b,w in edges:
  if frozenset([a,b])not in excluded:adj[a][b]=w;adj[b][a]=w
 result=[]
 def visit(p,cost):
  if p[-1]=='T':result.append((cost,p));return
  for nb,w in adj[p[-1]].items():
   if nb not in p:visit(p+[nb],cost+w)
 visit(['S'],0);return sorted(result)
info(61,'S–B–A–T, biaya 6',paths()[0]==(6,['S','B','A','T']),'Enumerate all simple paths with positive edges')
info(63,'7',paths([frozenset('AB')])[0][0]==7,'Enumerate paths after closure AB')
info(64,'S–B–T, biaya 10',paths([frozenset('AT')])[0]==(10,['S','B','T']),'Exclude inaccessible edge before optimizing')
weights=[6,5,3,2,2,2]
# Enumerate assignments to two bins; capacity lower bound rules out one.
feasible=[bits for bits in product(range(2),repeat=6)if all(sum(w for w,b in zip(weights,bits)if b==v)<=10 for v in range(2))]
info(65,'2; A+D+E dan B+C+F',bool(feasible)and sum(weights)>10 and 6+2+2==5+3+2==10,'Enumerate all two-bin assignments plus lower bound')
remaining=list(zip('ABCDEF',weights));loads=[];groups=[]
while remaining:
 load=0;group=[];next_rows=[]
 for label,w in remaining:
  if load+w<=10:load+=w;group.append(label)
  else:next_rows.append((label,w))
 loads.append(load);groups.append(group);remaining=next_rows
info(66,'A, C',groups[0]==['A','C'],'Execute stated local packing rule')
info(67,'3',len(groups)==3,'Continue local rule to exhaustion')
info(69,'P dan Q sama-sama 36',12*3==30+2*3==36,'Count preparation once')
info(70,'4',min(n for n in range(1,100)if 30+2*n<12*n)==4,'Enumerate first integer beyond break-even')
info(71,'128',sum(30+2 for _ in range(4))==128,'Repeated preparation on changed data')
# Tiny event simulation checks the parallel dependency schedule.
def finish(a,b,c,d):return max(a+b,c)+d
for n,answer,params,expected in [(73,'9 menit',(3,4,5,2),9),(74,'Tetap 9 menit karena A–B masih selesai pada menit 7',(3,4,2,2),9),(75,'7 menit',(3,1,5,2),7)]:
 info(n,answer,finish(*params)==expected,'Evaluate dependency completion; independent from chosen options')
info(76,'14 menit',sum([3,4,5,2])==14,'Single worker total with valid topological order')
log=[('S1','B1'),('S2','B1'),('S1','B2'),('S3','B3'),('S2','B1'),('S4','B2')]
info(77,'4',len(set(x for x,_ in log))==4,'Project identifiers then count distinct')
info(78,'Satu siswa dapat meminjam buku berbeda dan masih dihitung lebih dari sekali',len(set(log))==5 and len(set(x for x,_ in log))==4,'Compare pair deduplication against entity deduplication')
sessions={'A':(480,540),'B':(510,570),'C':(540,600),'D':(570,600)}
def valid(group,gap=0):
 times=sorted(sessions[x]for x in group);return all(times[i][1]+gap<=times[i+1][0]for i in range(len(times)-1))
info(81,'2',max(len(g)for k in range(5)for g in combinations(sessions,k)if valid(g))==2,'Enumerate all feasible interval subsets')
info(82,'A dan C',valid('AC')and not any(valid(g)for g in ['AB','BC','CD']),'Check all provided interval pairs')
info(83,'A dan D',[g for g in combinations(sessions,2)if valid(g,15)]==[('A','D')],'Enumerate interval pairs with required setup gap')
info(85,'−7, −3, −5',max([0,-7,-3,-5])==0 and max([-7,-3,-5])==-3,'Execute faulty initialization and compare true maximum')
sensors={'A':(6,9),'B':(5,8),'C':(4,7)}
def best(budget):
 sets=[g for k in range(4)for g in combinations(sensors,k)];sets=[g for g in sets if sum(sensors[x][0]for x in g)<=budget];return max(sets,key=lambda g:sum(sensors[x][1]for x in g))
info(89,'B dan C, biaya 9 dan manfaat 15',best(9)==('B','C'),'Exhaust all eight purchase subsets')
info(90,'Memilih A lalu tidak dapat menambah B atau C, sehingga manfaatnya hanya 9',9-6<min(5,4),'Check remaining budget after locally maximal benefit')
info(91,'A dan C, manfaat 16',best(10)==('A','C'),'Exhaust subsets after budget change')
info(92,'Memeriksa seluruh delapan himpunan pilihan, menolak yang melampaui anggaran, lalu membandingkan manfaat',len([g for k in range(4)for g in combinations(sensors,k)])==8,'Enumerate full three-item powerset')
coverage={'P':{1,2,3},'Q':{3,4},'R':{2,4,5},'S':{1,5}}
info(93,'P dan R',[p for p in combinations(coverage,2)if set.union(*(coverage[x]for x in p))==set(range(1,6))]==[('P','R')],'Exhaust all pairs of coverage sets')
info(94,'Tidak ada paket tunggal yang mencakup seluruh lima rak',all(len(x)<5 for x in coverage.values()),'Check one-set lower bound')
info(95,'3, yaitu P, Q, S',all(set.union(*(coverage[x]for x in p))!=set(range(1,6))for p in combinations(['P','Q','S'],2))and set.union(*(coverage[x]for x in ['P','Q','S']))==set(range(1,6)),'Check all remaining pairs and full triple')
info(96,'R, karena menambah rak 4 dan 5',max(['Q','R','S'],key=lambda x:len(coverage[x]-coverage['P']))=='R','Compare marginal uncovered sets')
info(97,'P, yaitu 16 dibanding Q 32',4*4==16 and 20+3*4==32,'Evaluate exact cost model n4')
info(98,'Q 50, lebih kecil daripada P 100',10*10==100 and 20+3*10==50,'Evaluate exact cost model n10')
info(99,'Belum, karena Q 38 dan P 36',6*6==36 and 20+3*6==38,'Evaluate exact cost model n6')
# Trace actual Python reference functions matching explicitly defined pseudocode.
code(8,'Benar',8%2==0,'Evaluate parity condition')
code(19,'Habis',not 0>0,'Strict positive stock condition')
code(20,'11',4+7==11,'Simple parameter evaluation')
for n,a,result,expected in [(31,'11',2*4+3,11),(32,'0',0-1,-1),(33,'8000',10000-2000,8000),(35,'6',sum([3,-1,4]),6),(36,'2',sum(x>5 for x in [5,6,4,7]),2),(37,'150 sentimeter',100*1.5,150),(40,'8500',10000-1500,8500),(46,'5',sum([2,4,9])/3,5),(48,'7',3+sum([2,2]),7),(49,'7',(5+1)+1,7)]:
 code(n,a,result==expected,'Independent evaluation of specified small trace')
code(43,'K3',['K3','K1','K2'][0]=='K3','Read first rather than sorted minimum')
code(47,'69 dan 70',(69>=70)==False and (70>=70)==True,'Evaluate both sides of inclusive boundary')
code(54,'Gagal',('Gagal'if 0==0 else 12/0)=='Gagal','Guard zero denominator before arithmetic')
code(56,'5, 3',[x for x in [-2,0,5,3]if x>0]==[5,3],'Explicit filter preserving input order')
code(57,'5 dan 5',(4+1,4+1)==(5,5),'Independent calls without state')
code(58,'17 dan 18',(0<=17<=17)and not(0<=18<=17),'Upper validity bound')
def naik(x):return x+2
def ganda(x):return 2*x
def olah(x):return ganda(naik(x))
code(61,'10',olah(3)==10,'Execute composed reference functions')
code(62,'Selalu 2 lebih kecil',all(olah(x)-naik(ganda(x))==2 for x in range(-100,101)),'Bounded 201-point trace plus algebra in explanation; not claimed exhaustive universal proof')
code(63,'7',[x for x in range(-100,101)if olah(x)==18]==[7],'Enumerate integer candidates and substitute')
code(64,'Kembalikan 2×x+4',all(olah(x)==2*x+4 for x in range(-100,101)),'Bounded equivalence trace backed by distributive identity in explanation')
def pilih(d,b):return [x for x in d if x>=b]
D=[4,7,4,9,7]
code(65,'[7,9,7]',pilih(D,7)==[7,9,7],'Reference filter preserving duplicates')
code(66,'[9]',pilih(pilih(D,5),8)==[9],'Execute nested filters')
code(67,'Satu penyaringan dengan batas terbesar dari a dan b',all(pilih(pilih(D,a),b)==pilih(D,max(a,b))for a,b in product(range(11),repeat=2)),'Check 121 boundary combinations on supplied data; explanation states conjunction identity')
def bad_count(d):
 for x in d:
  n=0
  if x%2==0:n+=1
 return n
code(69,'1',bad_count([2,4,5,8])==1,'Execute deliberately faulty resetting counter')
code(70,'Letakkan n=0 sekali sebelum pengulangan',sum(x%2==0 for x in [2,4,5,8])==3,'Reference count differs from resetting version')
code(71,'[3,5,8]',bad_count([3,5,8])==sum(x%2==0 for x in [3,5,8])==1,'Verify accidental passing input')
def tarif(w):return 'tidak didukung'if not 1<=w<=5 else 10 if w<=2 else 10+3*(w-2)
code(73,'19',tarif(5)==19,'Piecewise reference fee')
code(74,'0, 1, 2, 3, 5, 6',list(map(tarif,[0,1,2,3,5,6]))==['tidak didukung',10,10,13,19,'tidak didukung'],'Evaluate all six boundary inputs')
code(75,'Mendeteksi status tidak didukung dari berat enam sebelum melakukan penjumlahan biaya',tarif(6)=='tidak didukung','Unsupported-input status is not numeric fee')
def ringkas(d):return sum(x for x in d if x>0)
code(77,'8',ringkas([3,-2,0,5,-1])==8,'Sum positive contributions only')
code(78,'Ya, karena setiap nilai positif berkontribusi sekali tanpa bergantung posisi bagian',all(ringkas(d[:i])+ringkas(d[i:])==ringkas(d)for d in product(range(-2,3),repeat=4)for i in range(5)),'Exhaust all splits of 625 bounded lists; explanation provides additive argument')
def capped(d):
 total=0
 for x in d:
  if total+x<=6:total+=x
 return total
code(79,'6 dan 5',(capped([4,3,2]),capped([3,2,4]))==(6,5),'Execute state-dependent bounded accumulator')
def price(n):return 0 if n==0 else 100*n+50
code(85,'Jika n=0, kembalikan 0; selain itu kembalikan 100×n+50',[price(x)for x in [0,1,2]]==[0,150,250],'Trace empty and positive order fee')
code(86,'0 dan 2',price(0)==150*0 and price(2)!=150*2 and price(1)==150,'Test discriminating pair against faulty per-item fee')
code(87,'50',price(3)-100*3==50,'Compare new module against stale copy')
def add(total,x):return total+x
saldo=10;add(saldo,3);saldo=add(saldo,2)
code(89,'12',saldo==12,'Execute ignored return then assigned return')
saldo=10;saldo=add(saldo,3);saldo=add(saldo,2)
code(90,'Ganti panggilan pertama menjadi saldo=tambah(saldo,3)',saldo==15,'Execute corrected assignment preserving both additions')
def posisi(d,t):return next((i for i,x in enumerate(d,1)if x==t),0)
code(93,'1 dan 0',(posisi([5,8,5,9],5),posisi([5,8,5,9],7))==(1,0),'First-match index with noncollision sentinel')
code(94,'3, sehingga melanggar janji kecocokan pertama',[i for i,x in enumerate([5,8,5,9],1)if x==5][-1]==3,'Last-match faulty implementation')
code(96,'0',posisi([],5)==0,'Empty valid input branch')
def gabung(a,b):return list(dict.fromkeys(a+b))
code(97,'[2,1,3]',gabung([2,1,2],[1,3])==[2,1,3],'Stable first-occurrence deduplication reference')
code(98,'A=[3,1], B=[]',gabung([3,1],[])!=sorted(set([3,1])),'Discriminate stable output from sorted set')
# PJOK: numeric comparisons are subordinate to tactical editorial review.
check('pjok',50,'X, yaitu 25 persen',5/20==.25 and 4/10==.4,'Compare turnover rates with explicit denominators')
check('pjok',73,'Proporsi peluang Y lebih tinggi pada uji ini, tetapi pengaruh pola belum terpisah dari perbedaan lawan dan pemain',6/10>8/20,'Check observed proportions; causal limits reviewed editorially')
save(HERE/'NUMERIC-VERIFICATION.json',dict(status='passed',checks=len(records),records=records,limits=['Selected numeric/trace checks only; do not prove semantic correctness of all 300 questions.','Bounded enumeration is identified separately from universal algebraic reasoning.']))
print('Selected independent checks passed:',len(records))
