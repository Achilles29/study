"""Reference checks for selected explicit message constraints, schedules, turn counts and source cards.
Fictional classroom examples only; semantic review remains editorial."""
from pathlib import Path
from collections import Counter
import json,hashlib
S=Path(__file__).resolve().parent/'stage-78';p=json.loads((S/'PLAN.json').read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]=dict(answer=a,proof=proof)
def choose(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
ck(3,choose([('P','sekarang'),('Q','setelah selesai')],lambda x:x[0]=='setelah selesai'),'wait for current reader')
ck(5,'Maaf, maksudku buku nomor 3, bukan nomor 2.','correct old2/new3 explicitly')
ck(6,choose([('P',1,0),('Q',0,1),('R',1,1),('S',0,0)],lambda x:x==(1,1)),'object and tomorrow')
ck(12,choose([('P','Guru kelas'),('Q','Kelompok'),('R','Perpustakaan'),('S','Catatan sendiri')],lambda x:x[0]=='Guru kelas'),'specified recipient')
ck(15,'Ya, aku membawa buku merah.','red book visible')
ck(18,['Rani','Bima','Dita','Tio'][[1,0,0,0].index(0)],'first pending turn')
ck(21,choose([('P','warna'),('Q','bentuk'),('R','jumlah'),('S','judul')],lambda x:x[0]=='bentuk'),'question about shape')
ck(27,'membaca ulang draf','draft exists, reread pending')
ck(30,choose([('P','buku'),('Q','pensil'),('R','warna'),('S','judul')],lambda x:x[0]=='judul'),'specific help')
ck(31,'Di pengumuman guru tertulis Jumat. Mari kita cek lagi.','teacher Friday vs group Thursday')
ck(34,'Q','reason relates to readability')
roles={'Menulis':'Rani','Menggambar':'Bima','Membaca':'Tio','Periksa judul':None}
assert [r for r,a in roles.items()if a is None]==['Periksa judul']
ck(37,'Dita, apakah kamu ingin membantu memeriksa judul?','one role available')
ck(40,'Aku tidak membawa buku cerita.','Rani has no book per stem')
ck(42,'Mari hitung kembali dua benda dan satu benda. Jumlahnya tiga.','2+1=3')
ck(45,choose([('P',2,0),('Q',4,0),('R',None,1),('S',4,1)],lambda x:x==(4,1)),'new number and explicit correction')
ck(47,choose([('P','guru',5),('Q','group',4),('R','guru',4),('S','group',5)],lambda x:x==('guru',4)),'recipient and page')
ck(49,choose([('P',2,'both'),('Q',1,'title'),('R',1,'image'),('S',0,'title')],lambda x:x==(1,'title')),'one title question')
ck(52,'Menurut jadwal guru, menggambar hari Rabu.','Wednesday per teacher schedule')
names=Counter(['Tio','Dita','Bima','Tio']);assert names['Tio']==2 and names['Rani']==0
ck(55,'ganti salah satu giliran Tio menjadi Rani','duplicate and missing participant')
ck(57,choose([('P',1,0),('Q',0,1),('R',1,1),('S',1,0)],lambda x:x==(1,1)),'request and before departure')
ck(60,choose([('P',1,None,1),('Q',0,3,1),('R',1,3,0),('S',1,3,1)],lambda x:x==(1,3,1)),'greeting, exact book, permission')
ck(61,choose([('P',1,4,1),('Q',0,5,1),('R',1,5,1),('S',1,5,2)],lambda x:x==(1,5,1)),'greeting, page5, one question')
ck(62,choose([('Bima',1),('Rani',2),('Dita',1),('Tio',0)],lambda x:x[0]==0),'pending first turn')
ck(64,choose([('P','Selasa','Rabu'),('Q','Selasa',None),('R','Rabu',None),('S',None,None)],lambda x:x==('Selasa',None)),'known and unknown date')
ck(66,'Maaf, bukunya nomor 4, bukan 2. Tetap dibawa hari Rabu.','change number only')
ck(67,'S','actual clipped word plus constructive correction; title and image intact')
ck(70,choose([('P','guru','9.00','tanya'),('Q','guru','9.30','tanya'),('R','teman','9.00','tanya'),('S','guru','9.00','salam')],lambda x:x==('guru','9.00','tanya')),'recipient, time, purpose')
ck(73,'bawa buku gambar besok','combine initial date and clarified object')
titles=['Buku','Ayo Membaca','Mari Kita Membaca Buku'];v=[t for t in titles if t.split()[0]in ['Ayo','Mari'] and 1<=len(t.split())<=3];assert v==['Ayo Membaca']
ck(75,v[0],'one-to-three-word invitation')
done={'Rani':1,'Bima':0,'Dita':0,'Tio':1};v=[x for x,y in done.items()if not y and (x!='Bima' or done['Dita'])];assert v==['Dita'];ck(76,v[0],'must speak after Dita')
ck(78,'Bima — membaca','only unfilled agreed role')
schedules=[('P',{1,2},{2,3}),('Q',{1,2},{3,4}),('R',{3,4},{1,2}),('S',{1},{3,4})]
ck(79,choose(schedules,lambda x:len(x[0])==len(x[1])==2 and x[0]<={1,2} and x[1]<={3,4} and not x[0]&x[1]),'two distinct time slots each')
ck(82,choose([('P',None,0),('Q','Kamis',0),('R','Jumat',0),('S','Jumat',1)],lambda x:x==('Jumat',0)),'correct due day, no unrelated private story')
ck(85,choose([('P',1,1),('Q',0,1),('R',None,None),('S',1,0)],lambda x:x==(1,0)),'two accurate statuses')
ck(88,'R, P, Q','read, verify, then inform')
ck(95,choose([('P','guru',1,5,1,0),('Q','group',1,3,1,0),('R','guru',1,3,1,0),('S','guru',1,3,1,1)],lambda x:x==('guru',1,3,1,0)),'four stated constraints')
roles={'Rani':'menulis','Bima':'menggambar','Tio':'membaca','Dita':'memeriksa'};roles['Tio'],roles['Dita']=roles['Dita'],roles['Tio'];assert roles=={'Rani':'menulis','Bima':'menggambar','Tio':'memeriksa','Dita':'membaca'}
ck(97,'tukar peran Tio dan Dita, tanpa mengubah dua peran lain','swap two consenting people')
assert len(checks)>=35
(S/'UJI-PESAN.json').write_text(json.dumps(dict(status='passed',count=len(checks),plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='Selected reference readings of explicit facts, visual selections, role counts and time constraints. Semantic courtesy and safety were reviewed editorially.',checks=checks),ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
