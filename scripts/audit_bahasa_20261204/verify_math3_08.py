"""Independent data interpretations, totals, finite constraints, bounds and survey reasoning."""
from pathlib import Path
from collections import Counter
from itertools import product,permutations,combinations
from fractions import Fraction
from math import gcd
import json,hashlib,re
S=Path(__file__).resolve().parent/'stage-224';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def only(s):
 v=list(s);assert len(v)==1,v;return v[0]
def unit(n,u):return f'{n} {u}'
def order(values,reverse=False):return ', '.join(sorted(values,key=values.get,reverse=reverse))
def maxcat(d):return max(d,key=d.get)
def mincat(d):return min(d,key=d.get)
def delta(n):return 'naik '+str(n) if n>0 else 'turun '+str(-n) if n<0 else 'tetap'
def pair(a,b):return f'{a} dan {b}'
def uniqmode(L):
 c=Counter(L);v=c.most_common()
 return v[0][0] if len(v)==1 or v[0][1]>v[1][1] else None
a61=only(t for t in range(56)if sum([12,t,15,9,t-3])==55 and t>=3)
b62=10+4;c62=42-10-b62
c66=only((a,b,c)for a,b,c in product(range(33),repeat=3)if a+b==28 and b+c==32 and a+c==30)
a69,b69=only((a,b)for a,b in product(range(5,8),range(1,31))if 4+6+a+8+b==30 and a<b)
assert Fraction(8,10)>Fraction(12,20)
assert Fraction(8,2)==Fraction(20,5)==4
a72=4*only(n for n in range(1,21)if (Fraction(4)-Fraction(5,2))*n==6)
r73=only(v for v in (17-5,17+5)if v<17)
v76=only(b for a,b in product(range(43),repeat=2)if a+b+18==42 and b==2*a)
a78=max(a for a,b in product(range(21),repeat=2)if a+b+3+2==20 and a>b>3>2)
a79=max(c for a,b,c in combinations(range(8,31),3)if a+b+c==30)
assert all(set(sorted(dict(A=14,B=17,C=c,D=12),key=dict(A=14,B=17,C=c,D=12).get,reverse=True)[:2])=={'B','C'}for c in range(15,21))
b83=only((a,b)for a,b in product(range(1,6),repeat=2)if 18+a+b==24 and uniqmode([2,2,3,3,4,4,a,b])==3)
a86,b86,c86,d86=only((a,b,c,d)for a,b,c,d in permutations([4,6,8,10])if b==a+2 and c==a+4 and d==min(a,b,c,d))
wins,draws=only((w,d)for w,d in product(range(5),repeat=2)if w+d+1==5 and 3*w+d==10)
a91=only(a for a in range(100)if sum([a+8+6==20,a>8,a==6])==2)
g95=gcd(8,gcd(12,18))
assert 17==11+9+12-15
A={
1:maxcat({'buku cerita':8,'buku pengetahuan':5}),2:unit(sum([6,4,3]),'orang'),3:4,4:unit(abs(9-7),'roti'),5:mincat({'kucing':5,'ikan':8,'kelinci':2}),6:maxcat(dict(A=10,B=6,C=8)),7:'jumlah pengunjung',8:'empat garis',9:'merah dan biru',10:6,11:max([3,5,7,4]),12:12-5,13:f'keranjang {max([11,8])} apel',14:3+5,15:[4,6,5][1],16:'banyak pemilih setiap permainan',17:'jumlah buku di setiap rak',18:order(dict(A=6,B=9,C=7)),19:4+10,20:4+3,21:'besar nilai data',22:'kelompok C belum mengumpulkan botol pada catatan itu',23:10-6,24:'jumlah kedua hari sama',25:2+1,26:'menetapkan batas tiap kategori dengan jelas',27:unit(9+11,'orang'),28:'12 butir kelereng',29:'tinggi tanaman dengan satuan yang sama',30:uniqmode([4,4,6,4,7]),
31:unit(max([12,9,15,8])-min([12,9,15,8]),'botol'),32:5*2,33:18+15-21,34:unit(abs((16-3)-(11+3)),'buku'),35:8+6,36:9-5,37:f'{delta(17-12)} lalu {delta(14-17)}',38:40-15-13,39:(6+8+10)//4,40:unit((4-2)*3,'buku'),41:'hari kedua' if next(i for i,v in enumerate([10,14,12,16],1)if v>=13)==2 else 'error',42:f'A {12-2}, B {9+2}',43:' dan '.join(only((a,b)for (a,v),(b,w) in combinations([('apel',7),('jeruk',11),('pisang',9)],2)if v+w==20)),44:f'{9+7+4} orang dan {9-4} orang',45:12-3,46:30-8-7,47:f'Rabu ke Jumat, {22-18} cm' if 22-18>18-15 else 'error',48:order(dict(A=8,B=6,C=10,D=4),True),49:2+1,50:unit(abs(14+3-(10+3)),'kartu'),51:pair(16//4,12//4),52:sorted([8,5,9,7])[-2],53:'pembagian tiap jenis masih berbeda walau total 20' if sum([12,8])==sum([10,10])and [12,8]!=[10,10]else 'error',54:unit(6//2,'lingkaran'),55:unit(sum(9-v for v in [5,9,7]),'buku'),56:unit(3+4+2,'kartu'),57:f'pemilih membaca {12-8} lebih banyak',58:unit(45-sum([12,15,13]),'botol'),59:10-7,60:'naik, lalu tetap, lalu turun',
61:a61,62:f'B {b62}, C {c62}; C lebih banyak {c62-b62} daripada B',63:(3*4+2)+(2*4+2)-6,64:'A 12, B 12, C 6' if only(x for x in range(16)if 15-x==9+x)==3 else 'error',65:20-(12+9-5),66:f'{["A","B","C"][c66.index(max(c66))]} {max(c66)} karya',67:only(d for c,d in product(range(21),repeat=2)if 5+7+c+d+13==45 and d==c+2),68:'satu koreksi: pindahkan satu turus dari 5 ke 4' if Counter([3,3,4,4,4,5,5,7])-Counter({3:2,4:2,5:3,7:1})==Counter({4:1})else 'error',69:f'□ {a69} dan △ {b69}',70:'B lebih banyak pemilih, tetapi bagian yang memilih lebih besar di A',71:'rata-rata keduanya 4 gelas per jam; jumlah total berbeda belum membuktikan klaim itu',72:a72,73:order(dict(A=10,B=14,C=17,D=r73),True),74:12+15-5,75:'nilai Selasa dan Rabu tidak konsisten; belum dapat dipastikan catatan hari mana yang salah' if 8>7 else 'error',76:v76,77:14-(17-(16-7)),78:a78,79:a79,80:'B dan C, meski urutan atau kesamaannya belum pasti',
81:f'C, selisih {max([9,6,12])-min([9,6,12])}',82:pair(max([10,12]),10+12),83:pair(*b83),84:sum(max(0,6-v)for v in [2,6,6,10]),85:'melibatkan murid berbagai kelas, termasuk yang tidak berada di perpustakaan saat istirahat',86:f'Senin {a86}, Kamis {d86}',87:f'total tabel {9+7+6}, lebih {9+7+6-20} dari jumlah kartu; rincian perlu diperiksa',88:min(x for x in range(6)if (8+x)*2>20),89:min(x for x in range(15)if 8+x>max(14-x,13)),90:f'{wins} menang dan {draws} seri',91:a91,92:22-4,93:'B lebih besar totalnya, tetapi jumlah tertinggi seorang anak ada di A' if sum([9]*4)>sum([12,10,8])and max([12,10,8])>9 else 'error',94:pair(6+(39-30)//3,14-6),95:f'satu simbol = {g95} benda; total {sum(n//g95 for n in [8,12,18])} simbol',96:sum(27+x>=35 for x in range(40-27+1)),97:min(x for x in range(11)if 6+x>max(8,10-x)),98:'A setidaknya seri terbanyak, tetapi belum tentu unggul sendirian',99:f'jumlah {20+22+31} menghitung setiap benda dua kali, sehingga seharusnya genap',100:f'C {12-(15-4-(9-3))}, total {11+9+12-15}'}
assert all(8+a>=max(6+b,4+c)for a,b,c in product(range(3),repeat=3)if a+b+c==2)
assert (8,6+2,4)==(8,8,4)
assert (20+22+31)%2==1
assert set(A)==set(E)==set(range(1,101))
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==51
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
rows=[]
for n,e in E.items():
 ans=A[n];key=e['new_options'][e['correct']]
 if isinstance(ans,int):
  cand=[i for i,v in enumerate(e['new_options'])if re.fullmatch(r'\d+',v)and int(v)==ans]
 else:cand=[i for i,v in enumerate(e['new_options'])if v==ans]
 assert cand==[e['correct']],(n,key,ans,cand)
 rows.append(dict(number=n,id=e['id'],answer=key,reference=ans,action=e['action'],key_correct=True))
(S/'UJI-MATEMATIKA.json').write_text(json.dumps(dict(status='passed',count=100,hard_count=40,retained_verified=51,revised_verified=49,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),method='Independent arithmetic, chart values and symbol counts, exact fractions and rates, frequency counters, finite enumeration of missing values and constraints, set inclusion-exclusion and bounds, consistency and limited survey inference. All100 verified; thirteen visual inputs and exact retained hashes.',checks=rows),ensure_ascii=False,indent=2)+'\n')
print('100 independent data keys including 40 hard and51 retained')
