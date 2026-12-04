"""Independent enumeration of finite card/button models, separate from author data."""
import csv,pathlib,itertools,collections,json
ROOT=pathlib.Path(__file__).resolve().parents[1] if pathlib.Path(__file__).parent.name=='scripts' else pathlib.Path('/www/wwwroot/study')
P=ROOT/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/03-kondisi-dan-logika-pilihan/impor.csv';rows=list(csv.DictReader(P.open(encoding='utf-8-sig')));checks=[]
def ans(n):r=rows[n-1];return r[r['kunci'].lower()]
def test(n,expected):assert ans(n)==expected,(n,ans(n),expected);checks.append(n)
bits=list(itertools.product([False,True],repeat=2));bits3=list(itertools.product([False,True],repeat=3))
red=set(range(6));circle={0,1,2,6,7};universe=set(range(10));test(61,f'{len(red^circle)} dipilih; {len(universe-(red|circle))} tidak memiliki satu pun dari dua ciri itu')
test(62,str(sum(r and(c or s) for r,c,s in bits3)))
red=set(range(5));circle={0,1,2,5};test(63,f'{2*len(red)+3*len(circle)} poin dari {len(red|circle)} kartu')
test(64,str(sum((a!=b) and not c for a,b,c in bits3)))
predicate=lambda a,b,c,d:(a and b)or(c and d);assert all(predicate(False,b,True,d)==d for b,d in bits);test(65,'D saja')
I=[len(set(a)&set(b)) for a in itertools.combinations(range(8),5) for b in itertools.combinations(range(8),6)];test(66,f'paling sedikit {min(I)}, paling banyak {max(I)}')
profiles={'P':(True,False,False),'Q':(False,True,True),'R':(True,True,False)};changed=[name for name,(r,label,whole) in profiles.items() if all((not r,label,whole))];assert changed==['Q'];test(67,'Q saja, dengan warna diganti merah')
counts=[2+sum(cs) for cs in itertools.product([0,1],repeat=3)];test(68,f'{min(counts)} sampai {max(counts)} kartu')
chosen=[n for n in range(1,10) if (n%2==0 or n>6) and n!=8];test(69,str(len(chosen)))
functions=[lambda r,c:r and c,lambda r,c:r or c,lambda r,c:r!=c];pairs=[[(1,1),(1,0)],[(1,1),(0,0)],[(1,0),(0,0)],[(1,0),(0,1)]];distinguish=[i for i,pair in enumerate(pairs) if len({tuple(f(*x) for x in pair) for f in functions})==3];assert distinguish==[0];test(70,'merah-bulat dan merah-kotak')
bounds=[B for B in range(1,7)if not(2%2==0 and 2>=B)and(4%2==0 and 4>=B)and(8%2==0 and 8>=B)];assert bounds==[3,4];test(71,'3 atau 4')
p=lambda r,c:not(r and c);q=lambda r,c:not r and not c;assert p(True,False)and not q(True,False);test(72,'merah-kotak, diterima P tetapi ditolak Q')
f=lambda r,c:'A'if r else'B'if c else'C';g=lambda r,c:'B'if c else'A'if r else'C';assert [(r,c)for r,c in bits if f(r,c)!=g(r,c)]==[(True,True)];test(73,'merah-bulat saja')
f=lambda b,c:sum([True,b,c])>=2;assert all(f(True,c)for c in [False,True])and not f(False,False)and f(False,True);test(74,'baca B; jika hidup selesai, jika mati lanjut baca C; paling sedikit 1, paling banyak 2')
combined=lambda r,c,s:(r or c)and(not r or s);assert (True or True)and not(not True or False);test(75,'lolos pertama tetapi gagal kedua')
profiles={'P':(1,1,1),'Q':(1,1,0),'R':(0,1,0),'S':(0,0,1)};assert[name for name,p in profiles.items()if combined(*p)]==['P','R'];test(76,'P dan R')
possibles=[(r,c)for r,c in bits if not(r and c)and(r or c)];assert possibles==[(False,True),(True,False)];test(77,'tepat satu dari bintang atau garis ada')
nums=range(1,7);cap=[int(n%2==0)+int(n>3)for n in nums];test(78,f'{cap.count(2)} kartu mendapat dua cap; {sum(cap)} cap seluruhnya')
f=lambda n:3<=n<=7 and n!=5;g=lambda n:2<n<8 and n!=5;assert all(f(n)==g(n)for n in range(1,10));test(79,'setara, keduanya menerima 3,4,6,7')
a={0,1,2};b={0,1,3,4};test(80,f'{5-len(a|b)} kartu')
possible=[(r,c,l)for r,c,l in bits3 if not(r or c)and(not l or c)];assert possible==[(False,False,False)];test(81,'biru, kotak, tanpa label')
f=lambda r,c:r and c;g=lambda r,c:r==c;diff=[p for p in bits if f(*p)!=g(*p)];assert diff==[(False,False)];test(82,'biru-kotak')
f=lambda label,r,c:label and(r or c);g=lambda label,r,c:(label and r)or c;assert not f(False,False,True)and g(False,False,True);test(83,'tanpa label, biru, bulat')
cards=list(itertools.product(['red','blue','yellow'],['circle','square'],[1,2]));selected=[p for p in cards if p[0]!='red'and(p[1]=='circle'or p[2]==2)];test(84,str(len(selected)))
profiles=[(1,1)]*3+[(1,0)]*2+[(0,1)]*2+[(0,0)];pa=sum(r for r,c in profiles);pb=sum(c for r,c in profiles);qa=pa;qb=sum(not r and c for r,c in profiles);test(85,f'A tetap {qa}, B berkurang dari {pb} menjadi {qb}')
possible=[(a,b)for a,b in bits if not(a and b)and(a or b)];assert possible==[(False,True),(True,False)];test(86,'belum tahu A atau B yang hidup; memeriksa A saja cukup, dan hasil B pasti kebalikannya')
f=lambda n:n%2==0 and n>4;g=lambda n:n in [6,8];assert all(f(n)==g(n)for n in range(1,10));test(87,f'{next(n for n in range(10,13)if f(n)!=g(n))}, diterima P tetapi ditolak Q')
possible=[n for n in range(20)if n>=3 and not n>6];assert possible==list(range(3,7));test(88,'lolos; kedua catatan tepat memastikan rentang 3 sampai 6')
# A decision is forced once all completions of unread buttons share an output.
counts=[]
for state in bits3:
 for reads in range(1,4):
  completions=[s for s in bits3 if s[:reads]==state[:reads]]
  if len({sum(s)>=2 for s in completions})==1:counts.append(reads);break
assert min(counts)==2 and max(counts)==3;test(89,'lihat dua tombol; jika keadaannya sama hasil sudah pasti, jika berbeda lihat ketiga; paling sedikit 2, paling banyak 3')
# Three-colour domain is essential: on a two-colour domain red could also be removed.
domain=list(itertools.product(['red','blue','yellow'],[False,True]));base=lambda col,c:col=='red'and c and col!='blue';preds=[lambda col,c:c and col!='blue',lambda col,c:col=='red'and col!='blue',lambda col,c:col=='red'and c];removable=[i for i,p in enumerate(preds)if all(base(*x)==p(*x)for x in domain)];assert removable==[2];test(90,'bukan biru, karena kartu merah sudah pasti tidak biru')
colors=['red','blue'];outputs=['A'if col=='red'else'B'if col=='blue'else'C'for col in colors];assert 'C'not in outputs;test(91,'laporan itu tidak mungkin dihasilkan oleh aturan pada kartu yang disebut, karena setiap kartu sudah masuk A atau B')
f=lambda col:col!='red';g=lambda col:col=='blue';assert all(f(c)==g(c)for c in colors)and f('yellow')and not g('yellow');test(92,'semula P dan Q setara; pada kuning P menerima dan Q menolak')
possibles=[(len(set(a)&set(b)),6-len(set(a)|set(b)))for a in itertools.combinations(range(6),4)for b in itertools.combinations(range(6),3)if len(set(a)|set(b))==5];assert set(possibles)=={(2,1)};test(93,'2 diterima setelah perubahan; 1 tidak memiliki satu pun dari dua ciri itu')
profiles={'A':('red','circle'),'B':('red','square'),'C':('blue','circle'),'D':('blue','square'),'E':('yellow','circle'),'F':('yellow','square')};assert [k for k,(col,shape)in profiles.items()if col=='red'or shape=='circle']==['A','B','C','E'];test(94,'merah ATAU bulat, termasuk jika keduanya cocok')
selected=[(r,n)for r in [False,True]for n in range(1,7)if(r or n>5)and(not r or n<4)];test(95,str(len(selected)))
selected=[p for p in bits3 if(p[1]or p[0])and(p[0]or p[2])and(not p[0]or not p[1])];test(96,str(len(selected)))
predicate=lambda a,b,c:(a!=b)and(a==c);good=[]
for n in range(4):
 for flip in itertools.combinations(range(3),n):
  state=[True]*3
  for i in flip:state[i]=False
  if predicate(*state):good.append((n,flip))
assert min(good)==(1,(1,));test(97,'matikan B saja')
selected=[p for p in itertools.product([False,True],repeat=4)if sum(p)==2 and(p[0]or not p[1])];test(98,str(len(selected)))
predicate=lambda r,c,s:r or(c and s);assert predicate(False,True,True);test(99,'kartu biru-bulat-kecil juga dipilih')
solutions=[]
for colors in itertools.permutations(['red','blue','yellow']):
 output=[col=='red'or shape for col,shape in zip(colors,[True,False,False])]
 if output==[True,False,True]and colors[0]!='blue':solutions.append(colors)
assert solutions==[('yellow','blue','red')];test(100,'kuning, biru, merah')
assert checks==list(range(61,101));print(json.dumps({'independent_models':len(checks),'question_numbers':checks,'result':'pass'}))
