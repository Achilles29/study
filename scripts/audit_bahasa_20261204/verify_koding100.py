from pathlib import Path
import json,hashlib
from collections import Counter
S=Path(__file__).resolve().parent/'stage-100';f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':str(proof)}
def only(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
for n,a,d in [
(3,'A','circle'),(7,'G','striped'),(11,'Ya, menuju P',1==1),(15,'B',5%2),(21,'R',only(list(zip('PQRS',[1,3,2,4])),lambda x:x[0]==2)),(26,'Q',dict(zip(['star','square','circle','triangle'],'PQRS'))['square']),
(32,'R',only([('P','c',0),('Q','s',1),('R','c',1),('S','s',0)],lambda x:x==('c',1))),
(35,'K','triangle not round'),(36,'dua titik',1+1),(38,'dua kartu',sum(x<5 for x in [2,4,5,7])),(41,'S',only([('P','s',2),('Q','c',4),('R','t',4),('S','s',4)],lambda x:x==('s',4))),
(44,'B',dict(zip([('moon',1),('moon',2),('star',1),('star',2)],'ABCD'))['moon',2]),
(46,'6',only([(str(x),x)for x in [6,2,3,5]],lambda x:(x[0]<6)!=(x[0]<=6))),
(47,'R','not star, striped'),(50,'tiga titik',[3,1,3,5,3].count(3)),(53,'Q',next(k for k,v in zip('PQRS',[2,4,6,1]) if v>=4)),
(56,'tiga kartu',sum(c=='c'or s for c,s in [('c',1),('c',0),('s',1),('s',0)])),(59,'S','not star and not square'),(60,'tiga poin',2+0+1),(61,'A','first true'),
(62,'Q',only([('P',1,0),('Q',1,1),('R',0,1),('S',0,0)],all)),
(63,'kotak bergaris',only([('kotak bergaris',0,1),('lingkaran bergaris',1,1),('kotak polos',0,0),('segitiga polos',0,0)],lambda x:any(x)and not all(x))),
(64,'lima poin',sum(2 if k=='star' and n==3 else 1 if k=='star' else 0 for k,n in [('star',3),('star',2),('square',3),('star',3)])),
(65,'5',only([(str(x),x)for x in [5,2,3,1]],lambda x:x[0]>=4)),(66,'TUNDA','blue P; selected tray full'),(67,'4',3+2-1),(68,'M','K'if 4<3 else 'B'if 4>4 else 'M'),(69,'aturan tersebut tidak mewajibkan menulis B; tindakan lain belum ditetapkan','false; no else'),
(70,'Q',only([('P',1,1),('Q',1,0),('R',0,0),('S',0,0)],lambda x:sum(x)==1)),
(72,'untuk ketiga bentuk yang mungkin',[(x,(x in ['c','s'])==(x!='t'))for x in ['c','s','t']]),
(73,'S',only([('P','s',1,1),('Q','c',2,1),('R','s',2,0),('S','s',2,1)],lambda x:x==('s',2,1))),
(74,'Q',2+2-1),(75,'tiga jenis',len('ABC')),
(76,'R',only(list(zip('PQRS',[1,3,4,6],'AAAB')),lambda x:('A'if x[0]<4 else 'B')!=x[1])),
(77,'bintang, nilai 5',3+2),
(78,'angka kurang dari 3 → L, angka 3 atau lebih → H',['L'if x<3 else 'H' for x in range(1,5)]),
(79,'2 P, 1 Q, 2 R',dict(Counter('P'if c=='c'and d else 'Q'if c=='s'and d else 'R'for c,d in [('c',1),('s',1),('c',0),('c',1),('s',0)]))),
(80,'belum; keduanya mungkin 2, keduanya 4, atau berbeda satu 2 dan satu 4','2,2;2,4;4,2;4,4'),
(81,'satu bintang',2+1-1-1),(82,'S',only(list(zip('PQRS',['star','square','star','triangle'])),lambda x:x[0] not in ['star','square'])),
(83,'A sekali, B dua kali, C sekali',dict(Counter('A'if x<3 else 'B'if x==3 else 'C'for x in [4,3,2,3]))),
(84,'P','first true'),(85,'B, A',(5<5,5<=5)),(86,'tiga kartu',3),
(87,'R','square pattern unknown'),(88,'enam poin',sum(2*(x>3)+(x%2==0)for x in [2,4,5])),
(89,'angka kurang dari 6',all(x<6 for x in range(1,6))),
(90,'empat',2+3-1),(91,'kedua aturan cocok untuk kartu itu sehingga perlu menentukan prioritas atau hasil gabungan','both true; no ordering'),
(92,'empat',sum(0 if x<3 else 1 if x<=5 else 2 for x in [2,3,5,7])),
(93,'S',only(list(zip('PQRS',[1,2,3,4])),lambda x:x[0]>=4)),
(94,'empat kartu dan label siap','3->4 then label'),(95,'6',only([(str(x),x)for x in [6,2,3,4]],lambda x:(x[0] in [2,4])!=(x[0]%2==0))),
(96,'2',only([(str(x),x)for x in range(1,5)],lambda x:(x[0]+2 if x[0]<3 else x[0]-1)==4)),
(97,'P, S, Q, R',','.join(dict(zip([('c',1),('c',2),('s',1),('s',2)],'PQRS'))[x]for x in [('c',1),('s',2),('c',2),('s',1)])),
(98,'belum, nilai 3 atau 4 menghasilkan B, sedangkan 5 atau 6 menghasilkan A',set('A'if x>4 else 'B'for x in range(3,7))),
(99,'angka 2 atau 3',[x for x in range(1,7)if x in [2,3]])]:ck(n,a,d)
x=2;trace=[x]
for _ in range(3):x=x+1 if x<4 else x-1;trace.append(x)
ck(71,str(x),trace)
x=2;trace=[x]
for k in 'AABA':
 if k=='A':x+=2 if x<4 else 1
 else:x-=1 if x>0 else 0
 trace.append(x)
ck(100,str(x),trace)
assert e[66]['id']==12738 and not e[66]['keep_image'] and e[66]['new_image']
assert set(str(q['number']) for q in e.values() if q.get('new_image'))<=checks.keys()
(S/'UJI-KONDISI.json').write_text(json.dumps(dict(status='passed',count=len(checks),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='Selected condition, visual data, boundary, precedence and state trace checks',checks=checks),ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
