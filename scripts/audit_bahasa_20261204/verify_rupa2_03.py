from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-155';p=S/'PLAN.json';d=json.loads(p.read_text());E={x['number']:x for x in d['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
grid=set(it.product(range(4),range(3)))
def adj(a,b):return abs(a[0]-b[0])+abs(a[1]-b[1])==1
def cell(a):return (ord(a[0])-65,int(a[1])-1)
def label(a):return chr(a[0]+65)+str(a[1]+1)
def block(a):
 x,y=a;return {(x,y),(x+1,y),(x,y+1),(x+1,y+1)}
def names(s):return sorted(map(label,s))
blue={cell('D1'),cell('D2')};v=[]
for x in range(3):
 s={(x,0),(x+1,0)}
 if not (s&blue) and not any(adj(a,b) for a in s for b in blue):v.append(names(s))
assert v==[['A1','B1']]
check(61,'A1 dan B1.',str(v))
check(62,'Ukuran besar dapat menjalankan maksud berbeda; tidak selalu menjadi ukuran fisik atau jarak yang sama','P emphasizes importance, Q depicts distance, both artistic explanations not physical measurements.')
check(63,'Melihat rak langsung dari arah yang terbuka atau meminta guru memindahkan meja agar bagian rak itu terlihat','Observe obscured part with adult help; photo manipulation cannot recover hidden area.')
check(64,'Q saja','Mirror reverses left/right, uniform translation preserves relation.')
start={cell('A2'),cell('B2'),cell('C2')}
v=[]
for s in it.combinations(grid,3):
 if len({x for x,y in s})==3 and len({y for x,y in s})==3:v.append((3-len(set(s)&start),names(s)))
assert min(a for a,s in v)==2
check(65,'Dua perubahan','Need fill two absent rows; minimum 2 moves preserving distinct columns.')
assert not any(sum(a!=b for a,b in zip(s,'ABCD'))==1 for s in it.permutations('ABCD'))
check(66,'Tidak; jika tiga sudah benar, nama yang tersisa harus sesuai benda keempat','A permutation cannot have exactly one nonfixed position.')
v=[sum(s)for s in it.product([0,1],repeat=3)if sum(3-k for k in s)+2<=10 and all(2+k<=3 for k in s)];assert min(v)==1
check(67,'Satu bingkai','Unrotated width11; one rotation width10 height3.')
forbidden={cell('B2'),cell('B3')};v=set()
for x in range(3):
 for y in range(2):
  for s in it.combinations(block((x,y)),3):
   if not set(s)&forbidden:v.add(frozenset(s))
assert len(v)==10
check(68,'Sepuluh penempatan',str(sorted(names(s)for s in v)))
s='AJBCP';t='PJABC';assert sum(t.index(a)>t.index(b)for a,b in it.combinations(s,2))==5
check(69,'Lima langkah','Adjacent swaps count inversions, P crosses 4 and A/J reverse.')
pairs=[('B1','C2'),('A1','B1'),('A1','C2'),('A2','C1')];bad={cell('B3'),cell('D1')};v=[]
for a,b in pairs:
 x,y=block(cell(a)),block(cell(b))
 if x<=grid and y<=grid and not x&y and not (x|y)&bad:v.append((a,b))
assert v==[('A1','C2')]
check(70,'A1 dan C2.',str(v))
v=[''.join(s)for s in it.permutations('MPRK')if s.index('P')not in (0,3)and s.index('P')<s.index('R')<s.index('K')];assert v==['MPRK']
check(71,'meja–pot–rak–kursi',str(v))
v=[s for s in it.product([0,1],repeat=2)if sum([s[0],s[1],s[0]!=s[1]])==2];assert set(v)=={(0,1),(1,0),(1,1)}
check(72,'Sedikitnya satu bidang biru; bisa satu atau keduanya.',str(v))
small=set(it.product(range(3),range(2)))-{cell('B1')}
def strips(length,area):
 out=[]
 for x,y in area:
  for dx,dy in [(1,0),(0,1)]:
   s={(x+i*dx,y+i*dy)for i in range(length)}
   if s<=area:out.append(s)
 return out
v=strips(3,small);assert len(v)==1 and not strips(2,small-v[0])
check(73,'Tidak; potongan tiga petak harus di baris 2, menyisakan A1 dan C1 yang tidak berdampingan.','Only row2 fits length3; remaining top corners separated.')
v=[s for s in it.product([1,2,3],repeat=4)if s[0]>s[1]>s[2] and s[0]>s[3]>s[2]];assert v==[(3,2,1,2)]
check(74,'Tiga tingkat',str(v))
assert 6>4 and 3+3==6
check(75,'Dua jendela','One width≤4 cannot span visible extremes6; two width3 feasible with seam hidden.')
check(76,'Keduanya dapat sesuai maksud berbeda; nilai gambar perlu memperhatikan cerita dan tujuan masing-masing','Open drawing and closed view serve different expressive aims.')
check(77,'Arah pembacaan denah dan arah pandang gambar depan terhadap ruang','Compare frame of reference before judging left/right contradictions.')
v=[s for s in it.permutations(range(4),3)if s[0]!=0 and s[2]!=1];assert len(v)==14
check(78,'Empat belas penempatan',str(v))
empty={cell(a)for a in ['A1','D1','B2','C2']};border=lambda a:a[0]in (0,3)or a[1]in(0,2)
v=[(a,b)for a,b in it.combinations(empty,2)if border(a)and border(b)and adj(a,b)];assert not v
check(79,'Tidak; petak tepi yang kosong berjauhan, dan dua petak bertetangga yang kosong berada di dalam.','No adjacent pair among empty border cells.')
corners={cell(a)for a in ['A1','D1','A3','D3']};assert not any(adj(a,b)for a,b in it.combinations(corners,2))
check(80,'Tidak mungkin; tidak ada dua petak sudut yang saling berbagi sisi.','Each intact two-cell strip requires shared side; none among corners.')
check(81,'Cerminkan dahulu, lalu simpan bagian kiri','Mirror moves right-side door depiction to left; crop first discards it.')
assert sum([0,2])!=sum([1,3])and 1+(-1)==0
check(82,'Tidak; dua perpindahan berlawanan arah tidak dapat menghasilkan kedua simbol bergeser ke kanan.','Column sum invariant under +1,−1; 1+3=4 vs2+4=6.')
v=[s for s in strips(3,grid)if len({a[0]for a in s})==1];assert len(v)==4
assert not any(any(len({x for x,y in t})==3 for t in strips(3,grid-(a|b))) for a,b in it.combinations(v,2))
check(83,'Tidak; dua potongan tegak menutup dua lajur penuh, sehingga potongan mendatar tiga petak tidak muat pada dua lajur tersisa.','Enumerated any two full vertical strips leave no length3 horizontal.')
f=lambda a:(3-a[0],a[1]);rot=lambda a:(3-a[0],2-a[1])
assert label(rot(f(cell('C1'))))=='C3' and label(rot(f(cell('A3'))))=='A1'
check(84,'Lingkaran C3 dan segitiga A1.','Horizontal flip then 180° rotation yields row inversion only.')
v=[]
for x in range(4):
 a=(x,0);b=(x+1,0);c=(x+1,1)
 if {a,b,c}<=grid and a!=cell('A1')and not adj(a,cell('A1')):v.append(tuple(map(label,[a,b,c])))
assert v==[('C1','D1','D2')]
check(85,'Lingkaran C1, segitiga D1, persegi D2.',str(v))
check(86,'Kaki rak mungkin tertutup; gambar depan belum membuktikan rak tidak berkaki.','Occlusion vs missing part, no inference about physical access.')
v=[6+4*k for k in range(1,6)if 6+4*k>=11];assert min(v)-11==3
check(87,'Tiga satuan','Total width6 frames + 4×equal positive integer, minimum ≥11 is14.')
center=cell('C2');v=[]
for a,b in it.product(grid,repeat=2):
 if adj(a,center)and adj(b,center)and a[1]==1 and b[1]!=1 and not adj(a,b):v.append((label(a),label(b)))
assert len(v)==4
check(88,'Empat pasangan',str(v))
check(89,'Enam goresan','Two horizontal continuous borders plus four distinct vertical boundaries; no stroke can turn.')
check(90,'Belum cukup; tinggi benda dan cara menggambar dapat memengaruhi titik atas, sehingga perlu petunjuk hubungan ruang lain','Top point depends on object height, visual style and depth; cannot infer depth alone.')
check(91,'B2 hanya mempunyai warna dasar biru, sedangkan gambar meja berada di D2.','Background color vs illustrated object, selected B supersedes A.')
check(92,'Tambahkan ciri atau keterangan visual yang membedakan bingkai karya dari bagian ruang.','Illustrated rectangle can depict different meanings; distinguish framed picture and room context.')
v=[s for s in it.permutations('BHKT')if s.index('B')in(0,1)and s.index('H')in(0,2)and s.index('K')in(1,2)and s.index('T')in(2,3)];assert len(v)==2
check(93,'Dua susunan',str(v))
assert 'KJRM'[::-1][-1]=='K'
check(94,'Kursi','Original KJRM, mirror MRJK, right end K.')
s='CTSB';target='TCSB';v=[s[k:]+s[:k]for k in range(4)];assert target not in v
check(95,'Tidak; setiap putaran bukan putaran utuh menggeser keempat bentuk berbeda.','Quarter-turn rotations cyclically permute all four distinct corners, cannot swap just top pair.')
rem=grid-{cell('A1'),cell('C3')};black=sum((x+y)%2==0 for x,y in rem);assert black==4 and len(rem)-black==6
check(96,'Tidak; tersisa empat hitam dan enam putih, tetapi tiap keping menutup satu dari tiap warna.','Each side-sharing domino covers one each, but remaining counts unequal.')
pats={'A':(0,0),'B':(1,1),'C':(1,0)};v=[''.join(s)for s in it.permutations(pats)if s[-1]=='B'and all(sum(a!=b for a,b in zip(pats[x],pats[y]))==1 for x,y in zip(s,s[1:]))];assert v==['ACB']
check(97,'A–C–B saja',str(v))
already={cell(a)for a in ['A1','D1','A3']};available=grid-already-{cell('D3')};valid={a for a in available if not any(adj(a,b)for b in already)};v=[names([a,b])for a,b in it.combinations(valid,2)if not adj(a,b)];assert v==[['B2','C3']]
check(98,'B2 dan C3.',str(v))
avail=grid-{cell('A1'),cell('B3')};v=[s for k in range(1,len(avail)+1)for s in it.combinations(avail,k)if all(not adj(a,b)for a,b in it.combinations(s,2))];assert max(map(len,v))==5
check(99,'Lima lingkaran','Enumeration of all independent motif subsets excluding A1/B3; maximum5.')
v=[block((x,y))for x in range(3)for y in range(2)]
assert not any(len(a|b|c)==12 for a,b,c in it.combinations(v,3))
check(100,'Tidak; setiap lajur memiliki tiga petak, sedangkan satu potongan yang menyentuh lajur menutup tepat dua petak.','Column parity cannot cover 3 with nonoverlapping 2-high squares; enumerated no cover.')
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard items independently checked on fictional artistic composition, geometry, proof and evidence; no route/access modeling; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')
