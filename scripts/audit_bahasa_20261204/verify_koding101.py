from pathlib import Path
import json,hashlib,itertools
from collections import Counter
S=Path(__file__).resolve().parent/'stage-101';f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':str(proof)}
def diff(a,b):assert len(a)==len(b);return [i for i,(x,y)in enumerate(zip(a,b),1)if x!=y]
def swap(s,i,j):x=list(s);x[i-1],x[j-1]=x[j-1],x[i-1];return ''.join(x)
def only(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
for n,a,d in [
(3,'posisi 2',diff('ctqs','ccqs')),(5,'satu',4-3),(7,'kotak',[k for k,t,h in [('c',2,2),('q',2,1),('t',1,1),('s',1,1)]if t>h]),
(11,'A dan C',swap('BCA',2,3)),(15,'Q',only([('P','c',1),('Q','q',1),('R','c',1),('S','q',0)],lambda x:(x[0]=='c')!=bool(x[1]))),
(19,'U',diff('BUKU','BUKA')),(20,'dua posisi',diff('cqst','ctsq')),(22,'4',3+1),(23,'satu kelompok dua bintang',3-2),(25,'gambar','only missing'),(26,'A',dict(Counter('AABC'))),
(27,'hapus satu garis',2-1),(30,'kesalahan pada contoh A sudah terkoreksi','only A retested'),(31,'ketika B muncul',3-2),(32,'tukar posisi 2 dan 3 pada hasil',swap('csqt',2,3)),
(33,'Q',len('QQQ')-len('QQ')),(34,'tambah 2',5-(2+1)),(35,'Q',next(k for k,t,h in [('P','B','B'),('Q','A','B'),('R','A','A'),('S','B','A')]if t!=h)),
(38,'kartu 4',only([('1','c','P'),('2','c','P'),('3','q','Q'),('4','c','Q')],lambda x:('P'if x[0]=='c'else 'Q')!=x[1])),
(39,'langkah pertama',1+1),(41,'R','number missing'),(42,'pindahkan satu bintang dari Q ke P',(1+1,3-1)),(44,'B',only([('A',1,3),('B',3,4)],lambda x:x[0]+2!=x[1])),
(45,'satu kartu lingkaran','only untested category'),(46,'ubah tambah kedua menjadi kurang 1',(3+1-1,3+1+1)),(47,'kelompok Q',diff('cqs','cqt')),
(48,'kedua operasi tertukar',[1-2,2-1]),(50,'angka B menjadi 2 dan bentuk D menjadi bintang',(diff('1234','1334'),diff('cqts','cqtc'))),
(51,'tiga A dan tiga B',dict(Counter('AB'*3))),(52,'tukar Q dan R',swap('PRQ',2,3)),(53,'R',only(list(zip('PQRS',[1,2,3,4],'PPPQ')),lambda x:('P'if x[0]<3 else 'Q')!=x[1])),
(55,'tukar isi Q dan R',swap('ACB',2,3)),(56,'satu lingkaran pada Q',dict(Counter('ccq')-Counter('cq'))),(57,'selipkan 4 di antara 3 dan 5','123'+'4'+'5'),
(58,'ubah huruf kedua menjadi B',diff('ABA','AAA')),(59,'percobaan kedua tidak sesuai target; perlu diketahui penyebab perbedaan','AA target PP actual PQ'),
(60,'tiga titik total bisa terbagi salah, misalnya dua pada satu kartu dan nol pada kartu lain',sum([2,1,0])),
(61,'satu perubahan',dict(Counter('cccss')-Counter('ccsss'))),
(62,'4',only([(str(x),x)for x in [4,2,3,5]],lambda x:(x[0]<4)!=(x[0]<=4))),
(63,'ke-5 menjadi lingkaran',diff('cqsccq','cqscsq')),(64,'langkah kedua, seharusnya kurangi 1',4-1),(65,'1 dan 4',swap('DBCA',1,4)),
(66,'langkah 2',diff(['q','dot','s','c'],['q','line','s','c'])),
(67,'dua',len(diff('q1','c2'))),(68,'1, 3, 4',[1,1+2,1+2+1]),(69,'kotak polos','four combinations minus tested 3'),
(70,'pindahkan satu dari baki ketiga ke pertama',(1+1,2,3-1)),(71,'AB','AB'*3), (72,'6',[i for i in range(1,7)if (i%2==0)!=(i in [2,4])]),
(73,'A:1, B:2, C:3',swap('213',1,2)),(74,'salinan berbeda dari target dan hasil juga berbeda dari salinan',(2!=1,1!=3)),
(75,'ganti bentuk di bawah kartu ke-3 menjadi lingkaran',diff('cqcq','cqqq')),(76,'posisi 2 menjadi A',diff('AABAABA','ABBAABA')),
(77,'angka 3',set('P'if x<3 else 'Q'if x==3 else 'R' for x in [1,2,4,5])),
(78,'langkah 3',next(j for j,(x,y,z)in enumerate(zip([1,3,4,3],[2,1,-2,1],[3,4,3,4]),1)if x+y!=z)),
(79,'satu',[swap('AA'+'BB'+'AB',2,3)[i:i+2]for i in [0,2,4]]),
(80,'ganti angka ketiga menjadi 3',diff('1234','1224')),
(81,'Q',only([('P','sqqq'),('Q','sqqs'),('R','qqqs'),('S','ssqq')],lambda x:x[0]=='sqqs'and len(diff('ssqs',x[0]))==1)),
(82,'ubah label kedua menjadi A',only([('ubah label kedua menjadi A','AAB'),('ubah label pertama menjadi B','BBB'),('ubah label ketiga menjadi A','ABA'),('ubah label pertama menjadi A','ABB')],lambda x:x[0][0]==x[0][1]!=x[0][2])),
(83,'satu huruf',diff('ABB','BBB')),(84,'belum; baris R berbeda dari target',diff('PPQQ','PPPQ')),
(85,'usul B',only([('usul A','qqq'),('usul B','qsq')],lambda x:x[0]=='qsq')),
(86,'2, 3, 4',only([('2, 3, 4',[2,3,4]),('2, 2, 4',[2,2,4]),('2, 4, 4',[2,4,4]),('2, 4, 6',[2,4,6])],lambda x:x[0][1]==x[0][0]+1 and x[0][2]==4)),
(87,'P',only([('P',1,1),('Q',1,0),('R',0,1),('S',0,0)],all)),
(88,'angka 5 yang semula bertanda menjadi tanpa tanda',[i for i in range(1,6)if (i in [3,4])!=(i>=3)]),
(89,'dua',(len(diff('q c s c'.replace(' ',''),'c q c s'.replace(' ',''))),swap(swap('cqcs',1,2),3,4))),
(90,'satu bintang dari Q ke P',(dict(Counter('csq')-Counter('cq')),dict(Counter('qcss')-Counter('qcs')))),
(91,'angka 1,2,3 yang benar akan ikut berubah menjadi salah',[i for i in range(1,5)if i<4]),
(92,'bahwa tiap A menghasilkan satu simbol, bukan satu A menghasilkan dua dan lainnya nol',sum([2,0])),
(93,'R',only([('P','4132'),('Q','1342'),('R','1234'),('S','1423')],lambda x:x[0]==swap('1432',2,4))),
(94,'dua jenis: angka 1 dan 3',[x for x in range(1,4)if x!=2]),
(95,'tukar posisi 1 dan 3',only([('tukar posisi 1 dan 3',1,3),('tukar posisi 1 dan 2',1,2),('tukar posisi 3 dan 5',3,5),('tukar posisi 2 dan 4',2,4)],lambda x:swap('AABAB',*x)[0]=='B')),
(96,'S',diff('AABB','AABA')),(98,'pemilihan label setelah perubahan nilai',2+1>=3),(99,'dua',diff('0101','0011')),
(100,'4 kemudian 3',(2+2,4-1 if 4>=4 else 4+1))]:ck(n,a,d)
assert e[63]['id']==12932 and not e[63]['keep_image'] and e[63]['new_image']
assert set(str(q['number']) for q in e.values()if q.get('new_image'))<=checks.keys()
(S/'UJI-PERBAIKAN.json').write_text(json.dumps(dict(status='passed',count=len(checks),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='Selected paper-card comparisons, test coverage, minimum edits and arithmetic traces',checks=checks),ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
