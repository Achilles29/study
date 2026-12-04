"""Selected reference computations and finite cases independent of authoring."""
from core import *
from fractions import Fraction as F
from itertools import combinations,product
from collections import deque
records=[]
def check(s,n,a,ok,method):
 q=read_draft(s,5)[n-1];assert q['answer']==a,(s,n,q['answer'],a);assert ok is True,(s,n,method)
 records.append(dict(subject=s,material=5,number=n,answer=a,source_sha256=digest(draft_path(s,5)),source_line=q['source_line'],method=method))
def sport(n,a,ok,m):check('pjok',n,a,ok,m)
def info(n,a,ok,m):check('informatika',n,a,ok,m)
def ml(n,a,ok,m):check('koding-dan-kecerdasan-artifisial',n,a,ok,m)
sport(34,'Durasi unsur yang diwajibkan',2<4,'Compare performed hold against required count')
sport(35,'10 hitungan',sum([4,2,4])==10,'Include connecting movement in total count')
sport(52,'24',sum([12,12])==24,'Two repetitions with explicitly no added transition')
profiles={'N':(2,2,0),'O':(1,1,2),'P':(2,1,2)};qualify=lambda v:all(x>=1 for x in v)
sport(65,'O dan P',[k for k,v in profiles.items()if qualify(v)]==['O','P'],'Evaluate all mandatory component bounds')
sport(66,'Syarat minimum per komponen diabaikan',sum(profiles['N'])==sum(profiles['O'])==4 and not qualify(profiles['N'])and qualify(profiles['O']),'Equal total with different eligibility')
sport(67,'Keduanya memenuhi dan total sama lima',qualify((2,2,1))and sum((2,2,1))==sum(profiles['P'])==5,'Reevaluate updated component and compare entire profile total')
sport(73,'Catatan belum mencakup seluruh bagian; lama sesuai rancangan 12 hitungan',sum([4,2,2,4])==12 and 4+2+4==10,'Compute full and omitted-part timing')
sport(89,'Durasi tahan B tidak sesuai rancangan',2!=4,'Shared tempo, different prescribed hold durations')
# Memory capacity in deliberately restricted model.
info(14,'7 unit',sum([2,3,2])==7,'Sum system and process allocations')
info(15,'1 unit',8-sum([2,3,2])==1,'Remaining capacity')
info(16,'Tidak, kebutuhan 2 melampaui sisa 1',2>8-sum([2,3,2]),'Check capacity inequality without implicit paging')
info(17,'Terpakai 7 unit, tersisa 1',(2+3+2,8-(2+3+2))==(7,1),'Release B then allocate C, same size')
# Round-robin simulation uses a queue rather than a prewritten timeline.
left={'A':4,'B':3};queue=deque(['A','B']);timeline=[];groups=[];finish={}
while queue:
 name=queue.popleft();work=min(2,left[name]);groups.append(name)
 for _ in range(work):timeline.append(name);left[name]-=1
 if left[name]:queue.append(name)
 else:finish[name]=len(timeline)
info(24,'A,A,B,B',timeline[:4]==list('AABB'),'Execute first two scheduler time slices')
info(25,'7 milidetik',len(timeline)==7,'Complete all jobs with zero switching cost')
info(26,'6',finish['A']==6,'Capture A completion before all jobs finish')
switches=sum(a!=b for a,b in zip(groups,groups[1:]))
info(28,'10 milidetik',len(timeline)+switches==10 and switches==3,'Add only actual intertask transitions')
info(29,'A selesai lebih awal, waktu total tetap 7 milidetik',4<finish['A']and 4+3==7,'Compare serial completion against total fixed work')
# Reachability uses the defined graph and removes only the failed edge.
edges=[('K1','W'),('K2','W'),('S','W'),('R','W')]
def reachable(start,goal,es):
 seen={start};q=deque([start])
 while q:
  v=q.popleft()
  if v==goal:return True
  for a,b in es:
   nb=b if a==v else a if b==v else None
   if nb and nb not in seen:seen.add(nb);q.append(nb)
 return False
info(34,'Mengakses layanan S melalui jalur lokal yang tetap berfungsi',reachable('K1','S',edges),'Local path does not use absent external link')
info(35,'W',reachable('K1','S',edges)and not reachable('K1','S',[e for e in edges if'W'not in e]),'Switch is required on modeled local path')
info(38,'K1 dan K2 kehilangan jalur ke S melalui kabel itu',not any(reachable(k,'S',[e for e in edges if'S'not in e])for k in ['K1','K2'])and reachable('K1','K2',edges),'Remove only server edge, retain other local path')
used={'10.1.2.1','10.1.2.10','10.1.2.11'}
def local(a):return a.split('.')[:3]==['10','1','2']and 1<=int(a.split('.')[-1])<=254
options=['10.1.2.12','10.1.2.10','10.1.2.1','10.1.3.12']
info(64,'10.1.2.12',[x for x in options if local(x)and x not in used]==['10.1.2.12'],'Check entire list against prefix rule and address uniqueness')
info(65,'Duplikasi alamat','10.1.2.11'in used,'Detect explicitly duplicated assigned address')
info(66,'Di jaringan lokal yang berbeda dari K1',not local('10.1.3.12'),'Apply stated classroom prefix rule, not assumed universal IPv4 rule')
size_bytes=12*1_000_000;size_bits=size_bytes*8
info(74,'96 Mb',F(size_bits,1_000_000)==96,'Convert declared decimal megabytes to megabits')
info(75,'12 detik',F(size_bits,8_000_000)==12,'Data bits divided by fixed bit rate')
info(76,'6 detik',F(size_bits,16_000_000)==6,'Recompute after rate doubling')
info(77,'24 detik',F(size_bits,F(8_000_000,2))==24,'Equal sharing halves rate per sender')
info(78,'4 Mb per detik',min([8,4])==4,'Model bottleneck, not sum of serial capacities')
info(80,'Belum menyamakan byte dan bit',F(12,8)==F('1.5')and F(size_bits,8_000_000)!=F('1.5'),'Reproduce wrong raw-number division and compare units-aware calculation')
parts=[20,40,30,10]
info(84,'100 ms',sum(parts)==100,'Sum explicitly sequential nonoverlapping components')
info(85,'95 ms',sum(parts[:-1])+5==95,'Speed only changes one component')
info(86,'80 ms',sum(parts[1:])==80,'Remove valid cached naming lookup cost')
info(88,'Komponen dua arah sudah tercakup dalam 40 ms',sum(parts)+40==140 and parts[1]==40,'Show double-counted round-trip component')
info(89,'Waktu perjalanan 40 ms',max(zip(parts,['nama','perjalanan','server','transfer']))==(40,'perjalanan'),'Select largest explicitly removable model component')
# Classification records are constructed and counted independently.
conf={'TP':18,'FN':2,'FP':6,'TN':74}
accuracy=lambda c:F(c['TP']+c['TN'],sum(c.values()))
precision=lambda c:F(c['TP'],c['TP']+c['FP']) if c['TP']+c['FP']else None
recall=lambda c:F(c['TP'],c['TP']+c['FN']) if c['TP']+c['FN']else None
ml(4,'74',conf['TN']==74 and conf['TN']+conf['FP']==80,'Negative-reference partition consistency')
ml(5,'92 persen',accuracy(conf)==F(92,100),'All correct labels divided by all examples')
ml(6,'90 persen',recall(conf)==F(9,10),'Correct denominator for positive-reference detection')
ml(7,'75 persen',precision(conf)==F(3,4),'Positive-prediction denominator')
ml(8,'9/11, sekitar 81,8 persen',F(2*18,2*18+6+2)==F(9,11),'F1 exact rational value, not arithmetic mean')
ml(9,'Memakai banyak prediksi positif sebagai penyebut, sehingga yang dihitung presisi',F(18,24)==precision(conf)and F(18,24)!=recall(conf),'Distinguish metric denominators')
swapped={'TP':74,'FN':6,'FP':2,'TN':18}
ml(10,'Akurasi tetap 92 persen; recall positif baru 74/80=92,5 persen',accuracy(swapped)==accuracy(conf)and recall(swapped)==F('0.925'),'Swap both prediction and reference label meanings')
A={'TP':0,'FN':20,'FP':0,'TN':980};B={'TP':15,'FN':5,'FP':30,'TN':950}
ml(13,'0',A['TP']==0,'No positive predictions implies no positive detections')
ml(14,'98 persen',accuracy(A)==F(98,100),'Majority baseline overall accuracy')
ml(15,'75 persen',recall(B)==F(3,4),'Minority recall B')
ml(16,'96,5 persen',accuracy(B)==F('0.965'),'All correct decisions B')
cost=lambda c,fp=1,fn=5:c['FP']*fp+c['FN']*fn
ml(17,'B, biaya 55 dibanding A 100',cost(B)==55 and cost(A)==100,'Decision cost distinguishes lower-accuracy option')
ml(19,'Tidak terdefinisi karena penyebut nol',precision(A)is None,'Explicitly guard denominator zero without assigning perfect score')
scores=[('A',95,False),('B',85,True),('C',75,True),('D',65,False),('E',55,True),('F',20,False)]
def matrix(t):
 c=dict.fromkeys(['TP','FP','FN','TN'],0)
 for _,s,actual in scores:
  pred=s>=t;c[('TP'if actual else'FP')if pred else('FN'if actual else'TN')]+=1
 return c
ml(21,'3',sum(y for _,s,y in scores)==3,'Reference positives independently counted')
ml(24,'A,B,C,D',[k for k,s,y in scores if s>=60]==list('ABCD'),'Threshold candidate set')
ml(25,'2 dan 2',(matrix(60)['TP'],matrix(60)['FP'])==(2,2),'Compute confusion categories from individual cases')
ml(26,'1/3',recall(matrix(80))==F(1,3),'Recall after raising threshold')
ml(27,'Turun dari 1/2 ke 0',(precision(matrix(80)),precision(matrix(90)))==(F(1,2),0),'Concrete counterexample to guaranteed precision improvement')
ml(29,'t=60, biaya 6',[(t,cost(matrix(t),fn=4))for t in [60,80,90]]==[(60,6),(80,9),(90,13)],'Enumerate every candidate under asymmetric error costs')
ml(30,'Kedua calon memiliki jenis dan jumlah kesalahan positif yang berbeda',accuracy(matrix(60))==accuracy(matrix(80))==F(1,2)and matrix(60)!=matrix(80),'Equal accuracy with differing confusion profiles')
both,onlyA,onlyB,neither=14,2,3,1
ml(31,'20',sum([both,onlyA,onlyB,neither])==20,'Disjoint paired outcome groups cover all examples')
ml(34,'16',both+onlyA==16,'Model A marginal from joint outcomes')
ml(35,'85 persen',F(both+onlyB,20)==F(85,100),'Model B accuracy from paired outcomes')
ml(36,'5 poin persentase',(F(17,20)-F(16,20))*100==5,'Percentage-point rather than relative change')
ml(37,'19 dari 20',both+onlyA+onlyB==19,'Union of correctness sets gives hypothetical oracle maximum')
ml(39,'Tidak, ada 2 contoh hanya A benar',onlyA==2,'Higher aggregate model need not contain all lower model successes')
y=[10,20,30,40];P=[12,18,31,39];Q=[10,20,30,46]
err=lambda p:[a-b for a,b in zip(p,y)]
mae=lambda p:F(sum(abs(e)for e in err(p)),len(y))
mse=lambda p:F(sum(e*e for e in err(p)),len(y))
ml(41,'2',err(P)[0]==2,'Defined signed prediction error')
ml(42,'6',err(Q)[-1]==6,'Last-example signed error')
ml(44,'[2,−2,1,−1]',err(P)==[2,-2,1,-1],'Trace every paired residual')
ml(45,'1,5',mae(P)==F('1.5'),'Absolute errors cannot cancel')
ml(46,'1,5',mae(Q)==F('1.5'),'Same absolute mean with different tail errors')
ml(47,'Galat positif dan negatif saling meniadakan dalam jumlah',sum(err(P))==0 and any(err(P)),'Signed cancellation is not exact prediction')
ml(48,'2,5 dan 9',(mse(P),mse(Q))==(F('2.5'),9),'Squared errors distinguish concentration in large residual')
ml(49,'P saja',max(map(abs,err(P)))<=3 and max(map(abs,err(Q)))>3,'Check maximum-case constraint separately from average')
ml(54,'90 persen dan 40 persen',(F(72,80),F(8,20))==(F('0.9'),F('0.4')),'Within-group rates A')
ml(55,'80 persen dan 80 persen',(F(64,80),F(16,20))==(F('0.8'),F('0.8')),'Within-group rates B')
ml(56,'Keduanya 80 persen',F(72+8,100)==F(64+16,100)==F('0.8'),'Equal pooled accuracy masks group differences')
ml(57,'B saja',not all(r>=F('0.7')for r in [F(72,80),F(8,20)])and all(r>=F('0.7')for r in [F(64,80),F(16,20)]),'Evaluate every mandatory group bound')
ml(59,'6',min(n for n in range(21)if F(8+n,20)>=F('0.7'))==6,'Search smallest number of corrected existing cases, fixed denominator')
ml(60,'65 persen dan 80 persen',((F(72,80)+F(8,20))/2,(F(64,80)+F(16,20))/2)==(F('0.65'),F('0.8')),'Equal-group weighting differs from pooled examples')
probabilities=[F('0.2')]*5+[F('0.8')]*5;truth=[True,False,False,False,False,True,True,True,True,False]
classify=lambda ps:[p>=F('0.5')for p in ps]
pred=classify(probabilities);correct=sum(a==b for a,b in zip(pred,truth))
ml(64,'8',correct==8,'Construct ten predictions and compare to individual reference labels')
ml(65,'80 persen',F(correct,len(truth))==F('0.8'),'Overall correctness, separate from probability magnitudes')
ml(66,'4/5=0,8',F(sum(truth[5:]),5)==F('0.8'),'Observed event frequency within high-probability bin')
ml(67,'Tetap sama walaupun angka perkiraan peluang berubah',classify([F('0.49')]*5+[F('0.51')]*5)==pred,'All class decisions unchanged after probability changes on same threshold side')
ml(74,'90 persen dan 95 persen',(F(18,20),F(19,20))==(F('0.9'),F('0.95')),'Development-set results with same denominator')
ml(75,'1 contoh',19-18==1,'Net correct-count difference')
# Enumerate all placements of the two old errors and the one new error.
old_errors=[set(c)for c in combinations(range(20),2)];new_errors=[{i}for i in range(20)]
changes=[len(a^b)for a,b in product(old_errors,new_errors)]
ml(77,'Tidak, dua bisa membaik dan satu memburuk sehingga bersihnya satu',any(len(a-b)==2 and len(b-a)==1 for a,b in product(old_errors,new_errors)),'Construct paired regressions consistent with rising aggregate accuracy')
ml(78,'3',max(changes)==3 and set(changes)=={1,3},'Exhaust all bounded correctness-set changes')
ml(84,'84 persen',F(42,50)==F('0.84'),'Initial result against provisional labels')
ml(85,'46',42+5-1==46,'Apply both directions of reference correction')
ml(86,'92 persen',F(42+5-1,50)==F('0.92'),'Final result against corrected reference')
ml(88,'4',8-5+1==50-46==4,'Final mismatch conservation')
ml(94,'80 persen',F(8,10)==F('0.8'),'Automatic coverage uses all input examples')
ml(95,'87,5 persen',F(7,8)==F('0.875'),'Automatic accuracy uses automatic subset only')
ml(96,'90 persen',F(7+2,10)==F('0.9'),'Final full-flow accuracy after both reviews complete')
ml(97,'80 persen',F(7+1,10)==F('0.8'),'One review error lowers final rather than automatic accuracy')
save(HERE/'FIFTH-NUMERIC-VERIFICATION.json',dict(status='passed',checks=len(records),records=records,limits=['Selected computations, graph paths, scheduler traces and finite enumeration; not an automatic semantic proof of all questions.','Toy-model assumptions and metric definitions are explicit; empirical model calibration or competition calibration was not performed.']))
print('Fifth material independent checks passed:',len(records))
