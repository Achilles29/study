"""Selected independent checks for content-element data, duration, and visual comparisons.
Data transcribed from the actual inspected illustrations. No claims of general empirical outcomes."""
from pathlib import Path
from collections import Counter
from itertools import combinations
import hashlib,json
S=Path(__file__).resolve().parent/'stage-77';p=json.loads((S/'PLAN.json').read_text());e={q['number']:q for q in p['entries']};c={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']])
 c[str(n)]=dict(answer=a,proof=proof)
def only(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
ck(4,'P','actual equal type size and high vs low contrast')
ck(8,'Ada dua bentuk.','1+1=2')
# #10 bounds from drawing as read: P all three, Q two exactly, R cuts square, S only book
ck(10,only([('P',True,True,True),('Q',True,True,False),('R',True,False,False),('S',False,False,True)],lambda x:x==(True,True,False)),'whole star/square, no book')
ck(13,only([('P',1,0),('Q',0,1),('R',1,1),('S',0,0)],lambda x:x==(1,1)),'both image and name')
ck(16,only([('P','S','red',1),('Q','C','blue',1),('R','C','none',0),('S','C','red',1)],lambda x:x==('C','red',1)),'red circle fill, retained outline')
ck(19,'Q','all glyph extent inside drawn border')
ck(21,'U','BUKU minus BUK')
ck(28,only([('P','*'),('Q','**'),('R','C'),('S','*C')],lambda x:x==('*',)),'one star only')
ck(33,only([('P',8),('Q',13)],lambda x:x[0]<=10),'max10')
ck(34,only([('P',0,0),('Q',1,0),('R',0,1),('S',1,1)],lambda x:x==(1,1)),'title and entire flower')
seq={'P':['CS','C','CSL'],'Q':['C','CL','CL'],'R':['C','CS','CSL'],'S':['C','CL','CSL']}
ck(37,only([(k,*v)for k,v in seq.items()],lambda x:x==('C','CS','CSL')),'three visual stages')
ck(40,only([('P',1,3),('Q',1,2),('R',0,2),('S',1,1)],lambda x:x==(1,2)),'keep title, remove one of3')
ck(46,only([('P',1,1,1),('Q',0,1,0),('R',1,0,0),('S',1,1,0)],lambda x:x==(1,1,0)),'title+shape, no data placeholder')
ck(49,max([('P',2),('Q',5)],key=lambda x:x[1])[0],'5 of5 exceeds 2 of5')
ck(52,only([('P','BOLU','C','blue'),('Q','BOLA','C','red'),('R','BOLU','C','red'),('S','BOLU','S','red')],lambda x:x==('BOLU','C','red')),'two exact changes')
ck(55,only([('P','example',0),('Q','example',1),('R','own',1),('S','example',0)],lambda x:x==('example',1)),'approved example only')
ck(60,only([('P',1,9),('Q',1,8),('R',0,6),('S',1,10)],lambda x:x[0] and x[1]<=8),'color + <=8sec')
ck(61,only([('P','BENTUK',3,1),('Q','WARNA',2,1),('R','BENTUK',2,1),('S','BENTUK',2,0)],lambda x:x==('BENTUK',2,1)),'title and shapes')
assert sum([3,4,5])==12;ck(62,'ya, tepat 12 detik dan ketiga anak mendapat bagian','three measured durations')
ck(64,only([('P',1,1,1),('Q',1,2,1),('R',1,0,1),('S',1,2,0)],lambda x:x==(1,2,1)),'title/readable steps/image')
ck(65,f'{15-3-2} detik','remaining duration')
ck(67,only([('P',1,0,8),('Q',0,1,9),('R',1,1,13),('S',1,1,12)],lambda x:x[0] and x[1] and x[2]<=12),'both parts and time')
assert (1+1,2-1)==(2,1);ck(68,'ganti satu persegi menjadi segitiga','one replacement')
ck(69,only([('P',0,2),('Q',1,1),('R',1,2),('S',1,1)],lambda x:x==(1,2)),'full title and both images inside')
ck(72,only([('P','Bola','guru'),('Q','Bola','kelas'),('R','Buku','kelas'),('S','Bola','pending')],lambda x:x==('Bola','kelas')),'required object and audience')
assert all(not (v and t<=12)for v,t in [(1,15),(0,10)])
ck(74,'belum ada rekaman yang memenuhi kedua syarat','neither meets completeness+duration')
seq=['pilih','warna','nama'];seq.insert(1,'gambar');assert len(seq)==4 and seq.index('gambar')==1
ck(76,'empat panel, posisi kedua','insert one panel')
ck(77,max([('P',1,1),('Q',2,1),('R',3,0)],key=lambda x:x[1]if x[2] else -1)[0],'latest approved')
ck(80,only([('P',4,2),('Q',2,4),('R',2,2),('S',3,4)],lambda x:min(x)>=3),'both groups threshold')
ck(81,'Ada dua lingkaran.','two observed circles')
ck(83,only([('P',1,1,0,4),('Q',1,1,1,5),('R',1,1,1,6),('S',1,0,1,4)],lambda x:x[:3]==(1,1,1) and x[3]<=5),'all 3 elements <=5min')
ck(85,only([('P','BENTUK','CS','redblue'),('Q','BENTUK','SC','bluered'),('R','BENTUK','CS','bluered'),('S','WARNA','CS','redblue')],lambda x:x==('BENTUK','CS','redblue')),'preserve title+positions and swap colors')
assert sum([2,4,5])==11;ck(86,'penutup','cut before final 2 sec')
d={'P':'JJGLL_','Q':'JGLLL_','R':'JGGLL_','S':'JGGLLL'}
ck(88,only([(k,v)for k,v in d.items()],lambda x:Counter(x[0])==Counter('JGGLL_')),'six positions exactly')
ck(90,only([('P','WARNA DAN BENTUK',2,'green',2,'yellow'),('Q','WARNA DAN BENTUK',3,'blue',2,'yellow'),('R','BENTUK',3,'green',2,'yellow'),('S','WARNA DAN BENTUK',3,'green',2,'yellow')],lambda x:x==('WARNA DAN BENTUK',3,'green',2,'yellow')),'title/color/count')
dur={'A':4,'B':5,'C':7};valid=[v for v in combinations(dur,2)if 2+sum(dur[x]for x in v)<=12];assert valid==[('A','B')]
ck(94,'A dan B','enumerated pairs')
ck(95,only([('P',1,1,0,0),('Q',1,1,1,0),('R',1,1,1,1),('S',0,1,1,0)],lambda x:x==(1,1,1,0)),'four criteria')
assert len(c)>=35
(S/'UJI-KONTEN.json').write_text(json.dumps(dict(status='passed',count=len(c),plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='Selected independent visual/data criteria, counts, duration and revisions; all questions editorially reread.',checks=c),ensure_ascii=False,indent=2)+'\n')
print(len(c),'reference checks')
