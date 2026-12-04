"""Pemeriksaan model terbatas; tidak menggantikan kurasi bahasa/semantik."""
from itertools import product, permutations
from fractions import Fraction
from collections import deque
checks = []
def check(number, label, condition):
    assert condition, (number, label)
    checks.append((number, label))
check(61, 'pembaruan tiga kategori', (3+1,5,0)==(4,5,0))
states=[(1,0),(0,1),(0,0)]
pairs={(12+sum(x for x,y in v),12+sum(y for x,y in v)) for v in product(states,repeat=3)}
check(62,'jawaban gabungan tidak memisahkan tiga tidak', min(x for x,y in pairs)==12 and max(x for x,y in pairs)==15 and (15,15) not in pairs)
grouped=[v for v in product(range(3),range(3),range(3,6),range(3,6),range(6,9),range(6,9)) if sum(v)==24]
firsts={sum(v[:4]) for v in grouped}
check(63,'batas bagian data dari ringkasan dan total tepat',min(firsts)==8 and max(firsts)==12 and firsts==set(range(8,13)))
worlds=[({1},{1}),({1},{2})]
check(64,'marginal sama tidak menentukan irisan', {len(a&b) for a,b in worlds}=={0,1} and all(len(a)==len(b)==1 for a,b in worlds))
repair65=[(t,b,c) for t,b,c in product(range(14),repeat=3) if t+b+c==13 and t<b and t<c and sum((t+b==9,t+c==7,b+c==9))==2]
check(65,'audit satu ringkasan rusak dengan total dan minimum unik',repair65==[(3,6,4)] and 6+4==10)
valid=[]
for value in (1,2,3,5):
    counts=[Fraction(n,value) for n in (7,10)]
    if all(n<=5 and (n*2).denominator==1 for n in counts): valid.append(value)
check(67,'legenda tepat dan batas lima lambang',valid==[2])
possible=[dict(zip(('P','Q'),v)) for v in set(permutations((7,7)))]
check(68,'nilai tetap walau posisi tak diketahui',possible==[{'P':7,'Q':7}])
src=[(2,1,2),(1,2,1)]; out=[(1,2,2),(2,1,1)]
orders=[o for o in permutations(range(3)) if [tuple(row[i] for i in o) for row in src]==out]
check(69,'dua skema tersisa dan satu kasus pembeda',set(orders)=={(1,0,2),(1,2,0)} and len({tuple((1,1,2)[i] for i in o) for o in orders})==2)
check(70,'koreksi lalu tambahan', (5-1,4+1,3+1)==(4,5,4) and sum((4,5,4))==13)
before=['A']*12+['B']*8
after1=['B']*4+['A']*8+['B']*8
after2=['B']*12+['A']*8
check(71,'dua riwayat perpindahan dengan total sama',all(a.count('A')==8 and a.count('B')==12 for a in (after1,after2)) and [sum(x!=y for x,y in zip(before,a)) for a in (after1,after2)]==[4,20])
other=[v for v in product(range(1,7),repeat=3) if sum(v)==6]
check(73,'batas kategori tunggal dari tiga bagian positif',max(max(v) for v in other)==4 and (4,1,1) in other and (2,2,2) in other)
check(74,'jawaban jamak bukan jumlah orang', {len(set(range(5))|set(range(k,k+3))) for k in range(6)}=={5,6,7,8})
sol=[(r+4,r+2,r) for r in range(20) if (r+4)+(r+2)+r==12]
check(75,'informasi pengikat skala',sol==[(6,4,2)])
check(76,'sumber hidup dan salinan tetap',(2,3+1,4+2)==(2,4,6) and 2+4==6 and sum((2,4,6))==12)
last=[(5+v.count('A'),3+v.count('B')) for v in product('AB',repeat=2)]
check(77,'klarifikasi adaptif membedakan unggul dan seri',set(last)=={(7,3),(6,4),(5,5)} and all(a>b for a,b in [last[0],last[1]]) and (5,5) in last)
# Dua dunia setelah hasil pertama B: BA unggul, BB seri; satu klarifikasi tak cukup pada cabang itu.
world90=[(ab,aa,bb,ba) for ab,aa,bb,ba in product(range(11),repeat=4) if ab+aa==8 and bb+ba==2 and aa+ba==3 and ab+bb==7]
check(90,'batas irisan kebiasaan dan keinginan tanpa pasangan', {v[0] for v in world90}=={5,6,7})
check(78,'penyetaraan durasi adalah simulasi',9*2==18 and 18>12 and 30*2==60)
check(79,'panjang dari dasar terpotong berbeda dari jumlah',(8-6,10-6)==(2,4) and 10!=2*8 and 10-8==2)
labels=[' Taman Baca ',' Taman Baca ','taman baca','Taman Sekolah','Taman Sekolah','Taman']
clean=[s.strip().casefold() for s in labels]
check(80,'normalisasi tepat tanpa menggabung kategori berbeda',clean.count('taman baca')==3 and clean.count('taman sekolah')==2 and clean.count('taman')==1)
check(81,'pemulihan label dengan dua relasi',[p for p in permutations((4,6,8)) if p[0]==p[1]+2 and p[2]==2*p[1]]==[(6,4,8)])
check(82,'judul dipulihkan dengan jumlah peserta dan jenis pertanyaan',sum((5,4,3))==12 and sum((6,6,4))==16 and sum((6,6,4))>12)
check(83,'pembulatan sama tidak menyamakan data asli',[5*round(v/5) for v in (13,14)]==[15,15] and 14-13==1)
check(84,'dua kesalahan berbeda', [i for i,(a,b) in enumerate(zip((0,2,4,7,8),(0,2,4,6,8))) if a!=b]==[3] and (4*2,3*2)==(8,6))
branch=[('yes',3),('no',None),('yes',0),('yes',None)]
classify=lambda q,n: 'skip' if q=='no' and n is None else ('valid' if q=='yes' and n is not None and n>0 else ('missing' if q=='yes' and n is None else 'contradiction'))
check(85,'nol dan pertanyaan tidak ditanyakan berbeda',[classify(*x) for x in branch]==['valid','skip','contradiction','missing'])
base=(2,4,3)
fits=[]
for i in range(3):
    v=list(base);v[i]+=2
    if v[0]+v[1]==8 and v[1]+v[2]==7:fits.append(i)
check(86,'dua filter menentukan kategori tambahan',fits==[0])
check(87,'koreksi kategori pertanyaan negatif',(8-1,4+1)==(7,5) and 7+5==12)
check(88,'salinan bukan responden tambahan',(2+1,2+3)==(3,5) and (3+2,5+2)==(5,7))
check(89,'samakan unit sebelum membandingkan',[4*1,6*1,5*2]==[4,6,10])
P={f'p{i}' for i in range(12)};Q={'p0','p1','p2','u0','u1','u2','u3','u4'};late={'p0','u0'}
check(92,'irisan duplikat dan terlambat',len(P|(Q-late))==16 and len(Q-late)==6 and len(P&(Q-late))==2)
# A memperbaiki pemetaan dan menghitung T/G; B menambal G saja; C menyalin G ke E.
def apply(state,action):
    t,g,e=state
    return (True,True,e) if action=='A' else ((t,True,e) if action=='B' else (t,g,g))
solutions=[]
for n in range(1,5):
    for seq in product('ABC',repeat=n):
        state=(False,False,False)
        for action in seq:state=apply(state,action)
        if all(state):solutions.append((sum({'A':2,'B':1,'C':1}[a] for a in seq),seq))
check(93,'masa depan dan ekspor saat ini harus benar',min(c for c,s in solutions)==3 and (3,('A','C')) in solutions)
# Setelah R=A, total sebelas peserta lain A6/B5 masih cocok dengan S=A atau S=B.
possible_s={v[0] for v in product('AB',repeat=11) if v.count('A')==6 and v.count('B')==5}
small_s={v[0] for v in product('AB',repeat=1) if ('A',)+v==('A','B')}
check(95,'inferensi kelompok kecil tetap ada meski nama atau unit diubah',possible_s=={'A','B'} and small_s=={'B'})
pack=[(x,r,d) for x,r,d in product(range(9),repeat=3) if x+r+d+3==11 and 2*x+r+d+3==13]
check(96,'satu pilihan paket menghasilkan dua tanda',len(pack)>1 and {x for x,r,d in pack}=={2} and {r+d for x,r,d in pack}=={6})
diffs={12-(8+x) for x in range(3)}
check(97,'batas data yang hilang tetap membatasi simpulan',diffs=={2,3,4})
check(98,'pemotongan tampilan bukan kesamaan jumlah',[min(v,10) for v in (8,11,13)]==[8,10,10] and 13-11==2)
parent={'T1':'S','T2':'S','G1':'T1','G2':'T2','E1':'G1','E2':'G2'}
q=deque([(frozenset({'S'}),0)]);seen={q[0][0]};minimum=None
while q:
    current,n=q.popleft()
    if {'G1','E2'}<=current:minimum=n;break
    for obj,dependency in parent.items():
        if dependency in current and obj not in current:
            nxt=current|{obj}
            if nxt not in seen:seen.add(nxt);q.append((nxt,n+1))
check(99,'penutupan ketergantungan minimum',minimum==5)
d={'P':(6-4)*2,'Q':(8-5)*1,'R':(4-2)*3}
check(100,'selisih jumlah bukan selisih petak',d=={'P':4,'Q':3,'R':6} and sorted(d,key=d.get,reverse=True)==['R','P','Q'])
if __name__=='__main__':
    for number,label in checks: print(f'{number}: OK — {label}')
    print(f'{len(checks)} pemeriksaan model terbatas lulus; semantik tetap dikurasi manual.')
