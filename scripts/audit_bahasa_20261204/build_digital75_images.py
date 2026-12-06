"""Original observation, incomplete-information and evidence comparison diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-75';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/informatika-dan-literasi-digital/03-instruksi-dan-urutan-langkah';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'id1-03.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);name=f'revisi-digital-urutan-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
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
def grid(n,title,rows,cols,cells,ans,desc,path=None,commands=None):
 # uniform large cell borders, no relative heading: arrows are absolute directions.
 h=100+rows*108+(115 if commands else 25);w=900
 im,d=base(w,h,title);x0=(w-cols*108)/2;y0=83
 for r in range(1,rows+1):
  for c in range(1,cols+1):
   x=x0+(c-1)*108;y=y0+(r-1)*108
   d.rectangle((x,y,x+108,y+108),fill=pale,outline=ink,width=2)
   k=cells.get((r,c),'')
   cx=x+54;cy=y+54
   if k=='*':shape(d,cx,cy,'*',yellow,1.2)
   elif k=='X':
    ln(d,[(cx-26,cy-26),(cx+26,cy+26)],red,7);ln(d,[(cx+26,cy-26),(cx-26,cy+26)],red,7)
   elif k=='H':
    d.rectangle((cx-26,cy-5,cx+26,cy+31),fill='#dec9a8',outline=ink,width=3);d.polygon([(cx-35,cy-6),(cx,cy-35),(cx+35,cy-6)],fill=red,outline=ink);d.rectangle((cx-8,cy+9,cx+8,cy+31),fill='#a78e73',outline=ink,width=2)
   elif k=='B':book(d,cx,cy,blue,.95)
   elif k=='C':circ(d,cx,cy,27,blue)
   elif k:txt(d,(cx,cy),k,32)
 if path:
  pts=[(x0+(c-.5)*108,y0+(r-.5)*108)for r,c in path]
  for a,b in zip(pts,pts[1:]):
   dx=b[0]-a[0];dy=b[1]-a[1];length=math.hypot(dx,dy)
   for j in range(1,7):
    f=j/8;d.ellipse((a[0]+f*dx-4,a[1]+f*dy-4,a[0]+f*dx+4,a[1]+f*dy+4),fill=blue)
 if commands:
  yy=y0+rows*108+24;txt(d,(130,yy+35),'Kartu:',24);klen=len(commands);xx=(w-(klen*96))/2+25
  for j,k in enumerate(commands):
   x=xx+j*96;tile(d,x,yy,82,73)
   if k in '↑↓←→':arrow(d,x+41,yy+36,{'↑':'U','↓':'D','←':'L','→':'R'}[k]) if False else txt(d,(x+41,yy+36),k,46)
   else:txt(d,(x+41,yy+36),k,30)
 save(n,im,ans,desc)
def checklist(n,title,items,dones,ans,desc):
 im,d=base(1100,365,title)
 for i,(l,t) in enumerate(items):
  x=25+i*268;tile(d,x,80,250,255,l)
  txt(d,(x+125,127),t,23)
  d.rectangle((x+88,167,x+162,241),fill=pale,outline=ink,width=3)
  if dones[i]:ln(d,[(x+100,205),(x+119,224),(x+150,181)],green,7)
 save(n,im,ans,desc)
grid(2,'Satu gerak ke kanan',3,3,{(2,2):'*',(1,2):'P',(2,3):'Q',(3,2):'R',(2,1):'S'},'Q','Q right of center star.')
checklist(5,'Tiga tahap menggambar',[('P','Pilih bentuk'),('Q','Gambar'),('R','Tulis nama')],[True,True,False],'menulis nama bentuk','P and Q checked, R not.')
grid(8,'Papan arah dua langkah',3,3,{(2,2):'*',(1,2):'P',(2,3):'Q',(1,3):'R',(3,2):'S'},'R','Star row2col2, up-right R.')
im,d=base(1000,330,'Empat kartu kegiatan')
for i,(l,t) in enumerate(zip('PQRS',['Siapkan','Gambar','Periksa','Simpan'])):
 x=25+i*245;tile(d,x,80,230,225,l);txt(d,(x+115,140),t,25)
 if l=='P':device(d,x+115,210,'pencil',.55)
 elif l=='Q':shape(d,x+115,209,'*',yellow,.95)
 elif l=='R':circ(d,x+115,207,31,pale);ln(d,[(x+99,207),(x+111,220),(x+133,190)],green,5)
 else:book(d,x+115,205,blue,.85)
save(11,im,'S','P prepare Q draw R inspect S save.')
im,d=base(900,345,'Satu kartu dan dua kotak');tile(d,25,80,240,235);shape(d,145,190,'*',yellow,1.7)
for x,l in [(340,'P'),(625,'Q')]:
 d.polygon([(x,150),(x+220,150),(x+198,285),(x+22,285)],fill='#b7d1de' if l=='P' else '#eed4a5',outline=ink);txt(d,(x+110,220),l,32)
save(14,im,'P','Star shape shown; two boxes P,Q.')
im,d=base(1000,350,'Empat kartu panah')
for i,(l,k) in enumerate(zip('PQRS','↑←→↓')):
 x=25+i*245;tile(d,x,85,230,240,l);txt(d,(x+115,188),k,93)
save(20,im,'S','P up, Q left, R right, S down.')
grid(23,'Papan dengan empat petak tujuan',3,3,{(2,2):'*',(2,1):'T',(2,3):'P',(3,2):'Q',(1,2):'R'},'T','T left of star.')
grid(27,'Mencapai rumah',3,3,{(2,2):'*',(1,2):'H'},'↑','House one up from star.')
im,d=base(900,345,'Isi kotak awal');card(d,75,85,750,228,'')
for i in range(5):
 x=105+i*143;tile(d,x,130,115,140,c='#d8eafb')
save(30,im,'tiga','Five clearly separated cards.')
grid(32,'Rute melalui petak yang boleh diinjak',3,3,{(2,2):'*',(1,3):'H',(1,2):'X'},'→ lalu ↑','Up blocked, right then up reaches house.')
checklist(35,'Empat kartu kegiatan',[('P','Siapkan'),('Q','Kerjakan'),('R','Periksa'),('S','Kumpulkan')],[True,True,False,False],'R','First two done, R check next.')
grid(38,'Papan tiga perpindahan',3,4,{(2,1):'*',(2,2):'P',(2,3):'Q',(3,3):'R',(1,3):'S'},'Q','Second right reaches Q.')
im,d=base(900,345,'Kartu terakhir dibatalkan')
for i,k in enumerate('→↑←'):
 x=90+i*250;tile(d,x,90,220,230);txt(d,(x+110,203),k,78)
 if i==2:
  ln(d,[(x+35,125),(x+185,285)],red,8);ln(d,[(x+185,125),(x+35,285)],red,8)
save(41,im,'dua','Three commands, last visibly crossed.')
grid(44,'Papan dan kartu semula',3,3,{(2,2):'*',(2,3):'P',(1,3):'Q',(3,2):'R',(3,3):'S'},'S','Original right-up; replacement right-down ends S.',commands=['→','↑'])
im,d=base(1050,345,'Lima kartu untuk dipilah')
for i,k in enumerate(['apple','C','banana','S','T']):
 x=25+i*205;tile(d,x,85,190,235)
 if k=='apple':
  circ(d,x+95,204,34,red);ln(d,[(x+95,170),(x+104,151)],ink,5);d.ellipse((x+105,149,x+130,162),fill=green);txt(d,(x+95,280),'Apel',22)
 elif k=='banana':
  d.pieslice((x+40,149,x+151,250),0,180,fill=yellow,outline=ink,width=2);d.pieslice((x+47,139,x+143,213),0,180,fill=pale,outline=pale);ln(d,[(x+42,200),(x+34,186)],ink,5);txt(d,(x+95,280),'Pisang',22)
 else:shape(d,x+95,202,k,blue,1.2)
save(47,im,'tiga','Apple, circle, banana, square, triangle.')
grid(49,'Papan dua rute',3,3,{(1,1):'*',(1,2):'R',(2,1):'S',(2,2):'T'},'ya, di petak T','Right-down and down-right both T.')
im,d=base(1000,650,'Keadaan awal dan empat hasil')
# top initial
card(d,25,75,950,150,'');txt(d,(155,110),'Awal:',24)
for j in range(3):shape(d,385+j*115,150,'C',blue,.9)
for i,(l,ks) in enumerate(zip('PQRS',['CCCS','CCS','CC','CCC'])):
 x=25+(i%2)*490;y=250+(i//2)*185;tile(d,x,y,470,165,l)
 for j,k in enumerate(ks):shape(d,x+235+(j-(len(ks)-1)/2)*90,y+65,k,blue if k=='C'else green,.85)
save(54,im,'Q','Initial3C; Q2C1S; P3C1S R2C S3C.')
im,d=base(1000,330,'Lima kartu berurutan')
for i,l in enumerate('PQRST'):
 x=25+i*195;tile(d,x,85,180,220);txt(d,(x+90,195),l,65)
save(57,im,'Q','P,Q,R,S,T left to right.')
grid(60,'Berhenti segera saat tiba di rumah',3,4,{(2,1):'*',(2,3):'H'},'dua','Right right reaches house before third.',commands=['→','→','↓'])
grid(61,'Rute dengan satu petak silang',3,4,{(2,1):'*',(1,2):'X',(1,3):'H'},'kartu kedua dan ketiga','Right-up blocked; right-right-up valid.',commands=['→','↑','→'])
grid(66,'Tiga langkah menuju rumah',3,4,{(1,1):'*',(1,2):'X',(2,3):'H'},'↓, →, →','Only down-right-right valid among options.')
im,d=base(1000,340,'Empat kartu yang dibaca')
for i,k in enumerate('CSCC'):
 x=25+i*245;tile(d,x,85,230,230);shape(d,x+115,200,k,blue if k=='C'else green,1.5)
save(69,im,'empat','C,S,C,C, initial2; +1-1+1+1=4.')
grid(71,'Melewati buku sebelum rumah',3,4,{(2,1):'*',(2,2):'B',(1,3):'H'},'hanya P','Only right-up-right visits book at row2col2.')
grid(74,'Mengulang pasangan dua gerakan',3,4,{(3,1):'*',(3,2):'P',(2,2):'Q',(2,3):'R',(1,3):'T'},'T','Up right up right ends T.')
grid(77,'Jalur bertitik dan kartu yang belum lengkap',3,4,{(2,1):'*',(1,4):'H'},'↑','Path right right up right; third unknown.',path=[(2,1),(2,2),(2,3),(1,3),(1,4)],commands=['→','→','?','→'])
table(80,'Jadwal kerja lima menit',['Rencana','1','2','3','4','5'],[['P','Rekam','Rekam','Judul','Judul','Periksa'],['Q','Judul','Rekam','Rekam','Judul','Periksa'],['R','Judul','Judul','Rekam','Rekam','Periksa'],['S','Judul','Judul','Rekam','Rekam','-']],'R','R title1/2 audio3/4 check5.',w=1100)
table(82,'Dua rencana kotak keping',['Kotak','Isi awal','Tindakan pertama','Tindakan kedua'],[['P','1','Ambil 2','Tambah 2'],['Q','4','Ambil 1','Tambah 2']],'Q saja','P invalid -2 from1; Q4→3→5.')
grid(85,'Mencari petak akhir',3,4,{(1,1):'*',(1,3):'P',(2,2):'Q',(1,2):'R',(2,3):'T'},'T','Any sequence of right,right,down ends T.')
im,d=base(1000,515,'Isi kotak sebelum dan sesudah')
for i,(title,ks) in enumerate([('Awal','CCSS'),('Hasil akhir','CCCS')]):
 x=25+i*490;card(d,x,85,470,405,'');txt(d,(x+235,120),title,25)
 for j,k in enumerate(ks):shape(d,x+235+(j%2-.5)*143,236+(j//2)*135,k,blue if k=='C'else green,1.2)
save(88,im,'ambil satu persegi','Initial2C2S, final3C1S (first +1C stated).')
grid(90,'Kumpulkan keping pada petak lingkaran',3,4,{(2,1):'*',(2,2):'C',(1,3):'C'},'dua','Right,up,right,down hits circle2 times.',commands=['→','↑','→','↓'])
table(95,'Tiga tindakan pada kotak keping',['Rencana','Pertama','Kedua','Ketiga'],[['P','Ambil','Tambah','Tambah'],['Q','Tambah','Ambil','Tambah'],['R','Tambah','Tambah','Ambil'],['S','Tambah','Ambil','Ambil']],'Q','Q1→3→2→4, P below min1, R above max4, S ends1.')
assert set(map(int,rec))=={int(x.split('|')[0])for x in(H/'id1-03.txt').read_text().splitlines()if '[GAMBAR:1]'in x}-{64}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='75',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original toy route boards and action-state diagrams',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
