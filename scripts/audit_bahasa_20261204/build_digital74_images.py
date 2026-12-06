"""Original observation, incomplete-information and evidence comparison diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-74';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/informatika-dan-literasi-digital/02-bagian-dasar-perangkat';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'id1-02.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);name=f'revisi-digital-bagian-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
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
# Desktop, actual relative positions; labels not names
im,d=base(1000,530,'Bagian komputer di meja');card(d,25,75,950,425,'')
device(d,440,215,'screen',1.65);device(d,440,420,'keyboard',1.1);device(d,675,413,'mouse',.8);device(d,805,226,'speaker',1.03)
for (x,y,l) in[(230,175,'P'),(255,420,'Q'),(680,480,'R'),(907,226,'S')]:tag(d,x,y,l)
straight(d,260,175,309,175);straight(d,284,420,349,420);straight(d,680,465,676,450);straight(d,884,226,849,226)
save(1,im,'P','P monitor, Q keyboard, R mouse, S speaker.')
im,d=base(900,540,'Bagian belakang tablet')
d.rounded_rectangle((240,90,660,480),radius=19,fill='#b6cad6',outline=ink,width=5)
circ(d,289,140,20,'#536b82');circ(d,289,140,10,'#8ebbd4');d.rectangle((660,173,673,227),fill=grey,outline=ink,width=2)
for j in range(5):circ(d,399+24*j,460,4,ink)
for x,y,l,x2,y2 in[(120,280,'P',245,280),(120,135,'Q',266,140),(775,201,'R',676,201),(730,460,'S',500,460)]:
 tag(d,x,y,l);straight(d,x+(18 if x<450 else -18),y,x2,y2)
save(7,im,'Q','Back tablet Q lens, P body, R side button, S speaker holes.')
im,d=base(1000,525,'Tampilan tablet latihan')
d.rounded_rectangle((80,75,920,490),radius=20,fill='#aac0ce',outline=ink,width=4);d.rectangle((104,100,896,460),fill=pale,outline=ink,width=2)
d.rectangle((155,138,720,215),fill='#e4edf2',outline=ink,width=3);txt(d,(205,176),'B',40);tag(d,690,176,'P')
for i,k in enumerate('ABCD'):
 x=160+i*136;d.rounded_rectangle((x,285,x+112,365),radius=6,fill='#e1ebf0',outline=ink,width=2);txt(d,(x+56,325),k,33)
tag(d,705,325,'Q');device(d,825,171,'speaker',.45);tag(d,825,224,'R');device(d,825,320,'kamera',.43);tag(d,825,373,'S')
save(9,im,'kotak teks P','Text B in P, key row Q, speaker R, camera S.')
im,d=base(1000,330,'Empat tombol pada kartu peraga')
for i,(l,k) in enumerate(zip('PQRS',['Volume','Kecerahan','Daya','Putar'])):
 x=25+i*245;tile(d,x,80,230,220,l);txt(d,(x+115,170),k,27)
save(12,im,'R','R Daya.')
devcards(15,'Empat bagian perangkat',['mouse','keyboard','kamera','speaker'],'Q','Q keyboard, P mouse, R camera, S speaker.',labels='PQRS')
im,d=base(1000,350,'Perbandingan tanda baterai')
for i,(l,n) in enumerate(zip('PQRS',[4,3,2,1])):
 x=30+i*245;tile(d,x,100,225,215,l)
 d.rectangle((x+25,148,x+190,215),fill=pale,outline=ink,width=3);d.rectangle((x+190,170,x+203,193),fill=ink)
 for j in range(4):d.rectangle((x+32+j*39,155,x+63+j*39,208),fill=green if j<n else '#e4e8ea',outline=ink,width=1)
save(18,im,'S','Same four cells; P4 Q3 R2 S1.')
im,d=base(1000,550,'Arah bunyi pada dua kegiatan')
for i,l in enumerate('PQ'):
 y=80+i*225;card(d,25,y,950,210,'');tag(d,64,y+30,l)
 if i==0:
  person(d,230,y+96,blue,.8);device(d,765,y+105,'mic',.85);txt(d,(230,y+177),'Pembaca',20);txt(d,(765,y+177),'Mikrofon',20)
 else:
  device(d,230,y+101,'speaker',.75);person(d,765,y+96,green,.8);txt(d,(230,y+177),'Speaker',20);txt(d,(765,y+177),'Pendengar',20)
 straight(d,335,y+100,650,y+100)
save(24,im,'merekam suara dengan mikrofon','P reader→microphone, Q speaker→listener.')
im,d=base(900,365,'Dua bagian perangkat');tile(d,25,80,415,260,'P');tile(d,460,80,415,260,'Q');device(d,233,205,'screen',1.3);device(d,668,205,'speaker',1.2);save(27,im,'P','P monitor, Q speaker.')
im,d=base(900,330,'Satu pilihan huruf')
for x,l in [(155,'Awal'),(450,'Tombol'),(745,'Hasil')]:txt(d,(x,95),l,25);card(d,x-100,128,200,120,'')
txt(d,(450,188),'M',40);txt(d,(745,188),'?',38);straight(d,265,188,340,188);straight(d,560,188,635,188)
save(30,im,'M','Empty initial, key M, result question mark.')
im,d=base(1000,730,'Empat susunan bagian')
for i,(l,ks) in enumerate(zip('PQRS',[['speaker','store','mic'],['mic','speaker','store'],['mic','store','speaker'],['store','mic','speaker']])):
 y=75+i*157;tag(d,60,y+72,l)
 for j,k in enumerate(ks):
  x=230+j*320;device(d,x,y+62,k,.7);txt(d,(x,y+130),{'speaker':'Speaker','mic':'Mikrofon','store':'Penyimpanan'}[k],21)
  if j<2:straight(d,x+100,y+62,x+220,y+62)
save(32,im,'R','R mic→storage→speaker.')
im,d=base(1000,580,'Merekam dan memperdengarkan')
card(d,25,80,950,225,'');tag(d,60,113,'P');person(d,250,177,blue,.8);device(d,750,180,'mic',.95);straight(d,355,180,630,180);txt(d,(250,268),'Sari membaca',22);txt(d,(750,268),'Mikrofon',22)
card(d,25,325,950,225,'');tag(d,60,355,'Q');device(d,215,430,'store',.75);device(d,500,430,'speaker',.75);person(d,785,430,green,.8);straight(d,310,430,420,430);straight(d,580,430,690,430);txt(d,(215,515),'Rekaman tersimpan',20);txt(d,(500,515),'Speaker',20);txt(d,(785,515),'Pendengar',20)
save(38,im,'Q','P live reader to mic; Q stored recording to speaker to listener.')
table(43,'Catatan dua percobaan',['Percobaan','Ketikan tampil','Bunyi terdengar'],[['P','Ya','Ya'],['Q','Ya','Tidak']],'keluaran bunyi','P and Q both text; only P sound.')
im,d=base(1000,365,'Jenis informasi yang masuk')
for i,(l,t) in enumerate(zip('PQR',['Teks','Gambar benda','Bunyi pembaca'])):
 x=25+i*325;tile(d,x,80,310,260,l);txt(d,(x+155,115),t,23)
 if i==0:txt(d,(x+155,205),'BOLA',35)
 elif i==1:shape(d,x+155,205,'C',blue,1.7)
 else:device(d,x+155,205,'fileaudio',1.2)
save(46,im,'papan ketik, kamera, mikrofon','P text, Q visual object, R voice audio representation.')
im,d=base(1000,490,'Dua keadaan tampilan')
for i,l in enumerate(['Pertama','Kedua']):
 x=25+i*490;card(d,x,80,470,380,'');txt(d,(x+235,115),l,25)
 textscreen(d,x+235,240,'A' if i==0 else 'B',.92)
 txt(d,(x+235,393),'Gambar A tersimpan ✓',23)
save(49,im,'gambar pertama masih tercatat tersimpan meski tidak sedang ditampilkan','A displayed then B displayed; A saved both.')
im,d=base(1000,620,'Empat kegiatan perangkat')
for i,(l,k,t) in enumerate(zip('PQRS',['screen','speaker','kamera','printer'],['Tulisan tampil','Bunyi terdengar','Mengambil foto','Cetakan keluar'])):
 x=25+(i%2)*490;y=80+(i//2)*260;tile(d,x,y,470,242,l)
 if l=='P':textscreen(d,x+235,y+105,'BUKU',.67)
 else:device(d,x+235,y+96,k,.95)
 txt(d,(x+235,y+182),t,24)
save(52,im,'P dan S','P text display, Q sound, R acquisition, S paper output.')
im,d=base(1000,510,'Dua cara menampilkan ketikan');tile(d,25,80,470,395,'P');tile(d,515,80,460,395,'Q')
textscreen(d,260,219,'D',1);device(d,260,370,'keyboard',.9);textscreen(d,745,256,'D',1.25,True)
save(55,im,'menampilkan hasil ketikan pada layar','P keyboard desktop, Q touch keys, D on both.')
im,d=base(1000,590,'Empat jalur')
for i,(l,k,t) in enumerate(zip('PQRS',['Papan ketik','Mikrofon','Printer','Speaker'],['Teks','Rekaman suara','Rekaman suara','Gambar diam'])):
 y=85+i*122;tag(d,60,y+49,l);card(d,130,y,300,99,'');txt(d,(280,y+49),k,24);straight(d,445,y+49,565,y+49);card(d,580,y,370,99,'');txt(d,(765,y+49),t,24)
save(58,im,'P dan Q','P keyboard to text; Q mic to recording; R printer→audio; S speaker→image.')
table(63,'Hasil uji dua berkas',['Berkas','Gambar terlihat','Bunyi terdengar'],[['A','Ya','Ya'],['B','Ya','Tidak']],'speaker pasti rusak','A image+audio, B image only.')
im,d=base(1000,370,'Dua hasil belajar');tile(d,25,80,470,265,'P');tile(d,515,80,460,265,'Q');textscreen(d,260,200,'MATA',.86);device(d,745,180,'fileaudio',1.25);txt(d,(745,273),'Rekaman ucapan',23)
save(66,im,'layar pada P','P MATA; Q audio only with generic label.')
table(69,'Kemampuan tiga perangkat',['Alat','Masukan huruf','Tampilan teks','Putar audio','Terima suara'],[['P','Ya','Ya','Tidak','Tidak'],['Q','Tidak','Ya','Ya','Tidak'],['R','Tidak','Tidak','Tidak','Ya']],'P lalu Q','P types/displays, Q audio playback/display, R mic only.',w=1150)
table(74,'Bagian yang tersedia di setiap meja',['Meja','Papan ketik','Layar','Speaker','Kamera'],[['P','Ada','Ada','Tidak','Tidak'],['Q','Tidak','Ada','Ada','Tidak'],['R','Ada','Ada','Ada','Ada'],['S','Ada','Ada','Ada','Tidak']],'S','S only all three and no camera.')
im,d=base(1000,450,'Papan huruf simulasi');card(d,25,75,950,345,'');txt(d,(500,112),'Kotak teks awal',23);card(d,275,142,450,83,'');txt(d,(500,183),'BR',40)
for i,t in enumerate(['A','I','U','Hapus']):
 x=65+i*230;tile(d,x,265,200,110);txt(d,(x+100,320),t,29)
save(77,im,'Hapus, lalu A','Initial BR and A,I,U,Hapus.')
table(80,'Daftar bagian di empat meja',['Meja','Layar','Speaker','Mikrofon'],[['P','Ada','Tidak','Ada'],['Q','Tidak','Ada','Ada'],['R','Ada','Ada','Tidak'],['S','Ada','Ada','Ada']],'R','Only R lacks mic, screen+speaker present.')
table(82,'Hasil percobaan tombol',['Tombol','Huruf tampil'],[['P','P'],['Q','?'],['R','R']],'P dan R telah berhasil; hasil Q belum diketahui','P/R display exact, Q not examined.')
im,d=base(1000,475,'Dua tingkat volume')
for i,(l,n) in enumerate(zip('PQ',[2,4])):
 x=25+i*490;tile(d,x,80,470,365,l);textscreen(d,x+235,190,'IKAN',.85);txt(d,(x+235,299),f'Volume {n}',25)
 for j in range(4):
  xx=x+145+j*48;d.rectangle((xx,325,xx+32,365),fill=blue if j<n else '#e3e8eb',outline=ink,width=2)
save(86,im,'kata IKAN kehilangan satu huruf','Same text IKAN; 2 vs 4 bars.')
table(90,'Hasil uji bagian perangkat',['Alat','Teks tampil','Audio terdengar','Foto baru diambil'],[['P','Ya','Tidak','Tidak'],['Q','Ya','Ya','Tidak'],['R','Tidak','Ya','Tidak'],['S','Ya','Ya','Ya']],'Q','Q fulfills two output needs, no photo.')
table(95,'Empat rencana hasil belajar',['Rencana','Teks','Rekam','Putar ulang','Cetak'],[['P','Ya','Ya','Tidak','Tidak'],['Q','Tidak','Ya','Ya','Tidak'],['R','Ya','Ya','Ya','Ya'],['S','Ya','Ya','Ya','Tidak']],'S','S text+record+play, no print.')
assert set(map(int,rec))=={int(x.split('|')[0])for x in(H/'id1-02.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='74',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original generic component diagrams and recorded result tables',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
