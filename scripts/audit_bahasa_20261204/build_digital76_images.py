"""Original observation, incomplete-information and evidence comparison diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-76';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/informatika-dan-literasi-digital/04-ikon-dan-navigasi';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'id1-04.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);name=f'revisi-digital-ikon-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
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
def icon(d,cx,cy,k,s=1):
 if k=='home':
  d.polygon([(cx-40*s,cy-3*s),(cx,cy-43*s),(cx+40*s,cy-3*s)],fill=blue,outline=ink)
  d.rectangle((cx-30*s,cy-3*s,cx+30*s,cy+39*s),fill='#dce9ee',outline=ink,width=3);d.rectangle((cx-9*s,cy+13*s,cx+9*s,cy+39*s),fill=ink)
 elif k=='search':
  circ(d,cx-9*s,cy-9*s,25*s,pale);ln(d,[(cx+9*s,cy+10*s),(cx+37*s,cy+38*s)],ink,max(3,int(8*s)))
 elif k=='play':d.polygon([(cx-23*s,cy-40*s),(cx-23*s,cy+40*s),(cx+40*s,cy)],fill=blue,outline=ink)
 elif k=='pause':
  for q in [-24,9]:d.rectangle((cx+q*s,cy-36*s,cx+(q+15)*s,cy+36*s),fill=blue,outline=ink,width=2)
 elif k=='repeat':txt(d,(cx,cy),'↻',int(80*s))
 elif k=='help':circ(d,cx,cy,38*s,pale);txt(d,(cx,cy),'?',int(49*s))
 elif k in ['next','prev']:txt(d,(cx,cy),'→'if k=='next' else '←',int(68*s))
 else:raise ValueError(k)
def buttons(n,title,items,ans,desc):
 w=1100 if len(items)==4 else 1000;h=390
 im,d=base(w,h,title);cw=(w-50)/len(items)
 for i,(l,t,k) in enumerate(items):
  x=25+i*cw;tile(d,x,85,cw-12,275,l)
  if k:icon(d,x+(cw-12)/2,168,k,.82)
  txt(d,(x+(cw-12)/2,267 if k else 204),t,22 if len(t)>15 else 26)
 save(n,im,ans,desc)
buttons(1,'Empat tombol pada menu',[('P','Beranda','home'),('Q','Bantuan','help'),('R','Cari','search'),('S','Putar','play')],'P','P labeled home/beranda.')
buttons(5,'Menu kegiatan',[('P','Latihan',None),('Q','Contoh gambar',None),('R','Audio',None),('S','Petunjuk',None)],'Q','Q Contoh gambar.')
buttons(7,'Kartu pemutar cerita',[('P','Putar','play'),('Q','Jeda','pause'),('R','Berikutnya','next'),('S','Beranda','home')],'Q','Q pause.')
def sessions(n,rows,ans,desc):
 im,d=base(900,540,'Daftar sesi latihan')
 txt(d,(450,85),'✓ Selesai     ○ Belum selesai',23)
 for i,(l,t,done) in enumerate(rows):
  y=120+i*96;card(d,90,y,720,80,'');txt(d,(150,y+40),l,24);txt(d,(380,y+40),t,27)
  if done:txt(d,(730,y+40),'✓',39,green)
  else:circ(d,730,y+40,16,pale)
 save(n,im,ans,desc)
sessions(9,[('P','Sesi 1',False),('Q','Sesi 2',True),('R','Sesi 3',False),('S','Sesi 4',False)],'Sesi 2','Only session2 checked.')
buttons(13,'Tombol dengan bentuk yang sama',[('P','Baca',None),('Q','Perbesar',None),('R','Simpan',None),('S','Kembali',None)],'R','R Save.')
buttons(20,'Dua tombol cerita',[('P','Berikutnya','next'),('Q','Ulang bagian ini','repeat')],'Q','Q repeats same section; P next.')
im,d=base(1100,370,'Pilihan kegiatan pada kartu')
for i,(l,t) in enumerate(zip('PQRS',['Baca','Gambar','Audio','Belum tersedia'])):
 x=25+i*268
 if l!='S':tile(d,x,85,250,250,l);txt(d,(x+125,190),t,25)
 else:
  d.rectangle((x,85,x+250,335),fill='#e7e8e9')
  for j in range(0,250,26):
   ln(d,[(x+j,85),(x+min(j+13,250),85)],ink,3);ln(d,[(x+j,335),(x+min(j+13,250),335)],ink,3)
   ln(d,[(x,85+j),(x,85+min(j+13,250))],ink,3);ln(d,[(x+250,85+j),(x+250,85+min(j+13,250))],ink,3)
  txt(d,(x+125,190),t,21);txt(d,(x+125,312),l,21)
save(25,im,'S','S dashed and unavailable.')
buttons(30,'Empat arah pada kartu',[('P','Sebelumnya','prev'),('Q','Awal','home'),('R','Berikutnya','next'),('S','Bantuan','help')],'Q','Q Awal, P previous.')
def node(d,x,y,t,w=210,h=74,highlight=False):
 d.rounded_rectangle((x-w/2,y-h/2,x+w/2,y+h/2),radius=11,fill='#d3e8d7' if highlight else pale,outline=ink,width=4 if highlight else 2)
 txt(d,(x,y),t,22 if len(t)>12 else 25)
def connect(d,x1,y1,x2,y2,label=None):
 straight(d,x1,y1,x2,y2)
 if label:txt(d,((x1+x2)/2,(y1+y2)/2-18),label,18)
def tree(n,title,groups,ans,desc):
 im,d=base(1100,525,title);node(d,550,115,'Beranda',210,64)
 for i,(name,kids) in enumerate(groups):
  x=280+i*540;node(d,x,258,name,210,64)
  connect(d,550,147,x,226)
  for j,kid in enumerate(kids):
   xx=x+((j-(len(kids)-1)/2)*250);node(d,xx,425,kid,225,74);connect(d,x,290,xx,388)
 save(n,im,ans,desc)
tree(31,'Peta menu kegiatan',[('Bahasa',['Cerita Daun','Cerita Hujan']),('Seni',['Gambar Bunga'])],'Bahasa, lalu Cerita Daun','Home→Bahasa→Cerita Daun; Seni has Gambar Bunga.')
def pages(n,cur,total,ans,desc):
 im,d=base(1000,440,'Buku peraga')
 card(d,25,75,950,330,'')
 txt(d,(500,123),f'Halaman {cur} dari {total}',29)
 txt(d,(500,215),'Isi halaman',28)
 node(d,225,337,'Sebelumnya',250,74);node(d,775,337,'Berikutnya',250,74)
 save(n,im,ans,desc)
pages(33,2,5,'dua kali','Current2, target4, next twice.')
buttons(35,'Dua tombol dengan panah sama',[('P','Halaman sebelumnya','prev'),('Q','Kembali ke daftar cerita','prev')],'Q','P previous page; Q back to story list.')
sessions(37,[('P','Sesi 1',True),('Q','Sesi 2',False),('R','Sesi 3',True),('S','Sesi 4',False)],'Q','First unfinished Q2; S4 unfinished later.')
im,d=base(1250,480,'Peta menu buku')
for x,t in [(170,'Beranda'),(625,'Buku'),(1080,'Halaman Isi')]:node(d,x,215,t,220,80)
connect(d,280,195,515,195);txt(d,(397,158),'Buku',22)
connect(d,735,195,970,195);txt(d,(852,158),'Baca',22)
connect(d,970,247,735,247);txt(d,(852,290),'Kembali ke Buku',22)
# Direct home line from current to Beranda at bottom
ln(d,[(1080,255),(1080,373),(170,373)],ink,4);straight(d,170,373,170,255);txt(d,(625,402),'Beranda',23)
save(39,im,'Kembali ke Buku','Direct return Isi→Buku labeled Kembali ke Buku; separate home route.')
im,d=base(1000,460,'Status dan pilihan karya')
card(d,75,80,850,180,'');shape(d,220,169,'*',yellow,1.4);txt(d,(525,134),'Karya Bintang',29);txt(d,(550,201),'✓ Tersimpan',27,green)
for i,t in enumerate(['Buka contoh','Perbesar','Putar']):node(d,190+i*310,352,t,275,80)
save(41,im,'tanda Tersimpan pada karya','Status Tersimpan distinct from actions.')
buttons(43,'Halaman hasil latihan',[('P','Ringkasan nilai',None),('Q','Latihan baru',None),('R','Pembahasan',None),('S','Beranda',None)],'R','R Pembahasan.')
im,d=base(1000,375,'Urutan layar yang telah dikunjungi')
for i,l in enumerate('ABC'):
 x=170+i*330;node(d,x,185,l,205,105,l=='C')
 if i<2:connect(d,x+103,185,x+227,185)
txt(d,(830,280),'Sekarang',25)
save(45,im,'B','Visited A→B→C, C selected.')
table(47,'Hasil pencarian “Bentuk”',['Kartu','Judul','Kelas','Jenis'],[['P','Bentuk','1','Latihan'],['Q','Bentuk','2','Materi'],['R','Bentuk','2','Latihan'],['S','Bentuk','1','Materi']],'S','S grade1 Materi.')
im,d=base(1100,425,'Status karya saat ini');card(d,75,75,950,155,'');shape(d,225,150,'C',blue,1.2);txt(d,(645,150),'Belum tersimpan',29,red)
for i,(l,t)in enumerate(zip('PQRS',['Kembali','Simpan','Perbesar','Baca'])):
 x=25+i*268;tile(d,x,270,250,125,l);txt(d,(x+125,315),t,25)
save(49,im,'Q','Not saved label; Q Simpan.')
tree(53,'Dua jenis kegiatan',[('Materi',['Bentuk','Warna']),('Latihan',['Bentuk','Warna'])],'Beranda, Materi, Bentuk','Separate Materi and Latihan, both Bentuk/Warna.')
im,d=base(1100,650,'Daftar lengkap dan hasil pilihan')
for x,title,items in [(25,'Semua buku',[('Bentuk','Bentuk'),('Merah','Warna'),('Burung','Hewan'),('Biru','Warna'),('Hujan','Cuaca')]),(560,'Kategori Warna',[('Merah','Warna'),('Biru','Warna')])]:
 card(d,x,80,515,540,'');txt(d,(x+257,115),title,27)
 for i,(t,k) in enumerate(items):
  yy=152+i*87;card(d,x+25,yy,465,74,'');txt(d,(x+135,yy+37),t,25);txt(d,(x+367,yy+37),k,22)
save(60,im,'tiga','Five total; two after filter.')
im,d=base(1200,510,'Peta dari bacaan ke gambar')
node(d,600,125,'Beranda');node(d,170,350,'Bacaan',220,80,True);node(d,600,350,'Galeri');node(d,1010,350,'Gambar Awan',230)
connect(d,280,350,495,350);connect(d,705,350,895,350);connect(d,230,310,495,155);connect(d,600,162,600,313)
save(61,im,'dua','Bacaan→Galeri→Gambar Awan length2; via home length3.')
table(64,'Fungsi tombol pada latihan',['Tombol','Menyimpan','Tetap di halaman','Salinan baru'],[['P','Ya','Tidak','Tidak'],['Q','Ya','Ya','Ya'],['R','Ya','Ya','Tidak'],['S','Tidak','Ya','Tidak']],'R','R save yes, stay yes, copy no.')
im,d=base(1100,510,'Peta layar dan petunjuk')
node(d,550,120,'Beranda',230)
node(d,170,350,'Gambar 2',230,80,True);node(d,550,350,'Petunjuk 2',230,80);node(d,930,350,'Petunjuk 1',230,80)
connect(d,285,330,435,330);connect(d,435,370,285,370)
connect(d,205,310,435,105);connect(d,435,140,245,310)
connect(d,665,120,815,310)
save(67,im,'Gambar 2 → Petunjuk 2 → Gambar 2','Direct round trip avoiding home; P alternate through home, other routes fail.')
table(69,'Empat kartu berjudul Daun',['Kartu','Kelas','Jenis','Status'],[['P','1','Bacaan','Belum selesai'],['Q','1','Bacaan','Selesai'],['R','1','Audio','Belum selesai'],['S','2','Bacaan','Belum selesai']],'P','Only P grade1 reading unfinished.')
im,d=base(1200,550,'Dua keadaan daftar')
for i,(active,items)in enumerate([('Gambar',['Bunga','Bola']),('Audio',['Hujan','Lagu'])]):
 x=25+i*590;card(d,x,80,565,435,'');txt(d,(x+282,115),'Awal'if i==0 else 'Setelah pilih Audio',25)
 for j,t in enumerate(['Cerita','Gambar','Audio']):
  xx=x+100+j*180;node(d,xx,193,t,160,64,active==t)
 for j,t in enumerate(items):
  xx=x+150+j*265;tile(d,xx-110,265,220,190)
  if active=='Gambar':
   if j==0:
    for a in range(5):
     angle=a*2*math.pi/5;circ(d,xx+28*math.cos(angle),333+28*math.sin(angle),17,red)
    circ(d,xx,333,15,yellow)
   else:shape(d,xx,333,'C',blue,1.2)
  else:icon(d,xx,333,'play',.85)
  txt(d,(xx,414),t,25)
save(71,im,'dua','Audio tab then Hujan; two clicks.')
im,d=base(1100,475,'Status pemutar dua bagian')
for i,(l,n,status) in enumerate([('P',2,'Dijeda'),('Q',3,'Sedang diputar')]):
 x=25+i*540;card(d,x,80,515,365,'');txt(d,(x+257,114),f'{l} — Bagian {n}',27);txt(d,(x+257,190),status,25)
 for j,(k,t)in enumerate([('play','Putar'),('pause','Jeda'),('next','Berikutnya')]):
  xx=x+100+j*158;icon(d,xx,285,k,.7);txt(d,(xx,369),t,21)
save(74,im,'Putar lalu Jeda','P part2 paused, Q part3 playing.')
im,d=base(1000,470,'Hubungan empat layar')
node(d,140,330,'C',160,74,True);node(d,500,330,'D',160);node(d,860,330,'B',160);node(d,500,120,'A',160)
connect(d,220,330,420,330);connect(d,580,330,780,330);connect(d,580,120,805,293)
save(77,im,'Q','C→D→B; A→B only, no C→A/B.')
im,d=base(1200,530,'Peta dengan petunjuk')
for x,t in [(135,'Beranda'),(445,'Materi'),(755,'Petunjuk'),(1065,'Latihan')]:node(d,x,190,t,220,80)
for x in [135,445,755]:connect(d,x+110,190,x+200,190)
ln(d,[(135,230),(135,405),(1065,405)],ink,4);straight(d,1065,405,1065,230)
txt(d,(600,439),'Pilihan langsung',22)
save(80,im,'tiga','Home→Materi→Petunjuk→Latihan is3; direct skips help.')
table(82,'Keadaan setelah satu pilihan',['Pilihan','Halaman setelahnya','Status'],[['P','2','Belum tersimpan'],['Q','1','Tersimpan'],['R','3','Tersimpan'],['S','2','Tersimpan']],'S','S both page2 and saved.')
im,d=base(1000,540,'Peta enam layar')
node(d,500,110,'A',145,65,True);node(d,290,275,'B',145);node(d,780,275,'C',145);node(d,160,455,'D',145);node(d,420,455,'E',145);node(d,780,455,'F',145)
connect(d,445,142,325,238);connect(d,555,142,743,238)
connect(d,245,312,194,418);connect(d,335,312,386,418);connect(d,780,312,780,418)
save(85,im,'C','Exactly2A→D/E/F, C reached after one not two.')
im,d=base(1150,600,'Peta empat layar')
node(d,150,315,'C',175,80,True);node(d,1000,315,'B',175,80)
node(d,575,120,'A',175,80);node(d,575,505,'D',175,80)
connect(d,237,315,913,315);connect(d,235,283,487,145);connect(d,663,145,912,283)
connect(d,235,347,487,480);connect(d,663,480,912,347)
save(88,im,'C→B','Direct C→B vs via A/D, no A→D needed.')
table(90,'Lima kartu hasil pencarian',['Kartu','Judul','Jenis','Status'],[['P','Bunga','Gambar','Belum selesai'],['Q','Bunga','Gambar','Selesai'],['R','Daun','Gambar','Belum selesai'],['S','Bunga','Gambar','Belum selesai'],['T','Bunga','Audio','Belum selesai']],'dua','P,S satisfy all3.')
im,d=base(1250,530,'Peta menu kegiatan')
node(d,140,130,'Menu',190,70,True)
node(d,400,105,'Panduan',185,70);node(d,400,250,'Bahasa',185,70);node(d,400,395,'Musik',185,70)
node(d,740,250,'Daftar cerita',205,70);node(d,740,395,'Daftar lagu',205,70)
node(d,1110,250,'Cerita Bulan',210,70);node(d,1110,395,'Lagu Bulan',210,70)
connect(d,235,116,307,105);connect(d,205,165,307,235);connect(d,170,165,307,380)
connect(d,400,140,400,215);connect(d,493,250,637,250);connect(d,493,395,637,395);connect(d,843,250,1005,250);connect(d,843,395,1005,395)
save(95,im,'Menu → Bahasa → Daftar cerita → Cerita Bulan','3 choices via Bahasa to story; alternative via Panduan4, Musik only to song.')
assert set(map(int,rec))=={int(x.split('|')[0])for x in(H/'id1-04.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='76',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Generic original classroom navigation diagrams and result tables, no actual proprietary interface',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
