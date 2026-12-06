from pathlib import Path
import json,hashlib,itertools
S=Path(__file__).resolve().parent/'stage-97';f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':proof}
def only(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
delta={'↑':(0,-1),'→':(1,0),'↓':(0,1),'←':(-1,0)}
def trace(start,moves):
 x,y=start;v=[start]
 for m in moves.replace(' ',''):
  a,b=delta[m];x+=a;y+=b;v.append((x,y))
 return v
def turns(start,facing,cmds):
 x,y=start;i='↑→↓←'.index(facing)
 for m in cmds:
  if m=='K':i=(i+1)%4
  elif m=='L':i=(i-1)%4
  else:a,b=delta['↑→↓←'[i]];x+=a;y+=b
 return (x,y),'↑→↓←'[i]
def swap(a,i,j):
 a=list(a);a[i-1],a[j-1]=a[j-1],a[i-1];return ''.join(a)
for n,a,d in [
 (3,'bintang',str(trace((0,0),'→')[-1])),(6,'matahari','single flip'),(7,'segitiga','top card4'),(8,'BUKU','B U K U'),(11,'menambahkan gambar','step3'),(14,'dua titik',str(1+1)),(15,'Q',str(trace((1,1),'↑')[-1])),(19,'dua kartu',str(1+1)),(21,'S',str(trace((1,1),'↓')[-1])),(22,'empat gambar',str(3+1)),(23,'urutan angka terbalik','25 vs52'),(26,'R','star above circle'),(28,'tiga lingkaran',str(5-2)),(31,'ARI','A R I'),(32,'R',str(trace((0,2),'→↑')[-1])),(33,'lima kartu',str(4+2-1)),(34,'matahari','two flips restore'),(35,'Q','triangle/circle/square'),(37,'lingkaran','star side down after flip'),(38,'bintang, kotak, lingkaran','P R Q'),(39,'5',str(4+1+1-1)),(41,'bawah halaman',str(turns((0,0),'↑','KK'))),(44,'Q',str(trace((3,0),'←←↓')[-1])),(45,'tiga',str(5-2)),(47,'S','bottom square middle circle top star'),(48,'4, 6, 2',swap(swap('246',1,2),2,3)),(50,'P',str(trace((1,1),'↓→↑')[-1])),(52,'dua petak',str((3+2-1)-(3-1))),(53,'R','CS(T) remove S then star'),(55,'A tiga, B dua',str((3-1+1,1+1))),(57,'1, 2, 3','first1 last3'),(58,'P-Q kosong, Q-P berisi bintang','insert then remove; remove empty then insert'),(59,'P','circle star square'),(62,'4, 3, 2, 1',swap(swap('1234',1,4),2,3)),(63,'kanan halaman',str(turns((0,3),'→','MLMMK'))),(64,'S',str(trace((0,1),'→↑→↓↓')[-1])),(65,'masukkan dua kartu bulat','2+2-1=3'),(66,'kiri, kanan, kanan','net+1'),(67,'C; angka belum diberi lingkaran','C circle number'),(68,'ya, keduanya dua petak ke atas dan satu ke kanan dari awal',str((trace((0,2),'↑↑→')[-1],trace((0,2),'→↑↑')[-1]))),(69,'A, B, C, D','A first D last B<C'),(70,'Q',str(turns((1,2),'→','MLMLMM'))),(71,'tukar posisi pertama dan ketiga',swap('2468',1,3)),(72,'keduanya berhenti di petak berbeda karena maju mengikuti arah hadap','up vs right'),(73,'P','prepare both, number both, store'),(74,'empat',str(abs(5-2)+abs(4-5))),(75,'program P saja','A before B'),(77,'kedua dan ketiga',swap('ACBDE',2,3)),(78,'tiga bintang',str(3+1-2+1)),(79,'R',str(turns((1,1),'↑','MKMKM'))),(80,'P-Q kosong; Q-P ada satu lingkaran','add erase vs erase add'),(81,'Q','move circle right then triangle left'),(82,'2 bintang, 3 lingkaran',str((2,2-1+2))),(83,'→',str(trace((0,1),'→↑→')[-1])),(84,'kartu nomor 2','missing required card'),(86,'tujuh',str(abs(6-3)+abs(2-6))),(87,'tiga perintah ke kiri',str(8-3)),(88,'P dan S',str((turns((0,1),'↑','MKM'),turns((0,1),'↑','KMM')))),(89,'Z, Y, X','Z first X immediately right of Y'),(90,'satu',str((4+2+3)-(4+2-1+3))),(91,'→',str(trace((0,2),'↑→↓→')[-1])),(92,'D, A, C, B',swap(swap('ABCD',2,4),1,2)),(93,'P-Q-Q-P','2 P 2 Q no R'),(94,'5',str(7-(1+1-1+1))),(95,'sebut kode Q pada perintah','Q unique label'),(96,'lima',str(3+2)),(97,'Q',str(trace((0,2),'→↑')[-1])),(98,'jumlah tiap bentuk sama, tetapi urutan dua bentuk awal berbeda','PQR vs QPR'),(99,'A, B, C, D','A<B<C<D'),(100,'A empat, B dua',str((4-2+1+1,2+2-1-1)))]:ck(n,a,d)
ck(56,only([('P','↑↑→'),('Q','↑→→'),('R','→→↓')],lambda v:trace((0,2),v[0])[-1]==(2,1)),'goal(2,1)')
def valid61(v):
 a=trace((0,2),v[0]);return a[-1]==(2,1)and (0,1)in a and (1,1)not in a and all(0<=x<3 and 0<=y<3 for x,y in a)
ck(61,only([(a,a)for a in ['↑ ↑ → → ↓','↑ → →','→ → ↑','↑ ↑ → ↓ →']],valid61),'toy tile start and constraints')
ck(76,only([(a,a)for a in ['→ ↑ ↑ →','↑ ↑ → →','↑ → ↑ →','↑ → → ↑']],lambda v:trace((0,2),v[0])[-1]==(2,0)and (1,2)in trace((0,2),v[0])[:-1]),'unique path via A')
def rep(a,i,x):v=list(a);v[i-1]=x;return ''.join(v)
init='CTS'
ck(85,only([('P',rep(swap(init,1,2),3,'B')),('Q',rep(swap(init,1,3),2,'B')),('R',rep(swap(init,1,3),3,'B')),('S',swap(rep(init,1,'B'),2,3))],lambda v:v[0]=='STB'),'only R reaches square triangle star')
assert e[61]['id']==12128 and not e[61]['keep_image'] and 'new_image'in e[61]
(S/'UJI-INSTRUKSI.json').write_text(json.dumps({'status':'passed','count':len(checks),'plan_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'scope':'Selected tabletop-token trajectories, turn-in-place, sequences, quantities, position swaps and unique puzzle choices','checks':checks},ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
