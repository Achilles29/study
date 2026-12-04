"""Selected independent arithmetic, traces, exhaustive small searches and boundary checks."""
from core import *
from fractions import Fraction as F
from itertools import combinations,product,groupby
from collections import deque,Counter
from statistics import mean
records=[]
def check(s,n,expected,ok,method):
 q=read_draft(s,3)[n-1];assert q['answer']==expected,(s,n,q['answer'],expected);assert ok is True,(s,n,method)
 records.append(dict(subject=s,material=3,number=n,answer=expected,source_sha256=digest(draft_path(s,3)),source_line=q['source_line'],method=method))
def sport(n,a,ok,m):check('pjok',n,a,ok,m)
def info(n,a,ok,m):check('informatika',n,a,ok,m)
def data(n,a,ok,m):check('koding-dan-kecerdasan-artifisial',n,a,ok,m)
sport(31,'Lebih singkat 0,4 detik',F('12.4')-12==F('0.4'),'Decimal difference without floating-point rounding')
sport(32,'5 meter per detik',F(60,12)==5,'Distance divided by elapsed time')
sport(38,'15 cm',(F('2.25')-F('2.10'))*100==15,'Convert measured distance difference to centimetres')
sport(39,'75 persen',F(6,8)==F(3,4),'Success rate includes all attempts')
sport(41,'Bagian kedua ditempuh lebih lambat daripada bagian pertama',F(100,45)<F(100,35),'Compare speeds over equal distances')
sport(44,'12,8 detik',min(map(F,['13.0','12.8','13.1']))==F('12.8'),'Minimum time over same test distance')
sport(51,'Jarak yang sama dalam satuan berbeda',F('4.8')*100==480,'Unit equivalence')
sport(59,'400 meter',sum([100]*4)==400,'Sum explicitly defined school-lap distances')
sport(61,'Laju rata-rata bagian kedua lebih rendah, tetapi penyebab penurunannya belum pasti',F(100,28)<F(100,20),'Compare split speeds; causal interpretation reviewed separately')
sport(63,'Pembagian laju lebih merata dan total satu detik lebih singkat pada uji baru',sum([20,28])-sum([23,24])==1 and abs(23-24)<abs(20-28),'Evaluate total change and split-time dispersion')
sport(73,'8,0 meter',max([F('8.0'),F('7.8')])==8,'Filter invalid sector attempt before maximizing')
sport(76,'Konsistensi keabsahan membaik, sedangkan hasil jarak terbaik sedikit lebih pendek',F(3,3)>F(2,3)and F('7.9')<8,'Separate validity rate from best distance')
sport(79,'Waktu tercatat lebih singkat 0,1 detik, tetapi kepastian perubahan kemampuan memerlukan konteks ketelitian dan pengulangan',F('12.4')-F('12.3')==F('0.1'),'Recorded difference; not proof of measurement precision')
times=list(map(F,['13.0','12.8','13.1','12.7']))
sport(81,'Hasil terbaik terakhir lebih singkat daripada awal, tetapi perubahan tidak selalu membaik pada setiap pertemuan',times[-1]<times[0]and any(b>a for a,b in zip(times,times[1:])),'Distinguish net improvement and strict monotonic change')
sport(93,'Jumlah keberhasilan naik, tetapi proporsi turun dan pengaruh petunjuk belum terpisah dari kondisi lain',5>3 and F(5,10)<F(3,5),'Absolute count and success proportion change differently')
# Small sequential programs independently executed.
s=2
for x in [1,3,2]:s+=x
info(31,'8',s==8,'Execute accumulating state')
info(32,'2',sum(x%2==0 for x in [4,7,8,3])==2,'Reference parity count')
info(33,'6',min(9,6)==6,'Equivalent capped scalar expression')
a,b=3,5;a=b;b=a
info(34,'a=5 dan b=5',(a,b)==(5,5),'Execute sequential assignments, not simultaneous swap')
a,b=3,5;t=a;a=b;b=t
info(35,'Simpan a ke variabel sementara, isi a dengan b, lalu b dengan nilai sementara',(a,b)==(5,3),'Execute swap with saved original')
info(36,'6,2,9',[6,2,9][:3]==[6,2,9],'Inclusive one-based loop covers all input positions')
info(37,'4 dan 5',(1<=4<=4)and not(1<=5<=4),'Upper boundary changes validity')
q=deque('ABC');q.popleft();q.append('D')
info(38,'[B,C,D]',list(q)==list('BCD'),'Execute FIFO remove and append')
info(39,'8',2*(5-1)==8,'Compose operations in specified order')
info(41,'7',sum(x for x in [2,-1,5]if x>=0)==7,'Filter before sum')
info(42,'12',len(list(product(range(4),range(3))))==12,'Enumerate fixed work per input')
x=1
for _ in range(3):x*=2
info(44,'8',x==8,'Execute repeated multiplication')
info(46,'3',max(i for i,x in enumerate([5,8,5],1)if x==5)==3,'Last one-based matching index')
s=0
for x in [2,4,7]:s=0;s+=x
info(47,'7',s==7,'Execute resetting accumulator defect')
info(49,'[3,3,5]',[x for x in [3,3,5]if x>=3]==[3,3,5],'Filter preserves duplicates and order')
info(51,'Belum lulus menurut syarat itu',not(90>=70 and False),'Conjunction requires completed task too')
info(53,'n',all(sum(1 for _ in range(n))==n for n in range(30)),'Bounded check of one-read-per-item count, explanation states definition')
k=0;out=[]
while k<3:k+=1;out.append(k)
info(54,'[1,2,3]',out==[1,2,3],'Trace increment before record')
info(58,'[1,9]',[x*x for x in [1,2,3]if x%2]==[1,9],'Conditional mapping')
info(60,'5 langkah pengurangan hingga tidak ada tugas',len(list(range(5,0,-1)))==5,'Count progress to zero')
D=[2,4,7,9];pairs=[(i,j)for i,j in combinations(range(4),2)if D[i]+D[j]==11]
info(61,'2 dengan 9, serta 4 dengan 7',[(D[i],D[j])for i,j in pairs]==[(2,9),(4,7)],'Enumerate all unordered distinct-position pairs')
info(62,'4',len([(i,j)for i,j in product(range(4),repeat=2)if D[i]+D[j]==11])==4,'Enumerate ordered pairs including same-position candidates')
D=[2,2,9]
info(63,'2',len([(i,j)for i,j in combinations(range(3),2)if D[i]+D[j]==11])==2,'Count duplicate-valued positions separately')
info(65,'(6,2)',(sum(map(int,['2','4'])),len(['2','4']))==(6,2),'Convert then compute sum/count contract')
info(66,'Tandai tidak ada data untuk rata-rata karena ringkas menghasilkan (0,0)',(sum([]),len([]))==(0,0),'Empty valid list, guard zero denominator')
adj={'A':['B','C'],'B':['D'],'C':['D','E'],'D':['F'],'E':['F'],'F':[]};q=deque('A');seen={'A'};out=[];afterC=None;dist={'A':0}
while q:
 node=q.popleft();out.append(node)
 for nb in sorted(adj[node]):
  if nb not in seen:seen.add(nb);q.append(nb);dist[nb]=dist[node]+1
 if node=='C':afterC=list(q)
info(69,'A,B,C,D,E,F',out==list('ABCDEF'),'Execute defined queue traversal, mark on enqueue')
info(70,'[D,E]',afterC==['D','E'],'Capture intermediate queue state')
info(72,'3',dist['F']==3,'Unit-edge shortest distance from breadth-first queue')
x,y=1,2
for _ in range(3):t=x;x=y;y=t+y
info(73,'(5,8)',(x,y)==(5,8),'Execute saved-old-state recurrence')
x,y=1,2;x=y;y=x+y
info(74,'(2,4)',(x,y)==(2,4),'Trace no-temporary variant')
x,y=0,0
for _ in range(3):x=y;y=x+y
info(76,'Kedua versi tetap menghasilkan nol sehingga kesalahan penggunaan nilai lama tidak terlihat pada kasus tersebut',(x,y)==(0,0),'Degenerate input hides variant difference')
encoded=[(k,len(list(g)))for k,g in groupby('AABBBA')]
info(77,'[(A,2),(B,3),(A,1)]',encoded==[('A',2),('B',3),('A',1)],'Independent adjacent-group reference, not total frequency')
info(78,'[(A,2),(B,3)]',encoded[:-1]==[('A',2),('B',3)],'Compare omitted final-flush output')
info(79,'C,C,C',len(list(groupby('CCC')))==1 and len(list(groupby('ABCD')))>1 and len(list(groupby('ABAB')))>1,'Only provided nonempty single-run input loses all groups with missing flush')
info(80,'Frekuensi total tidak menyimpan urutan dan batas kelompok yang dipisahkan huruf lain',Counter('AABBBA')==Counter('AAABBB')and 'AABBBA'!='AAABBB','Construct distinct sequences sharing same frequency summary')
L=[1,4,4];R=[2,4,5];i=j=0;result=[];origins=[]
while i<len(L)and j<len(R):
 if L[i]<=R[j]:result.append(L[i]);origins.append('L');i+=1
 else:result.append(R[j]);origins.append('R');j+=1
result+=L[i:]+R[j:]
info(81,'[1,2,4,4,4,5]',result==[1,2,4,4,4,5],'Execute stable merge preserving every occurrence')
info(82,'L lalu L',origins[2:4]==['L','L'],'Trace origin under equal-front tie rule')
q=deque('ABC');states=[];weights=[];steps=0
while q:
 weights.append(sum({'A':1,'B':2,'C':3}[x]for x in q));v=q.popleft()
 if v=='B':q.append('A')
 if v=='C':q.append('B')
 steps+=1;states.append(list(q))
info(85,'[C,A]',states[1]==['C','A'],'Execute queue task-state transformations')
info(86,'6',steps==6,'Process to exhaustion')
info(87,'Jumlah bobot tugas dengan A=1,B=2,C=3 turun satu setiap putaran hingga nol',weights==[6,5,4,3,2,1],'Check decreasing measure on entire supplied execution')
def cap(x):return min(10,max(0,x))
info(89,'10 dan 12',(cap(9+3),cap(9)+3)==(10,12),'Compare compositions in both orders')
info(90,'−5',cap(-5+3)!=cap(-5)+3 and all(cap(x+3)==cap(x)+3 for x in [0,2,5]),'Check every provided candidate at lower boundary')
info(91,'Rencana awal karena pembatasan dilakukan terakhir',all(0<=cap(x+3)<=10 for x in range(-100,101))and cap(9)+3>10,'Bounded range check plus counterexample; explanation uses final clamp definition')
intervals={'A':set(range(480,540)),'B':set(range(540,600)),'C':set(range(510,570))}
info(93,'A–C dan B–C',[a+b for a,b in combinations(intervals,2)if intervals[a]&intervals[b]]==['AC','BC'],'Explicit minute-set intersections for half-open schedules')
all_int=[(s,e)for s in range(6)for e in range(s+1,7)]
info(94,'s1<e2 dan s2<e1',all(bool(set(range(s1,e1))&set(range(s2,e2)))==(s1<e2 and s2<e1)for(s1,e1),(s2,e2)in product(all_int,repeat=2)),'Exhaust all 441 pairs of bounded positive-duration integer intervals')
info(95,'Dua jadwal dengan akhir pertama tepat sama dengan awal kedua',not bool(intervals['A']&intervals['B']),'Meeting endpoint has no shared minute')
p=[('C',8),('A',9),('B',9),('D',7)];ordered=sorted(p,key=lambda z:(-z[1],z[0]))
info(97,'[A,B]',[k for k,_ in ordered[:2]]==['A','B'],'Rank by score descending then code ascending')
info(99,'Mengembalikan daftar kosong tanpa mengubah masukan',[k for k,_ in ordered[:0]]==[],'Allowed zero-selection boundary')
# Dataset transformations and proportions.
humidity={'W1':65,'W2':70,'W3':82,'W4':68}
data(3,'Periksa',humidity['W2']>=70,'Inclusive label boundary')
data(4,'W4',{k for k,v in humidity.items()if(v>=70)!=(k in ['W2','W3','W4'])}=={'W4'},'Compare declared labels with explicit rule')
data(6,'2',sum(v>=70 for v in humidity.values())==2,'Recount after correcting label')
data(9,'W2 saja',[k for k,v in humidity.items()if(v>=70)!=(v>=80)]==['W2'],'Compare old and new threshold classifications')
data(11,'100',80+20==100,'Independent photo count')
data(13,'Daun sehat di dalam ruang',set(product(['luar','dalam'],['sehat','rusak']))-set([('luar','sehat'),('luar','rusak'),('dalam','rusak')])=={('dalam','sehat')},'Verify 2 by 2 coverage including explicit zero cell')
data(14,'40',20+20==40,'Pool damaged category across environments')
data(15,'80 persen',F(80,100)==F(4,5),'Environment proportion')
data(22,'14',F('0.14')*100==14,'Convert source metres to target centimetres')
data(23,'16',F('0.16')*100==16,'Convert second source measurement')
data(24,'[12,15,14,16]',[12,15,F('0.14')*100,F('0.16')*100]==[12,15,14,16],'Do not reconvert values already in target units')
data(25,'14,25',F(sum([12,15,14,16]),4)==F('14.25'),'Mean after unit harmonization')
data(28,'Menjadi 1400 cm, seratus kali nilai sentimeter yang benar',F('0.14')*100*100==1400 and 1400/14==100,'Execute erroneous double conversion')
data(30,'Perhitungan mencampur nilai bersatuan berbeda sehingga satuan hasil yang diklaim tidak sah',sum(map(F,['12','15','0.14','0.16']))/4==F('6.825'),'Verify stated mixed-unit arithmetic, while rejecting claimed unit meaning')
data(31,'3',len([10,0,14])==3,'Exclude unavailable reading, include valid zero')
data(34,'8',F(sum([10,0,14]),3)==8,'Observed-only mean')
data(35,'6',F(sum([10,0,0,14]),4)==6,'Recompute zero-filled variant')
data(36,'12',mean([10,14])==12,'Recompute wrong zero-removal variant')
data(37,'Aturan menangani hilang dan nol dapat mengubah hasil meskipun sebagian besar angka sumber sama',len(set([6,8,12]))==3,'Compare the three explicitly defined summaries')
data(41,'12',len(set(range(12)))==12,'Distinct source-object cardinality')
data(42,'24',12*2==24,'One original and one crop per source')
data(44,'16 belajar dan 8 evaluasi',(8*2,4*2)==(16,8),'Group source objects before counting image files')
data(54,'10 persen',F(10,100)==F(1,10),'Minority category proportion')
data(55,'25 persen',F(10+20,100+20)==F(1,4),'Update numerator and denominator after adding new objects')
data(56,'80',90-10==80,'Equalize category counts by adding only plastic')
data(72,'30',20+10==30,'Total trials P across two groups')
data(73,'11',8+3==11,'Total acceptable photos Q')
data(74,'90 persen',F(18,20)==F(9,10),'Within-group quality proportion')
data(75,'15 persen',F(3,20)==F(15,100),'Q dark-object denominator')
data(76,'P, yaitu 20 persen dibanding Q 15 persen',F(2,10)==F(1,5)and F(2,10)>F(3,20),'Compare proportions despite opposite count ordering')
data(77,'P 55 persen, Q 47,5 persen',(F(18,20)+F(2,10))/2==F(55,100)and(F(8,10)+F(3,20))/2==F('0.475'),'Equal-group weighted rates, exact rational arithmetic')
data(78,'20/30, sekitar 66,7 persen',F(18+2,20+10)==F(2,3),'Pool photo counts instead of averaging group rates')
data(80,'P pasti unggul pada seluruh jenis benda, kamera, dan lingkungan yang belum diuji',F(18,20)>F(8,10)and F(2,10)>F(3,20),'Confirm limited observed ordering; universal extension reviewed editorially')
points=[(1,5),(2,6),(3,6),(4,8),(5,9),(6,10)]
data(83,'6',len(points)==6,'One plotted point per paired observation')
data(84,'2 jam dan 3 jam',[h for h,v in points if v==6]==[2,3],'Equal height does not mean equal exposure')
data(88,'Data tidak semuanya berada pada satu garis lurus; pendekatan garis tidak boleh menghapus penyimpangan yang nyata',any((y-points[0][1])*(points[1][0]-points[0][0])!=(points[1][1]-points[0][1])*(x-points[0][0])for x,y in points[2:]),'Cross-product collinearity check without fitting a model')
data(89,'Dua belas jam berada di luar rentang pengamatan sehingga pola yang sama belum terjamin',12>max(x for x,y in points),'Identify extrapolation outside observed range')
data(91,'50',30+20==50,'Original version count')
data(94,'26 dan 24',(30-4,20+4)==(26,24),'Label corrections transfer category membership without changing rows')
data(95,'47',50-3==47,'Delete only additional duplicate records')
data(96,'26 dan 21',(30-4,20+4-3)==(26,21),'Apply two nonoverlapping transformations')
data(97,'Empat koreksi label mengubah komposisi tanpa mengubah banyak baris',(30+20)==(26+24)and(30,20)!=(26,24),'Show why total count misses relabeling')
save(HERE/'THIRD-NUMERIC-VERIFICATION.json',dict(status='passed',checks=len(records),records=records,limits=['Selected computations and traces, not automatic proof of all semantic content.','Bounded exhaustive tests are identified as bounded; general reasoning is supplied in explanations.']))
print('Third material independent checks passed:',len(records))
