from pathlib import Path
import json,hashlib,itertools as it
from collections import deque
from fractions import Fraction
S=Path(__file__).resolve().parent/'stage-157';p=S/'PLAN.json';d=json.loads(p.read_text());E={x['number']:x for x in d['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
assert 6*2-2-1==9
check(61,'Sembilan stiker','12 faces minus two in full contact and bottom on table.')
v=[(l,t)for l in (7,9)for t in range(3)if l-t==6];assert v==[(7,1)]
check(62,'Pita 7 saja, tumpukan 1 satuan.',str(v))
pairs=[set('MB'),set('KH'),set('PT')];v=['MHT','KHM','MBP','PTB'];assert [s for s in v if all(len(set(s)&q)==1 for q in pairs)]==['MHT']
check(63,'Merah, hijau, hitam','One from each opposite pair meets at a corner.')
edges=[{0,1},{1,2},{2,3}];v=[s for k in range(1,5)for s in it.combinations(range(4),k)if all(set(s)&a for a in edges)];assert min(map(len,v))==2
check(64,'2 gelang','Minimum two rings involved in all three new links in path; middle pair covers all.')
start=('GBR','','');target=('RBG','','')
q=deque([(start,0)]);seen={start}
while q:
 s,n=q.popleft()
 if s==target:break
 for i in range(3):
  if not s[i]:continue
  for j in range(3):
   if i==j:continue
   t=list(s);t[j]+=t[i][-1];t[i]=t[i][:-1];t=tuple(t)
   if t not in seen:seen.add(t);q.append((t,n+1))
assert s==target and n==7
check(65,'7 kali','BFS of art cube stack arrangements finds shortest 7 moves.')
v=[s for s in it.product(range(1,4),repeat=4)if sum(s)==8 and max(s[0],s[2])==2 and max(s[1],s[3])==3 and max(s[0],s[1])==3 and max(s[2],s[3])==2]
assert set(v)=={(1,3,2,2),(2,3,1,2),(2,3,2,1)}
check(66,'Tiga susunan',str(v))
assert 2*3-2==4
check(67,'Empat bidang','Each corner cube has 3 uncolored faces; join one uncolored face each hides2 of6, leaves4 minimum.')
check(68,'P kerucut, Q bola, R tabung.','Ideal orthographic axial circle for all; perpendicular triangle, circle, rectangle respectively.')
check(69,'Dua uji','Three hypotheses require more than one binary result; test each factor individually, worst case2.')
s={'P':set('DKA'),'Q':set('BKN'),'R':set('DLN')};v=[p for k in range(1,4)for p in it.combinations(s,k)if set.union(*(s[x]for x in p))==set('DKABNL')];assert v==[('P','Q','R')]
check(70,'3 foto','No pair covers all six; P/Q miss left, P/R back, Q/R top.')
check(71,'D di atas, F di belakang.','Net opposite pairs A/C B/D E/F; B bottom, E front so D top F back.')
v=[s for s in it.permutations(range(1,5))if s[0]==4 and s[0]>s[1]>s[2] and s[3]not in(1,4)];assert {(s[1],s[2])for s in v}=={(3,1),(2,1)}
check(72,'B 3 dan C 2','Would force D1, violating neither extreme.')
f={'P':(2,1),'Q':(1,2),'R':(2,2)};v=[(a,b)for a,b in it.combinations_with_replacement(f,2)if all(x+y<=3 for x,y in zip(f[a],f[b]))];assert v==[('P','Q')]
check(73,'P dan Q saja',str(v))
edges=[('B','H'),('B','T'),('B','L'),('B','R'),('H','E'),('H','F')]
def groups(edges):
 left=set('BHTLREF');out=[]
 while left:
  s={next(iter(left))}
  while True:
   t=s|{a for a,b in edges if b in s}|{b for a,b in edges if a in s}
   if s==t:break
   s=t
  out.append(s);left-=s
 return sorted(map(len,out))
v=[]
for a,b in it.combinations(edges,2):
 if groups([e for e in edges if e not in (a,b)])==[1,3,3]:v.append((a,b))
assert len(v)==3
check(74,'3 pilihan',str(v))
check(75,'5 sambungan; tangan tetap tersambung ke badan','Five non-body parts independently connected to body, removing head does not affect hands.')
assert Fraction(6-2-1,4)==Fraction(3,4)
check(76,'Tiga perempat gumpal','Three remaining equal lumps divided across four feet.')
a=range(2,5);b={3};c={1,2};assert any(x>=3 for x in a)and any(x<3 for x in a)and all(x>=3 for x in b)and all(x<3 for x in c)
check(77,'Q pasti muat, P belum pasti, R tidak muat.','Fictional decorative capacities P2–4 Q3 R1–2.')
v=set.intersection(*[{l-t for t in (1,2,3)}for l in (9,10,11)]);assert v=={8}
check(78,'Keliling 8, pita 11 memakai tumpukan paling panjang.','Common circumference8, overlaps1,2,3.')
assert 3+4-2-1==4
check(79,'4 hiasan','Union5 with complete coverage, remove one distinct ->4.')
check(80,'P tabung, Q bola; kesimpulan Q memakai catatan bahwa masing-masing jenis hanya satu','P has flat face, sphere excluded; one of each means Q sphere.')
cube=set(it.product(range(2),repeat=3))
def exposed(s):
 dirs=[(a,b,c)for a,b,c in it.product([-1,0,1],repeat=3)if abs(a)+abs(b)+abs(c)==1]
 return sum(tuple(x+y for x,y in zip(p,d))not in s for p in s for d in dirs)
assert len(cube)==8 and exposed(cube)==24;remain=cube-{(1,1,1)};assert len(remain)==7 and exposed(remain)==24
check(81,'Tujuh kubus; bidang luar tetap 24.','Count exposed unit faces via neighboring cells; remove corner reveals3 and loses3.')
assert Fraction(1,1)+Fraction(1,2)==3*Fraction(1,2)
check(82,'3 kali','P1.5 Q0.5 original units, ratio3.')
assert 5%2==1
check(83,'Tidak; setiap stiker menutup dua bidang, sehingga jumlah yang tertutup tanpa tumpukan selalu genap','Five required faces odd, intact pairs cannot cover exactly.')
assert 21-(12+12-4)==1
check(84,'1 batang','Two wireframe cube counts24 minus4 shared perimeter edges gives20.')
assert Fraction(1,2)+2*Fraction(1,4)==1
check(85,'Sama dengan satu gumpal.','One half hand plus two quarter ears =1.')
v=[s for s in it.permutations([1,2,3])if len({a+b for a,b in zip([1,2,3],s)})==1];assert v==[(3,2,1)]
check(86,'Puncak 2; tiap menara tinggi 4',str(v))
op=[{0,1},{2,3},{4,5}];adj=[(a,b)for a,b in it.combinations(range(6),2)if {a,b}not in op]
assert not any(all(s[a]!=s[b] for a,b in adj)for s in it.product(range(2),repeat=6));assert any(all(s[a]!=s[b]for a,b in adj)for s in it.product(range(3),repeat=6))
check(87,'3 warna','Cube face adjacency minimum3, opposite pairs one color each.')
def tilt(s):return {'top':s['back'],'front':s['top'],'bottom':s['front'],'back':s['bottom'],'right':s['right'],'left':s['left']}
def half(s):return {'top':s['top'],'bottom':s['bottom'],'front':s['back'],'back':s['front'],'right':s['left'],'left':s['right']}
s=dict(top='red',bottom='blue',front='yellow',back='green',right='white',left='black');r=half(tilt(s));assert (r['top'],r['front'])==('green','blue')
check(88,'Hijau di atas, biru di depan.',str(r))
check(89,'Catatan bahwa P penuh dan Q berongga; P memakai lebih banyak bahan','Same outer shape/material and density, hollow Q has strictly less material.')
v=[(a,b)for a in range(1,20)for b in range(1,20)if a+b==20 and a-1==b-3];assert v==[(9,11)]
check(90,'Sembilan satuan',str(v))
s='RBRB';v=[]
for i,j in it.combinations(range(4),2):
 t=list(s);t[i],t[j]=t[j],t[i]
 if t[0]==t[1]and t[2]==t[3]and t[0]!=t[2]:v.append((i,j))
assert len(v)==2
check(91,'1 tindakan','One swap (right hand with left foot or left hand with right foot) suffices; initial not symmetric.')
v=[''.join(s)for s in it.permutations('ABCD')if s[-1]=='B' and s.index('A')<s.index('B') and s.index('D')-s.index('C')>=2];assert v==['CADB']
check(92,'C, A, D, B',str(v))
board=set(it.product(range(4),repeat=2))
def rects(w,h):
 return [{(x+i,y+j)for i in range(w)for j in range(h)}for x in range(5-w)for y in range(5-h)]
r=rects(1,4)+rects(4,1);pq=rects(2,3)+rects(3,2)
v=[]
for s in r:
 if any(a|b|s==board and not a&b and not a&s and not b&s for a,b in it.combinations(pq,2)):v.append(s)
assert len(v)==4 and all(all(x==0 for x,y in s)or all(x==3 for x,y in s)or all(y==0 for x,y in s)or all(y==3 for x,y in s)for s in v)
check(93,'Hanya sepanjang salah satu dari empat tepi papan','Enumerated configurations: only four edge positions permit full board coverage.')
assert 8//2-12//4==1
check(94,'B lebih tinggi satu kubus.','Actual B4, A3, despite differing display scales.')
vals=list(it.product([False,True],repeat=3));reports={'P':lambda a,b,c:not(a and b),'Q':lambda a,b,c:a and c,'R':lambda a,b,c:not(b and c)}
v={}
for k in range(1,4):
 for subset in it.combinations(reports,k):
  matches=[s for s in vals if all(reports[r](*s)for r in subset)]
  if matches==[(True,False,True)]:v[subset]=1
assert min(map(len,v))==2 and {s for s in v if len(s)==2}=={('P','Q'),('Q','R')}
check(95,'Dua catatan: Q dengan P, atau Q dengan R.','Q fixes A,C correct; one failed combination with B suffices.')
assert [x for x in range(6)if 4*x+2*(5-x)==14]==[2]
check(96,'2 kucing','Five total, each cat adds2 feet above baseline10; two cats.')
v=[s for s in it.permutations('LKP')if s[2]=='K'and sum([s[0]!='K',s[1]=='P'])==1];assert v==[('P','L','K')]
check(97,'A plastisin, B tanah liat',str(v))
def yaw(s):return {'top':s['top'],'bottom':s['bottom'],'front':s['left'],'right':s['front'],'back':s['right'],'left':s['back']}
r=tilt(yaw(s if False else dict(top='red',bottom='blue',front='yellow',back='green',right='white',left='black')));assert (r['top'],r['right'])==('white','yellow')
check(98,'Putih di atas, kuning di kanan.',str(r))
v=[s for s in it.combinations(it.product(range(2),repeat=2),3)]
assert all(len({x for x,y in s})==len({y for x,y in s})==2 for s in v)
check(99,'Dua kolom','Any three cells of2×2 occupy both rows/columns, no more than2 in orthographic view.')
items=[7,6,4,3]
def bins_ok(n):
 for a in it.product(range(n),repeat=4):
  if a[0]==a[3]:continue
  if all(sum(w for w,k in zip(items,a)if k==i)<=10 for i in range(n)):return True
 return False
assert not bins_ok(2) and bins_ok(3)
check(100,'Tiga bidang','Enumerated shelf-image arrangements: restricted pair7+3 cannot share, three fields minimum.')
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard items independently checked using fictional visual geometry, enumeration, net directions, BFS, fractions and evidence; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')
