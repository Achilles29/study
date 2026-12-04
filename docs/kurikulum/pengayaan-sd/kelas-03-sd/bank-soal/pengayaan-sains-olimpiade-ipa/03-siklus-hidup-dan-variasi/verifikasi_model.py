"""Periksa model data/logika, terpisah dari pembacaan konsep dan bahasa soal."""
from itertools import product,combinations,permutations
from fractions import Fraction
import json
checks=[]
def check(n,v,e,label):
 assert v==e,(n,v,e)
 checks.append({'soal':n,'model':label,'hasil':v,'status':'lulus'})
check(61,[6-3,4+3-2,2+2-1,1],[3,5,3,1],'Perpindahan tiga tahap dengan konservasi total')
def stage(t,start,d=(2,3,2)):
 age=t-start
 return next((i for i,b in enumerate((d[0],d[0]+d[1],sum(d)))if age<b),3)
check(62,[stage(6,0),stage(6,3)],[2,1],'Dua kohor bergeser tiga hari, batas dibaca sesudah perubahan')
pkg={'A':(2,{'daun','pupa'}),'B':(3,{'nektar','pupa'}),'C':(2,{'daun'}),'D':(1,{'nektar'})}
plans=[]
for k in range(1,5):
 for c in combinations(pkg,k):
  if set.union(*(pkg[x][1]for x in c))=={'daun','pupa','nektar'}:plans.append((sum(pkg[x][0]for x in c),list(c)))
check(63,min(plans),(3,['A','D']),'Seluruh himpunan paket, biaya minimum yang memenuhi tiga kebutuhan')
check(64,[6-3,2-1],[3,1],'Selisih dua keadaan cahaya pada dua tingkat air')
x=[z for z in range(20)if 8<z<10]
check(65,[x,[10-4,13-8,x[0]-3]],[[9],[6,5,6]],'Selesaikan tinggi hilang kemudian bandingkan pertambahan')
ends=[sum(d)for d in product((2,3),(4,5),(2,))]
check(66,[min(ends),max(ends),all(t>7 for t in ends)],[8,10,True],'Rentang total seluruh kombinasi durasi')
check(67,[Fraction(8,10)>Fraction(12,20),Fraction(4,8)==Fraction(6,12),6>4],[True,True,True],'Bagian menetas, bagian menjadi dewasa, dan jumlah akhir')
a=set('ABCD');b=set('BCEF')
check(68,[sorted(a|b),sorted(a&b)],[list('ABCDEF'),list('BC')],'Nama unik dan irisan yang dapat ditelusuri perkembangannya')
reports=[(0,0),(1,0),(0,2),(0,2)]
possible=[]
for bad in (1,2):
 seq=reports.copy();seq[bad]=tuple(reversed(seq[bad]))
 if all(seq[t][j]<=seq[t+1][j]for t in range(3)for j in (0,1)):possible.append(bad)
check(69,possible,[1],'Enumerasi dua calon baris tertukar dan urutan tahap tanpa mundur')
ends=[3,5,5,8];loads={day:sum(e+1<=day<=e+3 for e in ends)for day in range(1,13)}
check(70,[day for day,load in loads.items()if load>2],[6],'Irisan kebutuhan tepian empat kohor selama tiga hari tiap kohor')
A=[2,10,10,10];B=[3,3,3,11]
check(71,[sum(A),sum(B),2<3,10<11],[32,20,True,True],'Rangkuman campuran umur versus perbandingan dalam umur sama')
check(72,[7-4,8-5,5-4,8-7],[3,3,1,1],'Empat sel faktor asal/perawatan; perbandingan satu faktor tiap pasangan')
check(73,[3,2*4-3,3,3+2*4],[3,5,3,11],'Induk tetap, telur menetas tidak dihitung sebagai dua individu')
observations=[(1,False,False),(4,True,True),(3,False,False),(2,True,True)]
thresholds=[Fraction(n,2)for n in range(0,13)]
valid_p=[str(t)for t in thresholds if all((size>=t)==adult for size,wings,adult in observations)]
valid_q=all(wings==adult for size,wings,adult in observations)
check(74,[valid_p,valid_q],[[],True],'Uji batas ukuran di semua celah relevan dan aturan ciri sayap; kontradiksi batas2 versus3 membuktikan untuk semua batas riil')
check(75,[4*2,6*1,6*1-4*2],[8,6,-2],'Normalisasi skala foto sebelum menyimpulkan perubahan tinggi')
options=[(1,7),(4,7),(1,8),(4,1)]
check(76,[i+1 for i,(p,q)in enumerate(options)if p+3<=4 and q+2<=9 and p!=q],[1],'Kedatangan tanaman siap pakai pada dua batas kebutuhan')
loss=[8-6-hidden for hidden in (0,1)]
check(77,[min(loss),max(loss)],[1,2],'Jumlah mati dengan batas persembunyian satu')
check(78,[8<10,5>4],[True,True],'Tanda perubahan dua ukuran berbeda; penilaian konsep tetap manual')
# Semua alokasi A hanya P, B boleh P/Q; setiap porsi paling banyak satu pemakai.
def maximum(p_cap,q_cap):
 return max(a+bp+bq for a in range(6)for bp in range(4)for bq in range(4)if a+bp<=p_cap and bq<=q_cap and bp+bq<=3)
check(79,[maximum(4,4),maximum(5,4),maximum(4,5)],[7,8,7],'Optimasi kecocokan makanan, tambahan P atau Q tidak setara')
check(80,[6+4+2,6+4+2+6],[12,18],'Jumlah organisme versus cangkang kosong yang masih terlihat')
starts=[t for t in range(15)if t>2 and t<=5];finishes=[t for t in range(15)if t>8 and t<=10]
lens=[b-a for a in starts for b in finishes]
check(81,[min(lens),max(lens)],[4,7],'Batas durasi pupa dari empat cuplikan status diskret')
check(82,[24//3*2,(24//3*2)//4*3,24//4*3,(24//4*3)//3*2],[16,12,18,12],'Dua jalur keberhasilan tahap dengan hasil akhir sama')
check(83,[max(0,n-c)for n,c in zip((7,5,12),(8,6,10))],[0,0,2],'Defisit sumber daya pada tiap kebutuhan tahap, tidak saling menggantikan')
contra={0,1};errors=[set(c)for k in (0,1)for c in combinations(range(3),k)]
check(84,min(len(contra-e)for e in errors),1,'Satu pasangan boleh keliru, paling sedikit satu contoh lawan tetap benar')
a=[2,2,8,8];b=[2,5,5,8]
check(85,[[len(a),sum(a),min(a),max(a)],[len(b),sum(b),min(b),max(b)],sum(x<3 for x in a),sum(x<3 for x in b)],[[4,20,2,8],[4,20,2,8],2,1],'Ringkasan sama tidak menentukan seluruh sebaran tinggi')
initial={f'T{i}'for i in range(1,7)}|{f'G{i}'for i in range(1,7)}
first={f'T{i}'for i in range(1,6)}|{'G1','G2'};second={'T1','G1','G2'}
check(86,[second<=first<=initial,sum(x[0]=='T'for x in first)>sum(x[0]=='G'for x in first),sum(x[0]=='T'for x in second)<sum(x[0]=='G'for x in second)],[True,True,True],'Identitas/corak tetap, penyusutan kelompok dapat mengubah perbandingan')
old={'Q1','Q2','Q3'};new={'Q1','Q2','Q4'}
check(87,[len(old&new),sorted(old-new),sorted(new-old)],[2,['Q3'],['Q4']],'Batas perubahan individu yang punya pasangan ukuran awal-akhir')
morning=set(range(8));afternoon=set(range(5))|{8,9,10}
check(88,[len(morning),len(afternoon),len(morning&afternoon),len(morning|afternoon)],[8,8,5,11],'Tumpang tindih daftar observasi berbeda dari total hadir pada satu saat')
flow=[(x,y)for x,y in product(range(11),range(5))if 10-x==7 and 4+x-y==5 and y==2]
check(89,flow,[(3,2)],'Rekonstruksi aliran masuk dan keluar tahap dari perubahan bersih')
intervals={gap:all(any(s<=v<s+3 for v in range(0,13,gap))for s in range(1,10))for gap in (2,3,4,6)}
check(90,intervals,{2:True,3:True,4:False,6:False},'Jaminan kunjungan: akhir pupa bersifat batas tidak termasuk')
check(91,[2<4,5>4,5-2,4-4],[True,True,3,0],'Perubahan perbandingan menurut keadaan dan data kelompok C yang belum ada')
histories=[{'hatch':5,'adult':5},{'hatch':10,'adult':5}]
check(92,[len({h['adult']for h in histories}),len({h['hatch']for h in histories})],[1,2],'Dua riwayat berakhir sama tetapi dapat dibedakan oleh hitungan menetas')
q3=[]
for increments in product(range(5),repeat=4):
 heights=[2]
 for d in increments:heights.append(heights[-1]+d)
 if heights[2]==3 and heights[4]==10:q3.append(heights[3])
check(93,sorted(set(q3)),[6,7],'Enumerasi seluruh pertambahan harian bulat0..4 untuk data Q')
transitions=[x for x in range(8)if 5+2-x==4 and 3+x==6]
check(94,[transitions,(4+6)-(5+3)],[[3],2],'Pertumbuhan melintasi kategori versus individu baru masuk')
plans={'P':((2,5,3),5),'Q':((3,3,3),4),'R':((3,4,2),6)}
check(95,max((n,k)for k,(d,n)in plans.items()if sum(d)<=9),(6,'R'),'Saring durasi selesai sebelum optimasi jumlah akhir')
assign=[list(p)for p in permutations((4,6,7))if all(p[i]-s in (2,3)for i,s in enumerate((2,3,4)))]
check(96,assign,[[4,6,7]],'Pencocokan satu-satu tinggi akhir dengan batas pertambahan')
options=[(54,55,45,54),(45,64,54,54),(50,54,45,54),(54,55,54,55)]
def valid_counter(v):
 ps,pe,qs,qe=v
 return 45<=ps<=54 and 55<=pe<=64 and 45<=qs<=qe<=54 and qe-qs>pe-ps
check(97,[valid_counter(v)for v in options],[True,False,False,False],'Verifikasi seluruh sel pembulatan, monoton, dan contoh lawan klaim')
truth=[3,12-3-4-2,4,2];report=[3,4,3,2]
check(98,[truth,sum(a!=b for a,b in zip(truth,report))],[[3,3,4,2],2],'Dua kesalahan kategori dapat saling menutupi pada jumlah total')
eaters=set(range(5));visible={0,1,2,5};known=eaters|visible; pupa={6,7}
unknown=9-len(known|pupa)
possible_counts=[(len(known)+x,len(pupa)+unknown-x)for x in range(unknown+1)]
check(99,[len(known),len(pupa),unknown,possible_counts],[6,2,1,[(6,3),(7,2)]],'Gabungkan bukti ulat tanpa menggandakan individu, satu status tersisa')
check(100,[sum((2,3,2)),sum((2,3,2))+1+sum((2,3,2))],[7,15],'Dua generasi dengan jeda sebelum telur generasi berikut dihasilkan')
print(json.dumps({'model_checks':len(checks),'butir_berbeda':len({x['soal']for x in checks}),'catatan':'Model mencakup aritmetika/logika yang tertera, tidak menggantikan pembacaan fakta hidup, bahasa, semua opsi, dan keselamatan. Fakta variasi dan makna setiap opsi tetap ditelaah semantik melalui sumber dan pembacaan.','hasil':checks},ensure_ascii=False,default=str))
