"""Original observation, incomplete-information and evidence comparison diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-73';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/informatika-dan-literasi-digital/01-teknologi-sebagai-alat-bantu';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
def save(n,im,ans,desc):
 name=f'revisi-digital-alat-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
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
devcards(2,'Empat alat',['printer','kamera','speaker','keyboard'],'printer','Generic icons printer, camera, speaker, keyboard; labels.',caption=True)
devcards(5,'Empat alat',['kamera','speaker','ruler','keyboard'],'R','R ruler; P camera Q speaker S keyboard.',labels='PQRS')
def person(d,cx,cy,c,s=1):
 circ(d,cx,cy-43*s,27*s,'#e6be9e');d.rounded_rectangle((cx-36*s,cy-10*s,cx+36*s,cy+60*s),radius=12,fill=c,outline=ink,width=3)
 circ(d,cx-9*s,cy-47*s,2.5*s,ink);circ(d,cx+9*s,cy-47*s,2.5*s,ink)
im,d=base(900,455,'Melihat kartu bersama')
card(d,25,75,850,345,'')
person(d,180,205,blue,1.2);person(d,720,205,green,1.2)
d.rounded_rectangle((340,173,560,331),radius=8,fill=pale,outline=ink,width=3);shape(d,402,250,'C',red,1.1);shape(d,500,250,'T',green,1.1)
ln(d,[(224,235),(340,259)],ink,4);ln(d,[(677,235),(560,259)],ink,4)
save(9,im,'tunjukkan kartu kertas yang sudah ada','Two nearby pupils, clearly visible paper card between them.')
devcards(12,'Alat yang tersedia',['ruler','kamera','speaker','printer'],'Q','Q camera, others distinct.',labels='PQRS')
devcards(15,'Alat untuk membuat garis',['pencil','ruler','kamera','speaker'],'pensil dan penggaris','Pencil and ruler drawn, camera and speaker alternatives.',caption=True)
im,d=base(1000,410,'Cerita langsung dan rekaman')
for i,l in enumerate('PQ'):
 x=25+i*490;tile(d,x,80,465,300,l)
 if l=='P':
  person(d,x+130,204,green,1.15);d.rectangle((x+72,244,x+189,306),fill=pale,outline=ink,width=3);ln(d,[(x+130,245),(x+130,306)],ink,2)
  txt(d,(x+325,171),'Cerita langsung',21);d.rounded_rectangle((x+226,197,x+427,263),radius=10,fill=pale,outline=ink,width=2);txt(d,(x+327,230),'Pada suatu hari…',17)
 else:
  device(d,x+154,210,'fileaudio',1.3);device(d,x+335,219,'speaker',.72);txt(d,(x+232,308),'Rekaman tersimpan',22)
save(18,im,'Q, jika rekaman disimpan','P teacher live; Q saved audio plus speaker.')
im,d=base(1000,365,'Berkas dan hasil cetak');device(d,185,200,'screen',1.3);device(d,500,200,'printer',1.2)
# paper output close to printer, separate physical copy
d.rectangle((747,123,917,282),fill=pale,outline=ink,width=3);shape(d,791,200,'C',blue,.92);shape(d,870,200,'T',green,.92)
for a,b in [(292,403),(610,730)]:
 ln(d,[(a,202),(b,202)],ink,4);d.polygon([(b,202),(b-15,193),(b-15,211)],fill=ink)
txt(d,(185,329),'Berkas asli',23);txt(d,(500,329),'Printer',23);txt(d,(830,329),'Salinan kertas',23)
save(21,im,'ada salinan pada kertas dan berkas asal tetap tersedia','Screen file stays visible; printer→single matching paper.')
im,d=base(1000,440,'Dua sumber pada dua waktu')
for i,l in enumerate(['Kotak sekarang','Foto kemarin']):
 x=25+i*490;card(d,x,75,465,335,'');txt(d,(x+232,111),l,24)
 if i==0:
  d.polygon([(x+70,190),(x+385,190),(x+421,285),(x+35,285)],fill='#e9dfc8',outline=ink,width=3)
  for j in range(3):tile(d,x+84+j*104,160,87,100,str(j+1),c='#d8e9f1')
 else:
  device(d,x+232,238,'screen',1.7)
  # overlay display content with 2 cards
  d.rectangle((x+122,164,x+342,299),fill='#e4ecf3',outline=ink,width=2)
  for j in range(2):tile(d,x+140+j*100,183,82,96,str(j+1))
save(24,im,'kotak yang terbuka saat ini','Actual box3 today, screen old2.')
im,d=base(1000,380,'Empat bentuk hasil belajar')
for i,l in enumerate('PQRS'):
 x=25+i*245;tile(d,x,80,230,270,l)
 if l=='P':
  d.rectangle((x+37,126,x+193,262),fill='#d7e6ec',outline=ink,width=3);shape(d,x+115,191,'T',green,1.2)
 elif l=='Q':device(d,x+115,190,'fileaudio',1.25)
 else:
  d.rectangle((x+49,124,x+181,267),fill=pale,outline=ink,width=3)
  for j in range(4):ln(d,[(x+68,151+j*24),(x+165,151+j*24)],blue,3)
  if l=='R':d.rectangle((x+49,124,x+181,143),fill='#d6e5ed',outline=ink,width=2)
save(28,im,'Q','Q waveform/play; P image, R text, S paper.')
im,d=base(850,280,'Dua alat bantu')
device(d,315,155,'kamera',1.3);txt(d,(315,252),'Kamera',23);device(d,555,155,'speaker',1.25);txt(d,(555,252),'Speaker',23)
save(33,im,'kamera menangkap gambar, sedangkan speaker mengeluarkan bunyi rekaman','Camera and speaker shown in sequence.')
im,d=base(1000,510,'Dua pratinjau halaman')
for i,l in enumerate('PQ'):
 x=25+i*490;tile(d,x,80,465,405,l)
 d.rectangle((x+100,125,x+365,407),fill=pale,outline=ink,width=4)
 if l=='P':
  txt(d,(x+375,172),'Judul',34);shape(d,x+232,292,'*',yellow,1.45)
  # show actual crop boundary via fade overlay outside page
  d.rectangle((x+367,130,x+454,212),fill='#e6e8ec',outline=None)
  ln(d,[(x+366,125),(x+366,407)],ink,3)
 else:
  txt(d,(x+232,169),'Judul',34);shape(d,x+232,292,'*',yellow,1.45)
save(36,im,'Q','P heading beyond right edge clipped; Q complete.')
im,d=base(1000,580,'Empat cara membuat catatan')
for i,l in enumerate('PQRS'):
 x=25+(i%2)*490;y=80+(i//2)*240;tile(d,x,y,470,220,l)
 if l=='S':device(d,x+235,y+94,'fileaudio',1.1)
 else:
  d.rectangle((x+58,y+30,x+412,y+174),fill=pale,outline=ink,width=2);ln(d,[(x+235,y+30),(x+235,y+174)],ink,2)
  txt(d,(x+143,y+53),'Nama',19);txt(d,(x+324,y+53),'Gambar',19)
  if l in 'QR':txt(d,(x+143,y+111),'Bola',25)
  if l in 'PR':shape(d,x+324,y+115,'C',blue,1.07)
save(40,im,'R','R includes name and sketch on paper, P only sketch, Q only name, S audio.')
im,d=base(1000,600,'Empat hasil catatan')
for i,l in enumerate('PQRS'):
 x=25+(i%2)*490;y=80+(i//2)*250;tile(d,x,y,470,230,l)
 if l=='P':
  for j,(c,num) in enumerate([('Merah','2'),('Biru','3')]):
   txt(d,(x+140,y+62+j*68),c,24);txt(d,(x+350,y+62+j*68),num,30)
 elif l=='Q':
  for j,c in enumerate('RRBBB'):shape(d,x+62+j*85,y+103,'C',cl[c],.72)
 elif l=='R':
  txt(d,(x+235,y+65),'Merah',25);txt(d,(x+235,y+132),'Biru',25)
 else:txt(d,(x+235,y+103),'Jumlah: 5',31)
save(43,im,'P','P color-count records explicit; Q image only, R color names only S total only.')
devcards(46,'Perangkat dan alat',['audio','screen','printer','ruler'],'Q','Q large screen, other tools not display.',labels='PQRS')
im,d=base(1000,600,'Empat sumber untuk mencari buku')
for i,l in enumerate('PQRS'):
 x=25+(i%2)*490;y=80+(i//2)*250;tile(d,x,y,470,230,l)
 if l=='P':
  d.rectangle((x+142,y+24,x+328,y+177),fill='#ddeaf3',outline=ink,width=3);txt(d,(x+235,y+55),'Cerita Kucing',20);shape(d,x+235,y+120,'*',yellow,.9)
 elif l=='Q':
  txt(d,(x+235,y+44),'Daftar judul',23);txt(d,(x+235,y+94),'Cerita Kucing',25);txt(d,(x+235,y+145),'Bentuk di Kelas',24)
 elif l=='R':
  txt(d,(x+235,y+44),'Katalog',23);txt(d,(x+235,y+99),'Cerita Kucing → Rak 2',24);txt(d,(x+235,y+151),'Bentuk di Kelas → Rak 4',23)
 else:txt(d,(x+235,y+50),'Jadwal',23);txt(d,(x+235,y+113),'08.00 Membaca',25)
save(49,im,'R','R catalog title+rak; others partial.')
im,d=base(1000,700,'Empat pasangan alat')
for i,(l,a,b) in enumerate([('P','speaker','kamera'),('Q','screen','keyboard'),('R','ruler','printer'),('S','keyboard','screen')]):
 y=75+i*150;txt(d,(90,y+70),l,24);device(d,335,y+69,a,.92);device(d,665,y+69,b,.92)
 ln(d,[(442,y+69),(558,y+69)],ink,4);d.polygon([(558,y+69),(543,y+59),(543,y+79)],fill=ink)
save(52,im,'S','S keyboard→screen; others not.')
im,d=base(1000,600,'Empat rancangan bingkai foto')
for i,l in enumerate('PQRS'):
 x=25+(i%2)*490;y=80+(i//2)*250;tile(d,x,y,470,230,l)
 d.rectangle((x+46,y+38,x+265,y+160),fill=pale,outline=ink,width=2);shape(d,x+155,y+105,'*',yellow,1.35)
 d.rectangle((x+293,y+46,x+432,y+136),fill='#e7f0f3',outline=ink,width=2);txt(d,(x+362,y+77),'DATA',18);txt(d,(x+362,y+103),'PRIBADI',17)
 coords={'P':(x+33,y+25,x+444,y+171),'Q':(x+34,y+27,x+276,y+172),'R':(x+115,y+27,x+276,y+172),'S':(x+279,y+27,x+445,y+172)}[l]
 d.rectangle(coords,outline=green,width=6)
save(55,im,'Q','Green frame Q whole art excludes private-data placeholder; P includes both; R cuts art; S private only.')
im,d=base(950,490,'Daftar persiapan karya')
for i,(l,no,done) in enumerate([('Judul',1,1),('Gambar',1,1),('Keterangan',2,1)]):
 y=85+i*123;card(d,25,y,900,105,'');txt(d,(150,y+53),l,26)
 for j in range(no):
  x=405+j*187;d.rectangle((x,y+19,x+66,y+85),fill=pale,outline=ink,width=3)
  if j<done:ln(d,[(x+10,y+50),(x+25,y+65),(x+56,y+32)],green,7)
save(60,im,'kalimat keterangan kedua','Title and image checked, first of 2 descriptions checked.')
def table(n,title,headers,rs,ans,desc,w=1000):
 h=75+80*(len(rs)+1);im,d=base(w,h,title);card(d,25,75,w-50,h-85,'');cw=(w-80)/len(headers)
 for j,l in enumerate(headers):txt(d,(40+cw*(j+.5),115),l,23 if len(l)<15 else 18)
 for i,row in enumerate(rs):
  y=75+80*(i+1);ln(d,[(40,y),(w-40,y)],'#9ab4c4',2)
  for j,l in enumerate(row):txt(d,(40+cw*(j+.5),y+40),str(l),23 if len(str(l))<15 else 17)
 save(n,im,ans,desc)
table(69,'Uji alat bantu untuk lima murid',['Cara','Berhasil mengenali','Salinan baru'],[['P','3','Tidak'],['Q','5','Tidak'],['R','5','Ya'],['S','3','Tidak']],'Q','Q meets >=4, no copy.')
im,d=base(1100,570,'Enam alat bantu')
for i,(k,l) in enumerate([('tablet','Tablet gambar'),('ruler','Penggaris nyata'),('kamera','Kamera'),('speaker','Speaker'),('printer','Printer'),('audio','Perekam')]):
 x=25+(i%3)*360;y=75+(i//3)*235;tile(d,x,y,345,215)
 device(d,x+172,y+87,k,.95);txt(d,(x+172,y+183),l,21)
save(71,im,'tablet dengan aplikasi gambar dan penggaris nyata','Six generic devices including tablet app and physical ruler.')
table(74,'Empat rencana berdasarkan menit',['Rencana','1','2','3','4'],[['P','Rekam','Rekam','Tulis','Tulis'],['Q','Tulis','Rekam','Rekam','Tulis'],['R','Tulis','Tulis','Rekam','Rekam'],['S','Tulis','Tulis','-','-']],'R','Only R writes1-2, records3-4.')
im,d=base(1000,450,'Gambar benda dan catatan jumlah')
card(d,25,75,470,345,'');txt(d,(260,110),'Gambar bentuk',24)
for i,(k,c) in enumerate(zip('CTS','BGR')):shape(d,120+i*139,220,k,cl[c],1.25)
# card record counts and names
card(d,515,75,460,345,'');txt(d,(745,110),'Catatan jumlah',24)
for j,(name,n) in enumerate([('Bulatan',4),('Segitiga',2),('Persegi',3)]):
 y=170+j*85;txt(d,(650,y),name,24);txt(d,(891,y),str(n),28)
save(77,im,'gunakan gambar contoh untuk menunjukkan bentuk dan tabel untuk menyebut jumlah','Illustration sample forms, table totals4,2,3.')
table(80,'Pilihan menyiapkan lembar',['Rencana','Lembar cetak','Isi lengkap','Pemakaian'],[['P',2,'Ya','Dua kelompok'],['Q',1,'Tidak','Bergiliran'],['R',0,'Ya','Layar saja'],['S',1,'Ya','Bergiliran']],'S','S one complete sheet and shared turn.')
table(82,'Cara membuat catatan',['Cara','Nama','Gambar','Hasil','Waktu'],[['P','Ada','Tidak','Kertas','2 menit'],['Q','Ada','Ada','Kertas','3 menit'],['R','Ada','Ada','Kertas','4 menit'],['S','Ada','Ada','Layar','5 menit']],'Q','Q fastest complete on paper.')
im,d=base(1000,600,'Kartu pengenalan alat')
for i,l in enumerate('PQRS'):
 x=25+(i%2)*490;y=80+(i//2)*250;tile(d,x,y,470,230,l)
 if l!='Q':device(d,x+235,y+75,'ruler',1.1)
 if l in 'QRS':txt(d,(x+235,y+138 if l!='Q'else y+100),'Penggaris',24)
 if l in 'RS':txt(d,(x+235,y+173),'Mengukur panjang' if l=='R' else'Merekam suara',22)
save(86,im,'R','R pictured ruler plus name+correct function.')
table(90,'Empat rencana untuk dua kelompok',['Rencana','Kelompok P','Kelompok Q'],[['P','Sketsa saja','Sketsa saja'],['Q','Sketsa + rekam','Sketsa saja'],['R','Rekam saja','Rekam saja'],['S','Sketsa saja','Sketsa + rekam']],'Q','Only plan Q covers both, audio for P.')
im,d=base(1000,610,'Empat catatan tentang alat bunyi')
for i,l in enumerate('PQRS'):
 x=25+(i%2)*490;y=80+(i//2)*250;tile(d,x,y,470,230,l)
 if l in 'PRS':
  # generic bell sketch
  cx=x+120;cy=y+91;d.polygon([(cx-41,cy+47),(cx-29,cy-13),(cx,cy-44),(cx+29,cy-13),(cx+41,cy+47)],fill=yellow,outline=ink,width=2);circ(d,cx,cy+49,8,ink)
 if l in 'PQS':txt(d,(x+282,y+53),'Lonceng',25)
 if l in 'QRS':device(d,x+329,y+130,'fileaudio',.95)
save(95,im,'S','S sketch, name and playable audio representation; P lacks audio Q lacks sketch R lacks name.')
assert len(rec)==27
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='73',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original generic digital and nondigital tool pictograms and evidence diagrams',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1500,1440),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((740,690));x=i%2*750;y=i//2*720;sheet.paste(a,(x+(750-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
