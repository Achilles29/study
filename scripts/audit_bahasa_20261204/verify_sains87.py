from pathlib import Path
import hashlib,json,itertools
S=Path(__file__).resolve().parent/'stage-87';f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':proof}
def only(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
def end(seq):
 return (seq.count('R')-seq.count('L'),seq.count('U')-seq.count('D'))
def distance(seq):
 return sum(abs(a-b)for a,b in zip(seq,seq[1:]))
for n,a,d in [
(2,'Q','Taut string from box to hand, force toward hand'),(5,'ke kanan','1→3'),(8,'S','down arrow'),(11,'P','rotation around axis'),(14,'Q','4>2'),(17,'ke atas','A→B right, B→C up'),(20,'tiga langkah',str(4-1)),(23,'R','right opposite left'),(26,'P','left to right'),(29,'S','closed path'),(31,'B','3−1=2'),(37,'Q','1→3→3'),(40,'P','2→4'),(43,'S','LR'),(46,'R','rest move rest'),(49,'Q','RRU one turn to B'),(52,'Q menempuh jarak lebih panjang, tetapi laju rata-ratanya belum dapat dibandingkan','5>3 time Q missing'),(55,'P','4−0=4, 5−2=3'),(58,'P dan R','A same start0 different surface'),(61,'dua langkah',str(6-4)),(62,'tujuh langkah; satu petak di kanan awal',str((distance([2,6,3]),3-2))),(63,'R','2,4,2,1'),(64,'jarak ke rumah bertambah tiga petak; jarak ke pohon berkurang tiga petak',str((abs(6-2)-abs(3-2),abs(6-8)-abs(3-8)))),(65,'Q','force left motion right slowing'),(66,'keduanya menempuh dua petak per ketukan',str((6//3,4//2))),(69,'P dan S','same3 duration'),(70,'P dan Q; P tetap, Q bertambah','3+3=2+4=6'),(71,'P','1,4,4,2'),(73,'Q',str(end('LLU'))),(74,'keduanya mungkin; seimbang berarti tidak ada perubahan laju atau arah','equilibrium rest or constant motion'),(75,'R','6=2*3 both duration2'),(77,'P dan S','push right, pull right'),(78,'enam petak',str(distance([0,3,3,1,2]))),(79,'Q dan S','B cloth, different origin and direction'),(83,'P dan Q','same balok A, start0, initial speed2, different surface'),(84,'P dan R; P dan Q','same direction different distance; same distance opposite'),(85,'tiga petak',str(min(distance([0,2,x,1])for x in range(-5,10)))),(87,'S','right3, left3'),(89,'Q','1,5,3 reversal but final >1'),(90,'jarak total sama, A berubah laju rata-rata antar ketukan sedangkan B tetap','2+4+3=3+3+3'),(93,'R','right/right up/up down/left'),(95,'P','1 3 2 1 all intervals position change'),(96,'petak 5; A berakhir lebih kanan','2+3=7−2=5, then6 vs5'),(97,'Q','rest push rest'),(98,'enam langkah',str(distance([2,5,2,2])))]:ck(n,a,d)
ck(34,only([('P','RRU'),('Q','RUU'),('R','RUL'),('S','RL')],lambda x:end(x[0])==(0,1)and 'R' in x[0]),'exactly one above')
ck(67,only([('P','RURU'),('Q','RRLD'),('R','UURL'),('S','RRUL')],lambda v:end(v[0])==(1,1) and sum(a!=b for a,b in zip(v[0],v[0][1:]))==2),'end1right1up 2 turns')
ck(81,only([('P','RRRRL'),('Q','RUULD'),('R','RRRLL'),('S','LLRRL')],lambda v:len(v[0])==5 and end(v[0])==(1,0)),'five steps end+1')
rows=[('P','RR'),('Q','UR'),('R','URRD'),('S','LD')];v=[a[0]+' dan '+b[0] for a,b in itertools.combinations(rows,2)if end(a[1])==end(b[1])and len(a[1])!=len(b[1])];assert v==['P dan R'];ck(91,v[0],'same endpoint different distances')
rows=[('P',[4,7,4]),('Q',[4,6,3,4]),('R',[4,5,2]),('S',[4,6,2])]
ck(100,only(rows,lambda v:len(v[0])==3 and v[0][-1]==2 and distance(v[0])==6),'one reversal six total ends2')
(S/'UJI-GERAK.json').write_text(json.dumps({'status':'passed','count':len(checks),'plan_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'scope':'Selected visual motion and position, direction, path arithmetic, duration, and evidence checks.','checks':checks},ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
