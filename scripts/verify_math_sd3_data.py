import pathlib,csv,itertools,json,re,collections
from fractions import Fraction
p=(pathlib.Path(__file__).resolve().parents[1]/'docs/kurikulum/kelas-03-sd/bank-soal/matematika/08-data-tabel-dan-diagram-batang/impor.csv');rows=list(csv.DictReader(p.open(encoding='utf-8-sig')));models={}
def squash(v):return re.sub(r'\s+','',str(v))
def ck(n,expected):
 actual=rows[n-1][rows[n-1]['kunci'].lower()];assert squash(actual)==squash(expected),(n,actual,expected);models[n]=actual
sol=[n for n in range(3,30) if 12+n+15+9+n-3==55];assert len(sol)==1;ck(61,sol[0]);b=10+4;c=42-10-b;ck(62,f'B{b},C{c};Clebih banyak{c-b}daripadaB')
ck(63,int(Fraction(7,2)*4+Fraction(5,2)*4-6));n=next(n for n in range(10) if 15-n==9+n);ck(64,f'A{15-n},B{9+n},C6');ck(65,20-(12+9-5))
sol=[(a,b,c) for a,b,c in itertools.product(range(33),repeat=3) if a+b==28 and b+c==32 and a+c==30];assert len(sol)==1;assert sol[0][2]==max(sol[0]);ck(66,f'C{sol[0][2]}karya')
sol=[(c,d) for c,d in itertools.product(range(21),repeat=2) if 5+7+c+d+13==45 and d==c+2];assert len(sol)==1;ck(67,sol[0][1])
orig=collections.Counter([3,3,4,4,4,5,5,7]);bad=collections.Counter({3:2,4:2,5:3,7:1});repairs=[]
for old,new in itertools.permutations([3,4,5,7],2):
 trial=bad.copy();trial[old]-=1;trial[new]+=1
 if trial==orig:repairs.append((old,new))
assert repairs==[(5,4)];ck(68,'satu koreksi:dari kategori5ke4')
sol=[(a,b) for a,b in itertools.product(range(31),repeat=2) if 4+6+a+8+b==30 and 4<a<8 and b>a];assert sol==[(5,7)];ck(69,'□5dan△7')
assert 12>8 and Fraction(8,10)>Fraction(12,20);ck(70,'Blebih banyak pemilih,tetapi bagian yang memilih lebih besar diA')
assert Fraction(8,2)==Fraction(20,5)==4;ck(71,'pada selang itu keduanya4gelas perjam;lama buka berbeda sehingga jumlahtotal belum membuktikan klaimnya')
unit=Fraction(6)/(4-Fraction(5,2));assert unit.denominator==1;ck(72,int(4*unit))
a=10;b=a+4;c=b+3;ds=[d for d in [c-5,c+5] if d<=max(a,b,c)];assert ds==[12];assert [k for k,v in sorted({'A':a,'B':b,'C':c,'D':ds[0]}.items(),key=lambda v:-v[1])]==['C','B','D','A'];ck(73,'C,B,D,A')
ck(74,12+15-5)
vals=[5,8,7,12];badpairs=[(i,i+1) for i in range(3) if vals[i]>vals[i+1]];assert badpairs==[(1,2)];assert all(a<=b for a,b in zip([5,7,7,12],[7,7,12])) and all(a<=b for a,b in zip([5,8,8,12],[8,8,12]));ck(75,'nilaiSelasa danRabu tidak konsisten;belum dapat dipastikan catatan hari mana yang salah')
sol=[(a,2*a) for a in range(1,43) if 3*6+3*a==42];assert len(sol)==1;ck(76,max([6,*sol[0]]))
a_m=16-7;b_m=17-a_m;ck(77,14-b_m)
sol=[a for a,b in itertools.product(range(1,21),repeat=2) if a>b>3>2 and a+b+3+2==20];ck(78,max(sol))
sol=[max(t) for t in itertools.combinations(range(8,31),3) if sum(t)==30];ck(79,max(sol))
for c in range(15,21):assert all(v>14 and v>12 for v in [c,17])
ck(80,'BdanC,meski urutan atau kesamaannya belum pasti')
values={'A':9,'B':6,'C':12};assert max(values,key=values.get)=='C';ck(81,'C,selisih6');ck(82,'12dan22');assert max(10,12)==12 and 10+12==22
sol=[]
for a,b in itertools.combinations_with_replacement(range(1,6),2):
 values=[2,2,3,3,4,4,a,b];freq=collections.Counter(values)
 if sum(values)==24 and all(freq[3]>freq[k] for k in freq if k!=3):sol.append((a,b))
assert sol==[(3,3)];ck(83,'3dan3');values=[2,6,6,10];target=sum(values)//4;ck(84,sum(max(0,v-target) for v in values))
# 85 is a qualitative sampling-frame question; it requires independent human reading rather than a numeric oracle.
sol=[p for p in itertools.permutations([4,6,8,10]) if p[1]==p[0]+2 and p[2]==p[0]+4 and p[3]==min(p)];assert sol==[(6,8,10,4)];ck(86,'Senin6,Kamis4')
assert 9+7+6-20==2;ck(87,'jumlah tabel22melebihi20sebanyak2;perlu memeriksa rincian,belum diketahui kategori mana yang keliru')
ck(88,next(n for n in range(6) if 8+n>Fraction(20,2)));ck(89,next(n for n in range(15) if 8+n>14-n and 8+n>13))
sol=[(w,d) for w,d in itertools.product(range(6),repeat=2) if w+d+1==5 and 3*w+d==10];assert sol==[(3,1)];ck(90,'3menang dan1seri')
sol=[a for a in range(31) if sum([a+8+6==20,a>8,a==6])==2];assert sol==[6];ck(91,sol[0]);ck(92,22-4)
a=[12,10,8];b=[9,9,9,9];assert sum(b)>sum(a) and max(a)>max(b);ck(93,'Blebih besar totalnya,tetapi jumlah peranak terbesar berada diA')
shift=(39-30)//3;assert shift==3;ck(94,f'{6+shift}dan{14-6}')
units=[d for d in range(1,19) if all(n%d==0 for n in [8,12,18])];d=max(units);ck(95,f'1gambar={d}benda,total{sum(n//d for n in [8,12,18])}gambar')
sol=[n for n in range(0,40-sum([6,9,12])+1) if n+sum([6,9,12])>=35];ck(96,len(sol))
p,q,r=8,10,6;ck(97,next(n for n in range(q+1) if r+n>p and r+n>q-n))
results=[]
for votes in itertools.product('ABC',repeat=2):
 c=collections.Counter({'A':8,'B':6,'C':4});c.update(votes);assert c['A']>=c['B'] and c['A']>=c['C'];results.append(c['A']==c['B'])
assert any(results) and not all(results);ck(98,'Asetidaknya seri terbanyak,tetapi belum tentu unggul sendirian')
assert (20+22+31)%2==1;assert not any(a+b==20 and b+c==22 and a+c==31 for a,b,c in itertools.product(range(32),repeat=3));ck(99,'jumlah73menghitung setiap benda dua kali,sehingga seharusnya genap')
a_s=11-4;b_p=9-3;c_p=15-4-b_p;c_s=12-c_p;ck(100,f'C{c_s},total{a_s+3+c_s}')
print(json.dumps({'independent_models':len(models),'all_passed':True,'manual_semantic_review':[85],'answers':models},ensure_ascii=False,indent=2))
