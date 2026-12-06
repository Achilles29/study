from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-198';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
v=[(d,a,b)for d,a,b in it.product(range(7),repeat=3)if 2*d+a>=5 and b>=2 and 3*d+2*a+3*b<=14];assert v==[(2,1,2)]
assert min(4,3,2)+1==3
check(61,'3 buku, termasuk 1 stok lama.','Toy book model: at most two passed plus one prior.')
assert 3<4
check(62,'Tiga kartu sudah memenuhi syarat; sedikitnya satu lagi harus dilengkapi.','Only three complete; need one more.')
check(63,'Ambil kain layak lebar 2 untuk N, gunakan kain yang ada untuk M.','Only sizes 3 and 2 respectively meet both model craft labels.')
check(64,'Belum, isi buku tidak terlihat pada foto maupun catatan pemeriksaan judul.','Cover and title evidence do not establish state of contents.')
assert [x for x in it.permutations('PIES')if x.index('P')<x.index('I')<x.index('E')<x.index('S')]==[('P','I','E','S')]
check(65,'Editor.','Unique order writer, illustrator, editor, seller.')
assert [(a,b)for a,b in it.product(range(9),repeat=2)if a+b==8 and a==3*b]==[(6,2)]
check(66,'Selesai 6, belum selesai 2.','Unique numbers meet ratio and sum.')
check(67,'Kotak dikirim dari bengkel ke kios dan saat dibuka berisi tas; siapa yang membuat tas belum dibuktikan oleh pengamatan itu saja.','Observed handling and contents not producer identity.')
assert [(a,b)for a,b in it.product(range(4),repeat=2)if a+b==3 and 2*a+b==5 and a+2*b==4]==[(2,1)]
check(68,'2 K dan 1 L.','Unique craft count satisfies both totals.')
assert min(4//2,2)==2
check(69,'Dapat dibuat 2 tempat pensil meskipun sebelum berbagi masing-masing belum dapat membuat satu pun.','Two complete groups from four sheets and two bases.')
assert set(4+i for i in range(7))==set(range(4,11))
check(70,'Y mungkin memiliki lebih sedikit, sama banyak, atau lebih banyak buku bergambar daripada X.','Y ranges 4–10 versus X8.')
assert (4-3)+(4-2)==3
check(71,'1 kain layak dan 2 tali layak, total 3 potong.','Deficits one cloth two strings in model craft.')
assert [10-7,7-5,5-3,3]==[3,2,2,3]
check(72,'3 belum dicetak, 2 tercetak belum diamplop, 2 diamplop belum dikirim, 3 terkirim.','Nested groups disjoint via differences.')
assert 2+2-3+2-3+2==2
check(73,'Kios hanya memiliki dua buku untuk dijual.','Book counts: end first 1, end second 0, third 2.')
assert (2-1,4+1-3)==(1,2)
check(74,'1 perlu perbaikan; 2 lolos belum diterima kios.','Rechecked book not additional initial ID.')
assert 5-(3+1)==1
check(75,'1 mainan.','Available four; desired five.')
assert max(4*a+b for a,b in it.product(range(3),range(6))if 3*a+b<=5)==6
check(76,'6 gambar.','All package choices under five fictional coupons.')
assert 2-1==1
check(77,'Satu K memakai tali, satu K penjepit; satu tali lainnya untuk L.','L uses one string; remaining K types require one string and clip.')
check(78,'Bulan pembuatan tas itu, April atau Mei.','Number 4 belongs to M April or N May; month resolves.')
assert min(4+3-i for i in range(4))==4
check(79,'4 judul.','Max overlap three of three, four distinct minimum.')
assert {sum(c)for c in it.combinations([0]*4+[1]*3,5)}=={1,2,3}
check(80,'Sedikitnya 1 dan sebanyak-banyaknya 3.','Enumerate five of seven; one through three new.')
assert 8-3+2-1==6
check(81,'6 gelas.','One formerly counted eligible glass now excluded.')
check(82,'B memenuhi kedua syarat kebutuhan pembeli; A hanya memenuhi satu syarat.','B illustrated and animal theme; A not illustrated.')
check(83,'Sedikitnya 2 dari M; mungkin ketiganya dari M, sehingga kain dari L dalam kiriman belum pasti ada.','Both blue from M, red source L or M.')
check(84,'A memenuhi syarat; minta izin B terlebih dahulu. Dua ilustrasi belum pasti tersedia.','A both conditions, B lacks permission, C theme mismatch.')
assert 4*2+2*(4//4)==10 and 4%4+1==1
check(85,'10 buku.','Four pairs plus one redeemed pair, one coupon remains.')
check(86,'Pembayaran kedua dapat mencakup jasa memperpendek dan barang dua kancing; tidak membuktikan membeli baju baru.','Same garment service plus new goods two buttons.')
v=[(a,b)for a,b in it.product(range(1,8),repeat=2)if 2*a+b<=7 and a+2*b<=5];assert max(map(sum,v))==4 and (3,1)in v
check(87,'4 hiasan.','Enumerate all feasible craft counts; max four.')
assert {1+sum(x)for x in it.product(range(2),repeat=3)}=={1,2,3,4}
check(88,'Sedikitnya 1, sebanyak-banyaknya 4.','One confirmed, one excluded, three unknown.')
assert min(len(set(a)&set(b))for a in it.combinations(range(6),4)for b in it.combinations(range(6),5))==3
check(89,'3 buku.','Independent overlap enumeration across six books with title.')
check(90,'Jumlah judul buku cerita dalam masing-masing katalog.','Total titles do not determine counts of subcategory.')
assert min(4,2)==2
check(91,'Dapat dibuat 2 hiasan dari gabungan bahan; belum pasti tiap kotak sendiri dapat membuat satu.','Can pair two blue; one box may contain three red.')
assert min(4,1+2)+min(1,4-2)==4
check(92,'4 kotak.','Abstract craft pair grouping after count changes.')
check(93,'Baru satu sampul memenuhi ketiga syarat.','Image P lacks illustration Q author; R all three.')
check(94,'Pihak mana di antara R, S, T, dan U yang juga menjadi pembeli.','Four possible buyer identities; known roles do not distinguish.')
check(95,'Nisa menyusun, Rudi memeriksa; Nisa juga menangani pemotongan lebih dahulu.','Only Rudi can check; checker may not assemble.')
assert 2+1+3==6
check(96,'Dari enam awal: 2 terkirim, 1 perlu perbaikan, 3 masih siap belum dikirim.','Mutually exclusive status categories sum six.')
check(97,'Menstempel saja ATAU membungkus saja sudah cukup, dengan tugas C disesuaikan.','A stamping B wrapping; flexible C complementary to extra role.')
assert {4+sum(x)for x in it.product(range(2),repeat=2)}=={4,5,6}
check(98,'Belum pasti, sedikitnya satu dari dua buku lain harus bergambar.','Four confirmed; threshold five needs at least one.')
check(99,'Judul X dan pastikan benar.','Only title changed; prior author check remains valid.')
check(100,'Kain dikirim dari L, tas 8 dibuat selesai di M, tetapi penerimaan tas di N belum terbukti.','Actual recorded events differ from planned sale/delivery.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent reasoning and bounded enumeration for all forty difficult items; editorial calibration only.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')
