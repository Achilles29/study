from pathlib import Path
import json,hashlib,itertools
S=Path(__file__).resolve().parent/'stage-92';f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':proof}
def only(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
def valid(seq,edges):
 edges={frozenset(x)for x in edges};return all(frozenset([a,b])in edges for a,b in zip(seq,seq[1:]))
def follow(seq,start):
 x,y=start;out=[(x,y)]
 for a in seq:
  dx,dy={'E':(1,0),'W':(-1,0),'N':(0,-1),'S':(0,1)}[a];x+=dx;y+=dy;out.append((x,y))
 return out
for n,a,d in [(2,'rak buku','right of chair'),(4,'bola hijau','inside box'),(6,'persegi panjang cokelat','legend bench'),(9,'B','west abbreviation'),(11,'pohon','higher on paper'),(13,'B2','column B row2'),(16,'S','all straight'),(19,'bangku','direct edge garden-bench'),(22,'C','end of arrow'),(25,'kotak biru','A2 left of B2'),(26,'timur','north right quarter'),(31,'kolam','right of B2'),(34,'barat','N page right implies west page up'),(38,'empat langkah',str(5-1)),(40,'bangku','A2'),(43,'selatan','E turn right S'),(46,'pohon','last before pool'),(48,'bangku','B2 east of A2'),(51,'tidak, A terhubung ke B dan C, tetapi tidak langsung ke D','no A-D edge'),(52,'selatan','north left opposite right'),(54,'A, B, C','solid both edges'),(57,'selatan','N right right'),(59,'pohon','1 vs3 steps'),(61,'A, B, C, D','ordered edges'),(62,'dua petak ke timur dan satu petak ke utara',str(follow('EEN',(0,0))[-1])),(63,'barat dan selatan','N down W right S up'),(65,'kanan P dan kiri Q','east relative to opposite orientations'),(66,'satu petak ke barat',str(follow('NNESS',(0,0))[-1])),(67,'kolam','B2 aligns N of B3 and E of A2'),(68,'utara, timur, utara','vertical up, horizontal right, vertical up'),(70,'empat langkah','path length4, position2'),(72,'tetap B2 dan menghadap timur','W right=N right=E no displacement'),(73,'B3','south of B2 west of C3'),(74,'satu petak ke selatan menuju Q, lalu satu ke barat menuju P','reverse N then E'),(77,'selatan','N left E up S right'),(78,'ya, keduanya menempatkan bangku di timur taman','N up E right; N right E down'),(79,'Q','B2 west C2 north B3'),(81,'B2',str(follow('WWN',(4,3))[-1])),(83,'pojok baca',str(follow('ENNE',(1,3))[-1])),(84,'enam langkah; posisi akhir satu petak barat dan tiga petak utara',str(follow('ENNNWW',(0,0))[-1])),(85,'S','N W E'),(86,'satu petak ke barat','E half-turn W then one'),(89,'ya, keduanya di utara','tree aligned north on both'),(91,'B ke C','removed edge'),(93,'C3',str(follow('EES',(1,2))[-1])),(94,'A–C–D','counterexample route'),(95,'timur; taman berada di depan','A2→C2, B2 between'),(97,'barat, selatan, barat','reverse E N E'),(99,'keduanya mewakili empat langkah model','2*2=4*1')]:ck(n,a,d)
rows=[('P','ABD'),('Q','ACE'),('R','ACED'),('S','ABED')];edges=['AB','BD','AC','CE','ED']
vs=[a[0]+' dan '+b[0]for a,b in itertools.combinations(rows,2)if valid(a[1],edges)and valid(b[1],edges)and a[1][-1]==b[1][-1]=='D'and len(a[1])!=len(b[1])];assert vs==['P dan R'];ck(71,vs[0],'valid same endpoint unequal edge counts')
ck(75,only([('P','AXF'),('Q','ADF'),('R','ABCF'),('S','ABF')],lambda v:valid(v[0],['AB','BC','CF','AX','XF','AD','DF'])and v[0][0]=='A'and v[0][-1]=='F'and'B'in v[0]and'X'not in v[0]),'via B no X all edges')
ck(87,only([('P','ABDF'),('Q','ACDF'),('R','ACEDF'),('S','ACAB')],lambda v:valid(v[0],['AB','BD','DF','AC','CD','CE','ED'])and len(v[0])==4 and len(set(v[0]))==4 and v[0][-1]=='F'and 'C'in v[0]),'exact3 edges end F via C distinct')
ck(100,only([('P','ENE'),('Q','NEE'),('R','EEE'),('S','EEN')],lambda v:(2,2)in follow(v[0],(1,2))and(2,1)not in follow(v[0],(1,2))and follow(v[0],(1,2))[-1]==(3,1)),'3 moves via B2 not B1 ends C1')
(S/'UJI-DENAH.json').write_text(json.dumps({'status':'passed','count':len(checks),'plan_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'scope':'Selected fictional map symbols, orientation, relative direction, grid coordinates, lengths and network game rules.' ,'checks':checks},ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
