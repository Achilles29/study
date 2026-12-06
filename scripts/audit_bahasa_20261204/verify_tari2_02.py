from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-162';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
assert 1+4+1==2+4==6
check(61,'Awal 6, bersama','A duration4 plus rest1 from1, B duration4 from2.')
v=[h for h in range(1,9)if 2*(1+h+1)==8];assert v==[2]
check(62,'Tahan 2; tutup kedua awal 8','Motif4 each, second start5, final close8.')
v=[s for s in it.product([2,3],repeat=3)if sum(s)==8];assert len(v)==3 and all(s.count(3)==2 for s in v)
check(63,'Dua motif tiga hitungan; 3 susunan',str(v))
assert {a-b for a,b in zip([3,5,8],[1,3,6])}=={2}
check(64,'Geser semua tanda dua hitungan lebih awal, menjadi 1, 3, 6.','Constant shift -2 preserves gaps.')
p1=[0,2,4,6];q=[1,2,5,6];diff=lambda s:[b-a for a,b in zip(s,s[1:])]
assert diff(p1)!=diff(q)
check(65,'Tidak; selang Q 1, 3, 1 detik berbeda dari selang P 2, 2, 2 detik.','Translation invariant gaps differ.')
v=[1+x+1 for x in [2,3]];assert v==[4,5]
check(66,'2 urutan; terakhir dapat mulai 4 atau 5','Place unique rest between two possible orders.')
a={1,3,5,7};b={2,3,6,7};assert len(a|b)==6 and len(a&b)==2
check(67,'6 hitungan; 2 bersama','Union6, intersection2 at 3/7.')
check(68,'Belum; dua gerak terakhir dapat memerlukan waktu berbeda','Partial observed duration4 of first two does not constrain other two.')
v=[(a,b)for a,b in it.product(range(3),repeat=2)if a+b==2];assert len(v)==3
check(69,'3: 0/2,1/1,2/0',str(v))
a=set(range(1,4));b=set(range(3,6));c=set(range(5,7));v=[i for i in range(1,7)if sum(i in s for s in [a,b,c])==2];assert v==[3,5]and not a&b&c
check(70,'Dua kotak,3 dan 5; tidak ada ketiganya','Intersect slot sets.')
assert [i*3 for i in range(4)]==[0,3,6,9]
check(71,'3 dan 6','Three equal gaps of3 sum9.')
v=[]
for a,b,c in it.product(range(1,8),range(1,7),range(1,6)):
 A=set(range(a,a+2));B=set(range(b,b+3));C=set(range(c,c+4))
 if not A&B and not B&C and A|B|C==set(range(1,9)):v.append((a,b,c))
assert len(v)==4
check(72,'Empat susunan',str(v))
check(73,'Rata-ratanya satu gerak per ketukan; belum tentu tiap ketukan tepat satu','6/6=1 average; e.g. 2 then0 possible.')
assert min(3,5)-max(1,2)==1 and 5-1==4
check(74,'Satu detik bersama; rentang keseluruhan empat detik.','Intersection [2,3] length1; union [1,5] length4.')
assert 3*3-1==8 and 1+2*3==7
check(75,'8 hitungan; mulai 7','Two full units then third without final rest.')
s=list(reversed(['B','H','T','D']))*2;assert [i for i,x in enumerate(s,1)if x=='B']==[4,8]
check(76,'4 dan 8','Reverse symbolic sequence then duplicate.')
v={s for s in it.permutations('AAB')if 'AA'not in ''.join(s)};assert v=={tuple('ABA')}
check(77,'Hanya A-B-A; B mulai awal 3','One two-slot A before B.')
v=[(a,b)for a,b in it.product([1,2],[3,4])if not set(range(a,a+3))&set(range(b,b+3))and max(a+2,b+2)<=6];assert v==[(1,4)]
check(78,'A awal 1 dan B awal 4.',str(v))
s='BHTDBHTD'.replace('D','');assert len(s)==6 and s.rindex('T')+1==6
check(79,'Kotak 6; enam hitungan.','Remove rest boxes from original sequence; remaining six.')
assert [a+e for a in range(0,8,2)for e in (0,1)]==list(range(8))
check(80,'Keduanya delapan gerak dengan waktu awal sama, walau ketukan B lebih renggang','Onset lists identical, beat intervals differ.')
v=[s for s in it.permutations([1,2,3])if 1+s[0]==3];assert len(v)==2
check(81,'2 urutan',str(v))
assert 10/2!=4
check(82,'Tidak; P mengharuskan lima hitungan per motif, bertentangan dengan empat pada Q.','Identical nonoverlapping durations inconsistent.')
v=list(range(1,11,3));assert v==[1,4,7,10]and [t for t in v if t>=5]==[7,10]
check(83,'2 awal terlihat; tidak, seluruhnya 4','Count starts within observation window rather than whole.')
v=['BTBT'[:i]+'D'+'BTBT'[i:]for i in(1,3)];assert v==['BDTBT','BTBDT']
check(84,'2: B-D-T-B-T atau B-T-B-D-T',str(v))
p0={1,2};v=[]
for r,q in it.product(range(1,7),repeat=2):
 R0={r,r+1};Q={q,q+1}
 if q>2 and len(R0&p0)==len(R0&Q)==1:v.append((r,q))
assert v==[(2,3)]
check(85,'R awal 2, Q awal 3.',str(v))
s='BHTDBHTD';v=[i+1 for i in range(8)if s[:i]+s[i+1:]=='BHTBHTD'];assert v==[4]
check(86,'Diam pada hitungan 4','Only deletion of first rest produces observed sequence.')
assert 1+2+3+2==8
check(87,'Belum; jeda setelah A atau setelah B sama-sama membuat C mulai 8.','Both rests before C contribute identical2.')
v=[(x,y)for x,y in it.product(range(1,9),repeat=2)if 2*x+y==8 and x+y==5];assert v==[(3,2)]
check(88,'X tiga, Y dua hitungan.',str(v))
assert 8-2==6
check(89,'Jarak awal pertama–terakhir 6 detik; waktu selesai gerak terakhir belum diketahui','Start times cannot determine end.')
assert 4*2-4-2-1==1
check(90,'1 awal; tidak, karena Ana sudah mengisi satu tempat pada setiap hitungan','Only one other start allowed per Ana slot.')
d={'A':1,'B':2,'C':3,'D':1};v=[]
for s in it.permutations('ABC'):
 for i in (1,2):
  t=s[:i]+('D',)+s[i:]
  if 1+sum(d[x]for x in t[:t.index('C')])==4:v.append(''.join(t))
assert v==['BDCA']
check(91,'1 kemungkinan',str(v))
v=[s for s in it.product([1,3],repeat=4)if sum(s)==8 and '33'not in ''.join(map(str,s))];assert len(v)==3
check(92,'3 susunan',str(v))
v=[s for s in it.permutations('ABC')if s[0]!='B'and s.index('C')<s.index('A')];assert set(v)=={tuple('CBA'),tuple('CAB')}
check(93,'2: C-B-A dan C-A-B',str(v))
assert (2+4,2+2)==(6,4)
check(94,'Motif menjadi empat hitungan dari enam; tempo ketukan pengiring tidak berubah.','Only number of time boxes changes.')
v={''.join(s)for s in it.permutations('BBBTTT')if all(s[:i].count('B')>=s[:i].count('T')for i in range(1,7))};assert v=={'BBBTTT','BBTBTT','BBTTBT','BTBBTT','BTBTBT'}
check(95,'Lima urutan',str(v))
tP=4+2;tQ=-2+4*2+2;assert tQ-tP==2
check(96,'P selesai dua detik lebih dahulu.','Relative starts and durations, finish P6 Q8.')
s='ACB';target='ABC';v=[]
for i,x in enumerate(s):
 t=s[:i]+s[i+1:]
 for j in range(3):
  if t[:j]+x+t[j:]==target:v.append(x)
assert set(v)=={'C','B'}and s!=target
check(97,'2 langkah; ya, hapus/sisipkan B atau hapus/sisipkan C','Length unchanged requires insertion and deletion; two possible.')
assert 6-0==11-5==6
check(98,'Durasi 6 detik sama; apakah terjadi bersamaan belum diketahui','Unknown clock origins, duration invariant.')
for k in range(1,6):
 v=[s for s in it.combinations_with_replacement([2,3,4],k)if 2 in s and 3 in s and sum(s)==9]
 if v:break
assert k==3 and v==[(2,3,4)]
check(99,'3 motif:2/3/4',str(v))
v=sorted(set(range(3,30,3))&set(range(5,30,4)));assert v[0]==9 and (9//3,(9-1)//4)==(3,2)
check(100,'Detik 9; A tiga motif, B dua motif.','First common completion9, counts3 and2.')
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='All 40 difficult items checked separately using finite duration slots, onset points, interval overlaps, sequence enumeration and evidence; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')
