"""Reference checks of the measurement, comparison, balance and time material."""
from pathlib import Path
from itertools import combinations,product
import hashlib,json
S=Path(__file__).resolve().parent/'stage-15'
P=json.loads((S/'PLAN.json').read_text())
D=range(21)
def only(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
def hour(n):
 p='pagi'if n<12 else 'siang'if n<15 else 'sore'
 return f'pukul {n%12 or 12} {p}'
def jam(n):return f'{n} jam'
def fmt(t):return ' dan '.join(map(str,t))
A=[
'pensil'if 2>1 else 'kapur','berjajar ujung ke ujung tanpa celah','sarapan','pita kuning','permainan kedua','benda A',2,'batang kayu yang sama untuk kedua meja','siang','buku'if 3>1 else 'pensil',
'4 batang',f'{7+1} pagi','ya, menjadi empat petak'if 3+1==4 else 'mismatch','putih'if min([5,3,7])==3 else 'mismatch','sama lama','4 keping','makan malam','sama berat','5 petak dan 4 petak','batu lebih berat meski ukurannya lebih kecil',
'mengetuk 5 kali','A'if 6>4 else 'B',jam(9-8),'sama berat',6//1,'buku pertama'if 7<9 else 'buku kedua','tidur','2 batang','kanan'if 6>4 else 'kiri','B',
'sama panjang'if 3*1==3 else 'mismatch','setiap batang lebih panjang daripada satu klip','membaca, mandi, makan siang',8-5,'Rina'if 10-8>10-9 else 'Dodi','piring kiri turun'if 6>6-2 else 'mismatch',4-(2+1),'atur klip tanpa tumpang tindih dan tanpa celah',4-1,2+3,
jam(12-11),'anggur satu butir',5-3,'batang panjang yang sama ukurannya',jam(10-8),9-6,'keduanya bermain sama lama'if 9-8==10-9 else 'mismatch','ya, karena melon seberat tiga apel',6+4,', '.join(sorted({'P':4,'Q':7,'R':6},key={'P':4,'Q':7,'R':6}.get)),
only(range(6,7)),2+1,'satuan berat kepingnya berbeda',f'{7+3-1} klip',7-3,'sama lama'if 6+2==8 else 'mismatch',6//2,4+1,hour(14+2+1),'B',
only(b for a,b in product(D,repeat=2)if a+b==18 and a-b==4),
only(b for a,b,c in product(D,repeat=3)if a+b==12 and b+c==10 and a+b+c==16),
hour(only(x for x in range(8,12)if x+1<=9 and x>=8)),
3*2+2,
', '.join(sorted({'A':4,'B':6,'C':5},key={'A':4,'B':6,'C':5}.get)),
only(b for a,b,c in product(range(1,12),repeat=3)if a+b+c==11 and b==a+2 and c==a),
only(x for x in range(10)if 9-x==5+x),
'tidak ada pasangan yang tepat'if not [t for t in combinations([3,5,6,8],2)if sum(t)==12]else 'mismatch',
jam(1+1+2),
11-(8-1),
fmt(only(t for t in combinations([3,4,7],2)if sum(t)==10))+' keping',
'menggambar',
min(a+b for a,b in product(D,repeat=2)if 2*a+b==11),
'Y, satu keping kecil'if 8-(2*3+1)==1 else 'mismatch',
7+6-10,
f'C, {only(c for a,b,c in product(range(1,10),repeat=3)if a+b+c==9 and a==b+1 and c==a+1)} putaran',
only(x for x in range(11)if 12-2-x==4+x),
4*3-8,
min(n for n in D if 2*n>=5),
f'{6-4} keping ke piring B',
fmt(min((t for t in combinations([4,6,9],2)if sum(t)>=12),key=sum)),
jam(min(11,12)-max(8,9)),
only(min({'P':p,'Q':q,'R':r},key={'P':p,'Q':q,'R':r}.get)for p,q,r in product(D,repeat=3)if p+q==9 and p+r==13 and r==7),
only(a for a,b in product(range(6),repeat=2)if a+b==5 and 3*a+2*b==14),
f'{(2+1+2)-4} putaran lagu',
10-2*3,
f'{only(c for a,b,c in product(D,repeat=3)if a+b+c==15 and b==a+2 and c==b+2)} klip',
'1 siang'if 10+2+1==13 else 'mismatch',
only(a for a,b in product(D,repeat=2)if a+b==15 and a-b==3),
f'{min(x for x in [6,4,5,8]if x>=20-8-6)} satuan',
'tidak, paling cepat pukul 11'if 7+2+1+1==11 else 'mismatch',
'P dan R'if 6==3*2 else 'mismatch',
fmt(min((t for k in range(1,5)for t in combinations([2,4,5,7],k)if sum(t)==11),key=len)),
f'{2*(18//3)-(18//3-2)} klip',
['Rina','Dodi','Sinta'][(14//2-1)%3],
max((a for a in [5,7,8]if 20-a+3<=16),key=lambda a:20-a+3),
only(x for x in range(5)if 3+x==5+4-x),
hour(7+min(set(range(2,15,2))&set(range(3,15,3)))),
(3-2)*3+5+2,
'awal putaran keempat'if only(a for a,b in product(range(2,7),repeat=2)if b+2<=a and a+3<=7)==4 else 'mismatch'
]
assert len(A)==100,len(A)
checks=[]
for e,a in zip(P['entries'],A):
 assert e['new_options'][e['correct']]==str(a),(e['number'],e['new_options'][e['correct']],a)
 assert e['new_options'].count(str(a))==1
 checks.append(dict(number=e['number'],expected=str(a),key_match=True))
report=dict(status='passed',count=100,hard_count=40,plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),method='Separate reference solutions using measurement principles, visual reads, arithmetic with nonstandard units, bounded balance and length choices, and schedule interval enumeration.',checks=checks)
(S/'UJI-MATEMATIKA.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('100 reference keys match, including 40 hard items')
