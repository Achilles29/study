"""Independent finite models for reviewed debugging puzzles 61–100.
This validates the models stated by the questions; it does not assess naturalness or age calibration.
"""
import csv,itertools as it,pathlib
P=pathlib.Path('/www/wwwroot/study/docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/05-menguji-dan-mendebug-program/impor.csv')
rows=list(csv.DictReader(P.open(encoding='utf-8-sig')));done=[]
def key(n,text):
 r=rows[n-1];assert r[r['kunci'].lower()]==text,(n,r['kunci']);done.append(n)
def walk(seq):
 x=y=d=0;dirs=[(0,1),(1,0),(0,-1),(-1,0)]
 for c in seq:
  if c=='K':d=(d+1)%4
  elif c=='L':d=(d-1)%4
  else:x+=dirs[d][0];y+=dirs[d][1]
 return x,y,d
# 61: all four candidate combinations, exhaustive small domain including empty.
valid=[(s,skip) for s in (0,1) for skip in (False,True) if all(s+max(0,n-int(skip))==n for n in range(8))];assert valid==[(0,False)]
key(61,'mulai 0 dan hitung semua benda')
fails=[{1,2},{2,3},{3,4},{4,5}];pairs=[(2,4),(1,3),(2,3),(3,5)];assert [p for p in pairs if all(set(p)&f for f in fails)]==[(2,4)];assert not any(all(n in f for f in fails) for n in range(1,6))
key(62,'2 dan 4')
assert min(n for n in range(5) if len({n+1,n+2,2*n,n})==4)==3;key(63,'3')
assert walk('MKMM')==(2,1,1);assert walk('MMKM')==(1,2,1);assert all(walk(s)!=(1,2,1) for s in ['MMMK','MLMM','MKMM'])
key(64,'pindahkan satu M sesudah K ke tepat sebelum K, menjadi M–M–K–M')
trace=[1,3,4,5];assert [b-a for a,b in zip([0]+trace,trace)]==[1,2,1,1];assert list(it.accumulate([1]*4))==[1,2,3,4]
key(65,'ubah langkah kedua agar menambah 1, bukan 2')
patterns=lambda tests:[tuple(pred(n,d) for n,d in tests) for pred in [lambda n,d:n%2==0,lambda n,d:d=='E',lambda n,d:n==2]]
assert len(set(patterns([(4,'N'),(3,'E')])))==3
assert all(len(set(patterns(t)))<3 for t in [[(4,'E'),(6,'E')],[(3,'N'),(5,'N')],[(2,'E'),(2,'N')]])
key(66,'angka 4 dari utara, lalu angka 3 dari timur')
assert 0*60==0 and 1*60==60 and all(m*60!=120 for m in [0,1,3]);key(67,'uji 1 menit yang harus menjadi 60 detik; kalikan setiap angka menit dengan 60 sebelum diterima sebagai detik')
v=[(3,3,0),(2,4,0),(3,0,3)];assert [i+1 for i in range(3) if len({r[i] for r in v})==3]==[2];assert {sum(r) for r in v}=={6};key(68,'baris 2')
def oldcount(s):
 n=0
 for c in s:n=n+1 if c=='B' else 0
 return n
assert oldcount('RBB')==2 and oldcount('BBR')==0 and 'BBR'.count('B')==2;key(69,'uji biru–biru–merah, harapan tetap 2; pada merah biarkan penghitung tetap')
assert min(n for n in range(9) if min(n,5)+1!=min(n+1,5))==5;assert [min(n,5)+1 for n in [5,6,8]]==[6,6,6];key(70,'5; program memberi 6, seharusnya 5')
def locate(candidates):
 if len(candidates)<=1:return 0
 best=100
 for k in range(1,9):
  left=[x for x in candidates if x<=k];right=[x for x in candidates if x>k]
  if left and right:best=min(best,1+max(locate(left),locate(right)))
 return best
assert locate(list(range(1,9)))==3;key(71,'3')
p=list(it.accumulate([1,0,2,1]));q=list(it.accumulate([1,1,0,2]));assert next(i+1 for i in range(4) if p[i]!=q[i])==2 and p[-1]==q[-1]==4;key(72,'setelah langkah 2; P bernilai 1, Q bernilai 2')
expected=[n%2==0 for n in range(4)];rules=[lambda n:n%2==0,lambda n:n>4,lambda n:n<3,lambda n:n==0];assert [i for i,f in enumerate(rules) if [f(n) for n in range(4)]==expected]==[0];key(73,'ganti syarat menjadi angka genap')
old=[0,2,3];new=[1,2,2];target=[1,2,3];assert [i for i in range(3) if old[i]!=target[i]]==[0] and [i for i in range(3) if new[i]!=target[i]]==[2];key(74,'kesalahan pada 0 sudah pulih, tetapi revisi menimbulkan kesalahan pada 2')
assert 2*1+2==4 and 2*2+1==5;assert all(r*1+b*2==r*2+b for r,b in [(1,1),(2,2),(3,3)]);key(75,'hasil 4, seharusnya 5; tukar kembali kedua nilai penambahan')
assert (2>=2,2==3,2>=1)==(True,False,True) and (1>=2,1==3,1>=1)==(False,False,True);key(76,'tepat dua tanda benar harus diterima; tepat satu harus ditolak')
v=0;logs=[]
for _ in range(3):logs.append(v);v+=1
assert logs==[0,1,2] and v==3;key(77,'baca nilai setelah penambahan ketiga; catatan terakhir tadi masih sebelum penambahan itu')
space=set(it.product([0,1],['on','off']));assert space-{(0,'on'),(1,'on')}=={(0,'off'),(1,'off')};key(78,'dua uji: 0-MATI harapan 0 dan 1-MATI harapan 1')
assert not any(a==b+1 and b==c and a+b+c==5 for a,b,c in it.product(range(6),repeat=3));key(79,'ketiga syarat tidak dapat dipenuhi sekaligus; jumlah total yang mungkin selalu 1 lebih dari kelipatan 3')
assert 3*2==2*3 and [[1]*2 for _ in range(3)]!=[[1]*3 for _ in range(2)];key(80,'uji [3,2] dengan harapan 3 baris berisi 2; samakan urutan arti kedua data pada sambungan')
def lamps(seq):
 v=[False]*4
 for c in seq:v[c-1]=not v[c-1]
 return v
assert lamps([1,2,2,4])==[True,False,False,True] and lamps([1,2,3,4])==[True]*4;key(81,'ganti salah satu sentuhan 2 menjadi 3; pada program lama lampu 2 disentuh dua kali dan 3 belum pernah')
assert min(n for n in range(2,8) if n*3!=n*2+1)==2;key(82,'2; kedua program memberi 6, sedangkan tujuan 5')
patterns=[('R','R'),('R','B'),('B','R'),('B','B')];assert all(len({p[i] for p in patterns})==2 for i in range(2)) and len(set(patterns))==4;key(83,'2; satu bintang dan satu bulan')
seen={'R','B'};assert len(set('BG')-seen)==1 and len(set('BG'))==2 and len(set('GY')-seen)==2;key(84,'kosongkan daftar warna pada awal tiap kotak, kemudian hitung warna berbeda dalam kotak itu')
def copies(order):
 cells=['A','B','C',None]
 for src,dst in order:cells[dst-1]=cells[src-1]
 return cells
assert copies([(1,2),(2,3),(3,4)])==['A']*4
assert copies([(3,4),(2,3),(1,2)])==['A','A','B','C'];key(85,'3→4, lalu 2→3, lalu 1→2')
a,b,c=2,5,None;c=a;a=b;b=c;assert (a,b)==(5,2);key(86,'isi C dengan A; isi A dengan B; isi B dengan C')
def choose(values,replace_equal=False):
 best=0
 for i in range(1,len(values)):
  if values[i]<values[best] or replace_equal and values[i]==values[best]:best=i
 return best
assert choose([2,1,1,3],True)==2 and choose([2,1,1,3])==1;key(87,'ganti pilihan hanya jika nomor baru lebih kecil, bukan ketika sama')
assert 'BBRRR'.count('B')==2;assert min('BBRRR'.count('B'),2)+1==3;key(88,'pada biru-biru-merah-merah-merah jumlah benar 2, tetapi revisi akan memberi 3 dan tetap tidak membaca semua kartu')
classes=[{0},{1},set(range(2,10))];assert min(len(s) for r in range(1,4) for s in it.combinations(range(4),r) if all(set(s)&g for g in classes))==3;key(89,'3, mencakup kosong, satu benda, dan sedikitnya dua benda')
trace=[3,4,5,4,3];assert trace[-1]==3 and any(p<1 or p>4 for p in trace);key(90,'periksa jejak: 3→4→5 sudah keluar; perbaiki arti kanan satu, lalu uji ulang tanpa penutup kesalahan')
assert len({7,8})==2 and len({7,7})==1;key(91,'simpan nomor kartu yang sudah dihitung, lalu abaikan hanya nomor yang sudah tercatat')
assert walk('MKM M K M'.replace(' ',''))==(2,0,2);assert walk('MMKMMK')==(2,2,2);assert all(walk(s)!=(2,2,2) for s in ['MMMMK','KMMMMK','MKMMKMK']);key(92,'Ulangi 2 kali [M], K, Ulangi 2 kali [M], K')
old=lambda n:1 if n==1 else n//2;assert min(n for n in range(10) if old(n)!=(n+1)//2)==3;key(93,'3; program memberi 1 kantong, padahal perlu 2')
seq=['A','B','A'];out=[]
for remove in range(3):
 lamps2={'A':False,'B':False}
 for i,c in enumerate(seq):
  if i!=remove:lamps2[c]=not lamps2[c]
 if all(lamps2.values()):out.append(remove)
assert out==[0,2];key(94,'hapus A pertama atau A terakhir; keduanya menyisakan satu A dan satu B')
assert all(n*2+2==(n+1)*2 and (n+2)*2==n*2+4 for n in range(6));key(95,'tidak ada masukan sah yang membedakan P dan Q; keduanya sesuai, sedangkan R selalu lebih 2')
assert walk('MK'*4)==walk('ML'*4)==(0,0,0) and walk('MK')==(0,1,1) and walk('ML')==(0,1,3);key(96,'arah hadap setelah putaran pertama: P timur, Q barat')
states=[False,True,True,False,True];assert sum(states[i] and not states[i-1] for i in range(1,5))==2 and sum(states[1:])==3;key(97,'ingat keadaan sebelumnya; tambah hanya ketika sekarang tekan dan sebelumnya lepas')
old=lambda n:n-(n%2)+1;assert [old(n) for n in range(4)]==[1,1,3,3] and all(old(n)+(n%2)==n+1 for n in range(4));key(98,'setelah hasil lama didapat, tambah 1 hanya jika masukan asal ganjil')
s=list('ACBD');p=s.copy();p[1],p[2]=p[2],p[1];q=s.copy();q[0],q[3]=q[3],q[0];r=s.copy();del r[1];r.append('B');assert ''.join(p)=='ABCD' and ''.join(q)=='DCBA' and ''.join(r)=='ABDB';key(99,'P benar; Q menjadi D–C–B–A dan R menjadi A–B–D–B')
u={'P','Q'};v={'P'};w={'R'}
assert all(len(group)==2 for group in [u,set('PQRS')-u]);leaves={(name in u, name in (v if name in u else w)) for name in 'PQRS'};assert len(leaves)==4;assert len({(name in v,name in w) for name in 'PQRS'})==3;key(100,'uji U; jika gagal lanjut V, jika lulus lanjut W')
assert done==list(range(61,101));print('40 independent bounded models and 40 key matches passed; human review remains necessary.')
