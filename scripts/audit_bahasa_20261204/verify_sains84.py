from pathlib import Path
import hashlib,json,itertools
S=Path(__file__).resolve().parent/'stage-84';f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':proof}
def only(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
ck(2,'Q','stem pointer')
ck(5,'akar','branching roots below soil line')
ck(8,'R','open flower')
ck(11,'P','blade and veins')
ck(14,'S','pepper fruit attached')
ck(17,'3','flower at top')
ck(20,'Q','cut seeded papaya')
ck(23,'S','branching roots')
ck(26,'R','round fruit and stalk')
ck(29,'Q','circle roots below soil')
ck(31,'daun','P broad Q narrow')
ck(34,'Q dan S','tomato flower then young fruit')
ck(37,'P','elongated pointed leaf')
ck(40,'B dan C','stem and roots')
ck(43,only([('P',3,2),('Q',5,1)],lambda x:x[0]>3 and x[1]<2),'5 leaves 1 flower vs3 leaves2 flowers')
ck(46,'daun','both leaves pictured')
rows=[('P',2,'flower'),('Q',3,'fruit'),('R',1,'bud')]
v=sorted(rows,key=lambda x:x[1]);assert [x[2]for x in v]==['bud','flower','fruit']
ck(49,', '.join(x[0]for x in v),'ordered catatan')
ck(52,only([('P',1,0,0),('Q',1,1,1),('R',1,1,0),('S',0,1,0)],lambda x:x==(1,1,0)),'leaves and flowers seen, fruit unknown')
ck(55,'P','stem two leaves')
ck(58,'jumlah daun yang terlihat berkurang dua',str(4-2))
rows=[('P',1,1,3,1,0),('Q',1,1,2,0,0),('R',1,1,3,0,0),('S',1,1,3,0,1)]
ck(61,only(rows,lambda x:x==(1,1,3,0,0)),'root/stem/3 leaves/no flower/fruit')
rows=[('P',1,1,1,'notseen'),('Q',1,1,1,'unknown'),('R',0,1,1,'unknown'),('S',1,1,1,'seen')]
ck(63,only(rows,lambda x:x==(1,1,1,'unknown')),'explicit unknown flower')
ck(64,'sedikitnya tujuh daun terlihat pada kedua cabang; jumlah seluruh daun belum diketahui',str(3+4))
ck(65,'A, B, C','route root→stem→left leaf')
ck(67,'P dan R','elongated leaf and green stem')
ck(68,'keduanya enam bagian, tetapi jumlah daun dan bunganya tidak sama',str((4+2,3+3)))
rows=[('P',3,'stemleaf'),('Q',1,'seed'),('R',2,'root'),('S',4,'larger')]
v=sorted(rows,key=lambda x:x[1])[:3];assert [x[2]for x in v]==['seed','root','stemleaf']
ck(69,', '.join(x[0]for x in v),'Q1/R2/P3')
rows=[('P',2,4,1,2),('Q',2,2,1,1),('R',2,4,2,1),('S',2,4,1,1)]
ck(71,only(rows,lambda x:x[1]>x[0]and x[2:]==(1,1)),'leaf increase, flower 1 throughout')
ck(73,'R','both leaves3; P2 and Q1 flowers; roots not visible')
ck(75,'P','thick main and thinner branches')
rows=[('P',2,3,3,3),('Q',2,3,3,2),('R',2,2,3,3),('S',3,2,2,3)]
ck(77,only(rows,lambda x:x[1]>x[0]and x[0]+x[2]==x[1]+x[3]),'left rises total constant')
ck(79,'R','stem support + green leaf food')
ck(80,'satu daun dan dua label',str((4-3,3-1)))
rows=[('P','A',2,'B',4),('Q','B',3,'C',5),('R','C',2,'C',2),('S','D',2,'D',4)]
ck(81,only(rows,lambda x:x[0]==x[2]and x[3]>x[1]),'same ID and more leaves')
rows=[('P',2,5,2,1),('Q',2,3,2,1),('R',2,4,1,1),('S',3,2,2,1)]
ck(83,only(rows,lambda x:x[1]+x[3]>x[0]+x[2]and x[3]<x[2]),'total rises flowers decrease')
ck(85,'Q','stem incorrectly named Daun')
ck(86,'enam',str(len(set(['akar','batang','daun','bunga']+['batang','daun','buah','biji']))))
rows=[('P','G','O','G','O'),('Q','G','O','B','N'),('R','G','O','G','N'),('S','B','O','G','O')]
ck(87,only(rows,lambda x:x[0]==x[2]and x[1]!=x[3]),'same stem color, different leaf')
ck(89,only([('P','BDF'),('Q','BFD'),('R','DBF'),('S','BFF')],lambda x:x[0]=='BFD'),'bud, flower, fruit')
rows=[('P',3,2,1),('Q',2,3,2),('R',4,2,2),('S',3,2,2)]
ck(91,only(rows,lambda x:x[0]>x[1]and x[2]==2 and sum(x[:2])==5),'more leaves, fruit2, leaves+flowers5')
rows=[('P','covered',1,1,'unexamined'),('Q','absent',1,1,'unexamined'),('R','covered',1,1,'seen'),('S','covered',0,1,'unexamined')]
ck(93,only(rows,lambda x:x==('covered',1,1,'unexamined')),'covered root not absent')
ck(94,'paku, lalu akar anggrek di udara','nonflowering fern and aerial roots')
rows=[('P','B','round'),('Q','A','round'),('R','C','long'),('S','A','long')]
v=[(a[0],b[0])for a,b in itertools.combinations(rows,2)if a[1]==b[1]and a[2]!=b[2]];assert v==[('Q','S')]
ck(95,' dan '.join(v[0]),'same scale different shape')
ck(96,'B, bertambah dua daun lebih banyak daripada A',str((4-1)-(6-5)))
rows=[('P','leaf','stem','flower'),('Q','root','leaf','fruit'),('R','root','stem','leaf'),('S','root','stem','fruit')]
ck(97,only(rows,lambda x:set(x)=={'root','stem','leaf'}),'root stem leaf required')
rows=[('P',1,1,3,0,0),('Q',1,1,3,1,0),('R',1,1,3,1,1),('S',0,1,3,1,0)]
ck(100,only(rows,lambda x:x[0]==x[1]==1 and x[2]>0 and x[3:]==(1,0)),'root stem leaves one flower no fruit')
(S/'UJI-TUMBUHAN.json').write_text(json.dumps({'status':'passed','count':len(checks),'plan_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'scope':'Selected organ identification, visual counts, chronological order, matching and logic; no experiment protocols.','checks':checks},ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
