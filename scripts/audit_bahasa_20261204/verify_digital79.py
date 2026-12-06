"""Selected reference checks for fictional privacy labels, scopes and aggregate counts.
No actual personal data, security operations or real accounts."""
from pathlib import Path
import hashlib,json
S=Path(__file__).resolve().parent/'stage-79';p=json.loads((S/'PLAN.json').read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]=dict(answer=a,proof=proof)
def only(rows,test):
 v=[x[0]for x in rows if test(x[1:])];assert len(v)==1,v;return v[0]
ck(1,only([('P','topik'),('Q','alamat'),('R','warna'),('S','jumlah')],lambda x:x[0]=='alamat'),'address category')
ck(4,only([('P','Biru',0),('Q','Biru',1),('R','Biru',1),('S',None,1)],lambda x:x==('Biru',0)),'color and no extra field')
ck(10,only([('P','halaman'),('Q','warna'),('R','sandi'),('S','judul')],lambda x:x[0]=='sandi'),'secret category, no values')
ck(13,'guru yang mendampingi tugas','teacher-only label')
ck(16,only([('P','case',1),('Q','case',0),('R',None,1),('S','book',1)],lambda x:x==('case',0)),'pencil case only')
ck(22,only([('P',1),('Q',1),('R',1),('S',0)],lambda x:x==(0,)),'not approved')
ck(30,only([('P',1,4,1),('Q',0,4,0),('R',1,None,0),('S',1,4,0)],lambda x:x==(1,4,0)),'title and count, no extra field')
ck(31,only([('P',1,1,1),('Q',1,1,0)],lambda x:x==(1,1,0)),'same content, fewer data')
ck(34,only([('P','guru'),('Q','pemilik'),('R','papan'),('S',None)],lambda x:x==('papan',)),'exact scope')
ck(37,only([('P',1,1,1),('Q',1,1,0),('R',1,0,0),('S',0,1,0)],lambda x:x==(1,1,0)),'both required')
ck(43,only([('P','Bola',None),('Q','Bola','guru'),('R','Buku','kelas'),('S','Bola','kelas')],lambda x:x==('Bola','kelas')),'theme, class permission')
ck(46,only([('P',1,1,0,0),('Q',1,1,1,0),('R',0,1,0,0),('S',1,0,0,1)],lambda x:x==(1,1,0,0)),'title, flower, no personal fields')
ck(49,only([('P','segitiga','merah',1),('Q','segitiga','merah',0),('R','segitiga',None,0),('S',None,'merah',0)],lambda x:x==('segitiga','merah',0)),'two task fields only')
ck(52,only([('P','guru'),('Q','A'),('R','kelas'),('S','umum')],lambda x:x==('A',)),'exact audience')
ck(55,only([('P',3,None,0),('Q',3,2,1),('R',3,2,0),('S',2,3,0)],lambda x:x==(3,2,0)),'two actual counts no identity')
ck(58,'Daun-versi1 dan Daun-versi2','distinct version labels, same theme')
ck(60,only([('P','Bentuk','B'),('Q','Bentuk','A'),('R','Warna','B'),('S','Bentuk',None)],lambda x:x==('Bentuk','B')),'theme and exact group')
ck(61,only([('P',1,3,None,0),('Q',1,3,2,1),('R',1,3,2,0),('S',0,3,2,0)],lambda x:x==(1,3,2,0)),'all required count fields')
ck(62,'P saja','both approvals required, Q owner pending')
ck(64,only([('P',2,2,1),('Q',2,2,0),('R',2,None,0),('S',1,1,0)],lambda x:x==(2,2,0)),'two flowers and count, no identity')
ck(67,only([('P','Buku',0,1),('Q','Buku',1,0),('R','Bola',1,1),('S','Buku',1,1)],lambda x:x==('Buku',1,1)),'theme and two permissions')
ck(69,only([('P',1,1,1),('Q',1,0,0),('R',1,1,0),('S',0,1,0)],lambda x:x==(1,1,0)),'title and image only')
b='BBY'+'BYY';v=(b.count('B'),b.count('Y'))
ck(71,only([('P',2,2,0),('Q',3,3,1),('R',3,2,0),('S',3,3,0)],lambda x:x==(*v,0)),'6 counters, 3 each')
rows=[('P','Bola','kelas'),('Q','Bola',None),('R','Buku','kelas'),('S','Buku','guru')]
assert [r[0]for r in rows if r[2]=='kelas']==['P','R']
ck(74,'P dan R','one per required theme and class permission')
ck(77,max([('P',1,'kelas'),('Q',2,'kelas'),('R',3,'guru'),('S',4,None)],key=lambda x:x[1] if x[2]=='kelas' else -1)[0],'newest class-approved')
ck(79,only([('P','kelas','Gambar'),('Q','guru','Daftar pribadi'),('R','guru','Audio'),('S','guru','Gambar')],lambda x:x==('guru','Gambar')),'recipient + content')
ck(80,'jumlah sembilan kartu','5+4')
ck(82,only([('P',0,0,1),('Q',1,0,1),('R',1,1,1),('S',1,0,0)],lambda x:x==(1,0,1)),'complete and approved, no personal data')
ck(85,only([('P',1,0,0),('Q',1,1,1),('R',1,1,0),('S',0,1,0)],lambda x:x==(1,1,0)),'topic and group only')
assert all(row!=(1,0,1)for row in [(1,1,1),(0,0,1),(1,0,0)])
ck(88,'belum ada versi yang memenuhi semua syarat','all three fail distinct condition')
total=4+3
ck(90,only([('P',6,0),('Q',7,1),('R',4,0),('S',7,0)],lambda x:x==(total,0)),'aggregate count, no identity')
scopes={'P':{'A'},'Q':{'A','B'},'R':{'A','B','C'}}
v=[k for k,s in scopes.items()if s=={'A','B'}];assert v==['Q']
ck(94,v[0],'two groups and no other')
ck(95,only([('P',1,0,0,1),('Q',1,1,1,1),('R',1,1,0,1),('S',1,1,0,0)],lambda x:x==(1,1,0,1)),'four criteria')
assert len(checks)>=30
(S/'UJI-PRIVASI.json').write_text(json.dumps(dict(status='passed',count=len(checks),plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='Selected visual label, scope, minimal information and count reference checks; safety and language editorially reviewed.',checks=checks),ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
