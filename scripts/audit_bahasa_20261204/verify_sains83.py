from pathlib import Path
import hashlib,json
S=Path(__file__).resolve().parent/'stage-83';f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':proof}
def only(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
ck(2,'R','butterfly')
ck(5,'Q','webbed feet')
ck(8,'P','nest with eggs on branch')
ck(11,'S','snail shell')
ck(14,'Q','fish fin, not other structure')
ck(17,'R','duck in pool, swimming')
ck(20,'P','fish tail')
ck(23,'Q','squirrel tree cavity')
ck(26,'S','fish freshwater pond')
ck(29,'R','shelter')
ck(31,'ikan menggunakan sirip; bebek mengayuh dengan kaki berselaput','two distinct structures')
ck(34,'sumber makanan dan tempat hinggap','fruit and perch')
ck(37,only([('P','water','swim'),('Q','land','fly'),('R','land','jump'),('S','land','crawl')],lambda x:x==('land','fly')),'land→flight')
ck(40,'bagian Q',str((3,5)))
ck(43,'bebek dalam catatan menggunakan air dan darat untuk bergerak','swim pool then walk land')
ck(46,'P dan Q','wing, fin')
ck(48,'siang hari terlihat dua kupu-kupu lebih banyak daripada pagi',str(4-2))
ck(49,only([('P','land','land'),('Q','air','land'),('R','water','water'),('S','land','land')],lambda x:x==('water','water')),'fish and duck use different parts but both aquatic movement')
ck(52,'P','bird taking fruit on tree')
ck(55,'tempat berlindung','Q only shelter unknown')
ck(58,'S','snail crawls on land')
ck(61,only([('P',0,0,0,1),('Q',2,0,1,0),('R',2,1,1,1),('S',2,0,1,0)],lambda x:x==(2,1,1,1)),'2 webbed legs walking/swimming')
a={'makanan','air','ruang bergerak'};b={'makanan','tempat berlindung','ruang bergerak'};assert b-a=={'tempat berlindung'} and a-b=={'air'}
ck(63,'tempat berlindung, lalu air','Q-P shelter and P-Q water')
rows=[('P','tree','fence','eat','rest'),('Q','treeA','treeA','eat','rest'),('R','fence','fence','perch','rest'),('S','treeB','treeB','eat','eat')]
ck(65,only(rows,lambda x:x[0]==x[1]and x[2:]==('eat','rest')),'same site and two requested activities')
ck(66,'kedua area sama-sama tercatat tujuh hewan, meskipun jenis dan jumlah per jenis berbeda',str((5+2,3+4)))
ck(67,only([('P',1,1,0),('Q',0,1,1),('R',1,0,1),('S',1,1,1)],lambda x:x==(1,1,1)),'pond plants shade')
rows=[('R',3,'land'),('Q',2,'water'),('P',1,'land')]
v=sorted(rows,key=lambda x:x[1]);assert [x[2]for x in v]==['land','water','land']
ck(69,', '.join(x[0]for x in v),'P morning/Q noon/R evening')
ck(71,only([('P','H','H'),('Q','F','T'),('R','F','H'),('S','T','T')],lambda x:set(x)=={'F','H'}),'feeding + perch')
ck(73,only([('P',4,2),('Q',2,4),('R',2,3),('S',3,4)],lambda x:sum(x)==6 and x[1]>x[0]),'total6 grass>tree')
ck(75,'P','fish wrong legs claim')
ck(76,'S','flower visit and near stone, no feeding proven')
ck(77,'empat',str(2+1+1))
ck(79,only([('P','water','water','water'),('Q','land','land','land'),('R','water','land','land'),('S','land','water','water')],lambda x:set(x[:2])=={'land','water'}and x[2]=='land'),'both habitats, feeding on land')
ck(81,only([('P',1,1,'unknown'),('Q',1,1,'no'),('R',1,0,'unknown'),('S',1,1,'yes')],lambda x:x==(1,1,'unknown')),'food water yes, rest unknown')
rows=[('P',4,1),('Q',2,4)]
m=max(rows,key=lambda x:x[1]+x[2]);assert m[1]<max(x[1]for x in rows)
ck(83,'petak '+m[0],'total5 vs6, Q morning lower')
ck(85,'S','fish fin and webbed duck feet')
ck(87,only([('P',4,4,'walk','walk'),('Q',0,2,'swim','swim'),('R',2,2,'walk','paddle'),('S',2,2,'walk','walk')],lambda x:x==(2,2,'walk','paddle')),'both two legs, walk and paddle')
a=set('ABC');b=set('BCDE');ck(88,'lima',str(len(a|b)))
ck(89,only([('P','FHT'),('Q','FTH'),('R','RTH'),('S','TFH')],lambda x:x[0]=='FTH'),'fruit, flight, perch')
ck(91,only([('P',0,1,0),('Q',1,1,0),('R',1,0,0),('S',1,1,1)],lambda x:x==(1,1,0)),'shrubs and fruit tree, not near path')
rows=[('P',2,4,2,4),('Q',4,2,3,1),('R',2,2,3,1),('S',2,4,3,1)]
ck(93,only(rows,lambda x:x[1]>x[0]and x[3]<x[2]),'near plant increase, open decrease')
ck(94,'burung unta lalu bebek','flightless winged bird, aquatic feet not fin')
ck(95,'R','both reported events, no individual ID')
ck(96,'enam terkumpul, satu tersisa',str((2+1+1+2,7-(2+1+1+2))))
ck(97,'bebek A terlihat di air lalu di darat','A pool then grass; B grass both')
ck(100,only([('P',0,'fin',0),('Q',2,'paddle',0),('R',2,'walk',0),('S',2,'paddle',1)],lambda x:x==(2,'paddle',0)),'two legs swimming feet unrecorded food')
(S/'UJI-HEWAN.json').write_text(json.dumps({'status':'passed','count':len(checks),'plan_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'scope':'Selected anatomy, observation, count, sequence and habitat-card constraints; no live-animal tests.','checks':checks},ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
