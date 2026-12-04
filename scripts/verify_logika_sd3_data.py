from pathlib import Path
import csv,json,itertools,collections,functools
from fractions import Fraction
p=(Path(__file__).resolve().parents[1]/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/logika-dan-berpikir-kritis/05-membaca-data-sederhana');rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));checks={}
def ck(n,v,e,prefix):
 assert v==e,(n,v,e)
 q=rows[n-1];assert q[q['kunci'].lower()].startswith(prefix),(n,q[q['kunci'].lower()],prefix)
 checks[n]={'result':v,'expected':e}
sol=[(c,t) for c,t in itertools.product(range(1,14),repeat=2) if 3*c+2*t==13 and c+2*t==7]
ck(61,(sol,3*sol[0][0],4*sol[0][1]),([(3,2)],9,8),'R 9 kupon')
ck(62,(Fraction(4,5)>Fraction(7,10),Fraction(1,5)>Fraction(0,1),Fraction(5,10)<Fraction(7,11)),(True,True,True),'bagian berhasil B lebih besar')
ck(63,([x for x in range(10) if 9-3+x==8],(9+5,8+8)),([2],(14,16)),'2 kartu baru')
values=[sum(v>5 for v in z) for z in itertools.product(range(1,4),range(1,4),range(4,7),range(4,7),range(4,7),range(7,10)) if sum(z)==24]
ck(64,(min(values),max(values)),(1,2),'1 sampai 2')
ps=[z for z in itertools.product(range(4,7),repeat=2) if sum(z)==10];qs=[z for z in itertools.product(range(2,5),repeat=3) if sum(z)==10]
ck(65,(all(4 in z for z in qs),all(5 in z for z in ps)),(True,False),'Q mempunyai sedikitnya satu')
P=(8,11,10);Q=(10,12,10);valid=[z for z in itertools.product(range(31),repeat=3) if sum(z)==30 and sum(a!=b for a,b in zip(z,P))==1 and sum(a!=b for a,b in zip(z,Q))==1]
ck(66,valid,[(8,12,10)],'8, 12, 10')
borrowed=[8-5+2,6-8+4];ck(67,(borrowed,sum(borrowed)),([5,2],7),'7 kejadian peminjaman')
# Fix Monday set; symmetry permits enumerating all Tuesday/Wednesday identities.
mon=set(range(9));inter=[len(mon&set(tue)&set(wed)) for tue in itertools.combinations(range(10),8) for wed in itertools.combinations(range(10),7)]
ck(68,(min(inter),max(inter)),(4,7),'4 sampai 7')
start=(6,4,2);target=(4,7,1);q=collections.deque([(start,0)]);seen=set();ans=None
while q:
 z,d=q.popleft()
 if z==target:ans=d;break
 if z in seen:continue
 seen.add(z)
 for a,b in [(0,2),(2,1)]:
  if z[a]>0:
   nxt=list(z);nxt[a]-=1;nxt[b]+=1;q.append((tuple(nxt),d+1))
ck(69,ans,5,'5 tindakan')
original={'A':6,'B':10};doubled={k:v*2 for k,v in original.items()};printed={'A':doubled['B']//2,'B':doubled['A']//2}
ck(70,printed,{'A':10,'B':6},'cetakan terbaca A 10/B 6')
i=set(range(12));ii=set(range(8));iii=set(range(5));withdrawn={9,10,11}
ck(71,(len(withdrawn),len(i-ii-withdrawn),len(ii-iii)),(3,1,3),'3 mengundurkan diri')
ck(72,((2*6)//3,(6+3)//3),(4,3),'tambahkan 2 gambar')
poss=[(x,y) for x,y in itertools.product(range(10,13),repeat=2) if x+y==22];unique=set();r_top=False;r_unique=False
for x,y in poss:
 scores={'P':9,'Q':x,'R':11,'S':y};winners=[k for k,v in scores.items() if v==max(scores.values())]
 if len(winners)==1:unique.add(winners[0])
 r_top|='R' in winners;r_unique|=winners==['R']
ck(73,(sorted(unique),r_top,r_unique),(['Q','S'],True,False),'Q atau S dapat')
scores={'P':(7,2,590),'Q':(9,3,595),'R':(9-2,2,580),'S':(5,1,575)};ck(74,sorted(scores,key=lambda k:(-scores[k][0],scores[k][1],scores[k][2])),list('QRPS'),'Q, R, P, S')
heights=[10,6,8,4,12];labels=[]
for order in itertools.permutations('ABCDE'):
 d=dict(zip(order,heights))
 if d['A']==12 and d['D']==4 and d['E']==8 and order.index('C')==order.index('B')+1:labels.append(d)
ck(75,[d['B'] for d in labels],[10],'10')
initial76={1:'A',2:'B',3:'A',4:'C',5:'B',6:'C',7:'A',8:'B'};events76=[(595,8,'C'),(598,3,'B'),(599,5,'A'),(601,8,'A'),(605,2,'C')];valid76=initial76.copy()
for time,identity,choice in events76:
 if time<=600:valid76[identity]=choice
counter=collections.Counter(valid76.values());ck(76,dict(sorted(counter.items())),{'A':3,'B':2,'C':3},'3, 2, 3')
illustrated=set(range(8));matches=[len(illustrated&set(t)) for t in itertools.combinations(range(12),7)];ck(77,(min(matches),max(matches)),(3,7),'3 sampai 7')
possible78=sorted({h*5+(5-h)*3-2 for h in range(2,4)});ck(78,(possible78,[n-18 for n in possible78]),([17,19],[-1,1]),'Beni mungkin 17 atau 19')
examples={'K':[1,5,3,3],'L':[3,3,3,3],'M':[0,4,4,4]};ck(79,[(sum(z),all(x==3 for x in z)) for z in examples.values()],[(12,False),(12,True),(12,False)],'membagi 12 rata')
ck(80,[n for n in range(7) if n*5+(6-n)*2==21],[3],'3 catatan')
days=[4,5];days.append(13-sum(days));days.append(15-sum(days[-2:]));days.append(12-sum(days[-2:]));ck(81,(days,days.index(max(days))+1),([4,5,4,6,2],4),'hari 4')
changes=[]
for middle in itertools.permutations((1,7)):
 z=(4,)+middle+(8,);changes.append(sum(abs(b-a) for a,b in zip(z,z[1:])))
ck(82,sorted(changes),[10,16],'10 atau 16')
A={'t','ab1','ab2','ac'};B={'t','ab1','ab2','bc'};C={'t','ac','bc'}
ck(83,(len(A&B),len(A&C),len(B&C),len(A&B&C),sum(sum(x in s for s in (A,B,C))>=2 for x in A|B|C)),(3,2,2,1,5),'5 orang')
reds={'B1':{'R1','R2'},'B2':{'R2','R3'}}
def maxpacks(greens):
 triples=[(r,b,g) for b in reds for r in reds[b] for g in greens[b]];best=0
 for n in range(len(triples)+1):
  for choice in itertools.combinations(triples,n):
   if all(len({t[c] for t in choice})==n for c in range(3)):best=max(best,n)
 return best
ck(84,(maxpacks({'B1':{'G1'},'B2':{'G1'}}),maxpacks({'B1':{'G1'},'B2':{'G1','G2'}})),(1,2),'B 2 juga boleh dengan G 2')
counts=[sum(x>=3 for x in z) for z in itertools.product(range(5),repeat=5) if sum(z)==14];ck(85,(min(counts),max(counts)),(2,4),'2 sampai 4')
actual=[tuple(x-e for x,e in zip((12,10,9),error)) for error in itertools.permutations((-1,0,1))]
ck(86,(all(z[0]>=max(z[1:]) for z in actual),any(z[0]==z[1] for z in actual)),(True,True),'A tidak kalah jumlah')
ck(87,(7-3,6-3,7+6-6),(4,3,7),'4 dan 3')
plans=[(c+s,c,s) for c,s in itertools.product(range(7),repeat=2) if c*4+s*7==23];ck(88,min(plans),(5,4,1),'5 lambang')
deltas=[q-p for p in range(10,15) for q in range(15,20) if p+q==30];ck(89,(min(deltas),max(deltas)),(2,8),'2 sampai 8')
true90=[8*60+m-1 for m in (1,10,11,11,20,21)];group90=[sum(480<=t<490 for t in true90),sum(490<=t<500 for t in true90),sum(not(480<=t<500) for t in true90)];ck(90,group90,[2,3,1],'2, 3, 1')
common=[n for n in range(1,21) if 18%n==0 and 20%n==0];ck(91,max(common),2,'2 gambar per panel')
initial=[2,5,3,7];fixed=[]
for a,b in itertools.combinations(range(4),2):
 z=initial.copy();z[a],z[b]=z[b],z[a]
 if sum((i+1)*x for i,x in enumerate(z))==51:fixed.append(('ABCD'[a],'ABCD'[b]))
ck(92,fixed,[('B','C')],'B dan C')
initial=[4,9,8,15];repairs=[]
for position in range(4):
 for value in range(1,21):
  z=initial.copy();z[position]=value
  if value!=initial[position] and all(3<=b-a<=5 for a,b in zip([0]+z,z)):repairs.append((position+1,value))
ck(93,repairs,[(3,12)],'ubah hari 3 menjadi 12')
ck(94,[z for z in itertools.combinations(range(1,6),3) if sum(z)==25-sum((2,3,4,5))],[(2,4,5)],'2, 4, 5')
valid=[]
for x in range(11):
 scores=[10-x,7,6+x];maximum=max(scores)
 if scores.count(maximum)==2 and min(scores)<maximum:valid.append(x)
ck(95,valid,[2],'2 orang')
sol=[z for z in itertools.product(range(1,5),repeat=4) if sum(z)==10];ck(96,(any(4 not in z for z in sol),any(4 in z for z in sol)),(True,True),'belum pasti; susunan 2/2/3/3')
P97,Q97=6+2,8-2
plans97=[(u+v,Q97-u-2*v,u,v) for u,v in itertools.product(range(6),repeat=2) if 2*u+v<=P97 and u+2*v<=Q97]
max97=max(z[0] for z in plans97);best97=min(z[1] for z in plans97 if z[0]==max97)
ck(97,[z for z in plans97 if z[:2]==(max97,best97)],[(4,0,2,2)],'2 paket U dan 2 paket V')
allocs98=[(a,b,4-a-b) for a in range(5) for b in range(5-a)]
guarantee98=[k for k in range(5) if all(4+a>max(3+b,1+c) for a,b,c in allocs98 if a>=k)]
ck(98,min(guarantee98),2,'2 kartu')
correct=[4*3+2,3*4,2*5+4];ck(99,[(i+1,v) for i,(old,v) in enumerate(zip((14,12,10),correct)) if old!=v],[(3,14)],'ubah angka R menjadi 14')
records={'P':(8,3),'Q':(9,1),'R':(10,5),'S':(11,2),'T':(12,4)};valid=[]
for pair in itertools.combinations(records,2):
 total=sum(records[k][0] for k in pair);blue=sum(records[k][1] for k in pair)
 if total<=21 and blue>=6:valid.append((total,blue,pair))
best=max(t[0] for t in valid);ck(100,[x for x in valid if x[0]==best],[(21,7,('R','S'))],'R+S: 21 kartu')
print(json.dumps({'checks':len(checks),'question_numbers':list(checks),'results':checks,'scope':'Finite aspects of fictional scenarios; interpretation and all distractors still require manual semantic review.'},ensure_ascii=False))
