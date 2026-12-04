from core import *
from collections import Counter
from itertools import product
from statistics import mean,median
from fractions import Fraction
import json
records=[]
def check(s,n,a,result,note):
 q=read_draft(s,2)[n-1];assert q['answer']==a,(s,n,q['answer'],a);assert result is True,(s,n,note)
 records.append(dict(subject=s,material=2,number=n,answer=a,source_sha256=digest(draft_path(s,2)),source_line=q['source_line'],method=note))
def info(n,a,ok,note):check('informatika',n,a,ok,note)
def code(n,a,ok,note):check('koding-dan-kecerdasan-artifisial',n,a,ok,note)
info(4,'30',sum([12,18,0])==30,'Sum measured days, excluding unavailable value')
info(5,'10 peminjaman per hari',mean([12,18,0])==10,'Mean on three observed days')
info(8,'10 peminjaman per hari',mean([12,18,0,10])==10,'Mean after missing observation is verified')
info(11,'40',10+30==40,'Combine respondent counts')
info(12,'20',8+12==20,'Combine category counts')
info(14,'80 persen',Fraction(8,10)==Fraction(80,100),'Class A denominator')
info(15,'40 persen',Fraction(12,30)==Fraction(40,100),'Class B denominator')
info(16,'50 persen',Fraction(8+12,10+30)==Fraction(1,2),'Pool individuals rather than average class percentages')
info(17,'Ukuran kedua kelas berbeda sehingga tiap proporsi perlu dibobot jumlah responden untuk tujuan gabungan ini',(Fraction(8,10)+Fraction(12,30))/2==Fraction(3,5)and Fraction(20,40)==Fraction(1,2),'Compare equal-class and individual-weighted summaries')
info(18,'60 persen',Fraction(8+12+16,10+30+20)==Fraction(3,5),'Add third class with correct weight')
info(19,'B lebih banyak secara jumlah, tetapi A lebih tinggi secara proporsi',12>8 and Fraction(12,30)<Fraction(8,10),'Compare absolute and relative orderings')
info(22,'Turun 5 detik',50-45==5,'Absolute change')
info(24,'10 persen',Fraction(50-45,50)==Fraction(1,10),'Relative change uses initial value')
info(31,'20 detik',max([2,2,3,3,20])==20,'Maximum raw observation')
info(32,'5',len([2,2,3,3,20])==5,'Observation count includes duplicates')
info(34,'6 detik',mean([2,2,3,3,20])==6,'Independent statistics mean')
info(35,'3 detik',median([2,2,3,3,20])==3,'Independent statistics median')
info(36,'18 detik',max([2,2,3,3,20])-min([2,2,3,3,20])==18,'Observed range')
info(44,'75 persen',Fraction(30,40)==Fraction(3,4),'Respondent-only survey proportion')
info(47,'Perkalian tersebut merupakan proyeksi dengan asumsi keterwakilan yang belum didukung, bukan hitungan jawaban nyata',Fraction(30,40)*400==300 and 30!=300,'Verify projected arithmetic separately from unsupported sampling inference')
trans=[('T1','S1',12),('T2','S2',8),('T3','S1',5)];students=[('S1','Nara'),('S2','Nara')]
info(52,'3',len(trans)==3,'Count transactions')
info(53,'2',len(set(r[1]for r in trans))==2,'Distinct entity identifiers despite equal names')
info(54,'17',sum(v for _,s,v in trans if s=='S1')==17,'Group totals by unique ID')
info(55,'25',sum(v for _,_,v in trans)==25,'Prejoin control total')
names={s:n for s,n in students};badjoin=[(tid,s,s2,v)for tid,s,v in trans for s2,n in students if names[s]==n]
info(57,'6 baris dan total 50',len(badjoin)==6 and sum(x[-1]for x in badjoin)==50,'Execute erroneous many-to-many name join and detect inflation')
info(61,'120 detik',2*60==120,'Convert to common unit')
info(63,'A',90<120,'Compare durations after conversion')
info(64,'30 detik',120-90==30,'Difference in common unit')
info(65,'0,5 megabita per detik',Fraction(60,120)==Fraction(1,2),'Size divided by duration')
info(66,'25 persen',Fraction(120-90,120)==Fraction(1,4),'Time reduction relative to B')
rateA=Fraction(60,90);rateB=Fraction(60,120)
info(67,'Tidak; laju A sekitar sepertiga lebih tinggi daripada B karena laju berbanding terbalik dengan waktu',(rateA-rateB)/rateB==Fraction(1,3),'Compare rate increase against time reduction')
weekly=[100,150,120,180]
info(71,'Minggu 4',weekly.index(max(weekly))+1==4,'Maximum weekly value')
info(72,'Turun 30 pengguna aktif mingguan',weekly[1]-weekly[2]==30,'Signed adjacent change')
info(74,'50 persen',Fraction(weekly[1]-weekly[0],weekly[0])==Fraction(1,2),'Initial-to-next relative increase')
info(75,'80 pengguna aktif mingguan',weekly[-1]-weekly[0]==80,'Net rather than cumulative change')
info(76,'550',sum(weekly)==550,'Sum weekly counts without assuming distinct across weeks')
info(78,'180 sampai 550',max(weekly)==180 and sum(weekly)==550,'Union cardinality bounds: nested sets attain lower, disjoint attain upper')
info(80,'Ada penurunan pada minggu 3 meskipun nilai akhir lebih tinggi daripada awal',any(b<a for a,b in zip(weekly,weekly[1:]))and weekly[-1]>weekly[0],'Distinguish monotonicity from net growth')
info(92,'21',12+9==21,'Check category sum against asserted response count')
# Data programming reference implementations, deliberately separate from authoring.
d=[3,0,-1,5,2];valid=[x for x in d if x>=0]
code(4,'10',sum(valid)==10,'Filter then sum valid stock')
code(5,'4',len(valid)==4,'Include valid zero in count')
code(6,'2,5',Fraction(sum(valid),len(valid))==Fraction(5,2),'Valid-observation mean')
positive=[x for x in d if x>0]
code(7,'Total tetap 10, banyak menjadi 3',sum(positive)==10 and len(positive)==3,'Run changed strict filter and inspect both outputs')
code(8,'Periksa apakah banyak nol dan kembalikan status tidak ada data sah',not[x for x in [-2,-1]if x>=0],'All-invalid denominator boundary')
code(9,'Jumlahkan total kedua bagian dan banyak kedua bagian, lalu bagi jika banyak gabungan tidak nol',all(sum(x for x in d[:i]if x>=0)+sum(x for x in d[i:]if x>=0)==sum(valid)and sum(x>=0 for x in d[:i])+sum(x>=0 for x in d[i:])==len(valid)for i in range(len(d)+1)),'Check every partition with paired sum and count')
rows=[('A',4),('B',3),('A',4),('C',2),('B',5)];first={};last={};conflicts=set()
for k,v in rows:
 if k not in first:first[k]=v
 elif first[k]!=v:conflicts.add(k)
 last[k]=v
code(12,'A dan B',{k for k,v in Counter(k for k,_ in rows).items()if v>1}=={'A','B'},'Count repeated IDs')
code(14,'[(A,4),(B,3),(C,2)]',list(first.items())==[('A',4),('B',3),('C',2)],'Execute first occurrence deduplication')
code(15,'9',sum(first.values())==9,'Sum first-occurrence result')
code(16,'B',conflicts=={'B'},'Compare old and repeated values for each ID')
code(18,'4, 5, 2',list(last.values())==[4,5,2],'Execute last-value update preserving first key order')
code(19,'Empat pasangan dan konflik B masih ada',len(set(rows))==4 and len({v for k,v in set(rows)if k=='B'})==2,'Full-pair dedup does not resolve ID conflict')
a=[2,5,1,4,3];windows=[sum(a[i:i+2])for i in range(len(a)-1)]
code(21,'5',len(a)==5,'Input size')
code(22,'2 dan 5',a[:2]==[2,5],'Convert explicit one-based indexing')
code(24,'[7,6,5,7]',windows==[7,6,5,7],'Enumerate adjacent two-item windows')
code(25,'4',len(windows)==4,'Window cardinality')
code(26,'3 dan 4',windows.index(min(windows))+1==3,'Identify minimum starting position')
code(28,'Tiga elemen bagian tengah masuk ke dua jendela masing-masing',sum(windows)==25 and sum(a)==15 and sum(windows)-sum(a)==sum(a[1:-1]),'Account for overlapping interior elements')
b=[8,*a[1:]];other=[sum(b[i:i+2])for i in range(len(b)-1)]
code(29,'Hanya hasil jendela pertama, dari 7 menjadi 13',other==[13,6,5,7],'Recompute after changing first element')
code(30,'Kurangi elemen yang keluar lalu tambahkan elemen baru yang masuk',all(windows[i+1]==windows[i]-a[i]+a[i+2]for i in range(len(windows)-1)),'Verify recurrence at every supplied transition')
hours=[3,0,4,2];cum=[];before=[];total=0
for x in hours:before.append(total);total+=x;cum.append(total)
code(34,'[3,3,7,9]',cum==[3,3,7,9],'Execute append after accumulation')
code(35,'6',sum(hours[-2:])==6,'Compare two-hour sum with prefix difference')
code(36,'Jam kedua tidak menambah kunjungan',cum[0]==cum[1]and hours[1]==0,'Zero increment leaves prefix unchanged')
code(37,'[0,3,3,7]',before==[0,3,3,7],'Execute append before accumulation')
code(38,'Nilai keempat dikurangi nilai ketiga, yaitu 9−7',cum[3]-cum[2]==hours[3]==2,'Reconstruct last increment')
orders=[('P1','B1',2),('P2','B2',1),('P3','B1',3)];prices={'B1':4,'B2':7}
code(44,'8',orders[0][2]*prices[orders[0][1]]==8,'Quantity times referenced unit price')
code(45,'27',sum(n*prices[k]for _,k,n in orders)==27,'Join prices by key then aggregate')
code(46,'5',sum(n for _,k,n in orders if k=='B1')==5,'Group quantities for B1')
code(47,'32',sum(n*{'B1':5,'B2':7}[k]for _,k,n in orders)==32,'Recompute against updated price table')
data=[3,7,8,10,6]
def match_positions(d,predicate):return [i for i,x in enumerate(d,1)if predicate(x)]
positions=match_positions(data,lambda x:x>=8)
code(54,'3',positions[0]==3,'First qualifying one-based index')
code(55,'3',positions[0]==3,'Count inspected prefix before first match')
code(56,'4',match_positions(data,lambda x:x>8)[0]==4,'Strict threshold rather than inclusive')
code(57,'4',positions[-1]==4,'Continue scan with replacement at every match')
code(59,'Versi pertama menghasilkan 1 dan versi terakhir 3',match_positions([9,1,10],lambda x:x>=8)==[1,3],'Discriminate first from last match')
log=['A','B','A','C','B','A'];counts=Counter(log)
code(61,'6',len(log)==6,'Raw event count')
code(62,'3',len(counts)==3,'Distinct key count')
code(64,'3, 2, 1',[counts[k]for k in 'ABC']==[3,2,1],'Independent frequency reference')
code(65,'6',sum(counts.values())==len(log)==6,'Conservation of event counts')
code(66,'A',counts.most_common(1)[0][0]=='A','Compare frequency values')
bad={}
for k in log:bad[k]=0;bad[k]+=1
code(67,'A=1, B=1, C=1',bad==dict.fromkeys('ABC',1),'Execute erroneous resetting of frequency')
code(68,'Jumlahkan hitungan untuk kode yang sama, anggap kode absen pada satu bagian berkontribusi nol',Counter(log[:3])+Counter(log[3:])==counts,'Merge independently counted disjoint blocks')
people=[('R',8,3),('S',9,5),('T',9,2),('U',8,1)]
def ranked(p):return [x[0]for x in sorted(p,key=lambda x:(-x[1],x[2],x[0]))]
code(74,'T, S, U, R',ranked(people)==['T','S','U','R'],'Explicit lexicographic ranking')
changed=[(k,s,2 if k in ['S','T']else t)for k,s,t in people]
code(76,'S',ranked(changed)[0]=='S','Tie on score and time resolved by code')
code(77,'U, T, R, S',[x[0]for x in sorted(people,key=lambda x:x[2])]==['U','T','R','S'],'Execute wrong time-only sort to distinguish requirements')
code(78,'T, V, S',ranked([*people,('V',9,2)])[:3]==['T','V','S'],'Add full tie requiring tertiary rule')
def sentinel(d,mode):
 total=0;count=0
 for x in d:
  if mode=='early_negative'and x<0:break
  if mode=='include_sentinel':
   total+=x
   if x==-1:break
  else:
   if x==-1:break
   total+=x
  count+=1
 return total,count
z=[4,-2,3,-1,9]
code(84,'5',sentinel(z,'correct')[0]==5,'Stop before exact sentinel, retain other negatives')
code(85,'3',sentinel(z,'correct')[1]==3,'Count valid data before sentinel')
code(86,'0',sentinel([-1,4,5],'correct')[0]==0,'Sentinel first boundary')
code(87,'4',sentinel(z,'early_negative')[0]==4,'Execute wrong all-negative stopping condition')
code(88,'4',sentinel(z,'include_sentinel')[0]==4,'Execute wrong add-before-sentinel order')
code(90,'Versi berhenti pada negatif memberi 2, versi menambah penanda dahulu memberi 1',(sentinel([2,-1,7],'early_negative')[0],sentinel([2,-1,7],'include_sentinel')[0])==(2,1),'Discriminate two faulty programs with separate input')
raw=[('A',3),('B','hilang'),('C',0),('D',6)];original=raw.copy();good=[v for _,v in raw if isinstance(v,int)and v>=0];failed=[k for k,v in raw if not(isinstance(v,int)and v>=0)]
code(94,'[3,0,6]',good==[3,0,6]and raw==original,'Filter without mutating source, preserve valid zero')
code(95,'9',sum(good)==9,'Sum numeric outputs only')
code(96,'[B]',failed==['B'],'Preserve failed identifiers separately')
code(98,'2, padahal seharusnya 3',len([x for x in good if x])==2 and len(good)==3,'False-like zero removal changes count despite unchanged sum')
for n,a,ok,note in [(64,'75 persen',Fraction(15,20)==Fraction(3,4),'Success proportion P'),(65,'80 persen',Fraction(8,10)==Fraction(4,5),'Success proportion Q'),(66,'Q, meskipun jumlah berhasil mentahnya lebih kecil',8<15 and Fraction(8,10)>Fraction(15,20),'Separate absolute success count and success rate'),(69,'Proporsi P tampak lebih tinggi secara menyesatkan karena penyebut tidak lagi memuat semua kesempatan',Fraction(15,15)>Fraction(15,20),'Show inflation after deleting failed attempts')]:check('pjok',n,a,ok,note)
save(HERE/'SECOND-NUMERIC-VERIFICATION.json',dict(status='passed',checks=len(records),records=records,limits=['Selected traces, calculations, and bounded cases; semantic interpretation reviewed separately.']))
print('Second packet independent checks passed:',len(records))
