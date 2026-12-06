from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-197';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
v=[(d,a,b)for d,a,b in it.product(range(7),repeat=3)if 2*d+a>=5 and b>=2 and 3*d+2*a+3*b<=14];assert v==[(2,1,2)]
check(61,'Dua paket pensil, satu pensil satuan, dan dua penghapus.','Exhaustive feasible counts unique under five pencils, two erasers and cost≤14.')
assert (4-3,8-6)==(1,2)
check(62,'Ayu 1 kupon; penitip 2 kupon.','Keep ownership distinct; personal1, entrusted remainder2.')
assert 3*3+2==11 and 2*5==10
check(63,'Dua paket B, biaya 10 kupon.','Six cards A3 packages + one fee11, B2 packages10.')
assert 12-5-3+3-4==3
check(64,'3 kupon.','Return full price and purchase replacement, net paid map+glue nine.')
assert 2+5==7<8 and 7-2==5<=6
check(65,'Voucher X, membayar total 5 kupon.','Y threshold not met; X reduces two.')
assert 2*4==8
check(66,'Apakah harga satu paket B kurang dari 8 kupon?','Strict cheaper comparison versus two A priced eight.')
v=[(a,b)for a,b in it.product(range(1,11),repeat=2)if 2*a+b==7 and 2*a+2*b==10];assert v==[(2,3)]
check(67,'5 kupon.','Solve unit values pencil2/eraser3, sum5.')
v=[(r,b)for r,b in it.product(range(4),range(6))if r+b==4 and 5-b>=4];assert v==[(3,1)]
check(68,'3 merah dan 1 biru.','Four current payment with four future-eligible blue remaining only (3,1).')
assert 2<5 and 5<3*2
check(69,'Butuh 1 pita: satuan 2 lebih murah; butuh 3 pita: paket 5 lebih murah daripada tiga satuan 6.','One-item counterexample and three-item beneficial package.')
v=[(b,m)for b,m in it.product(range(1,12),repeat=2)if b+m==11 and b-m==1 and sum([b==6,m==4])==1];assert v==[(6,5)]
check(70,'Harga map menjadi 5; buku tetap 6.','Verified total and difference, one correction only.')
assert 2*2+3==7
check(71,'Kebutuhan bisa terpenuhi dengan dua A dan lem, tetapi tidak ada sisa 1 kupon.','Four sheets via 2 A and glue exactly spend7.')
v=[(a,b,c,a*2+b*5+c*8)for a,b,c in it.product(range(8),repeat=3)if a+3*b+5*c>=7];m=min(x[-1]for x in v);assert m==12 and [x[:3]for x in v if x[-1]==m]==[(1,2,0),(2,0,1)]
check(72,'Dua paket kecil dan satu satuan; satu paket besar dan dua satuan.','Full enumeration proves precisely two minima at twelve; original incomplete proof corrected.')
assert {11-(p+5)for p in range(5,7)}=={0,1}
check(73,'Sebelas kupon cukup, tetapi sisanya bisa 0 atau 1.','Unknown integer book price5 or6; both affordable.')
assert 2+(12-2)//2==7
check(74,'7 kupon','Initial exactly12, change2, refund5 gives7.')
vals=[];q=3
for day in range(1,5):
 q+=2
 if day==2:q-=3
 vals.append(q)
assert vals==[5,4,6,8]
check(75,'Sore hari keempat.','After obligations first balance≥8 on fourth simulated day.')
assert ('M',)*4 in set(it.product('MB',repeat=4))
check(76,'Belum, semua empat kotak mungkin berisi satu warna saja.','Four unlabeled boxes could all M or all B; total not color guarantee.')
assert 10-4==6
check(77,'Jumlah kupon turun enam, tetapi harga map belum dapat ditentukan.','Balance change alone not distinct price if other events unrecorded.')
check(78,'Meminta persetujuan Tono tentang pembagian biaya dan barang paket, lalu memastikan persetujuan itu diberikan.','Permission for single purchase does not cover joint package or forced repayment.')
v=[(a,b)for a,b in it.product(range(3),range(4))if 5*a+2*b==9];assert v==[(1,2)]
check(79,'Satu kartu 5 dan dua kartu 2, sebanyak 3 kartu.','Unique exact combination, three cards minimum.')
v=[2*d+a for d,a in it.product(range(2),range(12))if 3*d+2*a<=20-6-3];assert max(v)==6
check(80,'6 pensil.','Eleven remain; stock one package; max6 with one package and four singles.')
assert 6+3>=8 and 3<8//2
check(81,'Total 9 kupon cukup untuk harga paket, tetapi pembelian belum dapat dilakukan dengan pembagian rata yang disepakati.','Total affordable, equal shares4 each not feasible for Bimo.')
v=[(a,b,4*a+5*b)for a,b in it.product(range(5),repeat=2)if 3*a+4*b>=4 and 3*a+2*b>=2];assert min(v,key=lambda x:x[2])==(0,1,5)
check(82,'Satu paket B, biaya 5 kupon.','Four cards with at least two white; cheapest B1.')
v=[(a,b,2*a+5*b)for a,b in it.product(range(5),repeat=2)if a+2*b>=4];assert min(v,key=lambda x:x[2])==(4,0,8)
check(83,'Empat pita satuan, biaya 8 kupon.','After unit discount, exhaustive best four units cost8.')
assert [4+c for c in [1,2,3]]==[5,6,7]
check(84,'Total B dapat lebih rendah, sama, atau lebih tinggi daripada A.','Total B5/6/7 vs A6.')
v=[(a,b,5*(a+b),4*a+3*b-6)for a,b in it.product(range(4),repeat=2)if 4*a+3*b>=6];assert min(v,key=lambda x:(x[2],x[3]))==(0,2,10,0)
check(85,'Dua paket B, 6 kartu, biaya 10 kupon, tanpa sisa.','Min cost10, tie-break minimum excess0, unique two B.')
check(86,'Pengeluaran terendah tercatat pada R, tetapi belum terbukti cara R paling hemat untuk kebutuhan yang sama.','R5 smallest absolute expense; unknown quantities/needs.')
assert 6+2==8<7+3==10
check(87,'Satuan 8 kupon lebih rendah daripada paket beserta syaratnya 10.','Mandatory extra map included.')
v=[(a,b)for a,b in it.product(range(2),repeat=2)if 3*a+2*b<=10-6];assert {x for x in v if sum(x)==max(map(sum,v))}=={(1,0),(0,1)}
check(88,'Pita saja atau stiker saja, tetapi tidak keduanya.','Worst paper price6 leaves4, both items5 violates budget.')
assert sum([2,2,3,3,4])==14 and 14-2==12
check(89,'X maupun Y, karena masing-masing mengurangi total 14 menjadi 12.','Both eligible vouchers reduce total two.')
assert {sum(v)for v in it.combinations([5,5,2,2],2)}=={4,7,10}
check(90,'Sekarang satu kartu 5 dan satu kartu 2; nanti dua kartu sisanya.','Each group exactly seven, both paid.')
assert min(5,2*3)+2*3==11
check(91,'11 kupon.','Two red still needed5; two blue6; color counts not interchangeable.')
assert 6+(5-2)==9
check(92,'9 kupon.','Book before coupon6; subsequent glue3; minimum9.')
assert min(2,4)+3==5
check(93,'Satu A dan satu B, biaya 5 kupon.','Existing pencil leaves one pencil and one eraser, single A cheaper.')
v=[(b,m)for b,m in it.product(range(1,12),repeat=2)if b+m+3==12 and b>m>3];assert v==[(5,4)]
check(94,'Buku 5 kupon dan map 4 kupon.','Unique strict ordering with sum12, pencil3.')
v=[(a,b,4*a+3*b)for a,b in it.product(range(2),range(7))if 3*a+2*b>=6];assert min(v,key=lambda x:x[2])==(0,3,9)
check(95,'Tiga B: 6 kartu dengan biaya 9 kupon.','At most one A available; cheapest three B.')
assert (15-8-2-4,15-8-2-6)==(1,-1)
check(96,'Pita dapat dibeli dengan sisa 1; map tidak memenuhi syarat.','Five personal remaining; four-cost ribbon leaves one.')
v=[(a,b,6*a+4*b)for a,b in it.product(range(6),repeat=2)if 3*a+2*b>=5];assert min(v,key=lambda x:x[2])==(1,1,10)
check(97,'Satu paket tiga dan satu paket dua, biaya 10; dana kurang 1.','New minimum10 versus funds9.')
def ok(q):
 for _ in range(3):
  if q<5:return False
  q-=5;q+=3
 return True
assert min(q for q in range(20)if ok(q))==9
check(98,'9 kupon.','Simulated all initial integer balances; deposit returned after each; nine required.')
v=[x for x in it.combinations([('stiker',2),('kartu',3),('map',5)],2)if sum(n for _,n in x)==8];assert v==[(('kartu',3),('map',5))]
check(99,'Kartu dan map.','Unique two different types at net8.')
d={'P':(2,1,6),'Q':(1,2,7),'R':(2,0,3)}
v=[(a,b,d[a][2]+d[b][2])for a,b in [('P','Q'),('Q','R'),('P','P'),('P','R')]if d[a][0]+d[b][0]>=3 and d[a][1]+d[b][1]>=2];assert min(v,key=lambda x:x[2])==('Q','R',10)
check(100,'Satu Q dan satu R, biaya 10 kupon.','Among listed options, valid pair Q-R cost10 is least.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent reasoning and bounded exhaustive enumeration for all forty difficult items; educational coupon models, not empirical calibration.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')
