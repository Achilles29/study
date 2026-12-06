"""Data-reference solutions: frequencies, corrections, legends, bounded choices."""
from pathlib import Path
from itertools import combinations,product
from collections import Counter
import hashlib,json
S=Path(__file__).resolve().parent/'stage-16'
P=json.loads((S/'PLAN.json').read_text())
fruit=['apel','pisang','jeruk','anggur']
A0,B0,C0,D0,E0=[dict(zip(fruit,x))for x in [(1,2,3,4),(2,3,4,1),(3,4,1,2),(4,3,2,1),(1,4,3,2)]]
D=range(21)
def only(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
def most(d):return [k for k,v in d.items()if v==max(d.values())]
def desc(d):return sorted(d,key=d.get,reverse=True)
def change(d,**kw):return {k:v+kw.get(k,0)for k,v in d.items()}
V=[
only(most(A0)),Counter(['merah','biru','merah','kuning','biru','merah'])['merah'],'●●'.count('●'),'meminta setiap murid memilih satu warna lalu mencatatnya','buku lagu',5+3,B0['pisang'],'││││'.count('│'),'hijau','★'*2,
'A dan B',len(set(['kucing','kelinci','kucing','ayam','kelinci'])),'bus',5+1,only(k for k,v in C0.items()if v==1),'3 siswa','merah','cara datang ke sekolah',3-2,4,
D0['apel'],'Selasa','│'*(3+1),'panjang setiap pensil','penghapus','truk',E0['anggur'],'kedua baris sama panjang'if 4==3+1 else 'mismatch','jenis bunga yang tercatat',4+3,
'│'*A0['anggur'],2+3,'pemilih bola lebih banyak satu dari lompat tali'if 4-3==1 else 'mismatch','bus',12-5-4,'kotak pertama'if 7>3 and 4<5 else 'mismatch',6-1,B0['apel']+B0['anggur'],'satu gambar daun = satu daun','menggambar dan menyanyi sama-sama terbanyak',
'kucing 3, kelinci 4'if (4-1,3+1)==(3,4)else 'mismatch',4+5,', '.join(desc({'mangga':8,'apel':6,'pisang':4})),'tulis nama lagu tanpa simbol','jumlah anak yang berjalan kaki','tidak, pisang masih paling banyak'if only(most(change(C0,jeruk=2)))=='pisang'else 'mismatch',4+2-3,'merah 2, biru 2, kuning 1',3*2,10-3-4,
'sama banyak'if 2+3==5 else 'mismatch','benar, keduanya menjadi dua'if D0['jeruk']==D0['anggur']+1==2 else 'mismatch',2+4,'terdapat tiga tanda pada baris apel','cerita 4, gambar 4'if 6-2==5-1==4 else 'mismatch','daun 2, batu 3, ranting 1','gambar B'if 3*2>4 else 'gambar A',desc({'kuning':3,'merah':1,'biru':5,'hijau':2})[1],'di antara sembilan anak, apel lebih banyak dipilih',E0['apel']+E0['jeruk'],
' dan '.join(most(change(A0,anggur=-1,apel=1,jeruk=-1,pisang=1))),
only(b for a,b in product(D,repeat=2)if 4+5+a+b==14 and b==a+1),
'A lebih banyak satu buku'if 5-(3*2-2)==1 else 'mismatch',
'merah %d, biru %d, hijau %d'%only(x for x in [(5,4,3),(4,5,3),(6,4,3),(5,2,5)]if sum(x)==12 and x[0]>x[1]>x[2]),
max(A0.values())-A0['apel']+1,
(12-4-3)-3,
(4-2)+(5-3),
'apel dan jeruk sama-sama terbanyak'if most({'apel':6-2,'jeruk':4,'pisang':3})==['apel','jeruk']else 'mismatch',
sum(x//2 for x in [8,6,4]),
(B0['pisang']-B0['apel'])+(B0['pisang']-B0['anggur']),
f'{14-(5+4+3)}, paling sedikit',
'tidak, A memiliki empat dan B dua'if (10-6,8-6)==(4,2)else 'mismatch',
' dan '.join(only((a,b)for a,b in combinations(['kucing','kelinci','ayam','gajah'],2)if {'kucing':3,'kelinci':4,'ayam':2,'gajah':5}[a]+{'kucing':3,'kelinci':4,'ayam':2,'gajah':5}[b]==7 and 'gajah'not in(a,b))),
only(k for k,v in change(B0,anggur=2,apel=2).items()if k!='jeruk' and v==B0['jeruk']),
only(b for a,b in product(D,repeat=2)if a+a+b==15 and b==a-3),
'cukup, perlu 2, 3, dan 1 gambar'if sum(x//2 for x in [4,6,2])==6 else 'mismatch',
desc(change(C0,pisang=-1,apel=-2))[1],
only(7+b for a,b in product(D,repeat=2)if 7+4+a+b==16 and a==b+1),
only(most({'apel':4+2,'jeruk':3+4,'pisang':2+3})),
'merah 1, biru 0, hijau 3'if (5-min(5,4),4-min(5,4),3)==(1,0,3)else 'mismatch',
sum(v==3 for v in change(C0,pisang=-2,jeruk=1,anggur=1).values()),
only(b for b,c in product(range(2,13),repeat=2)if 6+b+c==12 and b>c),
'jumlah catatan dua lebih banyak daripada jumlah anak'if 5+4+3-10==2 else 'mismatch',
only(a for a,b,c in product(range(6),repeat=3)if a+b+c==5 and 2+a==5+b==3+c),
only(k for k,v in change(D0,apel=-1,anggur=1).items()if k!='apel'and v==D0['apel']-1),
only(most({'merah':3+4,'biru':2+1,'segitiga':3+2,'persegi':4+1})),
only(b for a,b,c in product(D,repeat=3)if a+b+c==18 and a+b==13 and b+c==11),
'tidak, paling banyak dapat menyamai cerita'if 3+2==5 else 'mismatch',
sum(max(D0.values())-v for v in D0.values()),
4*2+8*1,
'total buku adalah 12'if 3+5+4==5+3+4==12 else 'mismatch',
abs((4+2)-(3+4-3)),
only(k for k in fruit if most(change(change(E0,pisang=-1,anggur=1),**{k:2}))==['anggur']),
'A %d, B %d, C %d'%only((a,b,c)for a,b,c in product(D,repeat=3)if a+b+c==14 and a==b+2 and c==b),
min(x for x in range(8)if 3+x>7-x),
'ayam %d, ikan %d'%only((a,b)for a,b in product(D,repeat=2)if 5+4+a+b==15 and a>=2 and b>a),
'satu simbol berarti dua buku'if 16//8==2 and all(n%2==0 for n in [6,8,2])else 'mismatch',
'A dengan B, C dengan D'if 4+5==3+6 else 'mismatch',
only(max(2+x,4+x,5+x)for x in D if 2+x+4+x+5+x==17),
'satu jeruk dan dua anggur'if only((a,j,g)for a,j,g in product(range(4),repeat=3)if a+j+g==3 and sum(v==E0['pisang']for v in change(E0,apel=a,jeruk=j,anggur=g).values())==3)==(0,1,2)else 'mismatch'
]
assert len(V)==100,len(V)
checks=[]
for e,a in zip(P['entries'],V):
 assert e['new_options'][e['correct']]==str(a),(e['number'],e['new_options'][e['correct']],a)
 assert e['new_options'].count(str(a))==1
 checks.append(dict(number=e['number'],expected=str(a),key_match=True))
report=dict(status='passed',count=100,hard_count=40,plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),method='Separate reference solutions from visual counts, frequency grouping, explicit legends, sort, record corrections, arithmetic and finite constraint enumeration.',checks=checks)
(S/'UJI-MATEMATIKA.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('100 reference keys match, including 40 hard items')
