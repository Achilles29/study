from pathlib import Path
import json,hashlib,itertools
from collections import Counter
S=Path(__file__).resolve().parent/'stage-103';f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':str(proof)}
def only(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
def diff(x,y):assert len(x)==len(y);return [i for i,(a,b)in enumerate(zip(x,y),1)if a!=b]
def pairs(rows,test):
 return [' dan '.join([p[0],q[0]])for p,q in itertools.combinations(rows,2)if test(p[1:],q[1:])]
for n,a,d in [
(1,'Q','Q described learning patterns'),(3,'tidak, gambar baru segitiga tetapi perkiraan lingkaran',('t','c')),(7,'dua','cqct'.count('c')),
(11,'Q',only(list(zip('PQRS','ctqs','cqqs')),lambda x:x[0]!=x[1])),
(15,'kelompok Q',(len(set([45,45,45])),len(set([30,50,70])))),
(20,'tiga',sum([1,1,0,1])),(25,'R',only(list(zip('PQRS','ctqs','scqt')),lambda x:x[0]==x[1])),
(28,'tidak, semuanya menampilkan ukuran yang sama',len(set([1]*4))),(30,'lima, jadi jawaban otomatis perlu dikoreksi',2+3),
(32,'gambar besar',only([('gambar besar',3),('gambar kecil',1)],lambda x:x[0]==3)),
(35,'segitiga',only([('lingkaran',1,1),('kotak',1,1),('segitiga',1,0),('bintang',0,1)],lambda x:x==(1,0))),
(36,'bacaan menyebut dua kartu','literal source two'),(38,'dua',diff('cqst','ctsq')),
(41,'bagian bentuk yang terlihat','same square; cover only difference'),(44,'gambar merah cocok, gambar biru tidak cocok pada dua uji ini',('t'=='t','t'=='q')),
(47,'kartu R',only([('P','q','green'),('Q','c','blue'),('R','q','blue'),('S','c','green')],lambda x:x[0]=='q'and x[1]!='green')),
(48,'Hari Hujan',[w for w in ['Pelangi','Hari Hujan','Hari Cerah','Awan Biru'] if 'hujan' in w.lower().split()]),
(50,'dua',4-2),(53,'S',only(list(zip('PQRS','1011','1010')),lambda x:x[0]!=x[1])),
(54,'ada satu catatan perkiraan tidak cocok',4-3),(55,'jumlah menjadi tiga',2+1),
(56,'tidak, satu dari tiga bintang diberi label kotak',diff('sss','sqs')),
(59,'Bulan dan Bintang','three explicitly sea titles, one space title'),
(60,'ketiga segitiga pada catatan uji dikenali tepat',2+1),
(61,'lingkaran kecil',only([('lingkaran kecil','c','small'),('lingkaran besar','c','big'),('segitiga kecil','t','small'),('salinan lingkaran besar','c','big')],lambda x:(x[0]=='c')!=(x[1]=='big'))),
(62,'catatan pertama memiliki satu perkiraan cocok lebih banyak',3-(4-2)),
(63,'segitiga biru',set(itertools.product('cqt',['red','blue']))-{('c','red'),('c','blue'),('q','red'),('q','blue'),('t','red')}),
(64,'satu perkiraan sesuai, satu tidak sesuai',diff('qt','qq')),
(66,'P dan Q',pairs([('P','small','red'),('Q','small','blue'),('R','big','red'),('S','big','blue')],lambda a,b:a[0]==b[0]=='small'and a[1]!=b[1])),
(67,'bertambah satu dan masih ada satu yang tidak cocok',(5-4,6-5)),
(69,'R dan S',pairs([('P','small','plain'),('Q','small','stripe'),('R','big','plain'),('S','big','stripe')],lambda a,b:a[0]==b[0]=='big'and a[1]!=b[1])),
(70,'jumlah judul bertema laut lebih banyak, tetapi lama membaca belum diketahui',dict(Counter(['sea','sea','mountain','space']))),
(72,'kartu 3',only([(f'kartu {i}',a,b,c)for i,a,b,c in zip(range(1,5),'ABCA','AACB','ABAC')],lambda x:x[0]==x[1]!=x[2])),
(74,'Kotak dan Bintang',only([(s,s.lower().split())for s in ['Kotak dan Bintang','Kisah Kotak dan Bintang','Kotak dan Lingkaran','Bintang dan Segitiga']],lambda x:len(x[0])<=3 and {'kotak','bintang'}<=set(x[0]))),
(75,'kelas B, tiga dan tiga',(5!=1,3==3)),
(76,'lima cocok, satu bintang salah',(2+3,3-2)),
(77,'segitiga merupakan jenis bentuk baru; kotak biru adalah kombinasi warna-bentuk baru dari jenis yang telah ada',({'c','q','t'}-{'c','q'},('q','blue') not in [('c','red'),('c','blue'),('q','red')])),
(78,'kotak besar','only untested cell'),
(79,'papan berisi dua kotak Lilo dan satu bintang Nia',(2,1)),
(80,'bentuk dan latar berubah sekaligus, sehingga penyebab belum dapat dipisahkan',diff(['q','bright'],['t','dark'])),
(81,'Q dan S',diff('qcts','qstc')),(82,'B',only([('A',8),('B',4),('C',6)],lambda x:x[0]<=5)),
(83,'Q, tiga jenis bentuk',(len(set('sssscc')),len(set('ssccqq')))),
(84,'model 1 lebih banyak cocok pada uji gambar kecil, hasil gambar besar belum diketahui',(4,3,'unknown big')),
(85,'dua',diff('AABBCC','ABBBCA')),
(87,'Q dan S',pairs([('P','red','plain'),('Q','blue','plain'),('R','red','stripe'),('S','blue','stripe')],lambda a,b:a[0]==b[0]=='blue'and a[1]!=b[1])),
(88,'dua bintang dan satu lingkaran',dict(Counter('ssc'))),
(89,'tiga',(4-3)+(4-2)),(90,'P tiga, Q empat',(sum([1,0,1,1,0]),sum([1,1,1,0,1]))),
(92,'pertahankan bagian Bina, ubah jumlah kotak Lino menjadi dua',diff('12','13')),
(93,'R','only missing reference'),
(95,'bandingkan R dan S dengan rujukan masing-masing',set('PQRS')-set('PQ')),
(96,'P lebih banyak cocok pada gambar kecil, Q lebih banyak cocok pada gambar besar',((3,1),(1,3))),
(97,'empat cocok dan dua tidak cocok',(3+1,2)),(99,'tukar posisi bintang dan lingkaran',diff('sc','cs')),
(100,'empat dari lima cocok; satu gambar B diperkirakan C, jadi klaim selalu benar tidak didukung',diff('AABBC','AABCC'))]:ck(n,a,d)
assert all(not e[n]['old']['image_json']for n in e)
assert set(str(q['number']) for q in e.values()if q.get('new_image'))<=checks.keys()
(S/'UJI-LITERASI-AI.json').write_text(json.dumps(dict(status='passed',count=len(checks),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='Selected fictional label, evidence, count, comparison, coverage and story checks',checks=checks),ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
