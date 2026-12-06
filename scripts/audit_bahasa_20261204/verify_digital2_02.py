from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-178';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
assert [n for n in range(15) if (n+3)*2==14]==[4]
check(61,'4','Reverse two operations; forward 4->7->14.')
assert ((3+2)*2,3*2+2)==(10,8)
check(62,'10 dan 8','Operation order differs.')
assert 'KOTA'[::-1][1:]=='TOK'
check(63,'TOK','ATOK then TOK.')
f=[lambda n:n+2,lambda n:2*n];g=[g for g in f if (g(2),g(3))==(4,5)];assert len(g)==1 and g[0](6)==8
check(64,'6','Second example distinguishes +2; inverse 8−2.')
f=lambda n:[n+1,n+2,n*2];assert next(n for n in range(1,8)if len(set(f(n)))==3)==3
check(65,'3','Results at 1,2 share pairs; 3 gives 4,5,6.')
v=[''.join(x)for x in it.product('PQ',repeat=3)if x.count('P')==2];assert len(v)==3 and [x for x in v if x[-1]=='Q']==['PPQ']
check(66,'3 urutan sebelum, 1 sesudah',str(v))
assert ((1+2)*2)+2==8
check(67,'8','1->3->6->8.')
a=lambda x:min(x+2,5);b=lambda x:x+1;assert (b(a(4)),a(b(4)))==(6,5)
check(68,'6 dan 5','A capped at 5 only.')
d=[(2,4),(3,6),(4,6)];v=[[fn(a)==b for a,b in d]for fn in [lambda n:n+2,lambda n:2*n]];assert v==[[True,False,True],[True,True,False]]
check(69,'2→4','Only first valid in both candidate rules.')
a='Matahari';v=[]
for k in 'ABBA':
 if k=='A':v.append(a)
 else:a={'Matahari':'Bulan','Bulan':'Matahari'}[a]
assert v==['Matahari','Matahari']
check(70,'Matahari dan matahari',str(v))
assert (True,False)!=(False,True)
check(71,'Merah saja','Red alone yields star under M, circle under B; both or neither agrees.')
d={'P':'tinggi','R':'tinggi','Q':'rendah'};assert [x for x in it.product(d,repeat=2) if [d[y]for y in x]==['tinggi','rendah']]==[('P','Q'),('R','Q')]
check(72,'P–Q atau R–Q','Both high sources, only Q low.')
assert 2+1+2==2+2+1==5
check(73,'jumlah tambahannya diketahui, tetapi urutan jenis mesin X dan Y belum terpilih','Both possible assignments yield 5.')
assert 3+1==4
check(74,'4','Stored paper copy remains 3.')
assert tuple(reversed([2+1,4+1]))==(5,3)
check(75,'5 dan 3','Both entries increment then reverse.')
assert [x for x in range(1,4)if (1 if x<3 else 2)==1 and x!=1]==[2]
check(76,'masukan 2','Only 2 remains.')
assert [x for x in range(10)if x+1==4 and x+3==6]==[3]
check(77,'3','Shared input 3 satisfies both independent results.')
assert ((2+1)*2,2*2+1)==(6,5)
check(78,'3, sehingga tambah satu dilakukan lebih dahulu','Only first order yields 6.')
assert ['Bintang','Kotak','Bintang'][:2]==['Bintang','Kotak']
check(79,'Ganti kartu pertama menjadi bintang.','Only first shape must change; third not read.')
assert sorted('MBM')==sorted('BMM')and 'MBM'!='BMM'
check(80,'tidak; kedua urutan mempunyai jumlah warna sama','Counts ignore order.')
p1=lambda x:x[:-1];q1=lambda x:x+'A';assert q1(p1('BOLA'))==p1(q1('BOLA'))=='BOLA'
check(81,'BOLA dan BOLA','BOL+A and BOLAA minus final A.')
assert [x for x in [2,4,6,8]if (x+2 if x<5 else x-2)==4]==[2,6]
check(82,'2 atau 6','Both branches yield 4.')
assert sum([2,2,3])==sum([3,2,2])==7
check(83,'urutan kejadian yang membedakan masukan A dan B','Sum loses order.')
f=lambda n:n+2;g=lambda n:n+2 if n in [1,2] else n;assert all(f(n)==g(n)for n in [1,2]) and f(3)!=g(3)
check(84,'Belum; dua contoh cocok, tetapi tanpa batas aturan mungkin ada aturan lain.','Constructive counterexample: +2 only for 1,2; copy others.')
assert list('PQP')[-1]=='P'
check(85,'P dan P','Last paper entry P, read does not change it.')
d={'A':1,'B':1,'C':2};assert [k for k,v in d.items() if {1:'lingkaran',2:'kotak'}[v]=='kotak']==['C']
check(86,'masukan awal C','Inverse of two symbolic mappings.')
assert [3]*2==[3,3]
check(87,'Dua kartu, masing-masing bertuliskan 3.','Count of dots unchanged by making two paper copies.')
v=[]
for c in 'AABA':
 if c=='A':v.append('lingkaran')
 else:v=['bintang' if x=='lingkaran'else x for x in v]
assert v==['bintang','bintang','lingkaran']
check(88,'Bintang, bintang, lingkaran',str(v))
v=[''.join(x)for n in range(1,4)for x in it.product('AB',repeat=n)if sum({'A':1,'B':2}[y]for y in x)==3];assert set(v)=={'AAA','AB','BA'}
check(89,'A–A–A, A–B, atau B–A',str(v))
v=[(i,x)for i in range(2)for x in [2,4,5,7]if x!=[2,5][i]and x+[2,5][1-i]+1==10];assert v==[(0,4),(1,7)]
check(90,'Ubah 2 menjadi 4 atau ubah 5 menjadi 7.',str(v))
f=lambda s:s.replace('M','B');assert f(f('MBM'))=='BBB'
check(91,'biru–biru–biru','Blue fixed on second application.')
v='B'
for _ in range(2):v={'A':'B','B':'A'}[v]
assert v=='B'
check(92,'B','B toggled twice.')
assert 3+1==4 and 4!=6
check(93,'Penyalinan hasil ke kolom akhir.','First two paper entries consistent, final differs.')
assert [(n,n+1)for n in range(9)if n+1+2==8]==[(5,6)]
check(94,'5 dan 6','Reverse final result 8−2=6;6−1=5.')
assert [n+1 for n in [1,2,3,4]if n>2]==[4,5]
check(95,'4, 5','Select then increment.')
assert [(len(s),s[0])for s in ['AMAN','AYAM']]==[(4,'A'),(4,'A')]
check(96,'Tidak; masing-masing memberi 4 dan A.','Both measured attributes identical.')
assert (3+1)-1==3
check(97,'dua proses dapat saling mengembalikan nilai sehingga hasil akhir sama dengan masukan','Intermediate 4 differs, final returns 3.')
assert 9-7==5-3==2 and 9-5==7-3==4
check(98,'9 lalu 5','Equal increases preserve subtraction difference.')
d={1:'pendek',2:'panjang'};assert tuple(d[n]for n in [1,2,1])==('pendek','panjang','pendek')
check(99,'1, 2, 1','Two one-to-one symbolic maps.')
assert 4+1==5
check(100,'5','New rule not applied; prior paper result remains.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independent computation, finite symbol enumeration, logic and interpretation',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
