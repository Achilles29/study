from pathlib import Path
import hashlib,json
S=Path(__file__).resolve().parent/'stage-81';f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':proof}
def only(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
living={'tree','plant','flower','pepper','bird','fish','duck','cat','rabbit','butterfly','snail'}
animal={'bird','fish','duck','cat','rabbit','butterfly','snail'}
ck(2,only([('P','stone'),('Q','ball'),('R','butterfly'),('S','pot')],lambda x:x[0] in animal),'R only animal')
ck(6,'C','source card C snail')
ck(11,only([('P','plant','tree'),('Q','fish','cat'),('R','bird','book'),('S','pot','ball')],lambda x:set(x)<=animal),'Q two animals')
ck(14,only([('P','tree'),('Q','bird'),('R','flower'),('S','bench')],lambda x:x[0] not in living),'only bench')
ob={'P':'tree','Q':'duck','R':'umbrella','S':'ball'}
ck(17,' dan '.join(k for k,v in ob.items()if v not in living),'exact two nonliving as pair fixes prior double key')
ck(20,'P lalu Q','chick then big chicken')
ck(23,'daun','2 to 3 leaves')
ck(26,'P','pepper plant')
ck(29,'Pot A','old diagram A taller stem')
ck(31,only([('P',3),('Q',5)],lambda x:x[0]>3),'stem only not floor height')
marks={'P':1,'Q':0,'R':1,'S':0}
ck(34,' dan '.join(k for k,v in marks.items()if v),'checked P/R')
rows=[('P','plant','tree','ball'),('Q','fish','bird','pot'),('R','plant','duck','ball'),('S','pot','ball','book')]
def group(v):return tuple(sum(k in a for k in v)for a in (animal,living-animal))+(sum(k not in living for k in v),)
ck(37,only(rows,lambda x:group(x)==(1,1,1)),'one animal, one plant, one nonliving')
ck(39,'tinggi batang bertambah dua sentimeter',str(8-6))
ck(40,'P','rooted plant, not paper')
ck(43,'P','2 to 3 leaves vs same plant different platform')
ck(46,'A dan C','same soil baseline')
ck(49,'Q dan R','paper book and rabbit')
ck(52,'batang dan daun','source card visible')
ck(53,'P saja','leaf2->4; pot count not growth')
ck(56,'Q','toy animal as nonliving')
pos=['P','Q','Q'];assert sum(a!=b for a,b in zip(pos,pos[1:]))==1
ck(59,'posisi tercatat berubah sekali lalu sama pada dua gambar terakhir','P,Q,Q; no actual path inference')
r={'P':'plant','Q':'paperleaf','R':'fish','S':'toycat','T':'bird','U':'stone'}
ck(61,', '.join(k for k,v in r.items()if v in living).replace(', T',', dan T'),'P,R,T')
ck(62,'pohon dan bola','living stationary + nonliving movement, two-way rule counterexamples')
ck(63,'jumlah daun yang terlihat bertambah satu; jumlah seluruh daun minggu kedua belum diketahui','5-4=1 visible; occlusion')
rows=[('P',2,4),('Q',3,7),('R',8,9),('S',4,7)]
ck(64,max(rows,key=lambda x:x[2]-x[1])[0],'deltas2,4,1,3')
rows=[('P',5,3),('Q',8,4),('R',2,2)]
ordered=sorted(rows,key=lambda x:x[1]);assert [x[2]for x in ordered]==[2,3,4]
ck(66,', '.join(x[0]for x in ordered),'time and leaves')
rows=[('P','bird','fish','stone','book'),('Q','plant','tree','stone','ball'),('R','plant','duck','toycat','stone'),('S','bird','tree','stone','book')]
ck(68,only(rows,lambda x:group(x)==(1,1,2) and 'toycat' not in x),'1+1+2, no imitation')
ck(69,'angka kedua lebih besar tiga, tetapi pertumbuhan batang belum dapat dihitung','9-6=3, unlike baselines')
rows=[('P',5,7,2,2),('Q',6,6,2,4),('R',5,7,2,4),('S',7,9,2,4)]
ck(71,only(rows,lambda x:x[1]>x[0] and x[3]>x[2] and x[1]<=8),'both increase, final <=8')
ck(73,'Q','new leaf grown, no externally attached leaf')
ck(77,'dua','tree repeated and bird repeated')
rows=[('P',4,3,6),('Q',4,4,6),('R',4,4,4),('S',4,6,5)]
ck(79,only(rows,lambda x:x[2]>x[0] and x[0]<=x[1]<=x[2]),'increase and monotonic')
ck(81,'tiga makhluk hidup dan tiga benda tak hidup',str((4-1,2+1)))
rows=[('P','soil',4,'soil',6),('Q','soil',4,'base',6),('R','soil',4,'soil',7),('S','soil',6,'soil',4)]
ck(82,only(rows,lambda x:x[0]==x[2] and x[3]-x[1]==2),'same measurement origin and +2')
ck(83,'batang bertambah dua sentimeter; daun tetap tidak meniadakan pertumbuhan',str((7-5,3-3)))
ck(86,'total bertambah satu; makhluk hidup bertambah dua',str((5-4,4-2)))
ck(88,'R dan P','living growth+nutrition then powered replica')
from itertools import combinations
rows=sorted([('P',2,4),('Q',1,2),('R',4,3),('S',7,3)],key=lambda r:r[1])
v=[x for x in combinations(rows,3) if [a[2]for a in x]==[2,3,3]];assert len(v)==1
ck(90,', '.join(x[0]for x in v[0]),'ascending dates and required leaves')
ck(92,'S','growth + self movement')
ck(94,'C dan D','balloon and replica bird refute')
ck(95,only([('P',1,1),('Q',1,0),('R',2,1),('S',0,1)],lambda x:x==(2,1)),'two same-plant growth observations, actual animal movement')
ck(96,'keduanya bertambah satu daun',str((3-2,5-4)))
ck(97,'angka perubahan sama, tetapi hanya Q mencatat pertumbuhan makhluk hidup',str((5-3,5-3)))
ck(98,'P satu, Q dua',str((2-1,3-1)))
ck(100,'R, Q, P','growth, powered toy, seed uncertain')
(S/'UJI-SAINS.json').write_text(json.dumps({'status':'passed','count':len(checks),'plan_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'scope':'Selected visual classification, count, order and measurement constraints; macrobiology fact and editorial readings separate.','checks':checks},ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
