"""Independent finite/numeric checks for 24 reasoning items.
Other difficult items require semantic review of scope, permission and honesty; this file does not pretend to automate that judgement.
"""
import csv,itertools as it,pathlib,collections
P=pathlib.Path('/www/wwwroot/study/docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/08-penggunaan-ai-yang-aman-dan-jujur/impor.csv')
rows=list(csv.DictReader(P.open(encoding='utf-8-sig')));done=[]
def key(n,start):
 r=rows[n-1];assert r[r['kunci'].lower()].startswith(start),(n,r['kunci'],r[r['kunci'].lower()]);done.append(n)
#61 enumerate every aligned rectangle that preserves the three mandatory cells, then solve exact minimum cover.
private={(0,0),(0,3),(2,0),(2,3)};keep={(0,1),(1,0),(1,3)};covers=[]
for top in range(3):
 for bottom in range(top,3):
  for left in range(4):
   for right in range(left,4):
    rect={(r,c) for r in range(top,bottom+1) for c in range(left,right+1)}
    if not rect&keep and rect&private:covers.append(rect&private)
covers=list(set(map(frozenset,covers)));minimum=next(n for n in range(1,5) if any(set.union(set(),*map(set,combo))==private for combo in it.combinations(covers,n)));assert minimum==3;key(61,'3; tutup A1 dan A4')
profiles=[(3,'music'),(3,'draw'),(4,'music'),(4,'draw')];target=profiles[0]
def matches(indices):return sum(all(row[i]==target[i] for i in indices) for row in profiles)
assert matches([0,1])==1 and matches([0])==matches([1])==2;key(62,'hapus salah satu dari dua ciri itu')
assert min(16*60+45,16*60+30)-max(16*60+15,16*60)==15<20;key(63,'belum; waktu bersama hanya 16.15')
sources={'P':set('AB'),'Q':set('BC'),'R':set('A'),'S':set('C')};pairs=['PQ','PR','QS','RS'];assert [p for p in pairs if set.union(*(sources[x] for x in p))==set('ABC')]==['PQ'];key(66,'P dan Q')
assert min([(3,'P'),(2,'Q'),(1+2,'R')])==(2,'Q');key(67,'siapkan Q dengan pemeriksaan guru')
verified=set('ABCDE')|set('DEFG');assert verified==set('ABCDEFG');current=verified-{'E'};pending=set('ABCDEFGH')-current;assert pending=={'E','H'} and len(current)==6;key(68,'E versi baru dan H')
assignments=[]
for perm in it.permutations(['data','text','image']):
 a=dict(zip(['Nala','Bima','Rafi'],perm))
 if a['Nala'] not in ['text','image'] and a['Bima']!='image':assignments.append(a)
assert assignments==[{'Nala':'data','Bima':'text','Rafi':'image'}];key(70,'AI membantu judul; Nala data, Bima teks, Rafi gambar')
counts={int(a)+int(b)+int(a and b) for a,b in it.product([False,True],repeat=2)};assert counts=={0,1,3} and 2 not in counts;key(71,'tidak; kemungkinan jumlah benar hanya 0, 1, atau 3')
teacher=set(range(6));owner={0,1,2,3,4,6,7};assert len(teacher&owner)==5;owner.remove(0);teacher.remove(5);assert len(teacher&owner)==4;key(72,'4')
#74 times in hours after Tuesday00:00; fictional activity permissions, not a service retention policy.
limits=[min(15+20,24+10),min(14+18,24+12)];assert limits==[34,32] and [33<=v for v in limits]==[True,False];key(74,'A masih dalam batas waktu, B sudah melewati batas 08.00')
allowed=set('ABC');forward=[('B','D'),('D','E')];assert sum(dst not in allowed for src,dst in forward)==2;key(75,'2, yaitu B ke D dan D ke E')
parts=['title','picture','text','chart1','chart2','conclusion'];assisted={'title','picture','chart1'};assert len(assisted)==3 and set(parts)>=assisted;key(77,'3, yaitu judul, gambar, dan grafik pertama')
#80 select permitted joint photographs and cover all consenting participants.
pics={'P':set('AB'),'Q':set('BC'),'R':set('CD'),'S':set('AD')};consent=set('ABD');valid={k:v for k,v in pics.items() if v<=consent};assert set(valid)==set('PS') and set.union(*valid.values())==consent and all(v!=consent for v in valid.values());key(80,'2 foto, P dan S')
#85 fixing the first set is WLOG under relabelling; enumerate other sets to prove minimum intersection.
u=set(range(12));a=set(range(8));minimum=min(len(a&set(b)&set(c)) for b in it.combinations(range(12),9) for c in it.combinations(range(12),11));assert minimum==4;key(85,'4')
produced={'title1','title2','paragraph'};retained={'title1'};assert retained<=produced and 'paragraph' in produced-retained;key(87,'hasil akhir memakai saran judul')
#91 BFS under exact pair flips. Start with three wrong bits out of five.
start=(1,1,1,0,0);seen={start};queue=collections.deque([start])
while queue:
 s=queue.popleft()
 for i,j in it.combinations(range(5),2):
  t=list(s);t[i]^=1;t[j]^=1;t=tuple(t)
  if t not in seen:seen.add(t);queue.append(t)
assert (0,0,0,0,0) not in seen and {sum(s)%2 for s in seen}=={1};key(91,'tidak; jumlah salah tetap ganjil')
assert max(2+4,3+4)==7;key(93,'7 menit; bantuan membacakan instruksi')
checked={1,2};revised_and_rechecked={2};assert set(range(1,4))-(checked|revised_and_rechecked)=={3};key(94,'belum lengkap; perbaikan pada kalimat 2')
state={'A':{'content'},'B':{'permission'},'C':set()};state['A'].add('permission');state['B'].add('content');state['C'].add('content');assert [k for k,v in state.items() if v=={'content','permission'}]==['A','B'];key(95,'A dan B siap')
copies=set('ABCDE');copies.remove('A');assert copies==set('BCDE') and len(copies)==4;key(96,'4, yaitu B, C, D, E')
#100 each recipient permits exactly its own required subset. Every pair is incompatible.
need={'teacher':{'name','task'},'class':{'task','source'},'library':{'code','source'}}
assert len({frozenset(s) for s in need.values()})==3
for a,b in it.combinations(need,2):assert need[a]|need[b]!=need[a] and need[a]|need[b]!=need[b]
key(100,'3 versi berbeda')

#65 all permissions are given; evaluate latest content versions and absence of private frame.
files={'A':('story',1,True),'B':('story',2,True),'C':('image',1,True),'D':('image',2,False),'E':('image',2,True)}
choices=['BE','AE','BC','BD'];assert [p for p in choices if {(files[x][0],files[x][1]) for x in p}=={('story',2),('image',2)} and all(files[x][2] for x in p)]==['BE'];key(65,'B dan E')
#73 retaining A and C retains source P and Q, despite removing B and merging paragraphs.
origins={'A':'P','B':'P','C':'Q'};retained={'A','C'};assert {origins[x] for x in retained}==set('PQ');key(73,'buku P dan Q sebagai asal fakta')
#84 scope and budget are separate requirements on both pictures.
images={'P':('cat',2,False),'Q':('tree',1,True),'R':('cat',4,True),'S':('tree',3,True)}
choices=['RQ','PQ','PS','RS'];assert [p for p in choices if {images[x][0] for x in p}=={'cat','tree'} and all(images[x][2] for x in p) and sum(images[x][1] for x in p)<=6]==['RQ'];key(84,'R dan Q, biaya 5 kupon')

assert len(done)==24 and len(set(done))==24;print('24 independent finite/numeric models and CSV key matches passed; remaining16 difficult items need semantic review.')
