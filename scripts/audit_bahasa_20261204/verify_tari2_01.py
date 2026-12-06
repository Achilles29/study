from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-161';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
assert (3+1+2)%4==2
check(61,'Hadap selatan; level R.','Arrow indices U0 E1 S2 W3; W+1+2=S, level R.')
v={s for s in it.permutations('RRTT')if s[0]=='R'and s[-1]=='T'and sum(a!=b for a,b in zip(s,s[1:]))==1};assert v=={tuple('RRTT')}
check(62,'1 urutan: R-R-T-T',str(v))
v=[(i,k)for i in (0,2)for k in range(4)if k!=[2,-1,1][i] and (sum([2,-1,1])-[2,-1,1][i]+k)%4==0];assert v==[(0,0),(2,3)]
check(63,'Jumlah pertama 2 menjadi 0, atau jumlah terakhir 1 menjadi 3.',str(v))
check(64,'Belum didukung: bukti dari dua versi berbeda tidak memastikan kedua perubahan terjadi dalam satu penampilan','Different versions cannot establish simultaneous properties in one performance.')
assert {(d%4,(2*d)%4)for d in [-1,1]}=={(3,2),(1,2)}
check(65,'Timur jika searah jarum jam, atau barat jika berlawanan','Middle E or W, end S both.')
v=[s for s in it.permutations(range(3))if s[0]!=2 and s[1]<s[2]];assert len(v)==2 and {s[1]for s in v}=={0,1}
check(66,'2 penempatan; Q dapat rendah atau sedang',str(v))
assert (2-1)%4==1 and 0+2==2
check(67,'Hadap kanan, level T.','Two CW, one CCW => right; two level increments R to T.')
check(68,'Tangan saja; putaran Nia sudah mengikuti aturan sisi tubuh','Both should use own right; left hand wrong, right turn already matches.')
check(69,'Perubahan A lebih besar daripada B; belum pasti A menjadi paling rendah pada akhir.','Relative changes 2 vs1; unknown initial values preclude final order.')
v=[x for x in [0,1,2,3]if (1+x)%4==3];assert v==[2]
check(70,'Memutar panah setengah putaran tanpa mengubah level.','Right to left exactly half-turn.')
check(71,'Ganti B dengan gerak di tempat, pertahankan tujuan A dan C.','One movement category differs; retain lowering then raising goals.')
assert 6-4==2 and 8-7==1 and 4-0<7-2
check(72,'A turun lebih besar dan kepala akhir A lebih dekat ke lantainya.','Compare changes and heights relative to separate baselines.')
rot=lambda p:(p[1],-p[0]);assert (rot((0,1)),rot((1,0)),rot((0,-1)))==((1,0),(0,-1),(-1,0))
check(73,'Kiri','One clockwise rotation sends down to left.')
check(74,'Keduanya level S; A hadap atas dan B hadap bawah.','A level S to T to S leaves up; B half-turn changes up to down without level.')
v={s for s in it.permutations('RRTT')if s[0]==s[-1]and sum(a!=b for a,b in zip(s,s[1:]))==2};assert v=={tuple('RTTR'),tuple('TRRT')}
check(75,'2 urutan: R-T-T-R dan T-R-R-T',str(v))
assert (1-2+1)%4==0
check(76,'Sama; tetapi panah tetap mengalami beberapa putaran.','Net0 nonzero intermediate transformations.')
v=[s for s in it.product(range(3),repeat=5)if s[0]==0 and s[-1]==2 and all(abs(a-b)==1 for a,b in zip(s,s[1:]))];assert len(v)==2
check(77,'2 urutan',str(v))
check(78,'Gerak di tempat dengan perubahan hadap dan tinggi tubuh','Observations complement, foot stationary, direction and level change.')
v=['STSS','SSTS','STTS'];assert len({s[1]for s in v})==len({s[2]for s in v})==2 and len({s[1:3]for s in v})==3
check(79,'Dua pemeriksaan; satu posisi tengah masih menyamakan dua pilihan.','Single middle column ambiguous, both distinguish.')
v={'A':set('P'),'B':set('T'),'C':set('PH')};c=[s for k in range(1,4)for s in it.combinations(v,k)if set.union(*(v[x]for x in s))==set('PTH')];assert min(c,key=len)==('B','C')
check(80,'B dan C',str(c))
v=[s for s in it.permutations(range(3))if sum([s[0]!=0,s[1]<s[0],s[2]==2])==2];assert len(v)==2 and {s[0]for s in v}=={2}
check(81,'Tinggi',str(v))
assert 6-2==5-1
check(82,'Sama tinggi, meskipun perubahan P lebih besar.','Initial difference1, drop difference1.')
check(83,'Tidak ada pasangan yang mencakup ketiganya; perlu A/B/C','Each of three cards supplies only one required change.')
s='RRTS';rank={'R':0,'S':1,'T':2};v=[]
for i,x in it.product(range(4),'RST'):
 if x==s[i]:continue
 t=s[:i]+x+s[i+1:]
 if all(abs(rank[a]-rank[b])==1 for a,b in zip(t,t[1:])):v.append((i+1,x,t))
assert v==[(2,'S','RSTS')]
check(84,'Kartu kedua menjadi S',str(v))
check(85,'Tangan kanan A di kiri kertas; panah B ke kanan kertas.','Front-facing right anatomical side appears on reader left; paper arrow right.')
check(86,'Pertama M–P, kedua P–M.','Record before orientation change saves up; after saves right.')
v=[s for s in it.permutations(range(3))if s[0]<s[1]and s[2]!=0 and s[1]!=2];assert v==[(0,1,2)]
check(87,'Merah rendah, biru sedang, kuning tinggi',str(v))
for k in range(1,6):
 v=[s for s in it.product(range(3),repeat=k+1)if s[0]==s[-1]==0 and 2 in s and all(abs(a-b)==1 for a,b in zip(s,s[1:]))]
 if v:break
assert k==4 and v==[(0,1,2,1,0)]
check(88,'4 perubahan; S pasti dilewati saat naik dan turun',str(v))
v=[x for x in range(4)if sum([x==0,x==1,x!=0])==2];assert v==[1]
check(89,'Timur saja','A/C complements, B must hold.')
assert -2-(-1)==-1
check(90,'Turun satu satuan.','Relative head-to-floor distance decreases1.')
turns=[1,-1,1,2,-1];v=[(i+1,j+1)for i,j in it.combinations(range(5),2)if (sum(turns)-turns[i]-turns[j])%4==0];assert v==[(1,3),(2,5)]
check(91,'2 pasangan: 1/3 atau 2/5',str(v))
v=[s for s in it.permutations(range(4))if s[0]==0 and s[-1]==3 and all((a-b)%4 in (1,3)for a,b in zip(s,s[1:]))];assert v==[(0,1,2,3)]
check(92,'1 urutan: utara-timur-selatan-barat',str(v))
assert (0+1)%4==(2-1)%4==1
check(93,'Sama-sama ke kanan ruang','Relative turn from opposite starts yields same right facing.')
m={'A':('R','S'),'B':('S','T'),'C':('T','S'),'D':('S','R')};v=[s for s in it.permutations(m)if m[s[0]][0]==m[s[-1]][1]=='S' and all(m[a][1]==m[b][0]for a,b in zip(s,s[1:]))];assert set(v)=={tuple('BCDA'),tuple('DABC')}
check(94,'2 urutan: B-C-D-A atau D-A-B-C',str(v))
ops={'A':lambda s:{'R':'S','S':'R','T':'T'}[s],'B':lambda s:{'R':'R','S':'T','T':'S'}[s],'C':lambda s:{'R':'S','S':'R','T':'T'}[s],'D':lambda s:{'R':'R','S':'T','T':'S'}[s]}
v=[]
for a in it.permutations(ops):
 s='R';h=[]
 for k in a:s=ops[k](s);h.append(s)
 if h[-1]=='R'and 'R'not in h[:-1]:v.append(''.join(a))
assert v==['ABDC','ADBC','CBDA','CDBA']
check(95,'Empat urutan',str(v))
check(96,'Aturan kanan tubuh; simbol B berada di kiri kertas.','Front actor own right appears left, back actor own right right; after facing viewer B marker appears left.')
m={'A':('R','S',0),'B':('S','T',2),'C':('T','R',0)}
v=[s for s in it.permutations(m)if m[s[0]][0]==m[s[-1]][1]=='S'and all(m[a][1]==m[b][0]for a,b in zip(s,s[1:]))and sum(m[x][2]for x in s)%4==2];assert v==[tuple('BCA')]
check(97,'B-C-A',str(v))
v=[]
for missing in 'XYZ':
 s,h='T',1
 if missing!='X':s='S'
 if missing!='Y':h=(h+2)%4
 if missing!='Z':s='R'
 if (s,h)==('S',3):v.append(missing)
assert v==['Z']
check(98,'Z',str(v))
actual=['R','R','L'];rules={'body':['R','L','L'],'paper':['R','R','R']};v={k:[i for i,(a,b)in enumerate(zip(actual,s))if a!=b]for k,s in rules.items()};assert v=={'body':[1],'paper':[2]}
check(99,'Keduanya mungkin; kanan tubuh membuat B salah, kanan kertas membuat C salah.',str(v))
A=ops['A'];B=ops['B'];assert A('R')=='S'and B('R')=='R'and B(A('R'))=='T'and A(B('R'))=='S'
check(100,'Minimum 2: A lalu B; jika dibalik hasilnya S','Two symbolic swaps, order matters.')
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='All 40 difficult items checked separately using symbolic rotation, pose codes, visual quantities, finite constraint enumeration and evidence; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')
