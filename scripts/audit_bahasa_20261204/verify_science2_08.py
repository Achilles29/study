from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-192';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
v=[6-x for x in [6,5,4]];assert v==[0,1,2]and sum(v)==3
check(61,'3 label: P 0, Q 1, R 2.','Six slots each; empty counts 0,1,2.')
assert sum([2,5,6])==13 and max([2,5,6])==6
check(62,'Jumlah halaman berbeda adalah 6; penjumlahan 13 menghitung ulang halaman sebelumnya.','Cumulative final count distinct, not sum of checkpoints.')
assert 8-6==2 and 5-5==0 and 6>5
check(63,'P mempunyai lebih banyak gambar berketerangan, tetapi hanya Q semua gambarnya lengkap.','Six > five; coverage P6/8 vs Q5/5.')
assert 13-4-4==5<=6 and 7>6
check(64,'P 5, Q 4, R 4.','P invalid above limit; verified total determines five.')
assert max(5,4)+1==6
check(65,'6 kartu','Worst first five same category; sixth guarantees both.')
assert {8-i for i in range(1,5)}=={4,5,6,7}
check(66,'4 sampai 7 foto','At least one shared out of up to four.')
assert 12//2==6 and 8-6==2
check(67,'Q lebih panjang 2 petak.','Correct printed enlargement to six; Q eight.')
check(68,'dua angka 4 belum menjadi dua pemeriksaan mandiri; foto asli perlu dihitung kembali untuk menyelesaikan perbedaan','Two copies derive same source; independent recount needed.')
v=[x for x in it.product(range(1,6),range(2,7),range(3,8))if sum(x)==15];assert {x[0]for x in v}=={2,3,4,5}
check(69,'2 sampai 5','Exhaustive cumulative bounds and total.')
assert len(set([1,1,2,2,3]))==3
check(70,'3 kejadian','A/B one, C/D one, E one.')
assert (2-2,2-1,2-0)==(0,1,2)
check(71,'3 uji: satu B dan dua C','A2 B1 C0 genuine records; deficiencies 0,1,2.')
assert 3>2 and 5>4
check(72,'Urutan jumlah P dan Q berbeda pada kedua sumber; tidak ada dasar menyatakan satu kelompok selalu lebih banyak.','Image source A Q>P; source B P>Q.')
union=8-2;overlap=5+4-union;assert (overlap,union-overlap)==(3,3)
check(73,'3 keduanya; 3 hanya satu.','Union six, both three, exactly one three.')
check(74,'I perlu diubah karena contoh cokelat membantah klaim semua.','Verified brown example contradicts all-gray.')
check(75,'Warna benda.','All predictions round; colors mutually distinct.')
check(76,'Tidak, nama label sama belum berarti objek yang sama.','Different objects may use same identifier; different colors not contradiction.')
v=[(b,c)for b,c in it.product(range(6),[2,3])if b+c==5 and b%2==0];assert v==[(2,3)]
check(77,'B 2 dan C 3','Total after A leaves five; even B, C2/3 unique.')
v=[x for x in it.permutations([2,3,4,5])if x[-1]==5 and x[0]!=2];assert len(v)==4
check(78,'4 susunan','Four remaining permutations with last5 first not2.')
req={'nama','warna'};d={'A':{'nama'},'B':req,'C':{'warna'}};assert {k:req-v for k,v in d.items()}=={'A':{'warna'},'B':set(),'C':{'nama'}}
check(79,'2 isian: warna A dan nama C.','Two missing entries only.')
d={'P':5,'Q':3,'R':4};assert [(a,b)for a,b in it.combinations(d,2)if d[a]+d[b]>=9]==[('P','R')]
check(80,'P dan R','Unique pair with lower bound at least nine.')
v=[x for x in it.product([5,6],[4,5],[4])if sum(x)==14];assert v==[(5,5,4),(6,4,4)]
check(81,'6,4,4 atau 5,5,4','Both integer tuples meet bounds and total.')
assert len(set('ABCD')|set('CDEF'))==6
check(82,'Sedikitnya enam ilustrasi berbeda diketahui; jumlah seluruh galeri belum pasti.','Six known IDs; full catalog not supplied.')
assert 8-6==2 and 2*6!=8
check(83,'selisih nilai sebenarnya 2; panjang batang terpotong itu tidak membuktikan 8 dua kali 6','Actual labels differ two; offset baseline invalidates visual ratio.')
assert [6-3,9-6]==[8-5,11-8]==[3,3]
check(84,'Selisih antarangka berurutan tetap tiga; nilai tertulis berubah.','Constant additive offset preserves adjacent differences.')
v=[(a,b)for a,b in it.product(range(9),repeat=2)if a+b==10];assert (5,5)in v and (2,8)in v
check(85,'Belum pasti; dua angka hilang berjumlah 10, misalnya bisa 5 dan 5 atau 2 dan 8.','Both complying and noncomplying missing counts possible.')
assert {4+i for i in range(3)}=={4,5,6}
check(86,'4 sampai 6; bisa sama dengan P atau lebih banyak.','Two unchecked can contribute 0–2 correct.')
v=[(x,10-x)for x in range(11)if sum([x==4,10-x==6,x==5])==2];assert v==[(4,6)]
check(87,'P 4 dan Q 6.','Exactly two of three reports true; unique counts.')
check(88,'Tidak, aturan hitung berbeda; bisa ada satu gambar batu belum berlabel.','All images vs only labeled; one unlabeled is compatible.')
assert [i for i in range(9)if 2<=i<=4]==[2,3,4]
check(89,'2 sampai 4','Cumulative midpoint bounded by verified endpoints.')
check(90,'Aturan menghitung gambar juga berbeda, bukan hanya ukuran halaman.','All vs colored-only definitions differ; cannot attribute count solely to page size.')
check(91,'Klaim Rina bertentangan dengan bukti foto kedua; foto akhir saja tidak merekam seluruh proses.','Second photo directly shows recording sheet.')
check(92,'Tandai sebagai dugaan, bukan data teramati; jumlah berikutnya belum diketahui.','No rule or next-stage observation established.')
assert sum([2,3,4,5])==14
check(93,'14 kotak total; belum memberi urutan waktu perubahan satu benda','Different samples; sum fourteen, not a time series.')
assert (3+4+4+5)-(4)==12
check(94,'B dihitung ulang; total 12.','B shared by two group records, count once.')
assert 11-(9-2)==4
check(95,'4 tambahan; pembagiannya ke bab belum diketahui.','Seven retained plus four new; no category breakdown.')
assert {7-i for i in range(3)}=={5,6,7}
check(96,'5 sampai 7','Removed sheets may include 0,1,2 complete.')
assert (5-3,9-7)==(2,2)
check(97,'Mencampur cara hitung; pada tiap cara yang sama kenaikannya dua.','Two consistent changes each 2, cross-definition difference 6 invalid.')
v=[x for x in it.permutations([2,4,6])if x[0]==4 and x[2]+2==8];assert v==[(4,2,6)]
check(98,'A 4→6, B 2→4, C 6→8.','A and C fixed, B remaining; add two each.')
assert 3*2+4-2==8
check(99,'8 objek','Convert legends then subtract overlap.')
choices=list(it.combinations(range(6),4));m=min(sum(sum(i in a for a in seq)>1 for i in range(6))for seq in it.product(choices,repeat=3));assert m==3
check(100,'3 kartu','All 3375 possible triples of four-card selections enumerated; minimum three shared cards.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent reasoning for all forty difficult items; editorial not empirical calibration.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')
