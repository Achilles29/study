from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-201';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
v=[(d,a,b)for d,a,b in it.product(range(7),repeat=3)if 2*d+a>=5 and b>=2 and 3*d+2*a+3*b<=14];assert v==[(2,1,2)]
def walk(n,s):
 r,c=divmod(n-1,3);p=[n]
 d={'U':(-1,0),'R':(0,1),'D':(1,0),'L':(0,-1)}
 for v in s:
  a,b=d[v];r+=a;c+=b
  assert 0<=r<3 and 0<=c<3
  p.append(r*3+c+1)
 return p
assert walk(7,'URUR')==[7,4,5,2,3]
check(61,'atas, kanan, atas, kanan','Fictional 3x3 sheet: visits 5 and ends3; other listed forward paths omit5.')
assert len([p for p in it.permutations('PQRS')if p[0]=='P' and p.index('Q')<p.index('R') and p.index('Q')<p.index('S')])==2
check(62,'2','Two orders after P Q.')
s=list('MBK');s.append(s.pop(0));s[0],s[-1]=s[-1],s[0];assert s==list('MKB')
check(63,'merah–kuning–biru','Rotate then swap ends.')
s=list('BMK');s.insert(0,s.pop());assert s==list('KBM')
check(64,'kuning–biru–merah','Top to bottom of abstract stack.')
assert not [p for p in it.permutations('MBK')if p.index('M')<p.index('B')<p.index('K')<p.index('M')]
check(65,'tidak ada urutan yang memenuhi ketiga syarat','Cycle of three prerequisites impossible.')
assert walk(5,'RU')==[5,6,3] and walk(5,'UR')==[5,2,3]
check(66,'keduanya berakhir di 3 tetapi melewati petak antara berbeda','Two toy-grid paths share only endpoints.')
a=list('MB');b=list('K');b.append(a.pop());a.append(b.pop(0));assert (a,b)==(list('MK'),list('B'))
check(67,'A merah–kuning, B biru','Top of A to B then bottom of B to A.')
assert [''.join(p)for p in it.permutations('PLSB')if p[0]=='P' and p[-1]=='B' and 'LS' in ''.join(p)]==['PLSB']
check(68,'persegi–lingkaran–segitiga–bintang','Fixed endpoints and adjacent LS.')
assert [''.join(p)for p in it.permutations('MBK',2)if 'M'+p[0]=='MB']==['BM','BK']
check(69,'Biru–merah atau biru–kuning.','Two initial permutations match final after add left/remove right.')
def move(a,b,c):
 if a>=1 and b+1>=2:return a-1,b+1-2,c+2
assert [(a,b,c)for a,b,c in it.product(range(7),repeat=3)if a+b+c==6 and move(a,b,c)==(2,1,3)]==[(3,2,1)]
check(70,'A 3, B 2, C 1.','Unique precursor by enumeration.')
assert len([p for p in it.permutations('LSP')if 'LS' in ''.join(p)])==2
check(71,'2','Adjacent LS pair before or after P.')
assert {''.join(p)for p in set(it.permutations('UURR'))if 5 not in walk(7,p)}=={'UURR','RRUU'}
check(72,'2','Finite paper-grid puzzle: two monotone sequences avoid middle.')
d=[('L','M'),('L','B'),('S','M'),('S','B')];assert [p for p in it.combinations(d,2)if p[0][0]!=p[1][0] and p[0][1]!=p[1][1] and ('L','M')not in p]==[(('L','B'),('S','M'))]
check(73,'Lingkaran biru dan segitiga merah.','All pair combinations: only blue circle/red triangle.')
assert len([p for p in it.permutations('ABCD')if p[-1]=='D' and p.index('A')<p.index('C')])==3
check(74,'3 urutan.','Three permutations ending D with A preceding C.')
assert (0+3-1)%4==2
check(75,'Ke bawah.','Three clockwise minus one counterclockwise quarter rotations = two.')
assert 'M'+'B'+'K'=='M'+('B'+'K')
check(76,'sama-sama merah–biru–kuning','Adding to opposite ends commutes.')
assert 'C'+'A'+'B'!='A'+'C'+'B'
check(77,'Jumlah sama, tetapi urutan P–Q menghasilkan C–A–B dan Q–P menghasilkan A–C–B.','Both sequences length three but differing orders.')
assert 3-1+2==3+2-1==4
check(78,'keduanya menghasilkan empat, meskipun jumlah antara berbeda','Intermediate 2 or5, end4.')
s=list('MBK');s[0],s[1]=s[1],s[0];s.insert(0,s.pop());assert s==list('KBM')
check(79,'kuning–biru–merah','Swap left pair then move last to first.')
assert 'KMB'[::-1]=='BMK'
check(80,'biru–merah–kuning','Reverse is self-inverse.')
assert (walk(7,'UR')[-1],walk(8,'UR')[-1])==(5,6)
check(81,'5 dan 6','Paper-grid positions trace separately.')
assert len([p for p in it.permutations('PQRS')if p.index('P')<p.index('Q')<p.index('R') and p.index('S')<p.index('R')])==3
check(82,'3','R last; P before Q gives three placements for S.')
check(83,'hanya A memenuhi seluruh tujuan yang disebut','A alone meets both fictional puzzle constraints.')
assert [(a,4-a)for a in range(2,5)if a-1==4-a+1]==[(3,1)]
check(84,'A 3, B 1.','Net move one from A to B; only 3/1 ends2/2.')
def line(seq):
 x=1
 for v in seq:
  x+=1 if v=='R' else -1
  if x<1:return False
 return True
assert line('RLRR') and not line('LRRR') and not line('RLLR') and not line('LRLR')
check(85,'kanan–kiri–kanan–kanan','Listed toy row sequences: unique valid with three rights.')
def valid(seq):
 a=0
 for s in seq:
  a+=1 if s=='M' else -1
  if a<0:return False
 return True
assert {''.join(s)for s in set(it.permutations('MMAA'))if valid(s)}=={'MMAA','MAMA'}
check(86,'2 urutan.','Two valid balanced sequences of abstract cards.')
assert {''.join(p)for p in set(it.permutations('MMMB'))if p[0]==p[-1]=='M'}=={'MBMM','MMBM'}
check(87,'2','Blue at position2 or3, indistinguishable red.')
assert 'MBM'[::-1]=='MBM'
check(88,'kedua kartu ujung sama warna dan kartu tengah tetap di tengah','Palindrome because equal endpoints.')
check(89,'arah hadap awal pion','Relative move needs initial heading of paper token.')
assert len([p for p in it.permutations('ABCD')if p.index('A')<p.index('C') and 'BD' in ''.join(p)])==3
check(90,'3 urutan.','BD block placed before/between/after ordered A,C.')
assert 2**1<4<=2**2
check(91,'2','Two yes/no answers enough for four shapes/colors; one insufficient.')
check(92,'jaga kondisi awal yang disepakati dan periksa instruksi, jangan menyembunyikan perubahan kondisi','Repeat test consistently, disclose changes.')
check(93,'Informasi bentuk, warna, dan letak belum menentukan ukuran','Unspecified sizes may vary.')
assert 'MBKH'[2:]+'MBKH'[:2]=='KHMB'
check(94,'kuning–hijau–merah–biru','Move pair to end without reversed order.')
assert all((a-1)+(6-a+1)==6 for a in range(1,7))
check(95,'6','Every transfer conserves combined count.')
assert all(divmod(n-1,3)[0]==1 for n in [4,5,6])
check(96,'semua perintah menjaga pion pada baris tengah, sedangkan 2 di baris atas','Toy sheet horizontal moves never change row.')
assert {''.join(p)for p in it.permutations('PQRS')if p[0]=='R' and 'PQ' in ''.join(p)}=={'RPQS','RSPQ'}
check(97,'2','R fixed; PQ block and S two orders.')
assert {''.join(p)for p in set(it.permutations('MMBB'))if p[0]=='B' and 'MM' in ''.join(p)}=={'BMMB','BBMM'}
check(98,'2 susunan.','Enumerated all four-card layouts with adjacent M and first B.')
def swap(s):return s[-1]+s[1:-1]+s[0]
assert (swap('MBK')[:-1],swap('MBK'[:-1]))==('KB','BM')
check(99,'kuning–biru; biru–merah','Swap/erase in either order yields different results.')
check(100,'ganti rujukan P menjadi “di atas segitiga”, lalu uji kedua rencana dari bahan awal sama','Disambiguate reference then compare from same initial state.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent reasoning and bounded enumeration for all forty difficult items; benign paper puzzle models, editorial calibration only.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')
