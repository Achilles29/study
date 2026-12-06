from pathlib import Path
import json,hashlib,itertools
S=Path(__file__).resolve().parent/'stage-93';f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':proof}
def only(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
for n,a,d in [
 (3,'penggaris','label Rp2000'),(7,'empat poin','4*1'),(11,'kertas gambar','only Belum; krayon and pensil Ya'),(15,'R','ruler'),(21,'pita hias','Tambahan'),(26,'Q','4>2'),(31,'Rp5.000',str(3000+2000)),(34,'Q','paper and pencil exactly'),(37,'Pensil P','4000-3000=1000'),(40,'membuat gambar','paper+crayon available'),(43,'dua poin',str(8-sum([2,1,3]))),(46,'S','both yes'),(50,'P','both goods cost 6000'),(54,'Proyek B','5-4=1'),(59,'R','capacity6'),(61,'stiker seharga 1 kupon',str(12-5-3-3)),(62,'satu lembar',str(4+5-6-2)),(63,'belum dapat dipilih jika sisa Rp2.000 harus dipertahankan',str(12000-5000-3000-4000)),(66,'3 menit',str(20-7-8-2)),(67,'jumlah halaman kosong Q belum diketahui','Q unknown'),(69,'satu lembar',str(1+1+2+2-5)),(70,'dua kupon',str(7-4-1)),(72,'empat poin',str(9-4+2-3)),(73,'satu paket R','2 appropriate 5; Q+Q 6'),(74,'1 penggaris dan 2 pensil',str((3+2-2-2,4+5-5-2))),(75,'memilih warna selama 5 menit',str(25-9-8-3)),(76,'kelompok kedua','surplus2'),(77,'dua kotak Q','2*4=8 6-2*2=2>=1'),(78,'dua label',str(6-2+3-5)),(79,'Q',str(9-4-3)),(80,'satu paket kartu biru','white already sufficient'),(81,'Rabu','4<8;6<8;8=3+5'),(82,'kedua tambahan tidak bisa dipilih bersama setelah membeli alat wajib','10-6=4<6'),(83,'dua lembar',str((8-4)//2)),(84,'P',str(18-6-6-1)),(86,'cukup jika meminjam satu dan memilih satu dari toko; tersisa dua',str(6-4)),(87,'tidak, persediaan tepat sepuluh',str(9-2+3)),(88,'dua kupon',str((12-4)//4)),(90,'apakah map yang belum diperiksa juga sesuai','uncertainty'),(91,'tiga kartu',str(min(7//2,4))),(92,'empat kupon',str((10-3)-(10-7))),(94,'kedua tambahan tidak bisa dipenuhi sekaligus; kekurangan satu lembar',str(4+3+2+1-9)),(95,'enam kartu',str(5+3+2-4)),(96,'satu',str(11-5-4-1)),(98,'satu paket tiga kartu','8-5=3; cost2<3'),(99,'satu kupon',str(6+2+3-10)),(100,'dua paket P','6 cards cost4; P+Q 5 cards cost5')]:ck(n,a,d)
ck(64,only([('P dan Q',6,7),('P dan S',6,8),('P dan R',7,9),('Q dan R',5,6),('Q dan S',4,5),('R dan S',5,7)],lambda v:v[0]==6 and v[1]<=7),'exact6 price<=7')
ck(65,only([('Proyek P',3,0),('Proyek Q',2,1),('Proyek R',0,2)],lambda v:v[0]<=2 and v[1]<=1),'up to2 pencils1 book')
rows=dict(P=(3,1,4),Q=(1,2,3),R=(2,2,5),S=(4,1,8))
ck(68,only([(' dan '.join(k),*map(sum,zip(*(rows[j]for j in k))))for k in itertools.combinations(rows,2)],lambda v:v[0]==5 and v[1]==3 and v[2]<=10),'exact5 paper3 pencils price<=10')
ck(71,only([('P',8,3,3),('Q',4,8,4),('R',9,5,5),('S',6,6,3)],lambda v:min(v[:2])>=4 and max(v[:2])>=8 and v[2]<=4),'rotation allowed')
rows=dict(P=(2,1,5),Q=(1,1,4),R=(1,2,3))
ck(85,only([(' dan '.join(k),*map(sum,zip(*(rows[j]for j in k))))for k in itertools.combinations_with_replacement(rows,2)],lambda v:v[0]==3 and v[1]==2 and v[2]<=9),'exact3 pencils2 erasers price<=9')
ck(89,only([('P',0,5,6,11),('Q',1,6,8,13),('R',2,7,6,11),('S',3,8,10,15)],lambda v:v[1]-v[0]==5 and v[3]-v[2]==5 and v[2]-v[1]>=2 and v[3]<15),'gap>=2 end<15')
ck(93,only([('P',5,5,5),('Q',6,3,6),('R',6,4,7),('S',8,6,8)],lambda v:v[0]>=6 and v[1]>=4 and v[2]<=7),'capacity and budget')
ck(97,min([('buku '+b+' dan penggaris '+g,n+m)for b,n in [('P',4),('Q',3)]for g,m in [('P',2),('Q',4)]],key=lambda v:v[1])[0],'min cost5')
assert e[63]['keep_image'] and e[63]['id']==17732
(S/'UJI-PILIHAN.json').write_text(json.dumps({'status':'passed','count':len(checks),'plan_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'scope':'Selected needs, inventory, budget, duration and visual references','checks':checks},ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
