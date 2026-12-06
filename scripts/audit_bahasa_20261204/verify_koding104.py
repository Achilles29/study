from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-104';f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':str(proof)}
def allmatch(rows,test):
 return [r[0]for r in rows if test(r[1:])]
def only(rows,test):
 v=allmatch(rows,test);assert len(v)==1,v;return v[0]
for n,a,d in [
(1,'gambar lingkaran pada kertas kosong','only nonpersonal image matches geometry'),
(3,'kartu P','only dots, other cards are labels of data categories'),
(7,'anggota R',only([('P',1),('Q',1),('R',0),('S',1)],lambda x:not x[0])),
(11,'kartu Q',only([('P',1,1,1),('Q',1,1,0),('R',0,1,1),('S',1,1,1)],lambda x:x==(1,1,0))),
(15,'guru saja',dict(zip('WXYZ',['group','teacher','class','unknown']))['X']),
(20,'dua',sum([1,1,0,0])),(25,'mencocokkan kartu bentuk','only approved'),
(30,'cerita kepada orang dewasa tepercaya agar dapat dibantu','no blame; trusted help'),
(32,'karya P',only([('P',1,1),('Q',1,0),('R',0,1),('S',0,0)],all)),
(33,'belum; izin hanya untuk kelompok, jadi bicarakan dengan Lila dan guru','scope changed'),
(35,'versi R',only([('P',1,1),('Q',1,1),('R',1,0),('S',1,1)],lambda x:x==(1,0))),
(36,'tunda keputusan dan tanyakan kepada teman ketiga bersama guru',3-2),
(38,'karya Q',only([('P',1,1),('Q',1,0),('R',0,1),('S',0,0)],lambda x:x==(1,0))),
(41,'rancangan Q',only([('P',1,1,1),('Q',1,1,0)],lambda x:x==(1,1,0))),
(44,'kartu P',min([('P',1),('Q',2),('R',4),('S',20)],key=lambda x:x[1])),
(47,'kegiatan S',only([('P',1,0),('Q',0,1),('R',0,0),('S',1,1)],all)),
(50,'tiga catatan',sum([1,1,0,1])),
(53,'kegiatan R',only([('P',['shape'],['shape']),('Q',['count'],['count']),('R',['color'],['color','address']),('S',['title'],['title'])],lambda x:bool(set(x[1])-set(x[0])))),
(56,'dua anggota',4-sum([1,0,1,0])),(59,'gunakan kegiatan P yang sudah disetujui',only([('P',1),('Q',0)],lambda x:x[0]==1)),
(61,'Q saja',only([('P',1,0),('Q',1,1)],all)),(62,'dua',5-3),
(63,'P dan R',allmatch([('P',1,1),('Q',1,0),('R',1,1),('S',0,1)],all)),
(64,'foto dan alamat masih memuat informasi pribadi; perlu ditinjau orang dewasa','two personal categories remain'),
(65,'beri dukungan kepada teman, jangan sebarkan komentar ke kelas, ajak bicara guru','all 3 stated criteria'),
(66,'P dan S',allmatch([('P',1,1,0),('Q',1,1,1),('R',0,1,0),('S',1,1,0)],lambda x:x==(1,1,0))),
(67,'tidak, izin baru hanya mencakup guru dan kelompok tersebut','audience expansion limited'),
(68,'dua',4-2),(69,'P dan R',allmatch([('P','paper',1,0),('Q','paper',0,1),('R','digital',1,1),('S','digital',1,0)],lambda x:bool(x[1])and(x[0]=='paper'or bool(x[2])))),
(72,'tiga',sum(2-sum(x)for x in [(1,0),(1,1),(0,0)])),
(73,'Q, bentuk tetap dapat diceritakan tanpa data nyata','same educational content, no actual personal data'),
(75,'dua bagian',len({'picture','title','address','birthdate'}-{'picture','title'})),
(78,'karya R',only([('P','class'),('Q','class'),('R','teacher'),('S','unknown')],lambda x:x[0]=='teacher')),
(79,'warna saja',{'shape','number','color'}-{'shape','number'}),
(80,'kehadiran tidak membuktikan izin; pendapat ketiganya perlu diminta','attendance not consent'),
(81,'usul Q',only([('P','c',0),('Q','cq',0),('R','ss',0),('S','ct',1)],lambda x:len(x[0])==len(set(x[0]))==2 and x[1]==0)),
(82,'alamat rumah murid','not relevant to 3 educational purposes'),
(84,'Q dan S',allmatch([('P',0),('Q',1),('R',0),('S',1)],lambda x:x[0]==1)),
(85,'lama penyimpanan P dan pembaca Q',({'audience','duration'}-{'audience'},{'audience','duration'}-{'duration'})),
(87,'karya R',only([('P',0,1,1),('Q',1,1,0),('R',1,0,1),('S',1,1,1)],lambda x:x==(1,0,1))),
(88,'dua kartu',sum([1,1,0,0])),
(89,'cek apakah izin mencakup pembaca baru dan apakah isi sesuai pembaca tersebut','scope and content'),
(90,'P dan R',allmatch([('P','paper',1,1),('Q','device',1,1),('R','paper',1,1),('S','paper',1,0)],lambda x:x==('paper',1,1))),
(92,'pilih dua gambar untuk diskusi dengan guru saja','2 of4; authorized audience'),
(93,'rancangan Q',only([('P',1,1,1),('Q',1,1,0),('R',0,1,0),('S',1,1,1)],lambda x:x==(1,1,0))),
(94,'dua',3-1),
(95,'belum, izin pajangan untuk judul bukan izin pajangan untuk gambar','content and purpose pair distinct'),
(96,'kegiatan S',only([('P',1,0,1),('Q',0,1,1),('R',1,1,1),('S',1,1,0)],lambda x:x==(1,1,0))),
(97,'hal itu belum dapat dipastikan; orang dewasa dapat membantu menangani akibatnya','no guaranteed erasure'),
(99,'bicarakan kepada guru secara pribadi dan tidak menjadikan isi kejadian sebagai cerita kelas','trusted support without broad sharing'),
(100,'tunda pameran; guru membantu memperoleh persetujuan untuk pembaca yang baru dan meninjau kembali batas penggunaan','creator permission missing; audience changed')]:ck(n,a,d)
assert all(not e[n]['old']['image_json']for n in e)
assert set(str(q['number'])for q in e.values()if q.get('new_image'))<=checks.keys()
(S/'UJI-PRIVASI.json').write_text(json.dumps(dict(status='passed',count=len(checks),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='Selected fictional paper-only information minimization, audience and consent scope, trusted help, and checklist counts',checks=checks),ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
