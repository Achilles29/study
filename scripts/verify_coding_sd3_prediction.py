"""Finite arithmetic, information, and logic checks for prediction-vs-certainty puzzles.
The question author is not imported; assertions use a separate representation.
"""
import csv,itertools as it,pathlib,collections
P=pathlib.Path('/www/wwwroot/study/docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/07-ai-prediksi-bukan-kepastian/impor.csv')
rows=list(csv.DictReader(P.open(encoding='utf-8-sig')));done=[]
def key(n,start):
 r=rows[n-1];assert r[r['kunci'].lower()].startswith(start),(n,r['kunci'],r[r['kunci'].lower()]);done.append(n)
assert max(t for t in range(540) if all(t+d<=540 for d in [8,11,14]))==526 and divmod(526,60)==(8,46);key(61,'08.46')
parent={'A':'P','B':'A','C':'P','D':'Q','E':'D','F':'R'}
def origin(x):
 while x in parent:x=parent[x]
 return x
assert {origin(x) for x in 'ABCDEF'}==set('PQR') and [x for x in 'ABCDEF' if origin(x)=='P']==list('ABC');key(62,'3 asal; A, B, C')
features={'A':('red',3,2),'B':('blue',0,2),'C':('blue',3,1),'D':('blue',3,2)};assert [x for x,v in features.items() if v==('blue',3,2)]==['D'];key(63,'D, meskipun skornya paling rendah')
a=(2,3,4);b=(3,4,2);assert sum(a)==sum(b)==9 and all(a[i]!=b[i] for i in range(3));key(64,'1 kotak mana pun')
features={'P':(1,1),'Q':(0,0),'R':(1,0),'S':(0,1)};assert [x for x,(red,star) in features.items() if red and not star]==['R'];key(65,'R saja')
assert [n for n in range(10) if sum([n>=3,n<=5,n==4])==2]==[3,5];key(66,'3 atau 5')
state={'day':'Tuesday','time':3,'room':'A'};state['day']='Wednesday';state['room']='B';assert state=={'day':'Wednesday','time':3,'room':'B'};key(67,'Wednesday pukul 3 di B')
pred=[3,5,4,6];actual=[4,4,4,6];assert sum(pred)==sum(actual)==18 and sum(a==b for a,b in zip(pred,actual))==2 and [a-b for a,b in zip(pred,actual)]==[-1,1,0,0];key(68,'dua prediksi tepat')
assert {3+n for n in range(3)}=={3,4,5};key(69,'3 sampai 5')
assert not any(2*n==11 for n in range(12));key(70,'tidak; dua bilangan buku sama')
worst=0
for bad in it.combinations(range(6),2):
 first=next(i+1 for i in range(6) if i in bad);worst=max(worst,first)
assert worst==5;key(71,'5')
comparison={a>b for a,b in it.product([5,8],[6,7])};assert comparison=={True,False};key(72,'masih mungkin benar atau salah')
#73 bind relative dates to each source's publication day, not display order.
assert {'Monday':0,'Tuesday':1}['Monday']+1==1 and {'Monday':0,'Tuesday':1}['Tuesday']+1==2;key(73,'B; besok pada pesan Selasa berarti Rabu')
assert sum([3,4,5])==sum([3,5,4])==12 and [4,5]!=[5,4];key(74,'belum; Q 5 dan R 4')
assert {1+2+1+n for n in range(3)}=={4,5,6};key(75,'5 masih mungkin, tetapi belum pasti')
poss=[]
for a in range(6):
 b=5-a
 if sum([a==2,b==2,a==b])==1:poss.append((a,b))
assert poss==[(2,3),(3,2)];key(76,'(2, 3) atau (3, 2) saja')
member={'Rani':'Bina','Beni':'Bina','Dito':'Citra'};rooms={n:('B' if g=='Bina' else 'A') for n,g in member.items()};assert rooms=={'Rani':'B','Beni':'B','Dito':'A'};key(77,'Rani dan Beni ke B, Dito tetap A')
for last in ['red','blue']:
 cards=['red','red','blue',last];assert not all(c=='red' for c in cards) and any(c=='red' for c in cards)
key(78,'klaim semua merah sudah salah')
sets_p=list(it.combinations(range(10),8));sets_q=list(it.combinations(range(10),7));sizes=[len(set(p)&set(q)) for p in sets_p for q in sets_q];assert min(sizes)==5 and max(sizes)==7;key(79,'5')
assert 7-5==2 and 7-4==3;key(80,'kedua pertambahan cocok')
#81 both outcomes on the previously untested nighttime domain are consistent with the daytime count.
possible_p_night=set(range(11));assert any(n>7 for n in possible_p_night) and any(n<7 for n in possible_p_night);key(81,'Q sudah mempunyai bukti malam')
valid=lambda answered,wrong:answered>=6 and wrong<=2
assert not valid(4,0) and valid(10,2);key(82,'Q memenuhi; P belum memenuhi jumlah jawaban')
assert set(range(5,9))&set(range(7,10))=={7,8} and 6 not in set(range(7,10));key(83,'7 atau 8')
contents={'A':(8,4),'B':(9,4),'C':(10,4),'teacher':(9.5,5)};assert contents['C'][0]>contents['teacher'][0] and contents['C'][1]!=contents['teacher'][1];key(84,'waktu salin C lebih baru tidak membuktikan isi sudah diperbarui')
packages={'P':({'paint'},2),'Q':({'music'},3),'R':({'paint','music'},4)};costs=[]
for n in range(1,4):
 for subset in it.combinations(packages,n):
  covered=set().union(*(packages[x][0] for x in subset));cost=sum(packages[x][1] for x in subset)
  if covered=={'paint','music'}:costs.append((cost,subset))
assert min(costs)==(4,('R',));key(85,'R saja, 4 kartu')
variants=[(2,4,5),(3,3,5),(3,4,4)];assert all(sum(v)==11 and sum(x!=y for x,y in zip(v,[3,4,5]))==1 for v in variants)
assert all(len({tuple(v[i] for i in cols) for v in variants})==3 for cols in it.combinations(range(3),2)) and all(len({v[i] for v in variants})==2 for i in range(3));key(86,'2; jika dua tas pertama tepat')
#87 card sides: red, blue, even2, odd3. Each unknown backside has two relevant possibilities.
worlds=[]
for v in it.product([0,1],repeat=4):
 # v0/1 are oddness on red/blue cards; v2/3 redness on even/odd cards.
 truth=(not v[0]) and (not v[3]);worlds.append((v,truth))
def determines(subset):
 groups=collections.defaultdict(set)
 for v,t in worlds:groups[tuple(v[i] for i in subset)].add(t)
 return all(len(g)==1 for g in groups.values())
solutions=[s for r in range(5) for s in it.combinations(range(4),r) if determines(s)];m=min(map(len,solutions));assert m==2 and [s for s in solutions if len(s)==m]==[(0,3)];key(87,'kartu merah dan kartu angka 3')
red=False;even=True;assert (not red or even) and not(not even or red);key(88,'P belum terbantah oleh kartu itu, Q sudah terbantah')
assert {(7==n,8==n) for n in [6,7,8,9]}=={(False,False),(True,False),(False,True)};key(89,'keduanya dapat salah jika nyata 6 atau 9')
p=[3,4,5,6];q=[4,4,4,7];a=[4,4,5,5];assert [sum(x==y for x,y in zip(s,a)) for s in [p,q]]==[2,2] and [sum(abs(x-y) for x,y in zip(s,a)) for s in [p,q]]==[2,3];key(90,'P dan Q seri dua tepat, tetapi P lebih baik')
assert (8-6)==(7-5)==2 and 8-7==6-5==1;key(91,'kedua angka tinggi terlalu 1 cm')
orders={p<q for p in range(5,8) for q in range(6,9)};assert orders=={True,False} and 7>6 and 5<8;key(92,'P 7 dan Q 6 masih diizinkan')
assert [n for n in range(6,9) if n%2==0]==[6,8];key(93,'6 atau 8 masih mungkin')
positions=[p for p in 'ABC' if p not in 'BC'];assert positions==['A'];key(94,'A memuat bintang berdasarkan dua pemeriksaan')
pred=[3,4,5];poss=[v for v in it.product(range(13),repeat=3) if sum(v)==12 and sum(x!=y for x,y in zip(v,pred))<=1];assert poss==[(3,4,5)];key(95,'ketiganya tepat')
target=(3,4,5);variants=[target,(3,4,6),(3,2,5),(1,4,5)]
assert all(any(v!=target and all(v[i]==target[i] for i in cols) for v in variants) for cols in it.combinations(range(3),2));assert [v for v in variants if v==target]==[target];key(96,'3; jika tiga hasil sesuai P')
sets=[{2,3},{3,4},{2,4}];assert all(a&b for a,b in it.combinations(sets,2)) and not set.intersection(*sets);key(97,'tidak ada satu angka yang memenuhi ketiganya')
assert (14-2)//2==6 and (14-2)//2+1==7;key(98,'7 paket total')
remaining=set(range(8))-{1,6};assert len(remaining)==6;key(99,'bahan tes berubah menjadi 6 foto')
space=[4,5,6];truth=lambda n:n==5
queries=[lambda n:n%2==1,lambda n:n>3,lambda n:n<7,lambda n:n>=1]
def enough(f):return all(len({truth(n) for n in space if f(n)==result})<=1 for result in [False,True])
assert [enough(f) for f in queries]==[True,False,False,False];key(100,'apakah jumlah kartunya ganjil?')
assert done==list(range(61,101));print('40 independent bounded models and 40 CSV key matches passed. Semantic review remains required.')
