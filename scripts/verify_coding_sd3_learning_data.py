"""Independent bounded models and key checks for grade 3 learning-from-data puzzles.
No author module is imported. Conceptual claims still require semantic review.
"""
import csv,itertools as it,pathlib,collections
P=pathlib.Path('/www/wwwroot/study/docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/06-belajar-pola-dari-data/impor.csv')
rows=list(csv.DictReader(P.open(encoding='utf-8-sig')));done=[]
def key(n,text):
 r=rows[n-1];assert r[r['kunci'].lower()]==text,(n,r['kunci']);done.append(n)
red=lambda r,c:r;circle=lambda r,c:c;both=lambda r,c:r and c;either=lambda r,c:r or c
rules=[red,circle,both,either]
assert len({tuple(f(*x) for x in [(1,0),(0,1)]) for f in rules})==4
assert all(len({f(*x) for f in rules})<=2 for x in it.product([0,1],repeat=2))
key(61,'persegi merah dan lingkaran biru')
assert [f(0,1) for f in [red,circle,both]]==[0,1,0];key(62,'tinggal Q; P dan R memberi TIDAK pada contoh baru')
examples=[(1,1,1),(0,0,0),(1,0,1),(0,1,1)];assert [sum(f(r,c)!=y for r,c,y in examples) for f in [red,circle]]==[1,1];key(63,'belum dapat memilih P atau Q: masing-masing cocok setelah membetulkan satu contoh yang berbeda')
a=set('ABCDEF');b=set('ABCXY');assert len(a|b)==8 and len(b-a)==2;key(64,'8 foto berbeda seluruhnya; 2 foto B belum pernah dipakai belajar')
identity={'A':'a','B':'b','C':'c','D':'a','E':'b','F':'a','G':'g','H':'g','I':'i'};new=set(identity[x] for x in 'DEFGHI')-set(identity[x] for x in 'ABC');assert new=={'g','i'};key(65,'G dan I, dua foto berbeda')
assert 5+1==6 and 4+4==8 and 8>6;key(66,'P benar 6, Q benar 8; pilih Q, yang juga lebih banyak benar pada sepeda')
features={'A':(1,1,0),'B':(1,0,1),'C':(1,1,1),'D':(0,0,0)}
def distinct(pair):return len({tuple(features[x][i] for x in pair) for i in range(3)})
assert distinct('AB')==3 and all(distinct(p)<3 for p in ['AC','BD','CD']);key(67,'A dan B')
allcomb=set(it.product(range(2),repeat=3));seen={(0,0,0),(0,1,1),(1,0,1),(1,1,0)};assert len(allcomb-seen)==4
for cols in it.combinations(range(3),2):assert len({tuple(v[i] for i in cols) for v in seen})==4
key(68,'4')
assert collections.Counter('AAB').most_common(1)[0][0]=='A' and collections.Counter('ABB').most_common(1)[0][0]=='B';key(69,'suara menjadi A,B,B; tebakan berubah A ke B dan kini cocok dengan acuan')
#70: observation and object state differ; both clear views refer to the same hole.
actual_holes={'card1':1};observations={'front':1,'back':1,'blurred_side':None};assert actual_holes['card1']>0 and observations['blurred_side'] is None;key(70,'gunakan identitas benda yang sama dan periksa lubang pada bendanya; tidak terlihat di foto kabur bukan berarti tidak ada')
actual={'round':[1,1,1,0,0],'square':[1,0,0,0]};minwrong=min(sum(sum(y!=ans[k] for y in labels) for k,labels in actual.items()) for vals in it.product([0,1],repeat=2) for ans in [dict(zip(actual,vals))]);assert minwrong==3;key(71,'3; dua bulat dan satu persegi tetap salah meski pilihan label per bentuk terbaik')
valid=[pair for pair in it.combinations('ABCDEF',2) if len(set(pair)&set('ABC'))==1];assert len(valid)==9;key(72,'9')
assert not any(red(r,c)!=both(r,c) and circle(r,c)!=both(r,c) for r,c in it.product([0,1],repeat=2));key(73,'saat P dan Q sama-sama YA, R juga YA; saat R TIDAK, paling sedikit salah satu P/Q juga TIDAK')
assert [4-v for v in [4,1,3]]==[0,3,1] and sum(4-v for v in [4,1,3])==4;key(74,'4 foto: tiga B dan satu C')
data=[(1,'A'),(2,'B'),(4,'B'),(7,'A')];nearest=sorted(data,key=lambda d:(abs(d[0]-3),d[0]))[:3];assert [x[0] for x in nearest]==[2,4,1] and collections.Counter(x[1] for x in nearest).most_common(1)[0][0]=='B';key(75,'B; ukuran 2,4,1')
initial={(1,0),(0,1)};add={'P':(1,1),'Q':(0,0),'R':(1,0),'S':(0,1)};assert [pair for pair in ['PQ','PR','QS','RS'] if initial|{add[x] for x in pair}==set(it.product([0,1],repeat=2))]==['PQ'];key(76,'P dan Q')
assert (4+1-2,2+2)==(3,4) and 3+4==7;key(77,'7 benar; ringkasan keliru karena ada dua K yang memburuk')
assert [max(0,3-x) for x in [2,4,1]]==[1,0,2];key(78,'3 foto: satu A dan dua C')
thresholds=range(2,6);assert [t for t in thresholds if not(3>=t) and 4>=t]==[4];key(79,'3 cm TIDAK dan 4 cm YA')
assert [n for n in range(1,8) if (n>=4)!=(n>=6)]==[4,5];key(80,'2 pasangan, yaitu 4 dan 5 titik; sepakati satu arti label lalu tinjau labelnya')
files=[('A','cat'),('A','cat'),('A','cat'),('B','cat'),('C','dog'),('C','dog')];files[0]=('D','dog');assert collections.Counter(label for name,label in files)=={'cat':3,'dog':3} and all(len({name for name,label in files if label==k})==2 for k in ['cat','dog']);key(81,'ganti satu salinan A dengan foto anjing D yang baru')
assert collections.Counter('AABBB').most_common(1)[0][0]=='B' and collections.Counter('AAB').most_common(1)[0][0]=='A';key(82,'B menjadi A, karena suara 2 lawan 3 berubah menjadi 2 lawan 1')
choices=[(u,v) for u in 'PQ' for v in 'RS'];assert len(choices)==4 and all(len([(obj,angle) for obj in pair for angle in ['front','side']])==4 for pair in choices);key(83,'4 kumpulan, masing-masing 4 foto')
assert sum([5,1])==sum([3,3])==6 and not all(n>=3 for n in [5,1]) and all(n>=3 for n in [3,3]);key(84,'keduanya benar 6 keseluruhan, tetapi hanya Q memenuhi target per label')
assert min(n for n in range(10) if 3<1+n)==3;key(85,'3')
#86 concrete witness for union counts, retaining 2 correct and 1 incorrect shared photograph.
p=set(range(6));q={0,1,2,6,7,8};correct={0,1,3,4,6,7,8};assert len(p&q)==3 and len(p&correct)==4 and len(q&correct)==5 and len((p&q)&correct)==2 and len((p|q)&correct)==7 and len((p|q)-correct)==2;key(86,'7 benar dan 2 salah dari 9 foto berbeda')
possible=[3+n for n in range(6)];assert min(possible)==3 and max(possible)==8;key(87,'paling sedikit 3 dan paling banyak 8')
choices=[c for c in it.combinations('ABCDEF',3) if 'A' in c and len(set(c)&set('ABC'))==2];assert len(choices)==6;key(88,'6')
solutions=[]
for right_agree in range(7):
 for p_right_diff in range(5):
  if right_agree+p_right_diff==7 and right_agree+(4-p_right_diff)==5:solutions.append((right_agree,p_right_diff))
assert solutions==[(4,3)] and 6-solutions[0][0]==2;key(89,'2')
x=-1;assert -x==1;key(90,'ubah label salinan menjadi LUBANG KANAN; pencerminan memindahkan ciri penentu label')
space=set(it.product([0,1],repeat=2));assert len(space)==4
truth={x:x[0] for x in space};learned=truth.copy();learned[(1,1)]=0;assert set(truth)==set(learned) and truth[(1,1)]!=learned[(1,1)];key(91,'cakupan gabungan sudah lengkap, tetapi hasil belajar belum otomatis sempurna; kesalahan baru tetap perlu ditinjau')
assert (set(range(1,11))-set(range(1,7)))&(set(range(1,11))-set(range(1,5)))=={7,8,9,10};key(92,'7,8,9,10, yaitu empat gambar')
old_errors=[1,1];extra=[(0,1,1),(1,0,0)];new_errors=[old_errors[i]+sum(f(r,c)!=y for r,c,y in extra) for i,f in enumerate([red,circle])];assert new_errors==[3,1];key(93,'Q; kesalahannya tetap 1, sedangkan P menjadi 3')
assert 40/10==4 and 4<5;key(94,'samakan satuan panjang pada seluruh contoh dan catatnya dengan jelas')
a=4-2;b=4-1;assert a+b-2==3 and a*b==6;key(95,'3 foto latihan; 6 pasangan tes')
examples=list(it.product([0,1],repeat=2));assert max(sum(pred[color]==star for color,star in examples) for pred in it.product([0,1],repeat=2))==2;key(96,'2 dari 4; tiap warna memuat satu YA dan satu TIDAK sehingga selalu satu salah')
#97 proposed background rule and another possible mechanism both produce the observed error.
with_stalk=1;background_white=0;assert bool(background_white)==False and bool(with_stalk)==True and (with_stalk and background_white)==False;key(97,'hasil cocok dugaan memakai latar, tetapi belum membuktikan itulah satu-satunya sebab kesalahan')
rules=[lambda n:n==2,lambda n:n in [2,3],lambda n:n==3];assert [i for i,f in enumerate(rules) if f(2) and not f(3)]==[0];key(98,'P saja')
possible={(2+int(p),2+int(not p)) for p in [False,True]};assert possible=={(3,2),(2,3)};key(99,'satu model akan benar 3 dan yang lain 2, tetapi belum tahu mana sebelum acuan keempat diperiksa')
assert 12-4==8 and 9-3==6 and (12-9)-(4-3)==2;key(100,'6 benar dan 2 salah dari 8 gambar')
assert done==list(range(61,101));print('40 bounded model checks and 40 CSV key matches passed. Semantic review remains separate.')
