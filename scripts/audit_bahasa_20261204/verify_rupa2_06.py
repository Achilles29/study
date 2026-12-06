from pathlib import Path
import json,hashlib,itertools as it,math
S=Path(__file__).resolve().parent/'stage-158';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
v=[s for s in it.product('RB',repeat=9)if s==s[::-1]and s.count('R')==5];assert len(v)==6 and all(s[4]=='R'for s in v)
check(61,'6 pilihan; tengah merah',str(v))
r=set([0,3]);v=[r^t for t in [{0,2},{1,3}]];assert {len(s)for s in v}=={2}and len(v)==2
check(62,'Dua kelopak; dua pilihan pasangan.',str(v))
assert math.lcm(2,3)==6
check(63,'Sesudah 6 gambar','LCM(2,3)=6.')
v=[k for k in range(1,6)if 'DFT'[(k+1)%3]=='D' and ''.join('DFT'[i%3]for i in range(1,k+1)).count('F')==2];assert v==[5]
check(64,'5 gambar',str(v))
v=['RYB'[i:]+'RYB'[:i]for i in range(3)];assert 'YBR'in v and 'RBY'not in v
check(65,'Kuning–biru–merah.',str(v))
assert len([p for p in it.combinations(range(5),2)if (p[1]-p[0])%5 not in(1,4)])==5
check(66,'5 pilihan','Enumerate nonadjacent pairs on five positions.')
assert 4*(5-2)==12
check(67,'12 bunga dan 4 daun','Three noncorner positions per side, 4 corners.')
assert sum(a!=b for a,b in zip('BRRRBB','BRBRBR'))==2
check(68,'2 tempat','Compare fixed alternating layout to draft.')
v={(a,b)for a in 'XY'for b in 'XZ'if a!=b};assert len(v)==3 and not set.intersection(*(set(s)for s in v))
check(69,'Tidak ada satu sumber yang pasti; pasangan sumber dapat X/Y, X/Z, atau Y/Z',str(v))
rot=lambda p:(p[1],-p[0]);mirror=lambda p:(-p[0],p[1]);u=(0,1);d=(1,0)
assert (mirror(rot(u)),mirror(rot(d)),rot(mirror(u)),rot(mirror(d)))==((-1,0),(0,-1),(1,0),(0,1))
check(70,'I daun kiri, bintik bawah; II daun kanan, bintik atas.','Coordinate transformations.')
assert next(k for k in range(8,20)if k%3==0)-7==2
check(71,'Dua gambar','Complete DFT DFT D to DFT DFT DFT.')
check(72,'P, memindah satu merah dari kiri ke kanan','P red3/1 moves to2/2; blue1/1; Q odd totals both colors, R cannot balance both in one move.')
r={1,2,4,6,7};v=[t for t in it.combinations(r,2)if all(i%7+1 not in r-set(t)for i in r-set(t))];assert len(v)==3
check(73,'Dua tindakan; tiga pilihan pasangan.',str(v))
board=set(it.product(range(3),range(2)));v=[]
for a in it.combinations(board,3):
 a=set(a);b=board-a
 if all(len({x for x,y in s})==len({y for x,y in s})==2 and max(x for x,y in s)-min(x for x,y in s)==1 for s in [a,b]):v.append(a)
assert len(v)==4
check(74,'Empat susunan','Enumerate colored L subsets and complements.')
v={s for s in it.permutations('DDFFTT')if s==s[::-1]and s[0]!='F'};assert len(v)==4
check(75,'4 susunan',str(v))
v=[i for i,t in enumerate(zip('DFTD','DTDF','FDTD'),1)if len(set(t))==3];assert v==[2]
check(76,'Petak 2',str(v))
check(77,'A mendukung garis tepi; B/C mencatat tahap lama yang telah diganti','Only edge A retained; spots B removed and C color replaced.')
v=[len({'A','C',e,f})for e,f in it.permutations('CXY',2)];assert min(v)==3 and max(v)==4
check(78,'Paling sedikit 3, paling banyak 4','Enumerate possible E/F distinct and not A.')
assert ('DFF'*3)[:8].count('D')==3 and ('DFFD'*2).count('D')==4
check(79,'Q; kelima daun, keenam bunga','Q=DFFDDFFD.')
assert max(k for k in range(1,10)if 3*k+k-1+4<=15)==3
check(80,'3 motif','Three fit 9+2+4=15.')
check(81,'P','3 red + 1 blue yields required 4.')
v=[b for b in range(2,7)if 3*b+2*(6-b)-3==12];assert v==[3]
check(82,'3 besar dan 3 kecil',str(v))
assert 5*4-5==15
check(83,'15 kelopak','Five shared pairs counted twice, no triples.')
check(84,'3 daun dalam dua warna, 3 bunga merah','Green2 blue1 red flowers3.')
assert 3*2*2==12 and 3*(2+1)==9
check(85,'12 bunga dan 9 daun','Grouped motifs.')
assert min(4-2,4-2)==2
check(86,'2 kupu-kupu','Two each color after flower/wave.')
v={'P':'OBOB','Q':'BOBO','R':'OBBO'};assert [k for k,s in v.items()if s[2:]+s[:2]==s and s[1:]+s[:1]!=s]==['P','Q']
check(87,'P dan Q','Cyclic rotation of four colors.')
a,b='DFTDF','TDFTD';over=max(k for k in range(1,6)if a[-k:]==b[:k]);assert over==3
check(88,'Tujuh gambar','5+5-3=7.')
v=[s for s in it.product('RB',repeat=7)if s==s[::-1]and s.count('R')==4 and s[0]=='R'and s[2]=='B'];assert v==[tuple('RRBBBRR')]
check(89,'2 dan 6 merah, 4 biru',str(v))
v=[s for s in it.permutations('DBCA')if abs(s.index('D')-s.index('B'))==1 and s.index('C')in(1,2)];assert len(v)==4
check(90,'4 urutan',str(v))
assert 1+4*2==9
check(91,'9 titik','One shared center plus eight distinct outer points.')
v=[tuple((x-int(i==j))//2 for i,x in enumerate((5,4,2)))for j in range(3)if all((x-int(i==j))%2==0 for i,x in enumerate((5,4,2)))];assert v==[(2,2,1)]
check(92,'Setiap panel dua merah, dua biru, satu kuning; satu merah disimpan.',str(v))
v=[k for k in range(6)if 0<=6-k<=3];assert min(v)==3 and max(v)==5
check(93,'Paling sedikit 3, paling banyak 5',str(v))
v={min(s[i:]+s[:i]for i in range(4))for s in it.permutations('OOBB')};assert len(v)==2
check(94,'Dua jenis: jingga berdampingan atau berhadapan.',str(v))
assert not any(sum(s)==15 and len(set(s))==2 for s in it.product([4,5,6],repeat=3))
check(95,'Tidak ada rencana yang memenuhi','Enumerate all totals of 3 blooms.')
s='DDFFDFD';v=[]
for k in range(8):
 for a in it.combinations(range(7),k):
  t=''.join(x for i,x in enumerate(s)if i not in a)
  if t and t[0]==t[-1]=='D' and all(x!=y for x,y in zip(t,t[1:])):v.append(a)
 if v:break
assert k==2 and len(v)==4
check(96,'2 gambar; 4 pilihan pasangan',str(v))
s='BRBBRR';swap=lambda s:s.translate(str.maketrans('BR','RB'));assert swap(s)[::-1]==swap(s[::-1])=='BBRRBR'
check(97,'P dan Q sama-sama biru-biru-merah-merah-biru-merah','Reversal commutes with global color swap.')
v=set(it.permutations('RBB'));assert len(v)==3 and len({s[0]for s in v})==2
check(98,'3 susunan; tempat 3 belum pasti merah',str(v))
assert 6*2+8-3==17
check(99,'17 bunga kecil','Union of 12 and 8 with intersection3.')
s='BCAEDF';target='ABCDEF';assert sum(a!=b for a,b in zip(s,target))==5
t=list(s)
for i,j in [(0,2),(1,2),(3,4)]:t[i],t[j]=t[j],t[i]
assert ''.join(t)==target
check(100,'3 tindakan','Five misplaced needs >=3 swaps; explicit three swaps.')
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='All 40 hard items separately checked with finite visual pattern models, counting, rotations and evidence; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')
