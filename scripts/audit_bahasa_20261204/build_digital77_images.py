"""Original observation, incomplete-information and evidence comparison diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-77';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/informatika-dan-literasi-digital/05-konten-digital-sederhana';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'id1-05.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);name=f'revisi-digital-konten-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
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
def flower(d,x,y,s=1):
 for i in range(5):
  a=i*2*math.pi/5;circ(d,x+31*s*math.cos(a),y+31*s*math.sin(a),17*s,red)
 circ(d,x,y,15*s,yellow)
def paper(d,x,y,w,h,title='',font_size=24):
 d.rectangle((x,y,x+w,y+h),fill=pale,outline=ink,width=3)
 if title:txt(d,(x+w/2,y+30),title,font_size)
def bookopen(d,x,y,s=1):
 for dx in [-1,1]:
  xx=x+dx*43*s;d.polygon([(x,y-45*s),(xx+dx*38*s,y-58*s),(xx+dx*38*s,y+43*s),(x,y+56*s)],fill='#d8e9ef',outline=ink)
  for j in range(3):ln(d,[(x+dx*13*s,y-22*s+j*20*s),(x+dx*66*s,y-31*s+j*20*s)],blue,3)
 ln(d,[(x,y-45*s),(x,y+56*s)],ink,3)
def panels(n,title,draw,ans,desc,w=1100,h=610):
 im,d=base(w,h,title);cw=(w-65)/2;ch=(h-100)/2
 for i,l in enumerate('PQRS'):
  x=25+(i%2)*(cw+15);y=78+(i//2)*(ch+10);tile(d,x,y,cw,ch,l)
  draw(d,x,y,cw,ch,l)
 save(n,im,ans,desc)
im,d=base(820,490,'Kartu gambar')
card(d,70,75,680,380,'')
cx=410;cy=245
d.pieslice((cx-160,cy-145,cx+160,cy+145),180,360,fill=blue,outline=ink,width=4)
ln(d,[(cx,cy),(cx,cy+119),(cx+36,cy+119),(cx+49,cy+104)],ink,7)
for x,y in [(220,160),(265,130),(549,125),(600,163),(194,300),(624,300)]:
 ln(d,[(x,y),(x-9,y+27)],blue,6)
save(1,im,'Hujan turun','Umbrella and visible rain drops.')
im,d=base(950,400,'Dua tulisan berukuran sama')
for i,l in enumerate('PQ'):
 x=25+i*460;tile(d,x,80,440,285,l)
 d.rectangle((x+45,142,x+395,261),fill='#f6edce' if l=='P'else '#819aa4',outline=ink,width=2)
 txt(d,(x+220,200),'BUKU',57,ink if l=='P' else '#758d98')
save(4,im,'P','Same word/size, P much higher luminance contrast.')
im,d=base(850,570,'Rancangan poster')
paper(d,155,78,540,470)
txt(d,(425,145),'AYO MEMBACA',42)
# big cover overlays right half of title
d.rounded_rectangle((385,97,650,286),radius=5,fill='#c2d9e6',outline=ink,width=3)
bookopen(d,516,195,.95)
txt(d,(425,345),'Buka buku hari ini.',27)
shape(d,425,448,'*',yellow,.7)
save(7,im,'gambar yang menutupi judul','Large book illustration over title, small star below.')
def crop(d,x,y,w,h,l):
 cy=y+95
 shape(d,x+105,cy,'*',yellow,1.12);shape(d,x+241,cy,'S',blue,1.05);book(d,x+390,cy,green,1.1)
 coords={'P':(x+45,y+34,x+447,y+160),'Q':(x+44,y+34,x+301,y+160),'R':(x+44,y+34,x+241,y+160),'S':(x+343,y+34,x+437,y+160)}[l]
 d.rectangle(coords,outline=green,width=6)
panels(10,'Empat batas foto',crop,'Q','Q whole star and square, excludes book; P all, R cuts square, S book.')
def namecard(d,x,y,w,h,l):
 if l in 'PR':shape(d,x+w/2,y+77,'C',blue,1.15)
 if l in 'QR':txt(d,(x+w/2,y+164),'Bola',29)
panels(13,'Empat kartu nama benda',namecard,'R','R image and word, P image only Q word only S empty.')
im,d=base(1100,710,'Warna sebelum dan sesudah')
card(d,25,75,1050,150,'');txt(d,(205,153),'Awal',27);circ(d,550,150,44,blue)
for i,l in enumerate('PQRS'):
 x=25+(i%2)*540;y=245+(i//2)*220;tile(d,x,y,520,200,l)
 if l=='P':shape(d,x+260,y+85,'S',red,1.25)
 elif l=='Q':circ(d,x+260,y+85,40,blue)
 elif l=='R':
  d.ellipse((x+220,y+45,x+300,y+125),fill=pale,outline=red,width=5)
 else:circ(d,x+260,y+85,40,red)
save(16,im,'S','Red filled circle S with same dark outline.')
def bound(d,x,y,w,h,l):
 px=x+102;py=y+35;pw=300;ph=160
 paper(d,px,py,pw,ph)
 if l=='P':txt(d,(px+pw-25,py+55),'BACA',32)
 elif l=='Q':txt(d,(px+pw/2,py+55),'BACA',32)
 elif l=='R':txt(d,(px+pw/2,py+5),'BACA',32)
 else:txt(d,(px+pw/2,py+ph-6),'BACA',32)
panels(19,'Batas halaman dan judul',bound,'Q','Q entire title inside; P right, R above, S below crosses.')
im,d=base(1100,370,'Empat bentuk catatan')
for i,(l,k) in enumerate(zip('PQRS',['picture','text','audio','paper'])):
 x=25+i*268;tile(d,x,80,250,260,l)
 if k=='picture':shape(d,x+125,190,'T',green,1.5);txt(d,(x+125,275),'Gambar',22)
 elif k=='text':txt(d,(x+125,180),'BOLA',35);txt(d,(x+125,275),'Teks',22)
 elif k=='audio':device(d,x+125,186,'fileaudio',1.1);txt(d,(x+125,275),'Rekaman ucapan',21)
 else:device(d,x+125,183,'printer',.95);txt(d,(x+125,275),'Hasil cetak',22)
save(22,im,'R','R audio symbol with label.')
im,d=base(1000,400,'Tiga panel cerita')
for i,l in enumerate(['Ambil buku','Buka buku','?']):
 x=25+i*325;tile(d,x,80,310,290);txt(d,(x+155,110),l,24)
 if i==0:
  person(d,x+100,190,green,.9);book(d,x+235,221,blue,.9);ln(d,[(x+126,218),(x+210,221)],ink,4)
 elif i==1:bookopen(d,x+155,226,1.25)
 else:txt(d,(x+155,230),'?',65)
save(25,im,'membaca buku','Take book, open book, missing next panel.')
def stars(d,x,y,w,h,l):
 ss={'P':'*','Q':'**','R':'C','S':'*C'}[l]
 for j,k in enumerate(ss):shape(d,x+w/2+(j-(len(ss)-1)/2)*115,y+99,k,yellow if k=='*' else blue,1.2)
panels(28,'Empat kartu bentuk',stars,'P','P one star only.')
im,d=base(1000,460,'Dua kartu untuk tema membaca')
for i,l in enumerate('PQ'):
 x=25+i*490;tile(d,x,80,460,350,l);txt(d,(x+230,139),'AYO MEMBACA',29)
 if l=='P':bookopen(d,x+230,267,1.45)
 else:shape(d,x+230,267,'C',blue,1.8)
save(31,im,'P','P title+open book, Q title+ball.')
def layoutflower(d,x,y,w,h,l):
 px=x+81;py=y+22;pw=350;ph=200
 paper(d,px,py,pw,ph)
 if l!='R':txt(d,(px+pw/2,py+34),'BUNGA',29)
 if l=='P':
  d.rectangle((px+120,py+8,px+255,py+77),fill='#dce8ef')
  flower(d,px+187,py+53,1.25)
 elif l=='Q':flower(d,px+pw-15,py+125,1.15)
 else:flower(d,px+175,py+125,1.15)
panels(34,'Empat rancangan kartu bunga',layoutflower,'S','S complete title and flower; P overlaps Q exceeds right boundary R no title.',h=650)
im,d=base(1100,850,'Tiga tahap dalam empat susunan')
seq={'P':['CS','C','CSL'],'Q':['C','CL','CL'],'R':['C','CS','CSL'],'S':['C','CL','CSL']}
for i,l in enumerate('PQRS'):
 y=75+i*187;tag(d,64,y+80,l)
 for j,k in enumerate(seq[l]):
  x=145+j*310;tile(d,x,y,275,160)
  circ(d,x+137,y+48,28,red)
  if 'S' in k:ln(d,[(x+137,y+76),(x+137,y+130)],green,6)
  if 'L'in k:d.ellipse((x+139,y+91,x+199,y+113),fill=green,outline=ink,width=2)
save(37,im,'R','R C→C+stem→C+stem+leaf.')
im,d=base(1100,720,'Kartu awal dan empat hasil')
card(d,25,75,1050,155,'');txt(d,(180,110),'Awal',24);txt(d,(560,110),'BINTANG',26)
for j in range(3):shape(d,435+j*120,176,'*',yellow,.83)
for i,l in enumerate('PQRS'):
 x=25+(i%2)*540;y=250+(i//2)*220;tile(d,x,y,520,200,l)
 if l!='R':txt(d,(x+260,y+36),'BINTANG',25)
 for j in range({'P':3,'Q':2,'R':2,'S':1}[l]):
  m={'P':3,'Q':2,'R':2,'S':1}[l];shape(d,x+260+(j-(m-1)/2)*100,y+112,'*',yellow,.88)
save(40,im,'Q','Q same title,2 stars; P3 R lacks title S1.')
im,d=base(900,530,'Pratinjau batas cetak')
paper(d,120,80,560,400,'BACA',36)
bookopen(d,640,305,1.7)
save(43,im,'gambar buku keluar dari batas halaman','Book extends beyond right page; BACA complete.')
def priv(d,x,y,w,h,l):
 if l in 'PRS':txt(d,(x+w/2,y+39),'BENTUK',29)
 if l in 'PQS':shape(d,x+w/2,y+118,'T',green,1.25)
 if l=='P':
  d.rectangle((x+w-130,y+155,x+w-15,y+210),fill='#e3e9eb',outline=ink,width=2);txt(d,(x+w-72,y+171),'DATA',15);txt(d,(x+w-72,y+193),'PRIBADI',15)
panels(46,'Empat contoh isi poster',priv,'S','S title+shape without private placeholder.')
table(49,'Uji memahami pesan',['Kartu','Murid berhasil','Jumlah murid'],[['P','2','5'],['Q','5','5']],'Q','Q5/5 vs P2/5.')
im,d=base(1100,715,'Kartu sebelum dan sesudah')
card(d,25,75,1050,150,'');txt(d,(200,123),'Awal',24);txt(d,(460,150),'BOLA',31);shape(d,700,150,'C',blue,1.1)
for i,l in enumerate('PQRS'):
 x=25+(i%2)*540;y=245+(i//2)*230;tile(d,x,y,520,210,l)
 txt(d,(x+260,y+40),'BOLA' if l=='Q' else 'BOLU',29)
 shape(d,x+260,y+119,'S' if l=='S'else'C',blue if l=='P' else red,1.2)
save(52,im,'R','R BOLU red circle. P text only Q color only S wrong shape.')
table(55,'Daftar sumber ilustrasi',['Kartu','Asal gambar','Status persetujuan'],[['P','Contoh','Belum diperiksa'],['Q','Contoh','Disetujui'],['R','Buatan sendiri','Disetujui'],['S','Contoh','Menunggu']],'Q','Q approved example.')
im,d=base(1000,430,'Tata letak sebelum dan sesudah')
for i,l in enumerate('PQ'):
 x=25+i*490;tile(d,x,80,460,320,l)
 for j,t in enumerate(['AYO MEMBACA','Buka buku hari ini.']):
  txt(d,(x+230,160+j*(34 if l=='P' else 80)),t,25)
save(57,im,'susunan tulisan lebih renggang, tanpa mengubah pesan','Identical two text rows, Q larger gap.')
im,d=base(1020,505,'Hasil uji empat kalimat')
card(d,25,75,970,405,'')
for x,t in [(115,'Kartu'),(510,'Kalimat'),(905,'Waktu')]:txt(d,(x,118),t,25)
for i,(l,t,v) in enumerate([('P','Aku suka warna merah.','9 detik'),('Q','Daunnya hijau.','8 detik'),('R','Ini buku.','6 detik'),('S','Aku melihat balon biru.','10 detik')]):
 y=155+i*80;ln(d,[(45,y),(975,y)],'#9ab4c4',2);txt(d,(115,y+40),l,27);txt(d,(510,y+40),t,27);txt(d,(905,y+40),v,25)
save(60,im,'Q','Q color and <=8 seconds.')
def countcard(d,x,y,w,h,l):
 txt(d,(x+w/2,y+40),'WARNA'if l=='Q'else'BENTUK',29)
 ks={'P':'CCCS','Q':'CCS','R':'CCS','S':'CC'}[l]
 for j,k in enumerate(ks):shape(d,x+w/2+(j-(len(ks)-1)/2)*85,y+128,k,blue if k=='C'else green,.8)
panels(61,'Empat rancangan kartu bentuk',countcard,'R','R BENTUK, exactly2 circles1 square.')
def contentsteps(d,x,y,w,h,l):
 px=x+35;py=y+23;pw=w-70;ph=h-62
 paper(d,px,py,pw,ph,'AYO BACA',24)
 txt(d,(px+105,py+81),'1. Buka buku',20)
 if l!='P':txt(d,(px+105,py+132),'2. Baca buku',20)
 if l!='S':
  if l=='R':
   d.rectangle((px+50,py+62,px+220,py+162),fill='#c9dce7')
   bookopen(d,px+135,py+111,.85)
  else:bookopen(d,px+pw-105,py+113,.78)
panels(64,'Empat rancangan isi poster',contentsteps,'Q','Q title, two steps, image separated. P lacks step2 R overlap S no image.',h=670)
table(67,'Hasil uji naskah',['Naskah','Salam','Kalimat warna','Durasi'],[['P','Ada','Tidak','8 detik'],['Q','Tidak','Ada','9 detik'],['R','Ada','Ada','13 detik'],['S','Ada','Ada','12 detik']],'S','S both contents <=12.')
def preview(d,x,y,w,h,l):
 px=x+75;py=y+26;pw=w-150;ph=h-72
 paper(d,px,py,pw,ph)
 if l=='P':txt(d,(px+pw-20,py+30),'BUKU',29)
 else:txt(d,(px+pw/2,py+30),'BUKU',29)
 book(d,px+100,py+129,blue,1.1)
 if l!='S':book(d,px+pw-15 if l=='Q' else px+pw-100,py+129,red,1.1)
panels(69,'Empat pratinjau cetak',preview,'R','R title and two books inside; P title cut, Q second outside, S one.',h=660)
table(72,'Keterangan izin empat gambar',['Kartu','Objek','Izin penayangan'],[['P','Bola','Untuk guru saja'],['Q','Bola','Pameran kelas'],['R','Buku','Pameran kelas'],['S','Bola','Belum disetujui']],'Q','Only Q ball and permission classroom.',w=1100)
table(74,'Hasil uji dua rekaman',['Rekaman','Kalimat lengkap','Durasi'],[['P','Ya','15 detik'],['Q','Tidak','10 detik']],'belum ada rekaman yang memenuhi kedua syarat','P complete too long; Q short incomplete.')
table(77,'Riwayat tiga versi',['Versi','Urutan dibuat','Judul','Status'],[['P','Pertama','BUKU','Disetujui'],['Q','Kedua','BOLA','Disetujui'],['R','Ketiga','RODA','Belum disetujui']],'Q','Q newest approved version.')
table(80,'Uji dua kelompok pembaca',['Kartu','Kelompok A berhasil','Kelompok B berhasil'],[['P','4','2'],['Q','2','4'],['R','2','2'],['S','3','4']],'S','Only S at least3 in both.')
table(83,'Empat rencana membuat kartu',['Rencana','Judul','Gambar','Periksa','Total waktu'],[['P','Ada','Ada','Tidak','4 menit'],['Q','Ada','Ada','Ada','5 menit'],['R','Ada','Ada','Ada','6 menit'],['S','Ada','Tidak','Ada','4 menit']],'Q','Q complete and <=5 minutes.')
im,d=base(1100,730,'Kartu awal dan pilihan hasil')
card(d,25,75,1050,155,'');txt(d,(180,114),'Awal',24);txt(d,(550,108),'BENTUK',27);shape(d,453,180,'C',blue,.85);shape(d,650,180,'S',red,.85)
for i,l in enumerate('PQRS'):
 x=25+(i%2)*540;y=250+(i//2)*235;tile(d,x,y,520,215,l)
 txt(d,(x+260,y+34),'WARNA'if l=='S'else'BENTUK',27)
 ks='SC'if l=='Q'else'CS'
 cols=[blue,red] if l in 'QR' else [red,blue]
 for j,k in enumerate(ks):shape(d,x+180+j*160,y+120,k,cols[j],1.05)
save(85,im,'P','P same title and positions with red C blue S; Q swaps shape, R colors unchanged, S wrong title.')
def sixcells(d,x,y,w,h,l):
 ks={'P':['Judul','Judul','Gambar','Langkah','Langkah',''],'Q':['Judul','Gambar','Langkah','Langkah','Langkah',''],'R':['Judul','Gambar','Gambar','Langkah','Langkah',''],'S':['Judul','Gambar','Gambar','Langkah','Langkah','Langkah']}[l]
 for j,k in enumerate(ks):
  xx=x+28+(j%3)*157;yy=y+32+(j//3)*94
  d.rectangle((xx,yy,xx+143,yy+77),fill='#d8e6ed' if k else pale,outline=ink,width=2)
  if k:txt(d,(xx+71,yy+38),k,21)
panels(88,'Enam tempat pada setiap kartu',sixcells,'R','R1 title2 image2 step1 empty.',h=650)
def colors(d,x,y,w,h,l):
 txt(d,(x+w/2,y+35),'BENTUK'if l=='R'else'WARNA DAN BENTUK',24)
 ks='TTCC'if l=='P'else'TTTCC'
 for j,k in enumerate(ks):shape(d,x+w/2+(j-(len(ks)-1)/2)*88,y+122,k,(blue if l=='Q' else green) if k=='T'else yellow,.88)
panels(90,'Empat poster warna dan bentuk',colors,'S','S same title3 green triangles2 yellow circles.',h=630)
table(95,'Kelengkapan empat versi',['Versi','Gambar','Judul','Kalimat lengkap','Data pribadi'],[['P','Ada','Ada','Tidak','Tidak'],['Q','Ada','Ada','Ada','Tidak'],['R','Ada','Ada','Ada','Ada'],['S','Tidak','Ada','Ada','Tidak']],'Q','Q all required content and no private data.',w=1150)
assert set(map(int,rec))=={int(x.split('|')[0])for x in(H/'id1-05.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='77',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original visual learning content, layouts, and test tables',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
