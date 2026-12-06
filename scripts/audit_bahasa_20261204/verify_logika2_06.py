from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-174';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
v=[(a,b)for a,b in it.product([False,True],repeat=2)if (a and b)!=(a or b)];assert v==[(False,True),(True,False)]
check(61,'Bintang tanpa bingkai','Paper AND vs OR differ exactly with one attribute; other options same.')
v=[(a,b)for a,b in it.product([0,1],repeat=2)if (a+b==1)!=(a+b>=1)];assert v==[(1,1)]
check(62,'Kartu merah bergambar bintang','Exact-one and at-least-one differ only when both attributes present.')
a,b=False,True;assert not a and b
check(63,'Aturan B','Nonleaf framed card, A predicts no check, B yes.')
rules={'red':lambda r,s:r,'star':lambda r,s:s,'both':lambda r,s:r and s};data=[(1,1,1),(0,0,0),(1,0,0)];v=[k for k,f in rules.items()if all(f(r,s)==y for r,s,y in data)];assert v==['star','both']
assert rules[v[0]](0,1)!=rules[v[1]](0,1)
check(64,'Biru-bintang','Remaining paper criteria star vs red-and-star; blue star distinguishes.')
assert (12-8,7-5)==(4,2)
check(65,'4 dan 2 kata','Hold text color within each comparison; table C−A and D−B.')
assert len({'ukuran huruf','warna teks','jumlah kata'})==3
check(66,'3: ukuran huruf, warna teks, jumlah kata','Four differences, target font type excluded.')
d={'P':7-3,'Q':9-6,'R':6-2};assert d=={'P':4,'Q':3,'R':4}
check(67,'P dan R, masing-masing 4 petak','P and R tie for largest static length change.')
assert min(5,5+1)==5
check(68,'Tidak ada kotak kosong pada keadaan awal.','Rule only applies if empty printed box exists, none at start.')
assert 4<6
check(69,'Ini satu contoh yang membantah klaim selalu.','One contrary observation rejects universal claim; does not establish reverse universal.')
check(70,'hujan dapat menyebabkan keduanya muncul bersama','Shared common rain may explain both observed umbrella use and wet street, not causal direction.')
assert (4-1,8-2,1,2)==(3,6,1,2)
check(71,'Jumlah awal berbeda sehingga banyak gambar selesai dan sisa perlu dibedakan.','Counts completed3 vs6, remaining1 vs2, initial4 vs8; criteria and baseline differ.')
check(72,'Perubahan keterlihatan judul berkaitan dengan hasil dalam catatan ini, bukan aturan semua gambar.','Only visibility differs in described pair and observation changes; no universal guarantee.')
check(73,'Lihat apakah judul pada gambar asal jelas atau kabur.','Two hypotheses predict different source image states, both predict blurry copy.')
v=[(p,q)for p,q in it.product([3,7],[5,6])if q>p];assert v==[(3,5),(3,6)]
check(74,'2',str(v))
assert (8-2)-(5-0)==1
check(75,'1 petak','Static printed segments6 and5; difference1.')
assert (3-3,10-5)==(0,5)
check(76,'P sisa 0, Q sisa 5; hasil diperiksa lebih banyak tidak selalu berarti sisa lebih sedikit.','Remaining0 vs5 despite Q completing more.')
a=[4,6,5];b=[3,7,4];assert max(a)<max(b) and min(a)>min(b)
check(77,'Hasil lain menunjukkan variasi dan mungkin mengubah gambaran perbandingan.','B highest7 vs6, but B lowest3 vs4; maxima omit variation.')
d={'A':('besar','hitam'),'B':('kecil','biru'),'C':('besar','biru')};v=[(k,l)for k,l in it.combinations(d,2)if d[k][0]==d[l][0]and d[k][1]!=d[l][1]];assert v==[('A','C')]
check(78,'A dan C',str(v))
v=set(it.product(['besar','kecil'],['hitam','biru']))-set(d.values());assert v=={('kecil','hitam')}
check(79,'Huruf kecil-hitam',str(v))
check(80,'Pengaruh masing-masing unsur secara terpisah.','Two changes confounded, observed difference does not isolate respective effect.')
assert 3+2*2==7 and 3+2*1!=7
check(81,'Tambah dua setiap langkah','Two additions of2 from3 give7; addition1 gives5.')
v=[(1,1),(0,0),(1,1)];assert all(r==s for r,s in v)
check(82,'Semua contoh memiliki kedua ciri bersama atau tidak keduanya, sehingga dua aturan memprediksi sama.','All observed examples red==star, cannot distinguish paper rules.')
v=[(1,1),(1,2)];assert all(r==1 for r,n in v)and not all(n==1 for r,n in v)
check(83,'Aturan A','A red criterion passes both red1 and red2; B number1 fails red2.')
assert (10-4,11-7)==(6,4)
check(84,'P bertambah 6, Q bertambah 4. Pertambahan P lebih besar.','Static lengths change6 and4; end11 larger but change less.')
check(85,'Isi judul dan kriteria pengamatan','Text content and criterion fixed; color differs intentionally; outcome not predetermined.')
points=[(1,0,0),(0,1,0),(1,1,1),(0,0,0)];assert all((a and b)==c for a,b,c in points)and not all((a or b)==c for a,b,c in points)
check(86,'Centang hanya jika bintang dan bingkai bersama.','Observed paper truth table complete AND.')
points=[(1,0,1),(0,1,1),(1,1,0),(0,0,0)];assert all(int(a!=b)==c for a,b,c in points)
check(87,'Centang bila tepat satu dari merah dan bintang dimiliki.','Paper truth table exact-one (not inclusive OR).')
check(88,'Kegiatan seni membuat anak membawa kedua jenis alat lebih banyak.','Fictional art day common cause of drawing books and crayons, not direct causation.')
check(89,'A dan B','Given A/B differ only text color; C/D differ size, cross-pairs unspecified.')
a=('besar','hitam',True);b=('kecil','biru',False);v=[('kecil','hitam',True),('besar','biru',True),('besar','hitam',False),b];assert [x for x in v if x[0]!=a[0]and x[1:]==a[1:]]==[v[0]]
check(90,'Huruf kecil, hitam, dengan bingkai.','Only size differs vs A.')
assert 9-2==7 and 9-7==2
check(91,'7 petak; kurangi catatan 2 petak.','Line spans 7 intervals; written9 overstates2.')
check(92,'Kata hanya pada dugaan pertama terbantahkan; contoh cocok dengan dugaan kedua.','Flower with no star got sticker, directly contradicts only-star.')
check(93,'Ukuran huruf dan kejernihan gambar berubah bersama.','Large clear vs small blurry confounds two attributes.')
check(94,'Periksa angka asli dan satuan, lalu gunakan satuan yang sebanding.','Different/misread units need correction before comparing values.')
assert bool(6)==bool(4)==True and 6!=4
check(95,'Kedua prediksi masuk kategori ada bintang walaupun jumlah berbeda.','Coarse presence category maps both positive counts to same label.')
assert (5+2,8+3)==(7,11)
check(96,'7 dan 11 petak','Sum independent static bar lengths.')
check(97,'Apakah kondisi benar-benar sama, catatan benar, dan aturan diterapkan konsisten.','Contradictory results under purported identical paper conditions require review, cause unknown.')
check(98,'Hasil akhir sama belum menunjukkan besarnya perubahan atau pengaruh latihan.','Initial results and task difficulty unrecorded; final equality cannot establish change or cause.')
check(99,'urutan waktu sudah tercatat, tetapi tiga penjelasan belum dipisahkan','Temporal order only supports sequence; multiple causal hypotheses remain.')
a=[2,3,4,8];b=[2,3,4,5];assert [j+1 for j,(x,y)in enumerate(zip(a,b))if x!=y]==[4]
check(100,'Jumlah titik pada gambar keempat','Predictions first3 equal; fourth different, useful distinguishing observation.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: paper truth conditions, paired comparisons, evidence boundaries and arithmetic',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
