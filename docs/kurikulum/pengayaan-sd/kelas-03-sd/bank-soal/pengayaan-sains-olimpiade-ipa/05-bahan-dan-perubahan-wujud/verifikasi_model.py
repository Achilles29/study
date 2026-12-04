"""Finite checks of explicitly stated model aspects, not proof of physics or item quality."""
from pathlib import Path
from itertools import product,combinations,permutations
from fractions import Fraction
from functools import lru_cache
import csv,json,hashlib
p=Path(__file__).parent;r=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));out=[]
def ck(n,result,expected,prefix,scope):
 assert result==expected,(n,result,expected)
 q=r[n-1];assert q[q['kunci'].lower()].startswith(prefix),(n,q[q['kunci'].lower()],prefix)
 out.append({'nomor':n,'hasil':result,'lingkup':scope})
ck(61,(47-7,47-7-19-17-3),(40,1),'Massa seluruh air tetap 40','Mass partition, not proof that all unseen water is vapor outside the given model.')
ck(62,(28-4,27-3,28-27),(24,24,1),'Massa gelas beserta isi dan tutup tetap 24','Different weighed parts: removed dry base and added exterior dew.')
ck(63,(20-12>10-4,Fraction(20-12,20)<Fraction(10-4,10)),(True,True),'P kehilangan lebih banyak gram','Absolute loss vs fraction.')
ck(64,((4-2,7-5),(5-2,7-4)),((2,2),(3,3)),'Permukaan lebar menambah','Matched differences; empirical effects not proven.')
possible=[3+x for x in [0,1]]
ck(65,(min(possible),max(possible)),(3,4),'Paling sedikit 3 gram','Known paths and one unknown gram.')
existing={(0,'window'),(1,'shade')}
required=set(product([0,1],['window','shade']))
missing=required-existing
ck(66,(sorted(missing),len(missing)),([(0,'shade'),(1,'window')],2),'Dua uji: 20 gram/2 potong/dibungkus','All four controlled combinations; Q/R excluded because pieces/mass differ, two unique missing cells.')
round5=lambda n:5*((n+2)//5)
counter=(22,8,18,7)
ck(67,([round5(n) for n in counter],22-8,18-7),([20,10,20,5],14,11),'P 22→8','Counterexample with integer rounding.')
def cycles(start):
 for _ in range(3):
  if start<6:return False
  start=start-6+3
 return True
ck(68,min(n for n in range(30) if cycles(n)),12,'12 gram','Feasibility before each full round, with returns.')
source=[lostP for lostP in range(31) if 0<=20-lostP<=10]
ck(69,(min(source),max(source)),(10,20),'Paling sedikit 10 gram','Loss bounds for two separate vessels; no proportional evaporation law assumed.')
# Enumerate starts for cooling subject to its capacity2, with heating orders WLOG fixed.
best=100
for starts in product(range(3,18),repeat=3):
 if any(starts[i]<3*(i+1) for i in range(3)):continue
 if any(sum(s<=t<s+4 for s in starts)>2 for t in range(25)):continue
 best=min(best,max(starts)+4)
ck(70,best,13,'13','Finite scheduling; lower bound also last heating9+cooling4.')
ck(71,(Fraction(4,8),Fraction(4,4),Fraction(4,4)/Fraction(4,8)),(Fraction(1,2),Fraction(1),Fraction(2)),'Massa tetap','Mass per volume only; phase identity is a manual semantic limit.')
# JSON does not serialize Fraction; store common small results as strings.
out[-1]['hasil']=[str(x) for x in out[-1]['hasil']]
possible=[(a,18-a,a-4,18-a+2) for a in range(13) if a>=4 and 0<=18-a<=10]
ck(72,(min(x[0] for x in possible),max(x[0] for x in possible),all(x[3]>=x[2] for x in possible),any(x[3]==x[2] for x in possible)),(8,12,True,True),'Es awal A antara 8','All possible initial ice allocations and final comparison.')
#73 manual: reversibility, shape and state are different predicates.
windows={s:set(range(s,s+3)) for s in range(1,9)}
def covers(times):return all(v&set(times) for v in windows.values())
minimum=min(n for n in range(1,5) if any(covers(t) for t in combinations(range(1,12),n)))
ck(74,(minimum,covers([3,6,9]),covers([4,8]),covers([1,4,7]),covers([2,6,10])),(3,True,False,False,False),'Menit 3, 6, 9','Inclusive onset/exclusive end, integer starts.')
ck(75,(12-(7-5),10-(5-5)),(10,10),'Setelah koreksi','Constant offsets given explicitly; causation not numerically proven.')
ice=6;temp_delta=0
for _ in range(8):
 if ice:ice-=2
 else:temp_delta+=1
ck(76,(ice,6-ice,temp_delta),(0,6,5),'6 gram air cair, suhunya 5','Instruction stages, not equal heat units.')
configs=[(6,0,6),(0,6,6),(6,6,0),(1,5,6)]
valid=[c for c in configs if c[0]>=2 and 6-c[1]>=1 and c[2]>=1]
ck(77,(valid,12-2+1-1),([(6,0,6)],10),'P 6, Q 0, R 6','Resource availability in each phase and total.')
#78 check numbered original source reports, not shuffled letters.
reports=[(20,18+3),(30,20+5+5),(30,20+10),(12,12)]
ck(78,((29-5-3+2)-(26-5-2),(26-5-2)-(7+8+2)),(4,2),'Keluar 4 gram','Before/after inside mass excluding exterior dew and vessel; tracked transfers and final vapor remainder.')
ck(79,(5>4,12>10,5<10),(True,True,True),'Pada suhu sama X','Matched and crossed comparisons, not viscosity law.')
ck(80,(12-2,10,12-2-(8-2),10-4),(10,10,4,6),'Air awal keduanya 10','Fixed offset changes levels but not differences.')
#81 manual: order and mechanisms of filtration, evaporation and condensation.
ck(82,(20+6-12,20+10-4+6,10-4+(20+6-12)),(14,32,20),'14 gram mencair','Single-direction state change, addition and withdrawal.')
losses=(20-16,19-15)
ck(83,(losses,19-(16-losses[0])),((4,4),7),'7 gram','Equal two-minute loss and one hidden addition.')
U=set(range(10));trans=set(range(6));bounds=[]
for b in combinations(U,5):
 flex=set(b);bounds.append((len(trans&flex),len(U-(trans|flex))))
ck(84,(min(a for a,b in bounds),max(a for a,b in bounds),min(b for a,b in bounds),max(b for a,b in bounds)),(1,5,0,4),'Kedua sifat paling sedikit 1','All possible overlaps, one fixed size6 set without loss of generality.')
attrs={'A':(1,1,1),'B':(1,0,0),'C':(0,1,0),'D':(0,0,0)}
@lru_cache(None)
def depth(states):
 if len(states)==1:return 0
 options=[]
 for prop in range(3):
  a=tuple(k for k in states if attrs[k][prop]);b=tuple(k for k in states if not attrs[k][prop])
  if a and b:options.append(1+max(depth(a),depth(b)))
 return min(options)
first=[]
for prop in range(3):
 a=tuple(k for k in attrs if attrs[k][prop]);b=tuple(k for k in attrs if not attrs[k][prop]);first.append(1+max(depth(a),depth(b)))
ck(85,(depth(tuple(attrs)),first),(2,[2,2,3]),'Mulai dari lentur atau menyerap','Adaptive binary-property identification, not physical tests of unknown unsafe samples.')
process={('padat','cair'):'mencair',('cair','padat'):'membeku',('cair','gas'):'menguap',('gas','cair'):'mengembun'}
edges=[('X','Y','mencair'),('Y','Z','menguap'),('Z','Y','mengembun'),('Y','X','mencair')];valid=[]
for vals in permutations(['padat','cair','gas']):
 d=dict(zip('XYZ',vals));wrong=[(a,b) for a,b,name in edges if process.get((d[a],d[b]))!=name]
 if len(wrong)==1:valid.append((vals,wrong))
ck(86,valid,[(('padat','cair','gas'),[('Y','X')])],'Y→X seharusnya membeku','All phase assignments and one erroneous process.')
pool=[(a,b,c) for a in range(4) for b in range(2) for c in range(2) if a+b+c==4]
ck(87,(min(a for a,b,c in pool),max(a for a,b,c in pool)),(2,3),'Paling sedikit 2 gram','Three origins including initial vapor, not merely constant net vapor mass.')
def run(seq):
 i,l=8,4
 for step in seq:
  if step=='H':m=i//2;assert i%2==0;i-=m;l+=m
  else:m=l//2;assert l%2==0;i+=m;l-=m
 return i,l
ck(88,(run('HC'),run('CH')),((8,4),(5,7)),'H–C berakhir 8','Half of current phase amount, both operation orders.')
ck(89,(5-1,7-3,Fraction(5-1,4)>Fraction(7-3,6)),(4,4,True),'Keduanya memperoleh 4 gram','Dry salt vs residual water and initial recovery fraction.')
ck(90,(0+3*2,4+2*3),(6,10),'Sesudah menit nyata 6','Two time mappings; logical endpoint bounds read manually.')
packs={'A':(10,2,6),'B':(8,1,3),'C':(6,2,5),'D':(7,1,4)};plans=[]
for n in range(1,5):
 for z in combinations(packs,n):
  if sum(packs[k][0] for k in z)<=20 and sum(packs[k][1] for k in z)<=4:plans.append((sum(packs[k][2] for k in z),z))
ck(91,max(plans),(11,('A','C')),'A dan C','All subsets under two constraints.')
coverage={'A':({'K','L'},4),'B':({'M'},3),'C':({'K'},1),'D':({'L','M'},5)};plans=[]
for n in range(1,5):
 for z in combinations(coverage,n):
  if set().union(*(coverage[k][0] for k in z))==set('KLM'):plans.append((sum(coverage[k][1] for k in z),z))
ck(92,min(plans),(6,('C','D')),'C dan D','Optimization given evidence coverage; relevance and science manually read.')
#93 manual: states of macroscopic contents, not count of objects or ions.
thresholds=[t for t in range(1,9) if 4<=t and not 7<=t and 6<=t]
ck(94,(thresholds,5<=thresholds[0],8<=thresholds[0]),([6],True,False),'Batas 6°C','Explicit threshold model, not universal dew-point estimate.')
sol=[m for m in range(0,41,10) if (40-m)//10*11+m//10*10==42]
ck(95,(sol,40),([20],40),'20 gram mencair','Given rounded volume rule, mass and volume separated.')
def transfers(seq):
 liquid,gas,total=18,0,0
 for kind,n in seq:
  if kind=='E':assert liquid>=n;liquid-=n;gas+=n;total+=n
  else:assert gas>=n;gas-=n;liquid+=n
 return liquid,gas,total
ck(96,[transfers(s) for s in [[('E',6)],[('E',8),('C',2)],[('E',18),('C',18),('E',6)]]],[(12,6,6),(12,6,8),(12,6,24)],'Massa uap naik 6 gram','Three histories, same endpoint and different cumulative transfers.')
sol=[(i,12-i) for i in range(13) if sum([i>=5,12-i==8,i==4])==2]
ck(97,[i for i in range(1,12) if sum([i>=5,12-i==i+2,(12-i)%2==0])==2],[5,6,8,10],'5, 6, 8, atau 10 gram','All positive integer ice/liquid partitions, exactly two of threshold/difference/parity reports true.')
ck(98,(4*6,2*3,(4*6)//(2*3)),(24,6,4),'Bidang atas A 24','Geometry only; drying-time proportionality remains a manual semantic limit.')
P=10-(12-3-3);Q=10-(9-2)
ck(99,(P,Q,13-12,12-9),(4,3,1,3),'P kehilangan 4 gram','Contents loss vs exterior addition and container tare.')
plans=[]
for a,b,c in product(range(5),repeat=3):
 if 3<=a+b+c<=4 and a+2*b+3*c<=7:plans.append((6*b+8*c,(a,b,c)))
ck(100,max(plans),(20,(0,2,1)),'Dua cangkir memakai B','All method counts, at least6salt, at most4cups and7coupons.')
result={'sha256_csv':hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest(),'checks':len(out),'nomor':[x['nomor'] for x in out],'batas':'37 aspek pada37butir.73/81/93 manual. Model tidak membuktikan hukum bahan, relevansi seluruh bukti, mutu bahasa atau pengecoh; semua tetap memerlukan pembacaan semantik.','hasil':out}
(p/'model-hasil.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:result[k] for k in ['checks','nomor','sha256_csv']}))
