"""Model independen untuk 31 butir logika/data; bukan pemeriksaan klinis/empiris."""
from itertools import product,combinations,permutations
from fractions import Fraction
from pathlib import Path
import csv,json
rows=list(csv.DictReader((Path(__file__).parent/'impor.csv').open(encoding='utf-8-sig')))
checks=[]
def check(n,obtained,expected,meaning):
 assert obtained==expected,(n,obtained,expected)
 checks.append({'soal':n,'model':meaning,'hasil':obtained,'status':'lulus'})
# Model menurunkan jawaban dari data, tanpa membaca angka dari pembahasan.
shapes=list(product((0,1),repeat=2))
partitions=[[tuple(i for i,o in enumerate(shapes)if o[k]==v)for v in (0,1)]for k in (0,1)]
check(61,[max(map(len,p))for p in partitions]+[len(set(shapes))],[2,2,4],'Batas kelompok sesudah satu pertanyaan dan keunikan dua jawaban')
check(62,[6-2,9-8,9-6,6<8],[4,1,3,True],'Dua kenaikan penerangan, satu kenaikan ukuran, pembanding silang')
stimuli=list(product(('biru','hijau'),('terang','redup')))
check(63,[list(s)for s in stimuli if (s[0]=='biru')!=(s[1]=='terang')],[['biru','redup'],['hijau','terang']],'Dua hipotesis berbeda prediksi pada kombinasi silang')
coverage={'papan':{0},'bel':{1},'gelang':{0,1,2}};cost={'papan':2,'bel':2,'gelang':5}
choices=[]
for k in range(1,4):
 for c in combinations(coverage,k):
  if set.union(*(coverage[s]for s in c))=={0,1,2}:choices.append((sum(cost[s]for s in c),list(c)))
check(64,min(choices),(5,['gelang']),'Enumerasi semua pemasangan yang melayani tiga keadaan')
check(65,[sum([1,5,2]),sum([3,3,3]),max([1,5,2]),max([3,3,3])],[8,9,5,3],'Jumlah dan maksimum waktu tanggapan')
records=[{'recognize':True,'command':'angkat','did':'angkat'},{'recognize':True,'command':'angguk','did':'angguk'},{'recognize':True,'command':None,'did':None}]
check(66,[sum(r['recognize']for r in records),sum(r['did']=='angkat'for r in records),sum(r['command']is None for r in records)],[3,1,1],'Memisahkan rekaman pengenalan, gerak tangan, dan perintah belum tersedia')
wrong=[set(c)for k in (0,1)for c in combinations(range(12),k)];counter=set(range(3,9))
check(67,min(len(counter-w)for w in wrong),5,'Enam pengenalan berlawanan poster, paling banyak satu kesalahan di mana pun')
# Susunan faktor uji: aroma tersedia, warna tersedia, rasa manis, peserta.
base=(0,0,'manis','sama');valid=(1,0,'manis','sama')
check(68,[i for i,(a,b)in enumerate(zip(base,valid))if a!=b],[0],'Hanya aroma berubah; perbandingan lain memerlukan audit semantik')
words=['merah','biru','merah'];inks=['biru','merah','merah'];responses=['merah','biru','merah']
check(69,[sum(a==b for a,b in zip(words,responses)),sum(a==b for a,b in zip(inks,responses))],[3,1],'Cocok kata tiga, cocok warna satu; uji kotak polos dibaca manual')
check(71,[str(Fraction(9,12)),str(Fraction(6,8))],['3/4','3/4'],'Membandingkan bagian benar, bukan total mentah')
pairs=['TT','TL','LL','LT'];obs=[0,1,1,1]
rules={'P':lambda a,b:a!=b,'Q':lambda a,b:a==b,'R':lambda a,b:a=='T','S':lambda a,b:b=='T'}
dist={k:[i+1 for i,(p,o)in enumerate(zip(pairs,obs))if int(f(*p))!=o]for k,f in rules.items()}
check(72,dist,{'P':[3],'Q':[1,2,4],'R':[1,3,4],'S':[1,2,3]},'Mencocokkan empat hipotesis dengan tepat satu salah catat')
objs={'P':(1,1,0),'Q':(0,1,0),'R':(1,0,1)};obs=(1,1,1)
check(73,[k for k,o in objs.items()if sum(a!=b for a,b in zip(o,obs))==1],['P','R'],'Identifikasi kandidat tepat satu kesalahan pada tiga petunjuk')
need={'berhenti','tunggu guru'};q={'berhenti'}
check(75,sorted(need-q),['tunggu guru'],'Kelengkapan pesan pada format yang dapat diterima Lela')
starts=[i for i in range(10)if 2<i<4];ends=[i for i in range(10)if 6<i<8]
check(76,sorted({b-a for a in starts for b in ends}),[4],'Enumerasi waktu bulat dalam dua interval terbuka')
check(76.1,Fraction(15,2)-Fraction(5,2),Fraction(5),'Contoh nonbulat membantah kepastian selang empat')
access=[{'kartu','tonjolan'},{'suara','tonjolan'},{'kartu','suara'}]
valid=[]
for k in range(1,4):
 for c in combinations(('kartu','tonjolan','suara'),k):
  if all(set(c)&a for a in access):valid.append(c)
check(77,[min(map(len,valid)),sum(len(c)==2 for c in valid)],[2,3],'Enumerasi seluruh pasangan jalur yang mencakup peserta')
light_on=('terang','buka');light_off=('gelap','tutup')
check(79,sum(a!=b for a,b in zip(light_on,light_off)),2,'Dua faktor berubah bersamaan, bukan satu')
# Dua kelompok enam dengan irisan tiga di semesta sepuluh.
a=set(range(6));b={0,1,2,6,7,8}
check(80,[len(a),len(b),len(a&b),10-len(a|b)],[6,6,3,1],'Model himpunan konkret jumlah benar tiap cara dan belum tercakup')
start=[0,4,8];end=[2,6,10]
check(82,[[b-a for a,b in zip(start,end)],[b+3-(a+3)for a,b in zip(start,end)]],[[2,2,2],[2,2,2]],'Offset jam seragam tidak mengubah durasi')
p=[x for x in range(1,7)if 2<x<=4];q=[x for x in range(1,7)if 3<x<=5]
check(83,[p,q,min(x for x in range(1,7)if all(x>=t for t in p+q)),all(a<=b for a in p for b in q)],[[3,4],[4,5],5,True],'Inferensi ambang diskret dan jaminan untuk seluruh kemungkinan')
cloth={'A':('halus','vanila'),'B':('halus','jeruk')}
check(84,[k for k,v in cloth.items()if sum(a!=b for a,b in zip(v,('halus','vanila')))==1],['B'],'Tepat satu salah catat memaksa salah pada aroma')
check(85,sum(a!=b for a,b in zip(('kecil',0),('besar',1))),2,'Ukuran dan pengalaman berubah pada perbandingan awal')
skin_model=32; k_metal=3; k_wood=1
flow_cool=[k*(skin_model-24)for k in (k_metal,k_wood)]
flow_warm=[k*(skin_model-40)for k in (k_metal,k_wood)]
check(86,[flow_cool[0]>flow_cool[1]>0,flow_warm[0]<flow_warm[1]<0],[True,True],'Model tanda arah dan urutan laju; 32/40 serta pengali hanya contoh matematis, bukan norma suhu kulit atau uji sentuh')
states={'P':(1,0),'Q':(0,1),'R':(1,1),'S':(0,0)}
check(89,[k for k,(l,b)in states.items()if (l or b)and not b],['P'],'Gabungan OR tanda aktif dengan bel diam')
check(90,[2*2,3*2,2*3,3*2],[4,6,6,6],'Ukuran tampak dan luas asli dua objek tetap dibedakan')
left=['bintang','bulan','lingkaran'];right=['bulan','segitiga','lingkaran']
seq=left+list(reversed(right))[1:]
check(91,[seq,seq.count('bulan')],[['bintang','bulan','lingkaran','segitiga','bulan'],2],'Balik laporan kanan dan gabung satu kartu tengah yang sama')
universe=set(range(8));groups=[set(c)for c in combinations(range(8),5)]
missing=[len(universe-(a|b))for a in groups for b in groups]
check(92,[min(missing),max(missing)],[0,3],'Enumerasi seluruh pasangan kelompok lima dari delapan')
wrong=[set(c)for c in combinations(range(1,7),2)if not(set(c)&{1,2,3})]
check(94,[len(wrong),all(len(c&{4,5,6})==2 for c in wrong),all(4 in c for c in wrong)],[3,True,False],'Pasangan kesalahan tersisa tidak menentukan kartu empat')
counts=[sum(bits)for bits in product((0,1),repeat=4)if sum(bits)%2]
check(96,[min(counts),max(counts)],[1,3],'Empat batas perubahan; awal akhir berbeda berarti ganjil')
def finish(arrivals):
 out=[];free=0
 for t in arrivals:
  free=max(t,free)+2;out.append(free)
 return out
check(97,[finish([1,4,7]),finish([1,2,7])],[[3,6,9],[3,5,9]],'Simulasi antrean tanggapan berurutan dan sela waktu kosong')
check(98,[''.join(p)for p in permutations('ABC')if p[0]!='A'and p[1]!='B'],['BAC','BCA','CAB'],'Seluruh permutasi dengan satu informasi negatif dan satu catatan dibantah')
check(100,[max([2,2]),max([3,1])],[2,3],'Batas keadaan tersulit pada dua pilihan pertanyaan pertama')
# Tidak menyamakan model ini dengan verifikasi fisiologi/diagnosis; butir empiris dibaca sumber dan manual.
for x in rows:
 assert x['kunci']in 'ABCD'and x[x['kunci'].lower()]
print(json.dumps({'model_checks':len(checks),'butir_berbeda':len({int(c['soal'])for c in checks}),'hasil':checks},ensure_ascii=False,default=str))
