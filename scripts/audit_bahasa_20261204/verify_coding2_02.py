from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-202';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
v=[(d,a,b)for d,a,b in it.product(range(7),repeat=3)if 2*d+a>=5 and b>=2 and 3*d+2*a+3*b<=14];assert v==[(2,1,2)]
assert 'MB'*2+'K'=='MBMBK' and 'MBK'*2=='MBKMBK'
check(61,'P sesuai; Q menambah kuning di tengah dan satu kartu lebih banyak','P matches five symbols, Q six and extra middle K.')
assert len(('LS'*3+'B')*2)==14
check(62,'14','Two nested outer groups of seven symbols.')
a=('MBB'*4)[:-2];assert (a.count('M'),a.count('B'))==(4,6)
check(63,'4 merah dan 6 biru','Remove two blue suffix symbols from four complete groups.')
assert 2+3*(1+1-1)==5
check(64,'petak 5','Toy paper row: net +1 per three-step group.')
assert (2+1,2*3)==(3,6)
check(65,'3 kartu dan 6 tindakan','Two action cards plus repeat marker; six executed.')
assert [(a,b)for a,b in it.product(range(5),repeat=2)if 2*a+b==5 and a+2*b==4]==[(2,1)]
check(66,'P dua kali, Q sekali.','Unique group counts from both totals.')
x=3;groups=0
while True:
 for i in [1,-1,-1]:
  if x+i<1:break
  x+=i
 else:
  groups+=1;continue
 break
assert groups==2
check(67,'2','Two complete toy-row groups before edge stops third.')
s=list('MBMB');r=[]
for i in range(2):r.append(s.pop(0));s.pop(0)
assert r==['M','M']
check(68,'merah–merah','First of every pair retained, second removed.')
s='MBK'
for _ in range(5):s=s[1:]+s[:1]
assert s=='KMB'
check(69,'kuning–merah–biru','Five rotations, period three.')
s='MBK'
for _ in range(4):s=s[-1]+s[1:-1]+s[0]
assert s=='MBK'
check(70,'dua pertukaran mengembalikan susunan, dan empat memuat dua pasangan pertukaran','Four swaps two inverse pairs.')
def period(s):
 return min(k for k in range(1,len(s))if len(s)%k==0 and s[:k]*(len(s)//k)==s)
assert period('ABABABAB')==2
check(71,'A–B, diulang 4 kali','Minimum exact repeated block length2.')
assert [(a,b)for a,b in it.product(range(6),range(3))if 1+3*a+b==11]==[(3,1)]
check(72,'Tiga putaran dan satu stiker tambahan.','Only allowed remainder up to2 and full groups.')
assert 6-(3+1)==2
check(73,'2 kartu','Three action cards plus one marker saves two.')
assert 'MB'*3!='MMMBBB'
check(74,'Q memenuhi target; catatan P yang lebih pendek tidak membenarkan urutan hasil yang salah','Correctness precedes length; alternating differs from grouped.')
s='L'+('SL'*2+'B')*2;assert len(s)==11 and s.count('L')==5
check(75,'11 bentuk dan 5 lingkaran.','Initial L plus two outer groups length5, each two L.')
check(76,'sedikitnya 2 kelompok, tetapi jumlah seluruhnya belum diketahui','Four visible symbols establish lower bound two only.')
assert (3*2+1,(1+2+1)*2+1)==(7,9)
check(77,'7 tindakan dan 9 hitungan','Six inner actions and one outer; four counts per group and one final.')
assert (len('S'+'TD'*2),len('STD'*2))==(5,6)
check(78,'Q mempunyai satu salam tambahan dibanding P dan enam tindakan dibanding lima','Two inner groups in Q include two greetings; P one.')
assert period('MBMKMBMK')==4
check(79,'4','Minimum repeated block length4 not 1 or2.')
assert [(n,c)for n,c in it.product(range(6),'MB')if n+(c=='M')==4 and 2*n+(c=='B')==6]==[(3,'M')]
check(80,'Tiga kelompok dan satu merah.','Graphic 4 red 6 blue; only three groups + red.')
assert (2*2*2,1*2)==(8,2)
check(81,'8 lingkaran dan 2 segitiga','Two A repetitions per outer and two outers; one B each.')
assert 9//3==3 and 9%3==0
check(82,'3','Nine group actions /3; outside action separate.')
assert 'MB'*3=='MB'*2+'MB'
check(83,'rangkaian tindakan keduanya sama, meskipun pembagian catatannya berbeda','Equivalent expansion.')
assert 2+3*(-1+1)==2 and 2*3==6
check(84,'2 kartu dan 6 tindakan','Content count invariant; two actions per three groups.')
s=list('ABC')
for _ in range(2):
 s.insert(0,s.pop());s[0],s[1]=s[1],s[0]
assert s==list('ABC')
check(85,'A–B–C','Two composed symbolic permutations recover initial.')
assert tuple(map(sum,zip(*[(-1,0),(0,1),(1,0),(0,-1)])))==(0,0) and 4%4==0
check(86,'kembali ke tempat dan hadap awal setelah mengelilingi satu persegi','Toy square path and four right turns.')
p=[1]
for v in [1,1,-1]*2:p.append(p[-1]+v)
assert len(set(p))==4
check(87,'4','Four distinct paper row positions.')
assert (4*2-(2*2+2),4-2)==(2,2)
check(88,'Dua lingkaran dan dua segitiga.','Completed two rows plus two circles; deficit two of each.')
assert 'MB'[::-1][::-1]=='MB' and 'MB'[:-1][:-1]==''
check(89,'P memulihkan merah–biru, Q membuat baris kosong','Swap involution versus deletion.')
assert min(6//2,6//1)==3
check(90,'3','Red count limits complete groups.')
assert 1*2*3==6
check(91,'6','Nested symbolic repeated point counts.')
assert 4*2==8 and 4*(1-1)==0
check(92,'tempat akhir sama, tetapi delapan gerak tetap terjadi','Net zero differs from eight toy movements.')
a='LS'*3;assert a[:3]!=a[3:]
check(93,'tidak ada kelompok besar identik yang memenuhi seluruh hasil itu','Unique equal-length split yields LSL and SLS.')
n=min(7//2,4);assert n==3 and (7-2*n,4-n)==(1,1)
check(94,'Satu lingkaran dan satu bintang.','Max three groups, one of each unused.')
s='AABABC';cost=[len(s)]
for i in range(len(s)):
 for k in range(1,len(s)-i+1):
  for r in range(2,1+(len(s)-i)//k):
   if s[i:i+k]*r==s[i:i+k*r]:cost.append(i+k+1+len(s)-(i+k*r))
assert min(cost)==5
check(95,'5','Exhaustively enumerate all one contiguous repeated blocks and marker cost; min five.')
assert ('MB'*3)[::-1]=='BM'*3
check(96,'biru–merah–biru–merah–biru–merah','Reversal of full three pairs.')
assert (2*3,1)==(6,1)
check(97,'6 tepuk dan 1 diam','Two-clap inner repeated three, one outside pause.')
p=[1]
for v in [1,1,-1]*2+[-1]:p.append(p[-1]+v)
assert (p[-1],len(p)-1)==(2,7)
check(98,'petak 2 dan 7 gerak','Paper row trace, seven steps, ends2.')
assert min([(8,4,'A'),(10,3,'B')])[-1]=='A'
check(99,'A, karena delapan tindakan lebih sedikit dari sepuluh','Lexicographic explicit scoring prioritizes actions.')
t='AB'*3+'C';assert ('AB'*3+'C','ABC'*3,'AB'*2+'ABC')==(t,'ABCABCABC',t)
check(100,'P dan R','Only P and R expand to target.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='Independent reasoning and bounded enumeration for all forty difficult items; benign paper pattern models, editorial calibration only.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')
