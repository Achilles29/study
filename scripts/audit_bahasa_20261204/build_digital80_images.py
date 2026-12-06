"""Original observation, incomplete-information and evidence comparison diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-80';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/informatika-dan-literasi-digital/08-istirahat-postur-keseimbangan';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'id1-08.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);name=f'revisi-digital-jeda-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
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
def panels(n,title,draw,ans,desc,w=1100,h=680):
 im,d=base(w,h,title);cw=(w-65)/2;ch=(h-100)/2
 for i,l in enumerate('PQRS'):
  x=25+(i%2)*(cw+15);y=78+(i//2)*(ch+10);tile(d,x,y,cw,ch,l);draw(d,x,y,cw,ch,l)
 save(n,im,ans,desc)
def seated(d,x,y,foot=True,back=True,front=True,scale=1):
 # Illustrative supported arrangement; no medically prescriptive angles.
 def p(a,b):return (x+a*scale,y+b*scale)
 def line(coords,c=ink,w=6):ln(d,[p(a,b)for a,b in coords],c,max(2,int(w*scale)))
 # chair seat and back
 line([(80,175),(151,175)],'#71869b',13)
 line([(88,176),(88,235)],'#71869b',7);line([(150,176),(150,235)],'#71869b',7)
 if back:line([(80,88),(80,174)],'#71869b',12)
 # child profile in chair, body supported close to back
 circ(d,*p(109,60),28*scale,'#e6be9e')
 circ(d,*p(125,56),3*scale,ink)
 d.rounded_rectangle((*p(88,92),*p(137,169)),radius=10,fill=green,outline=ink,width=3)
 line([(108,168),(168,169),(168,221)],'#506d88',17);line([(168,221),(193,221)],ink,7)
 line([(133,116),(173,135),(194,135)],'#e3b78f',10)
 # stable foot support, visually contacts sole; when absent ground lower
 if foot:
  d.rectangle((*p(148,226),*p(205,247)),fill='#b7c8d4',outline=ink,width=3)
 # stable desk and display in front or opposite side
 if front:
  line([(185,144),(390,144)],'#8498a7',10);line([(203,148),(203,245)],'#8498a7',8);line([(371,148),(371,245)],'#8498a7',8)
  textscreen(d,*p(309,83),'A',.56*scale)
 else:
  # screen to rear of seated person, deliberately not at work position
  line([(3,145),(63,145)],'#8498a7',7);line([(14,147),(14,245)],'#8498a7',5)
  textscreen(d,*p(30,101),'A',.34*scale)
 line([(12,249),(407,249)],'#aab9c3',3)
def pose1(d,x,y,w,h,l):
 seated(d,x+70,y+15,foot=l!='P',back=l!='R',front=l!='S',scale=.86)
panels(1,'Empat susunan tempat belajar',pose1,'Q','Q backrest, footrest, front display; P feet unsupported, R no backrest, S display not front.')
# use clear labels and safe movement alternative
def activity(d,x,y,w,h,l):
 if l=='S':
  person(d,x+160,y+109,green,.95);person(d,x+354,y+109,blue,.95)
  ln(d,[(x+130,y+104),(x+95,y+77)],ink,6);ln(d,[(x+190,y+104),(x+225,y+77)],ink,6)
  ln(d,[(x+325,y+104),(x+290,y+77)],ink,6);ln(d,[(x+384,y+104),(x+419,y+77)],ink,6)
  txt(d,(x+w/2,y+204),'Jeda gerak bersama guru',23)
 else:
  device(d,x+w/2,y+105,'screen'if l=='P'else'tablet',.9)
  txt(d,(x+w/2,y+204),{'P':'Melihat video','Q':'Membaca layar','R':'Melihat gambar di layar'}[l],23)
panels(4,'Empat kegiatan',activity,'S','Only S guided non-screen movement, not forced identical movement.')
def top_table(d,x,y,w,h,l):
 # top-view schematic, not actual handling instructions
 if l=='Q':
  d.polygon([(x+40,y+40),(x+w-30,y+80),(x+w-55,y+190),(x+26,y+150)],fill='#e6d5b7',outline=ink)
  device(d,x+w/2,y+110,'tablet',.8)
  txt(d,(x+w/2,y+222),'Permukaan miring',21)
 else:
  d.rectangle((x+38,y+32,x+w-38,y+186),fill='#e7d9bf',outline=ink,width=3)
  device(d,x+w-73 if l=='P'else x+w/2,y+106,'tablet',.83)
  if l=='S':circ(d,x+w-105,y+82,23,'#e6f0f5')
  txt(d,(x+w/2,y+218),{'P':'Dekat tepi','R':'Datar dan kering','S':'Ada minuman'}[l],22)
panels(7,'Tempat perangkat yang disiapkan guru',top_table,'R','R device centered on flat dry table; P near edge Q sloping S drink present.')
def worktop(d,x,y,w,h,l):
 d.rectangle((x+32,y+40,x+w-32,y+235),fill='#e6d7bf',outline=ink,width=3)
 device(d,x+130,y+125,'tablet',.8)
 if l in 'PR':
  d.rectangle((x+270,y+78,x+450,y+197),fill=pale,outline=ink,width=2);txt(d,(x+360,y+139),'Kertas',24)
 if l=='R':
  circ(d,x+225,y+70,23,'#bcdce9');txt(d,(x+224,y+35),'Minuman',17)
 if l=='Q':
  for j in range(3):book(d,x+257+j*75,y+123,blue,.9)
 if l=='S':device(d,x+350,y+128,'screen',1.1)
panels(10,'Empat susunan meja',worktop,'P','P device and clear paper, no drink; Q books crowd, R drink, S second screen.')
im,d=base(1000,410,'Dua tampilan kata')
for i,l in enumerate('PQ'):
 x=25+i*490;tile(d,x,80,460,300,l);textscreen(d,x+230,217,'BUKU',1.18)
 if l=='P':
  d.polygon([(x+240,139),(x+315,139),(x+381,294),(x+310,294)],fill='#e8f1f5',outline='#fdfdfd')
save(13,im,'Q','Same BUKU; P visible glare covers some letters.')
# overhead orientation schematic, chair/front indicator arrows
im,d=base(1000,525,'Dua letak layar dari atas')
for i,l in enumerate('PQ'):
 x=25+i*490;tile(d,x,80,460,415,l)
 d.rectangle((x+45,133,x+415,342),fill='#e2d4bb',outline=ink,width=3)
 d.rounded_rectangle((x+178,365,x+282,448),radius=13,fill='#aac5d3',outline=ink,width=3);circ(d,x+230,398,26,'#e6be9e');straight(d,x+230,360,x+230,315)
 device(d,x+343 if l=='P'else x+230,y:=205,'tablet',.7)
 if l=='P':straight(d,x+230,365,x+328,247)
save(16,im,'Q','Top view front direction arrow, Q screen ahead; P off to side.')
def strip(n,title,rows,ans,desc,maxcols=None):
 im,d=base(1100,100+len(rows)*115,title)
 for i,(l,parts)in enumerate(rows):
  y=80+i*115;tag(d,65,y+49,l)
  cw=925/(maxcols or max(len(x[1])for x in rows))
  for j,t in enumerate(parts):
   x=115+j*cw;card(d,x,y,cw-12,94,'')
   ss=t.split('\n')
   for k,s in enumerate(ss):
    txt(d,(x+(cw-12)/2,y+47+(k-(len(ss)-1)/2)*29),s,24 if len(s)<=16 else 19)
 save(n,im,ans,desc)
strip(19,'Dua rencana penggunaan layar',[('P',['Layar','Layar','Layar']),('Q',['Layar','Jeda tanpa layar','Layar'])],'Q','Q non-screen break between two screens.')
labelsets=[('P','Rak buku'),('Q','Tempat minum'),('R','Rak alat'),('S','Meja seni')]
im,d=base(1000,620,'Empat tempat pada peta kelas')
for i,(l,t)in enumerate(labelsets):
 x=25+(i%2)*490;y=80+(i//2)*260;tile(d,x,y,470,240,l);txt(d,(x+235,y+40),t,29)
 if l in 'PR':
  d.rectangle((x+110,y+82,x+360,y+180),fill='#e2cfad',outline=ink,width=3);ln(d,[(x+110,y+130),(x+360,y+130)],ink,3)
  if l=='P':
   for j in range(3):book(d,x+165+j*70,y+102,blue,.38)
  else:device(d,x+235,y+104,'tablet',.5)
 elif l=='Q':circ(d,x+235,y+130,37,'#bcdce9')
 else:shape(d,x+235,y+132,'*',yellow,1.5)
save(22,im,'R','R Rak alat.')
im,d=base(1000,430,'Dua cara belajar tentang bentuk')
for i,l in enumerate('PQ'):
 x=25+i*490;tile(d,x,80,460,320,l)
 if l=='P':device(d,x+230,195,'screen',1.35)
 else:
  for j,k in enumerate('CTS'):
   tile(d,x+68+j*110,153,100,120);shape(d,x+118+j*110,207,k,['#438fbd','#67a16d','#d45e68'][j],.85)
 txt(d,(x+230,336),'Layar' if l=='P' else 'Kartu kertas',24)
save(25,im,'Q','Q paper shape cards.')
def bedtime(d,x,y,w,h,l):
 if l=='P':
  book(d,x+185,y+115,blue,1.2);d.rounded_rectangle((x+270,y+78,x+425,y+153),radius=22,fill='#d9e3ee',outline=ink,width=3);txt(d,(x+w/2,y+204),'Buku cetak lalu bersiap tidur',21)
 else:
  device(d,x+w/2,y+105,'tablet' if l!='R' else 'screen',1.0);txt(d,(x+w/2,y+204),{'Q':'Melihat ponsel','R':'Menonton video','S':'Bermain di tablet'}[l],23)
panels(28,'Kegiatan setelah waktu layar',bedtime,'P','P print book and sleep prep; others screen.')
strip(31,'Dua jadwal tujuh menit',[('P',['Contoh layar\n4 menit','Video tambahan\n2 menit','Kartu\n1 menit']),('Q',['Contoh layar\n4 menit','Kartu\n3 menit'])],'Q','Q4 example3 cards, P extra screen2 and only1 card.')
im,d=base(1100,455,'Dua ukuran tulisan pada jarak yang sama')
for i,l in enumerate('PQ'):
 x=25+i*540;tile(d,x,80,520,345,l)
 d.rounded_rectangle((x+153,120,x+367,273),radius=11,fill='#a8c2ce',outline=ink,width=3);d.rectangle((x+165,134,x+355,259),fill=pale,outline=ink,width=2)
 txt(d,(x+260,197),'BUKU',23 if l=='P'else 43)
 txt(d,(x+260,325),'Letak layar sama',23)
save(34,im,'Q','Same screen positions, Q larger text.')
strip(37,'Empat susunan kegiatan',[('P',['Lihat contoh','Diskusi','Jeda']),('Q',['Jeda','Lihat contoh','Diskusi']),('R',['Lihat contoh','Jeda','Diskusi']),('S',['Lihat contoh','Lihat contoh','Diskusi'])],'R','R example, pause, discuss.')
table(40,'Hasil uji membaca pada lima murid',['Tampilan','Nyaman membaca','Jumlah murid'],[['P','2','5'],['Q','5','5']],'Q','P2, Q5, reported comfort.')
def layout43(d,x,y,w,h,l):
 d.rectangle((x+40,y+34,x+w-40,y+197),fill='#e6d7ba',outline=ink,width=3)
 # front view overhead with person bottom; position of paper visually different
 circ(d,x+w/2,y+224,17,'#e6be9e');straight(d,x+w/2,y+207,x+w/2,y+174)
 device(d,x+w/2 if l!='Q'else x+110,y+80,'tablet',.65)
 if l!='R':
  if l=='P':px=x+w-124;py=y+48
  else:px=x+w/2+100;py=y+137
  d.rectangle((px-48,py-28,px+48,py+28),fill=pale,outline=ink,width=2);txt(d,(px,py),'Kertas',17)
 if l=='P':txt(d,(x+150,y+168),'Kertas jauh',18)
panels(43,'Empat rancangan meja belajar',layout43,'S','S screen centred and nearby paper; P paper far, Q screen side, R no paper.')
table(46,'Catatan kegiatan Danu',['Kegiatan','Layar?','Durasi'],[['Lihat contoh','Ya','3 menit'],['Diskusi lisan','Tidak','2 menit'],['Periksa gambar','Ya','2 menit'],['Susun kartu','Tidak','1 menit']],'lima menit','Screen3+2=5.')
im,d=base(1100,500,'Dua area kegiatan')
for i,l in enumerate('PQ'):
 x=25+i*540;tile(d,x,80,520,390,l)
 txt(d,(x+260,145),'Siap untuk menggambar'if l=='P'else'Belum diperiksa',24)
 if l=='P':
  d.rectangle((x+65,200,x+455,350),fill='#e6d6ba',outline=ink,width=3);d.rectangle((x+150,225,x+370,324),fill=pale,outline=ink,width=3);device(d,x+110,268,'pencil',.47)
 else:
  d.rectangle((x+65,200,x+455,350),fill='#e6d6ba',outline=ink,width=3);device(d,x+260,267,'tablet',.96)
save(48,im,'P','P ready paper area, Q awaiting review.')
strip(50,'Dua jadwal enam menit',[('P',['Layar\n6 menit']),('Q',['Contoh layar\n3 menit','Diskusi lisan\n3 menit'])],'Q','Q both example and discussion.')
table(53,'Hasil uji empat cara',['Cara','Tulisan terbaca','Suara nyaman'],[['P','Ya','Tidak'],['Q','Tidak','Ya'],['R','Ya','Ya'],['S','Tidak','Tidak']],'R','R both observed criteria.')
im,d=base(1100,474,'Dua tempat duduk peraga')
for i,l in enumerate('PQ'):
 x=25+i*540;tile(d,x,80,520,365,l);seated(d,x+65,105,foot=l=='Q',back=True,front=True,scale=.95)
save(55,im,'Q','Both backs supported, Q feet supported; no fixed posture prescription.')
table(57,'Pilihan saat menunggu giliran',['Kartu','Kegiatan','Layar?','Area siap?'],[['P','Baca buku','Tidak','Ya'],['Q','Lihat video','Ya','Ya'],['R','Lihat layar','Ya','Tidak'],['S','Gambar kertas','Tidak','Tidak']],'P','P non-screen and prepared area.')
im,d=base(900,460,'Urutan kegiatan')
for i,(t,b) in enumerate([('Lihat gambar',True),('Jeda tanpa layar',False),('Susun kartu',False)]):
 y=80+i*120;card(d,25,y,850,105,'');txt(d,(345,y+53),t,28)
 d.rectangle((690,y+23,747,y+80),fill=pale,outline=ink,width=3)
 if b:ln(d,[(700,y+51),(715,y+66),(736,y+35)],green,6)
save(60,im,'jeda tanpa layar','First done, second break next.')
strip(61,'Empat jadwal delapan menit',[('P',['Contoh\n3 menit','Video\n2 menit','Gambar\n3 menit']),('Q',['Jeda\n2 menit','Contoh\n3 menit','Gambar\n3 menit']),('R',['Contoh\n3 menit','Jeda\n2 menit','Gambar\n3 menit']),('S',['Contoh\n3 menit','Jeda\n2 menit','Gambar\n2 menit','Lain\n1 menit'])],'R','R required order and durations.')
table(64,'Empat rencana sepuluh menit',['Rencana','Layar','Kartu kertas','Jeda'],[['P','6 menit','2 menit','2 menit'],['Q','5 menit','3 menit','2 menit'],['R','5 menit','5 menit','0 menit'],['S','5 menit','0 menit','5 menit']],'Q','Q screen<=5, both nonzero other activities.')
table(67,'Pemeriksaan empat area',['Area','Sudah siap','Ruang kertas','Di jalur lewat'],[['P','Ya','Ada','Ya'],['Q','Ya','Tidak','Tidak'],['R','Belum','Ada','Tidak'],['S','Ya','Ada','Tidak']],'S','S ready, paper, no walkway.')
def layout69(d,x,y,w,h,l):
 # same two instruction lines on screen in all panels; glare on Q only
 sx=x+25;sy=y+42
 d.rounded_rectangle((sx,sy,sx+230,sy+145),radius=10,fill='#a9c1cf',outline=ink,width=3);d.rectangle((sx+14,sy+12,sx+216,sy+133),fill=pale,outline=ink,width=2)
 for j,t in enumerate(['Pilih bentuk','Tulis nama']):txt(d,(sx+115,sy+50+j*45),t,22)
 if l=='Q':d.polygon([(sx+116,sy+13),(sx+194,sy+13),(sx+215,sy+133),(sx+145,sy+133)],fill='#e5edf4')
 if l!='P':
  px=x+275;py=y+42;d.rectangle((px,py,px+214,py+145),fill=pale,outline=ink,width=3)
  txt(d,(px+107,py+21),'Kartu cetak',20)
  for j,t in enumerate(['Pilih warna','Tulis angka']if l=='S'else['Pilih bentuk','Tulis nama']):txt(d,(px+107,py+60+j*42),t,20)
panels(69,'Empat tampilan dan kartu cetak',layout69,'R','R clear screen and identical printed instructions; P no print Q glare S different text.')
strip(71,'Empat jadwal tujuh menit',[('P',['Layar\n2 menit','Jeda\n1 menit','Layar\n2 menit','Kartu\n2 menit']),('Q',['Layar\n4 menit','Jeda\n1 menit','Kartu\n2 menit']),('R',['Layar\n2 menit','Layar\n2 menit','Kartu\n2 menit','Jeda\n1 menit']),('S',['Layar\n2 menit','Jeda\n1 menit','Kartu\n4 menit'])],'P','P two screen segments with break and cards.')
table(74,'Empat area untuk tugas',['Area','Sudah siap','Ruang kertas','Bunyi nyaman'],[['P','Ya','Tidak','Ya'],['Q','Ya','Ada','Ya'],['R','Ya','Ada','Tidak'],['S','Belum','Ada','Ya']],'Q','Q all3.')
table(77,'Catatan putaran kelas',['Putaran','Waktu layar','Jeda tanpa layar'],[['P','5 menit','2 menit'],['Q','4 menit','1 menit'],['R','6 menit','1 menit'],['S','4 menit','2 menit']],'S','S <=4 and >=2.')
table(80,'Empat rencana giliran',['Rencana','Kelompok A','Jeda','Kelompok B'],[['P','Menit 1–2','Menit 4','Menit 2–3'],['Q','Menit 1–2','Menit 5','Menit 3–4'],['R','Menit 1–2','Menit 3','Menit 4–5'],['S','Menit 1','Menit 2','Menit 3–4']],'R','R2 minutes each, one pause between.')
table(82,'Empat pilihan penyelesaian',['Cara','Pakai layar','Sudah diizinkan','Hasil gambar'],[['P','Tidak','Ya','Ada'],['Q','Ya','Ya','Ada'],['R','Tidak','Belum','Ada'],['S','Tidak','Ya','Tidak']],'P','P all3.')
table(85,'Hasil uji dua kelompok',['Kartu','Kelompok A','Kelompok B'],[['P','5','3'],['Q','3','5'],['R','4','5'],['S','3','3']],'R','R both >=4 reports.')
strip(88,'Empat jadwal kegiatan',[('P',['Contoh layar\n5 menit','Jeda\n1 menit','Kartu\n2 menit']),('Q',['Contoh layar\n3 menit','Diskusi\n2 menit','Jeda\n1 menit','Kartu\n2 menit']),('R',['Contoh layar\n3 menit','Diskusi\n2 menit','Kartu\n2 menit','Jeda\n1 menit']),('S',['Contoh layar\n3 menit','Jeda\n1 menit','Kartu\n4 menit'])],'Q','Q required 3/2/1/2 order.')
table(90,'Empat hasil revisi jadwal',['Rencana','Layar','Diskusi','Gambar kertas'],[['P','4 menit','4 menit','2 menit'],['Q','4 menit','2 menit','2 menit'],['R','6 menit','2 menit','2 menit'],['S','4 menit','2 menit','4 menit']],'S','S screen4 discuss unchanged2 paper4, total10.')
strip(95,'Empat rencana belajar',[('P',['Contoh layar\n4 menit','Kartu\n6 menit']),('Q',['Jeda\n2 menit','Contoh layar\n4 menit','Kartu\n4 menit']),('R',['Contoh layar\n4 menit','Jeda\n2 menit','Kartu\n4 menit']),('S',['Contoh layar\n4 menit','Jeda\n2 menit','Kartu\n5 menit'])],'R','R required sequence total10, S11.')
assert set(map(int,rec))=={int(x.split('|')[0])for x in(H/'id1-08.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='80',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original illustrative classroom layout, activity and fictitious timing diagrams, no medical prescriptions',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
