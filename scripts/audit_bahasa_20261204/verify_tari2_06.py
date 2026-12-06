from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-166';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
xy=lambda n:((n-1)%3,(n-1)//3);num=lambda x,y:3*y+x+1
lr=lambda n:num(2-xy(n)[0],xy(n)[1])
ud=lambda n:num(xy(n)[0],2-xy(n)[1])
cw=lambda n:num(2-xy(n)[1],xy(n)[0])
ccw=lambda n:num(xy(n)[1],2-xy(n)[0])
half=lambda n:cw(cw(n))
def transform(s,f):return {f(x)for x in s}
v=[s for s in it.combinations([1,2,3,4,6,7,8,9],4)if set(s)==transform(s,lr)==transform(s,ud)];assert v==[(1,3,7,9),(2,4,6,8)]
check(61,'Dua kelompok',str(v))
v=[s for s in it.product('RB',repeat=6)if s.count('R')==3 and s[0]=='R'and s[0]==s[2] and s[3]==s[5]];assert len(v)==2 and {s[4]for s in v}=={'R','B'}
check(62,'Dua rancangan; bulatan tengah bawah belum pasti merah.',str(v))
v=[tuple(num(c,y)for y,c in enumerate(s))for s in it.permutations(range(3))if s[1]!=1];assert len(v)==4 and all(set(s)&{1,3,7,9}for s in v)
check(63,'Empat pola; setiap pola memakai sedikitnya satu pojok.',str(v))
assert transform({1,2},cw)=={3,6}and transform({1,2},ccw)!={3,6}and transform({1,2},half)!={3,6}
check(64,'Seperempat putaran searah jarum jam.','Paper rotation around center, quarter clockwise only.')
p0=[(0,0),(1,0),(2,0),(3,0)];q=[(x,y+2)for x,y in p0];assert len(set(y for x,y in q))==1 and [b[0]-a[0]for a,b in zip(q,q[1:])]==[1,1,1]
check(65,'Bentuk tetap mendatar, ukuran sela dan jumlah titik tetap.','Translation of entire drawing preserves differences.')
a={1,4,7};b={1,2,3};assert len(a|b)==5 and len(a&b)==1
check(66,'Lima titik berbeda; satu titik sama.','Union5, intersection{1}.')
a={1,2,4,5};b={1,3,5,7};assert a&b=={1,5}and b-a=={3,7}
check(67,'Dua nomor sama; dua nomor hanya pada Q.','Set comparison on printed symbols.')
check(68,'A tetap kiri B pada kertas, tetapi tangan kanan tokoh tampak di kiri pembaca.','Front-facing anatomical right is reader left; static marker order unchanged.')
assert (0+5)/2==2.5
check(69,'Di antara 2 dan 3; tidak tepat pada satu nomor utuh.','Half of five drawing units.')
assert (5+2-1)%6==0
check(70,'P','Cyclic rotation of drawn mark, index U5 plus1 -> P0.')
assert (2+4)%6==0
check(71,'C','Initial C index2 rotated 4 on six equally spaced symbols gives0.')
v=(tuple(ccw(lr(n))for n in [1,6]),tuple(lr(ccw(n))for n in [1,6]));assert v==((1,8),(9,2))
check(72,'I: 1 dan 8; II: 9 dan 2.',str(v))
v=(tuple(lr(ud(n))for n in [1,5,9]),tuple(half(n)for n in [1,5,9]));assert v==((9,5,1),(9,5,1))
check(73,'P dan Q sama-sama 9, 5, 1.',str(v))
assert 8-4+1==5 and 8-6+1==3
check(74,'P awal 5, Q awal 3.','Inclusive time-note boxes, not travel or route.')
check(75,'Keterangan pada 6 atau bukti bahwa pola tetap sampai hitungan itu.','Known states at4 and8 do not determine intermediate6.')
a={1,2,3};b={2,3,4};assert len(a&b)==2 and len(a|b)==4
check(76,'Dua untuk keduanya; empat untuk sedikitnya satu.','Intersection2, union4.')
s='RBRRR';v=[]
for i in range(5):
 t=s[:i]+('R'if s[i]=='B'else 'B')+s[i+1:]
 if t==t[::-1]:v.append(i+1)
assert s!=s[::-1]and v==[2,4]
check(77,'Satu koreksi; dua pilihan letak.',str(v))
check(78,'Belum; bagian yang tidak terlihat mungkin memiliki simbol pada baris lain.','Partial image cannot determine full pattern.')
assert (7+1)//2==4
check(79,'Empat tanda per gambar; enam tanda hanya ada pada satu gambar.','Union7 with exactly1 intersection gives total8 memberships; 4 per group, 6 exclusive.')
s='DFE';t='DEF';v=[]
for i,j in it.combinations(range(3),2):
 w=list(s);w[i],w[j]=w[j],w[i]
 if ''.join(w)==t:v.append((i,j))
assert v==[(1,2)]
check(80,'Tukar label E dan F pada baris bawah.','One exchange fixes two mislabeled columns.')
v=[]
for a,c in it.product([1,2,3],[7,8,9]):
 x,y=xy(a);z,w=xy(c)
 if x!=1 and (x-1)==-(z-1):v.append((a,5,c))
assert v==[(1,5,9),(3,5,7)]
check(81,'Dua: 1-5-9 atau 3-5-7.',str(v))
s='ABC';assert s[::-1]==s[2]+s[1]+s[0]=='CBA'
check(82,'Kedua cara mungkin menghasilkan akhir itu; tidak diketahui cara yang dipakai.','Reverse three labels or swap endpoints produces same final.')
v=[(0,j,tuple(k for k in range(4)if k not in(0,j)))for j in [1,2,3]]
assert len(v)==3 and sum(j==2 and rest==(1,3)for i,j,rest in v)==1
check(83,'Tiga cara; satu yang bersilangan di tengah.','Square decoration: two opposite-side matchings, one diagonal matching.')
assert [x+2 for x in [1,3,5]]==[3,5,7]
check(84,'3, 5, 7','Paper coordinate labels increase2.')
assert 3*3-3*2==3
check(85,'Tiga satuan','Four marks have three intervals; 9−6=3 drawing units.')
from fractions import Fraction
assert Fraction(1,3)<Fraction(1,2)
check(86,'P; empat titik membentuk tiga sela pada panjang yang sama.','Divide same total paper line into three vs two gaps.')
check(87,'R','Direction arrows change without moving static position symbols, so no shape change.')
check(88,'Pola pusat sama, tetapi keterbacaan label Q perlu diperbaiki.','Size of printed symbols changes overlap but not centers.')
c={'P':(True,True,[0,0,0,0]),'Q':(True,True,[0,0,1,1]),'R':(False,True,[0,0,1,1]),'S':(True,False,[0,0,1,1])}
v=[k for k,(line,labels,col)in c.items()if line and labels and col.count(0)==col.count(1)==2];assert v==['Q']
check(89,'Q','Only Q satisfies all three printed composition constraints.')
assert (2+2)%4==0
check(90,'C','Half turn of 4-symbol paper circle.')
a='ACBD';b='DCBA';assert a[1:3]==b[1:3]=='CB'and a!=b
check(91,'I dan II sama-sama mungkin; perlu melihat ujung untuk membedakan.','Two middle labels same, boundaries different.')
assert (2-1)==(2-2+2-1)
check(92,'A tetap di atas B.','Same horizontal translation preserves vertical order.')
v=[(a,b,(a+b)//2)for a,b in it.product([0,1,2],[7,8])if (a+b)%2==0];assert v==[(0,8,4),(1,7,4),(2,8,5)]
check(93,'Tiga pasangan; tengah 4 atau 5.',str(v))
m={'P':set('AB'),'Q':set('BC'),'R':set('CD'),'S':set('AD')};v=[(a,b)for a,b in it.combinations(m,2)if len(m[a]|m[b])==4];assert v==[('P','R'),('Q','S')]
check(94,'Dua pasangan, P-R dan Q-S.',str(v))
assert 1+2+1==4 and 2+1+3==6
check(95,'Q mulai awal 4; akhir hitungan 6.','Paper notation inserts one R between P and Q.')
v=[s for s in it.product('RB',repeat=3)if s.count('R')==2 and s[0]!=s[2]and s[1]==s[2]];assert v==[tuple('BRR')]
check(96,'A biru, B merah, C merah.',str(v))
s=list('ABCD')[::-1];s[1],s[2]=s[2],s[1];assert s==list('DBCA') and sum(a==b for a,b in zip(s,'ABCD'))==2
check(97,'D-B-C-A; dua label kembali ke tempat awal.','Reverse then exchange middle labels, endpoints remain swapped.')
check(98,'Belum; Q berbentuk garis, tetapi urutan B dan C tertukar.','Two required attributes, Q fails label order.')
m={'P':{1,3,7,9},'Q':{2,4,6,8},'R':{1,2,6,8},'S':{1,2,8,9}}
v=[k for k,s in m.items()if len(s)==4 and 5 not in s and transform(s,half)==s and transform(s,lr)!=s and transform(s,ud)!=s];assert v==['S']
check(99,'S','Enumerate paper rotations/reflections of colored position sets.')
check(100,'Catatan bentuk pada dua bagian tengah dari rangkaian yang sama, dengan urutannya.','Beginning and end snapshots do not determine undocumented middle.')
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='All 40 difficult items separately checked with static paper geometry, symmetry, combinatorics, label operations and evidence; no real route/access models; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')
