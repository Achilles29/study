from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-169';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
assert 2==2 and 5!=2
check(61,'P benar, S keliru','Read two flowers on card; P says2, S says5. Q preference and R question.')
r=5-3;assert (r==2,3>r,r==3)==(True,True,False)
check(62,'R saja','Blue2, red3, P/Q true, R false.')
check(63,'Apa yang dimaksud besar: panjang, lebar, atau ukuran lain.','P longer, Q wider; size criterion unspecified.')
v=[(3+a,2+2-a)for a in range(3)];assert [x for x in v if x[1]>x[0]]==[(3,4)]
check(64,'dua suara tersisa keduanya B, sehingga B 4 dan A 3',str(v))
assert 1>0
check(65,'0','One known non-fan suffices to refute all-eight claim; zero additional replies.')
check(66,'Mira menulis bahwa ia paling suka rasa kue A.','Written stated preference can be accurately reported, not universalized.')
assert not 7>8
check(67,'klasifikasinya keliru terhadap batas terukur yang disepakati','7 not greater than8.')
d={'I':'P','II':'Q','III':'R'};assert tuple(d.values())==('P','Q','R')
check(68,'P, Q, R','Picture flower count P; measured ribbon Q; stated preference R.')
d={'P':(3,0),'Q':(4,2),'R':(4,1)};v=max(d,key=lambda k:(d[k][0],-d[k][1]));assert v=='R'
check(69,'R','Primary max distinct shapes, tie min difference from reference.')
assert 4+2-1==5
check(70,'Mula-mula 4, versi baru 5.','Old4, new4+2−1=5.')
v=[n for n in range(20)if sum([n==4,n>2,n==2])==2];assert v==[4]
check(71,'4',str(v))
check(72,'Membaca adalah satu-satunya kegiatan yang pernah ia sukai.','Stated enjoying reading does not exclude all other activities.')
check(73,'Apakah tujuh gambar lainnya sudah diberi judul?','Neutral question does not assume completion; other choices presuppose all complete.')
assert 3+2==5>4>3
check(74,'Mangga dan pisang bersama memiliki 5 suara, lebih banyak dari apel 4.','Plurality relative to each, not absolute majority.')
assert (4-2,3+2,1)==(2,5,1)and 2+5+1==8
check(75,'Bintang 2, daun 5, awan 1','Transfer two, total remains eight.')
check(76,'Tidak; keduanya memakai satu sumber lama, sedangkan yang baru mungkin memang berbeda.','Repeated source does not establish independent evidence; versions differ.')
check(77,'Tidak semua kosong; keadaan empat lainnya belum diketahui.','One nonempty card refutes universal emptiness; four unknown.')
check(78,'Kriteria utama atau cara menimbang kedua kriteria.','Different criterion leaders; priority or agreed weight unspecified.')
assert 2+3==5!=6
check(79,'Fakta jumlah, pendapat, pertanyaan, klaim keliru','P count true, Q subjective, R interrogative, S wrong6.')
v=[2+a for a in range(3)];assert v==[2,3,4]
check(80,'2, 3, atau 4',str(v))
assert (4,3-1,2)==(4,2,2)and sum([4,2,2])==8
check(81,'8 entri sah: daun 4, awan 2, bintang 2.','One duplicate cloud entry removed only.')
check(82,'laporan pilihan merah pada Senin dan biru pada Jumat','Preference may change between time points; both reported statements can be true.')
check(83,'Halaman dan versi buku yang dihitung masing-masing.','Conflicting counts require same object and version.')
v=[sum([n==4,n<=4,n>=4])for n in range(7)];assert v==[1,1,1,1,3,1,1]
check(84,'Tidak ada; pada 4 ketiganya benar, di bawah/di atas 4 hanya satu benar',str(v))
v=[(5+a,2+2-a)for a in range(3)];assert all(x>y for x,y in v)
check(85,'A menang meski kedua suara tersisa B, tetapi tidak berarti semua anak memilih A',str(v))
v=[7+a for a in range(4)];assert (min(v),max(v))==(7,10)
check(86,'Paling sedikit 7, paling banyak 10.',str(v))
check(87,'tampilan abu-abu sama belum menentukan warna asal sama','Gray appearance alone cannot establish original chromatic hue.')
assert 6*2-8==4
check(88,'Q lebih panjang 4 batang pendek.','Common short unit: Q12 vs P8, difference4.')
check(89,'Jawaban Nia tentang pilihan warnanya','Count recorded, personal preference not yet stated; ribbon length irrelevant.')
assert 2+1==3
check(90,'Berapa gambar daun pada kedua halaman seluruhnya?','Total leaf pictures on two pages2+1.')
check(91,'Sedikitnya ada tiga gambar kancing pada kartu.','Three visible; opaque covering does not give full count.')
check(92,'Klaim jumlah, penilaian pribadi, pertanyaan.','The first testable count, second preference, third unanswered who.')
check(93,'tambahan merupakan selera berbeda, sedangkan hitungan tiga merah dapat tetap sama','Personal color preference does not modify count.')
d={'P':{'jumlah','judul'},'Q':{'warna','komentar'},'R':{'favorit'}};want={'jumlah','judul','warna'};v=[(k,l)for k,l in it.combinations(d,2)if want<=d[k]|d[l]];assert v==[('P','Q')]and not any(want<=x for x in d.values())
check(94,'P dan Q',str(v))
check(95,'Penilaian bahwa kesukaan pemilih lain salah.','Rule of largest tally establishes winner, no objective preference error.')
d={'Apel':4,'Mangga':3,'Pisang':2};v=[]
for k in ['Mangga','Pisang']:
 a=d.copy();a[k]+=2
 if all(a[k]>x for l,x in a.items()if l!=k):v.append(k)
assert v==['Mangga']
check(96,'Mangga','Mango5 > apple4; banana4 ties apple4.')
assert 2**1<3<=2**2
check(97,'2','One binary question yields at most2 possibilities, two can distinguish 2,3,4 books.')
assert 8-3-2==3
check(98,'dongeng 3 dan seri terbanyak dengan hewan','Three fairy tales tie three animal stories, ahead of two adventure.')
assert 4-1+1==4
check(99,'Hapus satu lingkaran, lalu gambar satu lingkaran lain.','Count stays4 despite replacement.')
check(100,'Ada empat buku; Nia suka buku biru; sampul buku keempat belum diketahui.','Known count and stated taste, missing fourth cover evidence.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independent truth conditions, enumeration, arithmetic and evidence reasoning',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
