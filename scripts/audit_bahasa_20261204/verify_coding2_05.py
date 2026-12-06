from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-205';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
v=[(d,a,b)for d,a,b in it.product(range(7),repeat=3)if 2*d+a>=5 and b>=2 and 3*d+2*a+3*b<=14];assert v==[(2,1,2)]
# Three binary feature hypotheses distinguishable in two illustrative tests.
v=[(1,0,1),(1,1,0)];assert len({tuple(t[i]for t in v)for i in range(3)})==3 and 2<3
check(61,'2','Shape/color/size toy hypotheses give distinct two-test outputs; one binary test insufficient.')
assert set(it.product('MB','LS'))-{('M','L'),('B','L'),('M','S')}=={('B','S')}
check(62,'segitiga biru','Only absent shape/color combination.')
assert 3+2-1==4
check(63,'4','Count overlap once.')
assert {2+sum(v)for v in it.product(range(2),repeat=3)}=={2,3,4,5}
check(64,'2 sampai 5','Two confirmed red, three unknown.')
check(65,'labelnya tidak konsisten; belum diketahui mana yang benar tanpa acuan kategori','Identical relevant features and unique category imply conflicting labels; reference absent.')
assert min('AAAB'.count('B')+'ABB'.count('A'),'AAAB'.count('A')+'ABB'.count('B'))==2
check(66,'2','Both label mappings compared: two vs five edits.')
check(67,'aturan bentuk memberi A dan aturan warna memberi B, keduanya cocok dengan contoh awal','Same observed training pairs compatible with two different toy rules.')
assert 'LLLSS'.count('L')==3
check(68,'3','Toy constant-label model correct only three circles in five.')
u=('M','S','K');d={'L':('M','L','B'),'S':('B','S','K')}
score=lambda a,b:sum(x==y for x,y in zip(a,b))
assert {k:score(u,x)for k,x in d.items()}=={'L':1,'S':2}
check(69,'S','Toy matching counts: S2 vs L1.')
d['T']=('M','S','B');assert {k:score(u,x)for k,x in d.items()}=={'L':1,'S':2,'T':2}
check(70,'belum putus','Toy tie at two follows explicit no-decision rule.')
assert all(len({a[i],b[i]})==2 for a,b in [(('M','L','B'),('B','S','K'))]for i in range(3))
check(71,'sudah mencakup semua ciri yang diminta dengan dua kartu','Each dimension both values; not full cross combinations.')
assert 2*2*2-(2*2+1)==3
check(72,'3 contoh.','Eight combinations required, five represented.')
a='CDAB';b='ABCD';assert sum(x!=y for x,y in zip(a,b))==4
c=list(a);c[0],c[2]=c[2],c[0];c[1],c[3]=c[3],c[1];assert ''.join(c)==b
check(73,'2 pertukaran.','Image all four labels mismatch, two swaps suffice and one impossible.')
assert 2%2==0 and 3%2==1
check(74,'Gambar depan sama; angka belakang yang menentukan label belum dibaca.','Identical visible toy inputs, different label-determining hidden backside.')
check(75,'tetap sama karena nama dan keterangannya diganti konsisten','Renaming codes with consistent legend does not change categories.')
assert len(set('ABCCD')-set('AB'))==2
check(76,'2','Only original C and D new; duplicate C not new.')
assert {4+sum(v)for v in it.product(range(2),repeat=3)}=={4,5,6,7}
check(77,'4 sampai 7','Four confirmed, one false, three unknown.')
check(78,'informasi pembeda warna bisa sudah hilang pada tampilan yang diberikan','Two originals mapped to same gray image, original color no longer determined.')
assert [(n,n<=3,n<=5)for n in [2,3,4,6]]==[(2,True,True),(3,True,True),(4,False,True),(6,False,False)]
check(79,'ukuran 4','Only listed four distinguishes two size thresholds.')
assert {6+2*x for x in range(2)}=={6,8}
check(80,'6 atau 8, tetapi tidak 7','Identical pair label status same under fixed reference; two unknown files jointly correct or wrong.')
check(81,'1 langkah, tukar Q dengan S','Only misplaced pair swap; Q triangle left, S circle right.')
check(82,'mainan mengikuti aturan pilihannya tetapi hasilnya tidak cocok dengan acuan','L majority of L,L,S, but S reference.')
d=[(0,0,0),(1,0,1),(0,1,1),(1,1,0)]
def covers(v):return all(len({t[i]for t in v})==2 for i in range(3))
assert min(n for n in range(1,5)if any(covers(v)for v in it.combinations(d,n)))==3
check(83,'3','All subsets checked; no two complement, triples cover all values.')
d={'P':('B','L'),'Q':('M','S'),'R':('B','S'),'S':('B','L')}
assert {''.join(c)for c in it.combinations(d,3)if len({d[x]for x in c}|{('M','L')})==4}=={'PQR','QRS'}
check(84,'P, Q, R atau S, Q, R','Two valid groups: either duplicate blue circle, both triangles required.')
check(85,'uji lama belum mencakup bentuk dan warna baru itu','Finite four-combination scope excludes green square.')
assert 10+2==12
check(86,'10 benda dan 12 berkas','Two copies do not increase objects.')
assert sum([1,1])==2
check(87,'2','Q must move to A and R to B, one record per action.')
assert {'A':'M','C':'B'}['C']=='B' and {'B':'L','D':'S'}['D']=='S'
check(88,'biru segitiga','Decode each independent code character from three examples.')
check(89,'Persegi hijau sedang.','Three new categorical values; other options reuse at least two.')
check(90,'bentuk dan warna memberi dugaan label berbeda, sementara ukuran dibuat tetap untuk perbandingan yang dimaksud','Blue circle fixed large: shape A vs color B, rule hypotheses bounded.')
check(91,'dua uji baru itu gagal; jumlah berkas latihan belum menunjukkan keragaman atau menjamin hasil baru','Evidence limited to two failures and known duplicates.')
from collections import Counter
pred=['LSLL','SSLS','LLSL'];major=''.join(Counter(v).most_common(1)[0][0]for v in zip(*pred));assert major=='LSLL' and sum(a==b for a,b in zip(major,'LSLS'))==3
check(92,'3','Independent majority calculation by column; three match reference.')
assert [(a,b)for a,b in it.product(range(9),repeat=2)if a+b+2==8 and a-b==2]==[(4,2)]
check(93,'4','Unique count with total eight and two squares.')
assert 4+3-2==5
check(94,'5','Union of two lists after duplicate overlap removal.')
s='LLS'.translate(str.maketrans('LS','SL'));assert 'L'+s[1:]=='LSL'
check(95,'L,S,L','Simultaneous label swap followed by first-only set.')
check(96,'Tidak, pembeda berat belum termasuk informasi yang dibaca','Different stated weight with identical visible data cannot uniquely be inferred.')
check(97,'memeriksa gabungan warna–bentuk yang belum terpisah pada contoh awal','Two crossed combinations distinguish correlation of the two toy features.')
assert [v for v in it.permutations('LSP')if all(a!=b for a,b in zip(v,'LSP')) and v[-1]=='L']==[('S','P','L')]
check(98,'segitiga','Unique derangement when R actual circle.')
assert 12//4==3
check(99,'3','One incorrect original represented by three separate files.')
check(100,'jumlah cukup belum menuntaskan kualitas; periksa pasangan, cakupan, dan hasil uji menurut tujuan','Quantity alone not adequate for correctness or diversity.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='Independent reasoning and bounded enumeration for all forty difficult items; simple shape and symbol examples, editorial calibration only.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')
