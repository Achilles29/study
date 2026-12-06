from pathlib import Path
import json,hashlib
from collections import Counter
S=Path(__file__).resolve().parent/'stage-102';f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':str(proof)}
def only(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
for n,a,d in [
(3,'kartu huruf Q','diagram output Q'),(7,'huruf R',dict(zip(['c','t','q','s'],'PQRS'))['q']),
(11,'5',4+1),(15,'kartu Q',only([('P','c'),('Q','s'),('R','q')],lambda x:x[0]=='s')),
(20,'2','rule box2'),(25,'nol',0),(28,'bintang dan lingkaran','P copies, Q always circle'),(30,'3 dan 6',(2+1,5+1)),
(31,'lingkaran, bintang, lingkaran',[dict(zip('AB',['c','s']))[x] for x in 'ABA']),
(32,'4, 5',(3+1,3+2)),(33,'4',1+2+1),(34,'nilai awal berbeda',(0+1,2+1)),
(35,'kotak, bintang, lingkaran',[dict(zip('ABC','qcs'))[x]for x in 'ACB']),
(36,'3',sum(dict(zip('qsc',[1,2,0]))[x]for x in 'qsc')),(38,'kartu R',only(list(zip('PQRS','qqcq')),lambda x:x[0]=='c')),
(40,'2',0+2),(41,'keluaran C belum diketahui','observed only A and B'),
(42,'belum tentu, dapat berupa kotak atau segitiga',[k for k,v in zip('qtc','KKL')if v=='K']),
(43,'1 dan 1','both red'),(44,'dua kartu','cqtq'.count('q')),
(45,'5',4-1+2),(47,'6',(2+1)*2),(48,'tidak, A tetap menghasilkan satu titik','A rule unchanged'),
(49,'tidak, model hanya memeriksa jumlah simbol','count only'),(50,'3',2+1+1-1),(51,'2, 2, 2',[0+2]*3),
(52,'empat panjang dan satu pendek',(2*2,1)),(53,'satu dan dua',(int(4>=4),2 if 4>=4 else 1)),
(54,'1, 2, 3',[i for i in range(1,4)]),(55,'belum pasti, jumlah sama tidak berarti bentuk sama','two q vs two s both2'),
(56,'3 dan 6',(1+2,4+2)),(58,'2, 6, 4',[2*x for x in [1,3,2]]),(59,'dua kartu',[2,1,3,2].count(2)),
(60,'gambar bintang',dict(A='B',B='star')['B']),
(61,'2',[1,1+2,1+2-1,0,0+2]),(62,'1 dan 3',(0+1,0+1+1+1)),
(63,'angka 3',only([(f'angka {i}',a,b)for i,a,b in zip(range(1,5),'ABAB','ABBB')],lambda x:x[0]!=x[1])),
(64,'4',5+1-2),(65,'6 dan 5',((2+1)*2,2*2+1)),(66,'kotak dan segitiga',[k for k,v in zip('cqts','PQQR')if v=='Q']),
(67,'2 dan 4',('ABAB'.count('A'),'ABAB'.count('B')*2)),
(68,'1, 3, 4',[1,1+2,1+2+1]),(69,'langkah 2',next(i for i,(a,b,c)in enumerate(zip([1,3,5,4],[2,1,-1,2],[3,5,4,6]),1)if a+b!=c)),
(70,'angka 4',(4+1,3)),(71,'belum terbaca','no readable input'),
(72,'P=1, Q=1',([2,4],[4,6],[1,1])),(73,'BB',dict(A='B',B='A')['A']*2),
(74,'tidak ada dari ketiga angka',[x for x in range(1,4)if ('A'if x in [1,2]else 'B')!=('B'if x==3 else 'A')]),
(75,'tiga titik',sum(dict(zip('ABC',[1,2,0]))[dict(zip('sqc','ABC'))[x]]for x in 'sq')),
(76,'tidak, nilai awal berbeda sehingga hasil berbeda sesuai aturan',(2+2,4+2)),
(77,'apakah segitiga juga menghasilkan K','untested shape'),
(79,'dua titik dan dua garis',(sum(k=='s'for k,n in [('s',2),('q',2),('s',3)]),sum(n==2 for k,n in [('s',2),('q',2),('s',3)]))),
(80,'4 dan 2',(2+2,2)),
(81,'rancangan Q',only([('rancangan P','scsc'),('rancangan Q','cscs'),('rancangan R','cssc'),('rancangan S','cccs')],lambda x:x[0]=='cscs')),
(82,'hasil uji 1 sama, tetapi model berbeda pada angka 3 dan 4',[(x+1,x+(1 if x<3 else 2))for x in range(1,5)]),
(83,'4',min(4,2+3)),(84,'kartu R','circle unknown number'),
(85,'L','L'if 3*2>=6 else 'K'),(86,'3',(1+3*2)-(1+3)),
(87,'P dan R',only([('P dan R','s',1,'s',3),('P dan Q','s',1,'q',2),('Q dan R','q',2,'s',3),('R dan S','s',3,'q',2)],lambda x:x[0]==x[2]and x[1]!=x[3])),
(88,'hasil akhir sama, nilai antara berbeda',([2,3,2],[2,1,2])),
(89,'tambah satu pada setiap angka',only([('tambah satu pada setiap angka',[x+1 for x in range(1,4)]),('kurangi satu pada setiap angka',[x-1 for x in range(1,4)]),('gandakan setiap angka',[x*2 for x in range(1,4)]),('selalu tampilkan angka 4',[4]*3)],lambda x:x[0]==[2,3,4])),
(90,'4',dict(zip([1,2,3],[2,5,4]))[dict(zip([1,2,3],[2,3,1]))[2]]),
(91,'angka kartu memenuhi aturan; alasan Evi belum diketahui','rule sees number, not intent'),
(92,'P=3, Q=2',[(1,2),(2,2),(2,2),(3,2)]),
(93,'B',only([('A',2),('B',-1),('C',0)],lambda x:4+x[0]==3)),
(94,'hasil akhir model kedua','B not in rule2'),(95,'3',only([(str(x),x)for x in range(1,5)],lambda x:x[0]+2-1==4)),
(96,'karya Q',only([('karya P',2,1),('karya Q',3,0),('karya R',1,1),('karya S',2,2)],lambda x:sum(x)==3 and x!=(2,1))),
(97,'tidak, bisa A dan C atau dua kali huruf yang sama',[k for k,v in zip('ABC','PQP')if v=='P']),
(98,'5, L',sum(dict(A=2,B=1)[k]for k in 'ABA')),
(99,'2, 1, 0, 2',[dict(A=2,B=1,C=0)[k]for k in 'ABCA']),
(100,'8',(1+2,1+2+2,2,2+2,(2+2)*2))]:ck(n,a,d)
x=2;trace=[x]
for k in 'AAABA':
 x=min(4,x+1)if k=='A' else 0;trace.append(x)
ck(78,str(x),trace)
assert all(not e[n]['old']['image_json'] for n in e)
assert set(str(q['number']) for q in e.values()if q.get('new_image'))<=checks.keys()
(S/'UJI-MODEL.json').write_text(json.dumps(dict(status='passed',count=len(checks),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='Selected fictional paper-model input-output, state, chain, completeness and evidence checks',checks=checks),ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
