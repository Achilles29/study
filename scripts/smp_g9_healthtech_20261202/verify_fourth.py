"""Reference traces and small exhaustive cases, separate from question authoring."""
from core import *
from fractions import Fraction as F
from itertools import product
from collections import Counter
records=[]
def check(s,n,a,ok,method):
 q=read_draft(s,4)[n-1];assert q['answer']==a,(s,n,q['answer'],a);assert ok is True,(s,n,method)
 records.append(dict(subject=s,material=4,number=n,answer=a,source_sha256=digest(draft_path(s,4)),source_line=q['source_line'],method=method))
def sport(n,a,ok,m):check('pjok',n,a,ok,m)
def info(n,a,ok,m):check('informatika',n,a,ok,m)
def ml(n,a,ok,m):check('koding-dan-kecerdasan-artifisial',n,a,ok,m)
order=list('ABCDA')
sport(1,'C',order[order.index('B')+1]=='C','Check explicit ordered marker successor')
sport(3,'A',order[order.index('D')+1]=='A','Verify closing marker')
sport(4,'Urutan perpindahan',list('ABDCA')!=order and set('ABDCA')==set(order),'Visit set is not enough to satisfy ordered route')
mirror={'kiri':'kanan','kanan':'kiri'}
sport(11,'Kanan tubuhnya',mirror['kiri']=='kanan','Apply explicitly defined mirrored body-side rule')
sport(12,'Kiri tubuhnya',{'kiri':'kiri','kanan':'kanan'}['kiri']=='kiri','Compare follow versus mirror rule')
sport(14,'Kiri, kanan',[mirror[x]for x in ['kanan','kiri']]==['kiri','kanan'],'Map two cues in order')
profiles={'P':(2,2,0),'Q':(1,1,2),'R':(2,1,2),'S':(1,0,2)}
qualify=lambda v:all(x>=1 for x in v)
sport(62,'0',profiles['P'][2]==0,'Read correct rubric component')
sport(64,'Q dan R',[k for k,v in profiles.items()if qualify(v)]==['Q','R'],'Evaluate every mandatory component for all candidates')
sport(65,'R',max([k for k,v in profiles.items()if qualify(v)],key=lambda k:sum(profiles[k]))=='R','Filter eligibility before ranking total')
sport(66,'Satu komponen P masih 0',sum(profiles['P'])==sum(profiles['Q'])==4 and not qualify(profiles['P'])and qualify(profiles['Q']),'Same total, different eligibility')
sport(67,'Memenuhi syarat, total 5',qualify((2,2,1))and sum((2,2,1))==5,'Update one component and reevaluate')
sport(69,'Keseimbangan dari 0 ke 1',profiles['S'][1]==0 and qualify((1,1,2)),'Identify minimum change that repairs failed mandatory component')
sport(74,'Kiri, kanan, kanan',[{'biru':'kiri','kuning':'kanan'}[x]for x in ['biru','kuning','kuning']]==['kiri','kanan','kanan'],'Execute explicit cue sequence')
# Sentinel reference returns both sum and count.
def read_sentinel(d,count_before=False,stop_nonpositive=False):
 total=count=0
 for x in d:
  if not count_before and(x<=0 if stop_nonpositive else x==0):break
  total+=x;count+=1
  if count_before and x==0:break
 return total,count
info(2,'4 dan −2',[4,-2,0,7][:2]==[4,-2],'Locate data strictly before zero sentinel')
info(4,'2',read_sentinel([4,-2,0,7])==(2,2),'Execute correct sum and count')
info(5,'Menambahkan penanda nol tidak mengubah total',read_sentinel([4,-2,0,7],True)[0]==read_sentinel([4,-2,0,7])[0],'Demonstrate neutral-zero masks process difference')
info(7,'3, padahal yang sah 2',(read_sentinel([4,-2,0,7],True)[1],read_sentinel([4,-2,0,7])[1])==(3,2),'Count exposes processed sentinel')
info(9,'[4,−2,0,7]',read_sentinel([4,-2,0,7],stop_nonpositive=True)[0]==4 and read_sentinel([4,-2,0,7])[0]==2 and all(read_sentinel(d,stop_nonpositive=True)==read_sentinel(d)for d in [[4,0,7],[0,7],[4,7]]),'Check all provided distinguishing inputs')
D=[5,2,8,1]
info(11,'4',len(D)==4,'List length')
info(12,'8',D[2]==8,'Translate one-based position to reference indexing')
info(14,'15',sum(D[:-1])==15,'Execute off-by-one summation')
info(15,'16',sum(D)==16,'Reference full sum')
info(17,'[5,2,8,0]',sum([5,2,8,0][:-1])==sum([5,2,8,0])and all(sum(d[:-1])!=sum(d)for d in [[5,2,8,1],[5,2,8,-1],[5,2,8,3]]),'Only provided zero-ending candidate masks omitted last value')
info(18,'3,75',F(sum(D[:-1]),len(D))==F('3.75'),'Trace wrong numerator with correct length')
info(19,'Menghasilkan 0 padahal seharusnya 9',sum([9][:-1])==0 and sum([9])==9,'Single-element boundary')
people={'A':(13,True),'B':(13,False),'C':(11,True),'D':(11,False)}
info(22,'A',[k for k,(age,complete)in people.items()if age>=12 and complete]==['A'],'Both predicates required')
info(24,'A, B, C',[k for k,(age,complete)in people.items()if age>=12 or complete]==['A','B','C'],'Execute wrong disjunction')
info(25,'A saja',[k for k,(age,complete)in people.items()if age>=12 and complete]==['A'],'Execute intended conjunction')
info(27,'Kedua operator memberi hasil sama ketika dua kondisi sama-sama benar atau sama-sama salah',all((a and b)==(a or b)for a,b in [(True,True),(False,False)]),'Truth-table cases that do not distinguish operators')
info(28,'B dan C',{k for k,(age,complete)in people.items()if(age>=12 or complete)!=(age>=12 and complete)}=={'B','C'},'Exhaust all four condition combinations')
A=[2,4];B=A;B.append(6)
info(34,'[2,4,6]',A==[2,4,6],'Execute shared-list reference convention')
A=[2,4];B=A.copy();B.append(6)
info(35,'A=[2,4], B=[2,4,6]',A==[2,4]and B==[2,4,6],'Independent flat-list copy protects input')
info(39,'[4,2]',sorted([4,2])!=[4,2]and all(sorted(d)==d for d in [[2,4],[2,2],[]]),'Check every proposed candidate for hidden in-place sort')
shared=0
results=[]
for d in [[2,-1,3],[0,5],[]]:
 for x in d:
  if x>0:shared+=1
 results.append(shared)
info(44,'2 lalu 3',results[:2]==[2,3],'Execute repeated calls with shared state')
info(45,'2 lalu 1',[sum(x>0 for x in d)for d in [[2,-1,3],[0,5]]]==[2,1],'Reference per-call count')
info(48,'3, padahal yang benar 0',results[-1]==3 and sum(x>0 for x in [])==0,'Empty call exposes retained state')
n=0
for x in [2,-1,3]:
 n=0
 if x>0:n+=1
info(49,'1, bukan 2',n==1,'Trace incorrect per-element reset repair')
k=0;bad=[]
for _ in range(6):
 if not k<4:break
 if k%2==0:bad.append(k)
 else:k+=1
info(54,'0',k==0,'Bounded simulation of non-progressing branch')
info(55,'Nol dicatat berulang dan proses tidak maju',bad==[0]*6 and k==0,'Repeated same state with finite guard in test')
k=0;good=[]
while k<4:
 if k%2==0:good.append(k)
 k+=1
info(57,'[0,2]',good==[0,2]and k==4,'Fixed unconditional increment')
k=0;early=[]
while k<4:
 k+=1
 if k%2==0:early.append(k)
info(58,'[2,4]',early==[2,4],'Increment-before-check shifts observed values')
strings=['3','x','0','5'];valid=[];failed=[]
for i,t in enumerate(strings,1):
 try:
  v=int(t)
  if v<0:failed.append(i)
  else:valid.append(v)
 except ValueError:failed.append(i)
info(61,'“x”',failed==[2]and strings[1]=='x','Reference conversion with invalid text')
info(64,'8',sum(valid)==8,'Accumulate valid numeric values including zero')
info(65,'1',len(failed)==1,'Count rejected input independently of sum')
info(69,'3',int(strings[0])==3 and failed[0]==2,'Stop-at-first-failure differs from continue contract')
def bill(price,quantity,mode):
 total=price*quantity
 ok=(quantity>=100)if mode=='wrong_variable'else(total>100)if mode=='strict'else(total>=100)
 return total-(10 if ok else 0)
info(72,'100',20*5==100,'Product before discount')
info(74,'90',bill(20,5,'correct')==90,'Inclusive total threshold')
info(75,'100',bill(20,5,'wrong_variable')==100,'Execute wrong-variable condition')
info(77,'Total dan jumlah sama-sama mencapai ambang pada masukan itu',bill(1,100,'correct')==bill(1,100,'wrong_variable')==90,'Input where bug is masked')
info(78,'Harga 25, jumlah 4',25*4==100 and 4!=100,'Boundary test distinguishes total from quantity')
info(79,'Harga 20, jumlah 5',bill(20,5,'strict')!=bill(20,5,'correct')and all(bill(p,q,'strict')==bill(p,q,'correct')for p,q in [(20,6),(20,4),(1,0)]),'Check all boundary-discriminating candidates')
def robot(turn_first=False,n=4):
 x=y=heading=0;step=[(0,1),(1,0),(0,-1),(-1,0)];trace=[]
 for _ in range(n):
  if turn_first:heading=(heading+1)%4;trace.append((x,y,heading))
  dx,dy=step[heading];x+=2*dx;y+=2*dy;trace.append((x,y,heading))
  if not turn_first:heading=(heading+1)%4;trace.append((x,y,heading))
 return(x,y,heading),trace
info(84,'(0,2), timur',robot(n=1)[0]==(0,2,1),'One complete move-then-turn round')
info(85,'(0,0)',robot()[0][:2]==(0,0),'Four-square sides return to origin')
info(86,'Utara',robot()[0][2]==0,'Four right turns restore heading')
info(87,'(2,0), barat',robot(n=3)[0]==(2,0,3),'Off-by-one loop ends before closing side')
info(88,'Posisi dan arah akhir sama, tetapi urutan lintasan berbeda',robot()[0]==robot(True)[0]and robot()[1]!=robot(True)[1],'Compare traces as well as final state')
info(89,'Keadaan setelah tindakan pertama',robot()[1][0]!=robot(True)[1][0],'Smallest trace prefix distinguishes swapped actions')
info(91,'−2',max([-4,-2,-7])==-2,'Reference maximum of all-negative list')
info(95,'−9',max([-9])==-9,'Single-element valid input')
info(98,'[−2000,−1500]',max([-1000,-2000,-1500])==-1000 and max([-2000,-1500])==-1500,'Counterexample to replacing zero with fixed lower constant')
# Conceptual ML cases: execute explicitly defined toy models only.
train=[(1,'K'),(2,'K'),(7,'P'),(8,'P')]
def classify(x,t):return 'P'if x>=t else'K'
def errors(rows,t):return sum(classify(x,t)!=y for x,y in rows)
ml(21,'4',len(train)==4,'Count labeled examples')
ml(23,'P',classify(6,5)=='P','Apply candidate threshold')
ml(24,'Ketiganya: t=3,5,7',all(errors(train,t)==0 for t in [3,5,7]),'Enumerate entire candidate set on all training examples')
ml(25,'P lalu K',(classify(4,3),classify(4,7))==('P','K'),'Candidate agreement in training need not imply new-input agreement')
ml(26,'P',all(classify(7,t)=='P'for t in [3,5,7]),'Inclusive threshold at existing example')
ml(28,'t=3 saja',[t for t in [3,5,7]if errors(train+[(4,'P')],t)==0]==[3],'Add informative new example and reevaluate all candidates')
ml(29,'t=7 saja',[t for t in [3,5,7]if errors(train+[(6,'K')],t)==0]==[7],'Alternative new label selects other candidate')
ml(30,'Tidak ada calon yang cocok pada semua contoh',all(errors(train+[(4,'P'),(6,'K')],t)>0 for t in [3,5,7]),'Exhaust all candidate thresholds for conflicting new examples')
pairs=[(1,3),(2,5),(3,7)];models={'A':lambda x:2*x+1,'B':lambda x:3*x,'C':lambda x:x+2}
loss=lambda f:sum(abs(f(x)-y)for x,y in pairs)
ml(31,'5',dict(pairs)[2]==5,'Read target rather than feature')
ml(33,'7',models['A'](3)==7,'Evaluate candidate linear expression')
ml(34,'6',models['B'](2)==6,'Second candidate prediction')
ml(35,'1',abs(models['B'](2)-5)==1,'Absolute error without signed cancellation')
ml(36,'A',[k for k,f in models.items()if loss(f)==0]==['A'],'Evaluate all three specified candidates')
ml(37,'3',loss(models['B'])==3,'Sum all three absolute errors B')
ml(38,'3',loss(models['C'])==3,'Equal total loss does not mean equal predictions')
ml(39,'Rumus memberi 21, tetapi ketepatan di luar rentang contoh belum terbukti',models['A'](10)==21 and 10>max(x for x,y in pairs),'Separate calculable extrapolated output from unproven correctness')
ml(40,'Keduanya memberi perkiraan yang sama pada setiap masukan',loss(models['B'])==loss(models['C'])and models['B'](2)!=models['C'](2),'Counterexample to equal loss implying equal prediction function')
examples=[('A0',0,'K'),('A2',2,'K'),('B5',5,'P'),('B9',9,'P'),('A12',12,'K')]
def near(q,k):return sorted(examples,key=lambda z:(abs(z[1]-q),z[0]))[:k]
def majority(q,k):return Counter(z[2]for z in near(q,k)).most_common(1)[0][0]
ml(41,'1',abs(6-5)==1,'Defined one-dimensional distance')
ml(44,'P',majority(6,1)=='P','Nearest labeled example')
ml(45,'B5, B9, A2',[z[0]for z in near(6,3)]==['B5','B9','A2'],'Sort actual distances with declared tie-break')
ml(46,'P',majority(6,3)=='P','Three-neighbor majority')
ml(47,'K lalu P',(majority(11,1),majority(11,3))==('K','P'),'Different neighborhood sizes genuinely disagree')
ml(49,'B5',near(7,1)[0][0]=='B5'and abs(7-5)==abs(7-9),'Explicit equal-distance tie rule')
values=[1,2,8,9];centers={'L':F(2),'R':F(8)}
assign=lambda x,c:min(c,key=lambda k:(abs(F(x)-c[k]),k))
groups={k:[x for x in values if assign(x,centers)==k]for k in centers}
ml(52,'L',assign(1,centers)=='L','Assign to nearer initial center')
ml(54,'8 dan 9',groups['R']==[8,9],'Enumerate cluster assignment')
updated={k:F(sum(v),len(v))for k,v in groups.items()}
ml(55,'1,5',updated['L']==F('1.5'),'Mean left cluster')
ml(56,'8,5',updated['R']==F('8.5'),'Mean right cluster')
ml(57,'L karena jarak seri dan aturan memilih L',abs(5-updated['L'])==abs(5-updated['R'])and assign(5,updated)=='L','Exact rational tie at updated centers')
ml(64,'40 persen',F(4,10)==F(2,5),'New-example result H')
ml(65,'80 persen',F(8,10)==F(4,5),'New-example result P')
ml(66,'P',F(8,10)>F(4,10),'Compare counts with shared test denominator')
def policy(score,upper=60):return'K'if score<40 else'P'if score>=upper else'tinjauan'
for n,a,s,expect in [(71,'K',30,'K'),(72,'P',60,'P'),(73,'Tinjauan',50,'tinjauan'),(74,'Tinjauan',40,'tinjauan')]:ml(n,a,policy(s)==expect,'Evaluate exact decision interval boundary')
ml(75,'2',sum(policy(s)=='tinjauan'for s in [20,39,40,59,60,90])==2,'Count all review-region examples')
ml(77,'60 sampai 69',[s for s in range(101)if policy(s)=='P'and policy(s,70)=='tinjauan']==list(range(60,70)),'Exhaust every permitted integer score under old and new policies')
ml(94,'P,P',[classify(x,4)for x in [4,6]]==['P','P'],'Apply updated model boundary')
ml(95,'4 saja',[x for x in [3,4,5,6]if classify(x,4)!=classify(x,5)]==[4],'Check all candidate version differences')
save(HERE/'FOURTH-NUMERIC-VERIFICATION.json',dict(status='passed',checks=len(records),records=records,limits=['Checks cover selected toy-model outputs, traces, arithmetic and bounded exhaustive cases; semantic content is reviewed separately.','No claim that sample agreement or finite tests prove all real-world model behavior.']))
print('Fourth material independent checks passed:',len(records))
