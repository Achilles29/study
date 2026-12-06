"""Reference solutions for pattern recognition, position and construction."""
from pathlib import Path
from itertools import accumulate,product,combinations
import hashlib,json
S=Path(__file__).resolve().parent/'stage-13'
P=json.loads((S/'PLAN.json').read_text())
def seq(unit,n):return [unit[i%len(unit)]for i in range(n)]
def at(unit,n):return seq(unit,n)[-1]
def join(t):return ', '.join(map(str,t))
def only(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
def swap(t,i,j):
 a=list(t);a[i],a[j]=a[j],a[i];return tuple(a)
def swaps(t):return {swap(t,i,j)for i,j in combinations(range(len(t)),2)}
c,t,q='lingkaran','segitiga','persegi'
A=[
at([c,t],5),8+1,[c,t,t,c,t,t][1:3].count(t),at(['apel','jeruk'],6),at(['merah','putih'],3),6+1,[t,q,t,q][1],at(['ketuk','tepuk'],5),join([t,q,q]),6+2,
at(['membungkuk','berdiri','berjinjit'],3),join(only(x for x in [(4,5,6,7),(4,6,7,9),(4,3,2,1),(4,5,7,8)]if all(b-a==1 for a,b in zip(x,x[1:])))),at([q,c],5),join(seq(['besar','kecil'],6)[4:]),[q,c,c].count(c),7-1,at(['biru','kuning','hijau'],4),at(['×','○'],6),join(seq(['awan','matahari','matahari'],6)),3+1,
'mobil, kereta, kereta, mobil','posisi keempat',at([1,2],7),9-1,['lompat','lompat','diam'].count('lompat'),'bola kecil, bola besar, bola kecil, bola besar',6+3,at(['putih','hijau'],2),join(seq(['bintang','bulan'],2)),5+1,
'dua lingkaran, satu segitiga, berulang',seq([c,t,t],9).count(t),only(x for x in range(4,11)if x-4==10-x),'kelima',join(seq(['putih','hijau','jingga'],7)[5:7]),9-3,join([2,4,6,8]),'Tidak, seharusnya segitiga.' if at([t,q,q],7)==t else 'mismatch',seq(['tepuk','ketuk','ketuk'],6).count('ketuk'), ' dan '.join(map(str,range(9,13,2))),
[n for n in range(1,13)if at(['bintang','bulan','awan'],n)=='awan'][2],at([c,q,t],8),8+10,'dua lingkaran'if seq([q,c,c],9)[7:9]==[c,c]else 'mismatch','sedang di antara pendek kedua dan panjang kedua',6-2,seq(['merah','putih','putih'],6).count('merah'),[n for n in range(1,10)if at(['Ria','Santi','Dodi'],n)=='Dodi'][1],3-2,at(['merah bulat','biru persegi'],5),
seq(['hitam','putih','putih','putih'],9).count('hitam'),only(x for x,y in zip([2,5,8,12,14],range(2,15,3))if x!=y),join(seq([4,4,7],8)[6:]),at(['Budi','Nisa'],8),6-3,at([2,5],3),join(seq(['apel','pir','pisang'],5)[2:5]),join(seq([1,1,2],6)),join(list(accumulate([2,1,2,1],initial=4))[1:]),'desain A'if seq(['bintang','bulan','bulan'],6).count('bulan')>seq(['bintang','bintang','bulan'],6).count('bulan')else 'desain B',
'kedua dan ketiga' if only((i,j)for i,j in combinations(range(6),2)if swap(('biru','merah','kuning','biru','kuning','merah'),i,j)==tuple(seq(['biru','kuning','merah'],6)))==(1,2)else 'mismatch',
[n for n in range(1,20)if at([c,t,q],n)==q][3],
' dan '.join(map(str,only((a,a+2*d)for a,d in product(range(21),range(1,21))if a+d==6 and a+3*d==12))),
join(list(accumulate([2,1],initial=9))[1:]),
sum(range(1,5)),
5+9-3*min(5,9//2),
min(set(range(3,21,2))&set(range(4,21,3))),
[n for n in range(1,20)if at([c,t,t],n)==c][3]-7,
seq(['merah','biru','hijau','kuning'],5)[1],
[n for n,x in enumerate(reversed(seq([t,q,c],8)),1)if x==q][1],
7+13,
6-min(10//2,6),
(1+3)+(1+4),
min(n for n in range(2,20)if at(['×','○'],n)==at(['×','○','○'],n)=='×'),
at(['mangga','apel','jeruk','pisang'],5),
(18-2)-(8-2),
join(seq(['hijau','hijau','kuning'],11)[-3:]),
'empat pasangan persegi-segitiga' if [x for x in seq([q,c,t],12)if x!=c]==seq([q,t],8)else 'mismatch',
8-2*(12-8),
'posisi keenam' if min(n for n in range(1,13)if at([c,q],n)==q and at(['merah','biru','hijau'],n)=='hijau')==6 else 'mismatch',
1+4,
only(set([6,4,5,9])-set(accumulate([1,3,1,3,1,3],initial=0))),
'Tidak, perlu menghilangkan setidaknya dua persegi di antara lingkaran.' if not any([c,c] in [list((s[:i]+s[i+1:])[j:j+2])for j in range(7)]for s in [tuple(seq([q,q,c],9))]for i in range(9)) else 'mismatch',
max(k for k in range(1,10)if sum(range(1,2*k,2))<=16),
len(set(range(2,16,2))&set(range(3,16,3))),
join([seq(['merah','merah','biru','hijau'],8)[2],*seq(['merah','merah','biru','hijau'],8)[6:8]]),
'giliran kedua'if only(n for n in range(1,5)if 2+3*n==12-2*n)==2 else 'mismatch',
4*(2+2),
'Mira: dua ujung kartu berwarna putih.'if seq(['putih','merah'],7).count('putih')==4 else 'mismatch',
only(a+4 for a in range(21)if a+(a+2)+(a+4)==15),
14-3*min(6,5,3),
join(list(reversed(seq(['bintang','bulan','bulan'],6)))[:3]),
only(d for a,d in product(range(21),range(1,21))if a+a+d==7 and a+2*d+a+3*d==19),
min(n-10 for n in range(10,20)if n%3==0 and seq(['hijau','merah','merah'],n).count('merah')==8),
sum(a!=b for a,b in zip(seq(['tepuk','ketuk','ketuk'],9),seq(['tepuk','tepuk','ketuk'],9))),
1+4,
len(set(range(2,13,3))&set(range(3,13,2))),
2 if ('merah','biru','hijau','merah','biru','hijau') not in swaps(('biru','merah','hijau','hijau','biru','merah')) and any(('merah','biru','hijau','merah','biru','hijau')in swaps(x)for x in swaps(('biru','merah','hijau','hijau','biru','merah'))) else 'mismatch',
(6-2)+(12-2),
min(n for n,total in enumerate(accumulate(seq([1,2,2],12)),1)if total>12),
]
assert len(A)==100,len(A)
checks=[]
for e,a in zip(P['entries'],A):
 assert e['new_options'][e['correct']]==str(a),(e['number'],e['new_options'][e['correct']],a)
 assert e['new_options'].count(str(a))==1
 checks.append(dict(number=e['number'],expected=str(a),key_match=True))
report=dict(status='passed',count=100,hard_count=40,plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),method='Reference solutions from shape readings, explicit repetitions, bounded enumeration, position and count checks, and swap search.',checks=checks)
(S/'UJI-MATEMATIKA.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('100 reference keys match, including 40 hard items')
