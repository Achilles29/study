"""Original observation, incomplete-information and evidence comparison diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-79';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/informatika-dan-literasi-digital/07-privasi-dan-bantuan-orang-dewasa';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#273b51';blue='#438fbd';red='#d45e68';green='#67a16d';yellow='#edc653';grey='#a6abb3';bg='#edf5fa';pale='#fffdf7';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
cl={'B':blue,'R':red,'G':green,'Y':yellow}
def txt(d,p,t,z=24,c=ink):d.text(p,t,font=ImageFont.truetype(font,z),fill=c,anchor='mm')
def ln(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def circ(d,x,y,r,c=pale):d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
def rect(d,b,c=pale,r=10):d.rounded_rectangle(b,radius=r,fill=c,outline='#94aebd',width=3)
def shape(d,x,y,k,c,s=1):
 r=31*s
 if k=='C':circ(d,x,y,r,c)
 elif k=='S':d.rectangle((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
 elif k=='T':d.polygon([(x,y-r*1.13),(x-r,y+r*.85),(x+r,y+r*.85)],fill=c,outline=ink)
 elif k=='*':
  pts=[(x+(r if i%2==0 else r*.45)*math.cos(i*math.pi/5-math.pi/2),y+(r if i%2==0 else r*.45)*math.sin(i*math.pi/5-math.pi/2))for i in range(10)]
  d.polygon(pts,fill=c,outline=ink)
 else:raise ValueError(k)
def book(d,x,y,c,s=1):
 d.rounded_rectangle((x-25*s,y-33*s,x+25*s,y+33*s),radius=4,fill=c,outline=ink,width=3)
 ln(d,[(x-16*s,y-31*s),(x-16*s,y+31*s)],ink,3)
 ln(d,[(x-6*s,y-15*s),(x+16*s,y-15*s)],'#fffdf7',3)
def arrow(d,x,y,k):
 dx,dy={'R':(47,0),'L':(-47,0),'U':(0,-47),'D':(0,47)}[k];p=(x-dx,y-dy);q=(x+dx,y+dy)
 ln(d,[p,q],blue,7);x,y=q;a=math.atan2(dy,dx);d.polygon([q,(x-18*math.cos(a-.48),y-18*math.sin(a-.48)),(x-18*math.cos(a+.48),y-18*math.sin(a+.48))],fill=blue)
def base(w,h,title):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);txt(d,(w/2,36),title,29);return im,d
def card(d,x,y,w,h,k):
 rect(d,(x,y,x+w,y+h))
 if k:txt(d,(x+(60 if len(k)>1 else 24),y+24),k,23)
files={};rec={}
author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'id1-07.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);name=f'revisi-digital-privasi-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();rec[str(n)]=dict(file=name,answer=ans,description=desc)
def tile(d,x,y,w,h,l='',c=pale,sh=None,col='B',size=1,dots=None,mark=None,lined=False,status=None,frame='S'):
 if status:d.rounded_rectangle((x-7,y-7,x+w+7,y+h+7),radius=12,fill=status)
 if frame=='C':d.ellipse((x,y,x+w,y+h),fill=c,outline=ink,width=3)
 else:d.rounded_rectangle((x,y,x+w,y+h),radius=8,fill=c,outline=ink,width=3)
 if lined:
  for xx in range(x+10,x+w-5,13):
   ln(d,[(xx,y+3),(xx,y+13)],ink,2);ln(d,[(xx,y+h-13),(xx,y+h-3)],ink,2)
 if l:txt(d,(x+w/2,y+h-20),l,21)
 if sh:shape(d,x+w/2,y+h/2-9,sh,cl[col],size)
 if dots is not None:
  for j in range(dots):circ(d,x+w/2+(j-(dots-1)/2)*24,y+h/2-10,7,ink)
 if mark:shape(d,x+21,y+20,mark,ink,.42)
def choices(n,title,items,ans,desc):
 im,d=base(900,320,title)
 for i,v in enumerate(items):
  tile(d,30+216*i,100,192,190,**v)
 save(n,im,ans,desc)
def device(d,cx,cy,k,s=1):
 # generic pictograms, not branded interface
 def box(x1,y1,x2,y2,col=pale,r=6):d.rounded_rectangle((cx+x1*s,cy+y1*s,cx+x2*s,cy+y2*s),radius=max(1,round(r*s)),fill=col,outline=ink,width=max(1,round(3*s)))
 def line(pts,c=ink,w=3):ln(d,[(cx+x*s,cy+y*s)for x,y in pts],c,max(1,round(w*s)))
 def circle(x,y,r,c):circ(d,cx+x*s,cy+y*s,r*s,c)
 def word(x,y,t,z=21,c=ink):txt(d,(cx+x*s,cy+y*s),t,max(10,round(z*s)),c)
 if k=='printer':
  box(-68,-26,68,43,'#a9bac6');box(-41,-69,41,-27,pale,2);line([(-50,19),(50,19)]);box(-44,21,44,70,pale,2);line([(-31,39),(30,39)],blue,3);line([(-31,49),(20,49)],blue,3);circle(47,-10,5,green)
 elif k=='kamera':
  box(-63,-41,63,48,'#b6c3ca');box(-39,-59,-13,-40,'#b6c3ca');circle(12,4,34,'#566e87');circle(12,4,21,'#8ebbd4');circle(44,-27,5,yellow)
 elif k=='mic':
  box(-19,-57,19,3,'#a8bfcb',16);line([(-30,-5),(-30,15),(0,32),(30,15),(30,-5)],ink,4);line([(0,32),(0,55),(-25,55),(25,55)],ink,4)
 elif k=='mouse':
  box(-37,-57,37,55,'#b5c7cf',30);line([(0,-55),(0,-5)],ink,3);line([(-34,-5),(34,-5)],ink,2)
 elif k=='store':
  box(-65,-42,65,53,'#b5c7cf',6);box(-48,-28,48,-6,pale,3);word(0,24,'Simpan',15)
 elif k=='speaker':
  box(-39,-64,39,64,'#b4c4ce',10);circle(0,-28,15,'#536b82');circle(0,27,24,'#536b82')
 elif k=='keyboard':
  box(-79,-42,79,42,'#bac8d1')
  for j in range(3):
   for i in range(7):box(-66+i*19,-31+j*22,-50+i*19,-13+j*22,pale,1)
 elif k=='ruler':
  box(-78,-23,78,23,yellow,4)
  for i in range(11):
   x=-65+i*13;line([(x,-18),(x,-1 if i%5==0 else -8)],ink,2)
   if i%5==0:word(x,11,str(i),11)
 elif k in ['screen','tablet']:
  box(-76,-55,76,47,'#809aae',10);box(-65,-44,65,36,'#dcecf4',3)
  shape(d,cx-29*s,cy-5*s,'C',blue,.7*s);shape(d,cx+27*s,cy-5*s,'T',green,.7*s)
  if k=='screen':line([(0,48),(0,63),(-30,63),(30,63)],ink,5)
 elif k=='audio':
  box(-39,-62,39,64,'#a7b9c7',10);box(-27,-48,27,-8,pale,3);circle(0,28,14,red);line([(-17,53),(17,53)],ink,2)
 elif k=='pencil':
  box(-11,-53,11,48,yellow,2);d.polygon([(cx-11*s,cy-53*s),(cx,cy-71*s),(cx+11*s,cy-53*s)],fill='#d4bc8f',outline=ink)
 elif k=='clock':
  circle(0,0,57,pale);line([(0,-38),(0,0),(28,3)],ink,4);word(0,-49,'12',12);word(49,0,'3',12)
 elif k=='fileaudio':
  box(-64,-48,64,48,'#dce8ef')
  d.polygon([(cx-47*s,cy-14*s),(cx-47*s,cy+14*s),(cx-23*s,cy)],fill=blue,outline=ink)
  pts=[(-12,0),(-4,-13),(5,14),(14,-23),(23,16),(32,-9),(44,0)]
  line(pts,blue,3)
 else:raise ValueError(k)
def devcards(n,title,ks,ans,desc,labels=None,caption=False):
 im,d=base(1000,365,title)
 for i,k in enumerate(ks):
  x=25+i*245;tile(d,x,90,230,245,labels[i] if labels else '')
  device(d,x+115,192,k,.95)
  if caption:txt(d,(x+115,285),{'printer':'Printer','kamera':'Kamera','speaker':'Speaker','keyboard':'Papan ketik','ruler':'Penggaris','audio':'Perekam','screen':'Layar','tablet':'Tablet','pencil':'Pensil','clock':'Jam','fileaudio':'Rekaman'}[k],20)
 save(n,im,ans,desc)
def tag(d,x,y,k):txt(d,(x,y),k,24)
def straight(d,x1,y1,x2,y2):
 ln(d,[(x1,y1),(x2,y2)],ink,4);a=math.atan2(y2-y1,x2-x1);d.polygon([(x2,y2),(x2-15*math.cos(a-.5),y2-15*math.sin(a-.5)),(x2-15*math.cos(a+.5),y2-15*math.sin(a+.5))],fill=ink)
def person(d,cx,cy,c,s=1):
 circ(d,cx,cy-43*s,27*s,'#e6be9e');d.rounded_rectangle((cx-36*s,cy-10*s,cx+36*s,cy+60*s),radius=12,fill=c,outline=ink,width=3)
 circ(d,cx-9*s,cy-47*s,2.5*s,ink);circ(d,cx+9*s,cy-47*s,2.5*s,ink)
def table(n,title,headers,rs,ans,desc,w=1000):
 h=75+80*(len(rs)+1);im,d=base(w,h,title);card(d,25,75,w-50,h-85,'');cw=(w-80)/len(headers)
 for j,l in enumerate(headers):txt(d,(40+cw*(j+.5),115),l,23 if len(l)<15 else 18)
 for i,row in enumerate(rs):
  y=75+80*(i+1);ln(d,[(40,y),(w-40,y)],'#9ab4c4',2)
  for j,l in enumerate(row):txt(d,(40+cw*(j+.5),y+40),str(l),23 if len(str(l))<15 else 17)
 save(n,im,ans,desc)
def textscreen(d,x,y,t,s=1,touch=False):
 d.rounded_rectangle((x-130*s,y-95*s,x+130*s,y+95*s),radius=10,fill='#a9c0ce',outline=ink,width=3)
 d.rectangle((x-116*s,y-80*s,x+116*s,y+80*s),fill=pale,outline=ink,width=2)
 yy=y-30*s if touch else y
 txt(d,(x,yy),t,int(35*s))
 if touch:
  for j,k in enumerate('ABCD'):
   xx=x+(j-1.5)*49*s;d.rectangle((xx-22*s,y+18*s,xx+22*s,y+60*s),fill='#e1ebf0',outline=ink,width=2);txt(d,(xx,y+39*s),k,int(21*s))
def wrap(t,width,size):
 f=ImageFont.truetype(font,size);lines=[];cur=''
 for word in t.split():
  a=(cur+' '+word).strip()
  if cur and f.getlength(a)>width:lines.append(cur);cur=word
  else:cur=a
 if cur:lines.append(cur)
 return lines
def wordsbox(d,x,y,w,h,t,size=29):
 lines=[]
 for line in t.split('\n'):
  lines.extend(wrap(line,w-18,size) if line else [''])
 lead=size*1.42;assert len(lines)*lead<=h,(t,len(lines),h)
 for i,t in enumerate(lines):txt(d,(x+w/2,y+h/2+(i-(len(lines)-1)/2)*lead),t,size)
def labelcards(n,title,labels,ans,desc):
 w=1000;h=620;im,d=base(w,h,title)
 for i,(l,t)in enumerate(zip('PQRS',labels)):
  x=25+(i%2)*490;y=80+(i//2)*260;tile(d,x,y,470,240,l)
  wordsbox(d,x+20,y+20,430,175,t,31)
 save(n,im,ans,desc)
def privatebox(d,x,y,t='DATA PRIBADI',w=170,h=55):
 d.rectangle((x-w/2,y-h/2,x+w/2,y+h/2),fill='#e3e7e9',outline=ink,width=2)
 wordsbox(d,x-w/2+4,y-h/2+3,w-8,h-6,t,16)
def flower(d,x,y,s=1):
 for i in range(5):
  a=i*2*math.pi/5;circ(d,x+31*s*math.cos(a),y+31*s*math.sin(a),17*s,red)
 circ(d,x,y,15*s,yellow)
def panels(n,title,draw,ans,desc,w=1100,h=630):
 im,d=base(w,h,title);cw=(w-65)/2;ch=(h-100)/2
 for i,l in enumerate('PQRS'):
  x=25+(i%2)*(cw+15);y=78+(i//2)*(ch+10);tile(d,x,y,cw,ch,l)
  draw(d,x,y,cw,ch,l)
 save(n,im,ans,desc)
labelcards(1,'Empat label informasi',['Judul karya','Alamat rumah','Warna','Jumlah benda'],'Q','Q home address type, no actual data values.')
labelcards(4,'Contoh isi kartu jawaban',['Biru','Biru\n[Nama lengkap]','Biru\n[Alamat rumah]','[Nomor telepon]'],'P','P chose color only; placeholders represent extra data.')
labelcards(10,'Empat jenis informasi',['Nomor halaman','Warna','Kata sandi','Judul cerita'],'R','R password label, no actual value.')
im,d=base(900,440,'Satu kartu karya')
card(d,110,80,680,320,'');shape(d,450,191,'*',yellow,1.6);txt(d,(450,303),'Untuk guru saja',34)
save(13,im,'guru yang mendampingi tugas','Only teacher label.')
def pencilcase(d,x,y,s=1):
 d.rounded_rectangle((x-80*s,y-38*s,x+80*s,y+45*s),radius=12,fill='#b9d8e7',outline=ink,width=3)
 ln(d,[(x-72*s,y-17*s),(x+72*s,y-17*s)],ink,3)
 d.rectangle((x+59*s,y-22*s,x+70*s,y-8*s),fill=yellow,outline=ink,width=2)
def pencilpan(d,x,y,w,h,l):
 if l in 'PQ':pencilcase(d,x+w/2,y+88,1.15)
 if l=='S':book(d,x+w/2,y+88,blue,1.25)
 if l in 'PRS':privatebox(d,x+w/2,y+166,'DATA PRIBADI',200,60)
panels(16,'Empat contoh isi gambar',pencilpan,'Q','Q pencil case only; P case+data,R data only,S book+data.')
labelcards(22,'Empat catatan persetujuan',['Disetujui untuk guru','Disetujui untuk kelas','Disetujui untuk kelompok','Belum disetujui'],'S','S pending, others explicitly approved.')
im,d=base(900,370,'Kartu yang diperlihatkan')
card(d,100,80,700,250,'');d.rectangle((160,142,740,254),fill='#d9dce0',outline=ink,width=3);txt(d,(450,198),'DATA TIDAK DITAMPILKAN',31)
save(27,im,'tidak, hanya tanda bahwa data tidak diperlihatkan','Grey placeholder no actual values.')
labelcards(30,'Empat rancangan laporan',['Hasil hitung\n4 benda\n[Identitas murid]','4 benda','Hasil hitung','Hasil hitung\n4 benda'],'S','S title and count only.')
im,d=base(1000,485,'Dua rancangan kartu roda')
for i,l in enumerate('PQ'):
 x=25+i*490;tile(d,x,80,460,375,l);txt(d,(x+230,130),'RODA',31);circ(d,x+230,235,58,blue);circ(d,x+230,235,20,pale)
 if l=='P':privatebox(d,x+230,360,'KONTAK KELUARGA',230,60)
save(31,im,'Q','Both title and wheel, P extra family contact placeholder.')
labelcards(34,'Empat batas penerima',['Untuk guru saja','Untuk pemilik karya','Untuk papan kelas','Belum disetujui'],'R','R classroom board permission.')
im,d=base(1100,665,'Isi yang diperlukan dan pilihan')
card(d,25,75,1050,155,'');txt(d,(290,110),'Wajib untuk tugas',26);txt(d,(290,174),'Judul + gambar',29);txt(d,(825,110),'Tidak diperlukan',26);txt(d,(825,174),'[Kontak keluarga]',27)
ln(d,[(575,90),(575,214)],ink,2)
for i,(l,t)in enumerate(zip('PQRS',['Judul + gambar\n[Kontak keluarga]','Judul + gambar','Judul saja','Gambar saja'])):
 x=25+(i%2)*540;y=245+(i//2)*200;tile(d,x,y,520,185,l);wordsbox(d,x+20,y+8,480,140,t,29)
save(37,im,'Q','Q both required only.')
table(43,'Empat pilihan karya',['Kartu','Tema','Izin penayangan'],[['P','Bola','Belum disetujui'],['Q','Bola','Guru saja'],['R','Buku','Kelas'],['S','Bola','Kelas']],'S','S ball and class approval.')
def flowerpan(d,x,y,w,h,l):
 if l!='R':txt(d,(x+w/2,y+35),'BUNGA',29)
 if l in 'PQR':flower(d,x+w/2,y+118,1.05)
 if l=='Q':privatebox(d,x+w-114,y+175,'NAMA LENGKAP',190,55)
 if l=='S':privatebox(d,x+w/2,y+115,'FOTO ORANG',220,80)
panels(46,'Empat kartu untuk pameran',flowerpan,'P','P title and flower only; Q name placeholder,R no title,S person photo placeholder.')
labelcards(49,'Isi empat kartu pilihan',['Segitiga, merah\n[Identitas murid]','Segitiga, merah','Segitiga','Merah'],'Q','Q both shape and color, no extra identifiers.')
labelcards(52,'Empat batas penerima',['Guru saja','Kelompok A saja','Seluruh kelas','Umum'],'Q','Q group A only.')
labelcards(55,'Empat rancangan laporan',['Bulat: 3','Bulat: 3\nPersegi: 2\n[Nama pengamat]','Bulat: 3\nPersegi: 2','Bulat: 2\nPersegi: 3'],'R','R both correct, no name.')
table(60,'Jenis dan izin karya',['Kartu','Jenis','Izin penayangan'],[['P','Bentuk','Kelompok B'],['Q','Bentuk','Kelompok A'],['R','Warna','Kelompok B'],['S','Bentuk','Belum disetujui']],'P','P shape and group B.')
labelcards(61,'Empat rancangan laporan',['HASIL HITUNG\nMerah: 3','HASIL HITUNG\nMerah: 3, Biru: 2\n[Nama pengamat]','HASIL HITUNG\nMerah: 3, Biru: 2','Merah: 3, Biru: 2'],'R','R title and both counts without identity.')
def flowers64(d,x,y,w,h,l):
 m=1 if l=='S'else 2
 for j in range(m):flower(d,x+w/2+(j-(m-1)/2)*150,y+80,1.12)
 if l!='R':txt(d,(x+w/2,y+175),'1 bunga'if l=='S'else '2 bunga',28)
 if l=='P':privatebox(d,x+w-100,y+175,'IDENTITAS',180,60)
panels(64,'Empat kartu penayangan bunga',flowers64,'Q','Q two flowers and count, no data; P identity,R lacks count,S one.')
table(67,'Pemeriksaan izin untuk papan kelas',['Kartu','Tema','Izin pemilik','Izin guru'],[['P','Buku','Belum','Ada'],['Q','Buku','Ada','Belum'],['R','Bola','Ada','Ada'],['S','Buku','Ada','Ada']],'S','S all three requirements.')
def cloud(d,x,y,s=1):
 for dx,dy,r in [(-38,0,28),(-6,-19,33),(32,-4,31),(49,14,22)]:
  d.ellipse((x+(dx-r)*s,y+(dy-r)*s,x+(dx+r)*s,y+(dy+r)*s),fill='#b6dce7',outline='#a4cfdf')
def awan(d,x,y,w,h,l):
 if l in 'PQR':txt(d,(x+w/2,y+35),'AWAN',28)
 if l in 'PRS':cloud(d,x+w/2,y+115,1.15)
 if l=='P':privatebox(d,x+w-118,y+180,'DATA KELUARGA',220,57)
panels(69,'Empat kartu penayangan awan',awan,'R','R title/cloud only. P family data,Q title only,S cloud only.')
im,d=base(1100,680,'Dua kelompok dan pilihan rekap')
for i,(g,k)in enumerate([('Kelompok A','BBY'),('Kelompok B','BYY')]):
 x=25+i*540;card(d,x,75,520,145,'');txt(d,(x+155,108),g,24)
 for j,v in enumerate(k):shape(d,x+225+j*104,166,'C',blue if v=='B'else yellow,.78)
for i,(l,t)in enumerate(zip('PQRS',['Biru: 2, Kuning: 2','Biru: 3, Kuning: 3\n[Identitas anggota]','Biru: 3, Kuning: 2','Biru: 3, Kuning: 3'])):
 x=25+(i%2)*540;y=248+(i//2)*200;tile(d,x,y,520,185,l);wordsbox(d,x+12,y+7,496,142,t,29)
save(71,im,'S','A2B1Y, B1B2Y; S 3+3 totals only.')
table(74,'Empat gambar dan izin',['Kartu','Tema','Izin penayangan'],[['P','Bola','Kelas'],['Q','Bola','Belum disetujui'],['R','Buku','Kelas'],['S','Buku','Guru saja']],'P dan R','P and R both themes and class permission.')
table(77,'Urutan versi karya',['Versi','Urutan dibuat','Izin penayangan'],[['P','1','Kelas'],['Q','2','Kelas'],['R','3','Guru saja'],['S','4','Belum disetujui']],'Q','Q latest class-approved.')
table(79,'Empat tujuan laporan',['Kartu','Penerima','Isi laporan'],[['P','Seluruh kelas','Gambar'],['Q','Guru kelas saja','Daftar pribadi'],['R','Guru kelas saja','Audio'],['S','Guru kelas saja','Gambar']],'S','S teacher only and picture.')
table(82,'Pemeriksaan sebelum penayangan',['Versi','Gambar utuh','Data pribadi','Izin kelas'],[['P','Tidak','Tidak ada','Ada'],['Q','Ya','Tidak ada','Ada'],['R','Ya','Ada','Ada'],['S','Ya','Tidak ada','Belum']],'Q','Q complete, no data, permission.')
labelcards(85,'Empat rancangan sampul',['Topik: Daun','Topik: Daun\nKelompok A\n[Kontak keluarga]','Topik: Daun\nKelompok A','Kelompok A'],'R','R topic and group only.')
table(88,'Pemeriksaan tiga versi',['Versi','Gambar utuh','Data pribadi','Izin kelas'],[['P','Ya','Ada','Ada'],['Q','Tidak','Tidak ada','Ada'],['R','Ya','Tidak ada','Belum']],'belum ada versi yang memenuhi semua syarat','Each fails a different criterion.')
im,d=base(1100,680,'Catatan guru dan pilihan rekap')
card(d,25,75,1050,150,'');txt(d,(195,111),'Catatan asli',24);txt(d,(550,111),'A: 4 benda     B: 3 benda',27);privatebox(d,550,177,'NAMA PENGAMAT',250,55)
for i,(l,t)in enumerate(zip('PQRS',['6 benda','7 benda\n[Nama pengamat]','4 benda','7 benda'])):
 x=25+(i%2)*540;y=250+(i//2)*200;tile(d,x,y,520,185,l);wordsbox(d,x+15,y+8,490,145,t,30)
save(90,im,'S','4+3=7, S only total without name.')
table(95,'Pemeriksaan empat kartu laporan',['Kartu','Judul','Hitungan','Identitas','Izin papan'],[['P','Ada','Tidak','Tidak','Ada'],['Q','Ada','Ada','Ada','Ada'],['R','Ada','Ada','Tidak','Ada'],['S','Ada','Ada','Tidak','Belum']],'R','R title/count/no identity/approved board.',w=1150)
assert set(map(int,rec))=={int(x.split('|')[0])for x in(H/'id1-07.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='79',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original fictional privacy labels, purpose-limited messages and data tables, no actual private information or credentials',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
