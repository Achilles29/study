"""Original illustrations and fictional records of ordinary materials, no real-world safety certification."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-88';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sains-olimpiade-ipa/08-penyelidikan-mini-dan-cerita-bukti';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#283d51';blue='#4690b8';yellow='#efc85b';green='#6da781';red='#c9625d';grey='#a0aab0';brown='#b18459';pale='#fffdf6';bg='#eff5f8';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def tx(d,x,y,t,z=24,c=ink):d.multiline_text((x,y),str(t),font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=4)
def rect(d,b,c=pale):d.rounded_rectangle(b,radius=9,fill=c,outline='#a0b7c7',width=3)
def line(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def ellipse(d,b,c):d.ellipse(b,fill=c,outline=ink,width=2)
def base(w,h,t):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);tx(d,w/2,36,t,29);return im,d
def drop(d,x,y,s=1):
 d.polygon([(x,y-31*s),(x-18*s,y-2*s),(x-18*s,y+12*s),(x,y+25*s),(x+18*s,y+12*s),(x+18*s,y-2*s)],fill=blue,outline=ink);d.ellipse((x-18*s,y-8*s,x+18*s,y+28*s),fill=blue,outline=ink,width=2)
def state(d,x,y,k,s=1):
 if k=='round':ellipse(d,(x-43*s,y-43*s,x+43*s,y+43*s),green)
 elif k=='flat':d.rounded_rectangle((x-60*s,y-20*s,x+60*s,y+20*s),radius=int(15*s),fill=green,outline=ink,width=3)
 elif k=='square':rect(d,(x-40*s,y-40*s,x+40*s,y+40*s),green)
 elif k=='oval':ellipse(d,(x-52*s,y-31*s,x+52*s,y+31*s),green)
 elif k=='unknown':tx(d,x,y,'?',38)
 else:raise ValueError(k)
def star(d,x,y,r=50,c=yellow):
 pts=[(x+(r if j%2==0 else r*.45)*math.cos(j*math.pi/5-math.pi/2),y+(r if j%2==0 else r*.45)*math.sin(j*math.pi/5-math.pi/2))for j in range(10)]
 d.polygon(pts,fill=c,outline=ink)
def item(d,x,y,k,s=1):
 def pt(a,b):return(x+a*s,y+b*s)
 def p(v,c):d.polygon([pt(*a)for a in v],fill=c,outline=ink)
 def r(a,b,c,e,fill):d.rectangle((*pt(a,b),*pt(c,e)),fill=fill,outline=ink,width=2)
 def l(v,col=ink,w=3):line(d,[pt(*a)for a in v],col,w)
 if k=='wood':
  p([(-55,-35),(45,-35),(65,-56),(-35,-56)],'#c69d73');r(-55,-35,45,40,brown);p([(45,-35),(65,-56),(65,16),(45,40)],'#966744')
  l([(-42,-13),(26,-13)],'#8c613b',2);l([(-42,3),(26,3)],'#8c613b',2)
 elif k=='sponge':
  rect(d,(*pt(-65,-35),*pt(65,35)),yellow)
  for a,b,radius in [(-40,-17,5),(-14,-20,7),(28,-16,6),(43,10,6),(-45,15,8),(-9,15,5),(17,6,7)]:ellipse(d,(*pt(a-radius,b-radius),*pt(a+radius,b+radius)),'#d69e31')
 elif k=='stone':ellipse(d,(*pt(-56,-32),*pt(56,35)),grey);l([(-30,-15),(-10,-20),(10,-16)],'#d5dadf',4)
 elif k=='ruler':
  r(-85,-17,85,17,blue)
  for i in range(11):l([(-75+15*i,-15),(-75+15*i,4 if i%5==0 else -5)],pale,2)
 elif k=='spoon':
  ellipse(d,(*pt(-35,-54),*pt(35,9)),grey);rect(d,(*pt(-10,0),*pt(10,67)),grey)
 elif k in ('boxplastic','boxcard'):
  c=blue if k=='boxplastic'else brown
  p([(-64,-15),(-30,-42),(64,-42),(30,-15)],'#b6cdd9' if k=='boxplastic' else '#d7b28e')
  p([(-64,-15),(30,-15),(30,45),(-64,45)],c);p([(30,-15),(64,-42),(64,17),(30,45)],'#669eb6' if k=='boxplastic'else '#946b49')
 elif k=='sheet':
  p([(-62,-42),(60,-42),(78,29),(-46,44)],'#d9bc91')
 elif k=='fold':
  p([(-67,-36),(1,-36),(1,44),(-67,44)],'#e8c68b');p([(1,-36),(60,-56),(60,23),(1,44)],'#b38351');l([(1,-36),(1,44)],ink,4)
 elif k=='ball':ellipse(d,(*pt(-46,-46),*pt(46,46)),green)
 elif k=='flat':rect(d,(*pt(-65,-16),*pt(65,16)),yellow)
 else:raise ValueError(k)
names={'wood':'Balok kayu','sponge':'Spons','stone':'Batu','ruler':'Penggaris plastik','spoon':'Sendok logam','boxplastic':'Kotak plastik','boxcard':'Kotak karton','sheet':'Lembar karton','fold':'Kertas terlipat','ball':'Bola','flat':'Busa pipih'}
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'sa1-08.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-sains-bukti-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():assert p.read_bytes()==data,fn
 else:p.write_bytes(data)
 files[fn]=hashlib.sha256(data).hexdigest();cards[str(n)]={'file':fn,'answer':ans,'description':desc}
def table(n,title,heads,rows,ans,desc,w=1170,widths=None):
 h=74+82*(len(rows)+1)+12;im,d=base(w,h,title);rect(d,(20,76,w-20,h-10));weights=widths or [1]*len(heads);edges=[30]
 for z in weights:edges.append(edges[-1]+(w-60)*z/sum(weights))
 def cell(a,b,y,t,z=23):
  t=str(t);f=ImageFont.truetype(font,z)
  while max(f.getlength(x)for x in t.splitlines())>b-a-16 and z>13:z-=1;f=ImageFont.truetype(font,z)
  tx(d,(a+b)/2,y,t,z)
 for j,t in enumerate(heads):cell(edges[j],edges[j+1],116,t,21)
 for i,row in enumerate(rows):
  y=76+82*(i+1);line(d,[(30,y),(w-30,y)],'#a7bcc9',2)
  for j,t in enumerate(row):cell(edges[j],edges[j+1],y+41,t)
 save(n,im,ans,desc)
def icons(n,title,ks,ans,desc,labels=True):
 w=1140;im,d=base(w,340,title);cw=(w-43)/len(ks)
 for i,k in enumerate(ks):
  x=20+i*cw;rect(d,(x,76,x+cw-10,317));item(d,x+(cw-10)/2,185,k,.96)
  if labels:tx(d,x+(cw-10)/2,268,names[k],18)
  tx(d,x+(cw-10)/2,296,'PQRS'[i],22)
 save(n,im,ans,desc)
def waterpanel(d,x,y,w,h,mode,label):
 rect(d,(x,y,x+w,y+h))
 # schematic side-view: thick layer is shown in section, blue inside indicates observed wet part.
 yy=y+95;d.rectangle((x+35,yy,x+w-35,yy+43),fill='#e1cfb1',outline=ink,width=3)
 if mode in ['absorbed','leak']:
  d.rectangle((x+w*.36,yy+2,x+w*.67,yy+41),fill='#8bc4df',outline=blue,width=2)
  for i in range(3):line(d,[(x+w*.42+i*20,yy+7),(x+w*.38+i*20,yy+35)],blue,2)
 if mode=='surface':drop(d,x+w*.5,yy-22,.80)
 if mode=='leak':drop(d,x+w*.5,yy+86,.70)
 tx(d,x+w/2,y+24,label,20)
 if mode=='absorbed':tx(d,x+w/2,y+h-26,'Bahan basah di dalam',18)
 elif mode=='surface':tx(d,x+w/2,y+h-26,'Air di permukaan',18)
 elif mode=='leak':tx(d,x+w/2,y+h-21,'Tetes terlihat di bawah',18)
def shapegrid(n,title,rows,ans,desc):
 w=1120;h=85+145*len(rows);im,d=base(w,h,title)
 for i,(lab,seq)in enumerate(rows):
  y=78+i*145;tx(d,52,y+61,lab,23);gap=(w-115)/len(seq)
  for j,k in enumerate(seq):
   x=90+j*gap;rect(d,(x,y,x+gap-12,y+132));tx(d,x+(gap-12)/2,y+18,['Awal','Saat ditekan','Setelah dilepas','Catatan berikutnya'][j],17);state(d,x+(gap-12)/2,y+78,k,.91)
 save(n,im,ans,desc)
def symbol(d,x,y,k,s=1):
 def e(a,b,c,f,col):d.ellipse((x+a*s,y+b*s,x+c*s,y+f*s),fill=col,outline=ink,width=2)
 def ln(pts,c=ink,w=4):line(d,[(x+a*s,y+b*s)for a,b in pts],c,w)
 if k in ('sun','suncloud'):
  sx=-23 if k=='suncloud' else 0;sy=-25 if k=='suncloud'else 0
  for i in range(8):
   v=i*math.pi/4;ln([(sx+math.cos(v)*43,sy+math.sin(v)*43),(sx+math.cos(v)*59,sy+math.sin(v)*59)],'#be8c28',4)
  e(sx-32,sy-32,sx+32,sy+32,yellow)
 if k in ('cloud','rain','suncloud'):
  cx=20 if k=='suncloud'else 0;cy=-20 if k=='rain'else 0
  pts=[(-61,-3),(-47,-25),(-22,-27),(-5,-49),(23,-46),(41,-25),(60,-17),(66,8),(48,25),(-48,25),(-66,12)]
  d.polygon([(x+(a+cx)*s,y+(b+cy)*s)for a,b in pts],fill='#aebecb',outline=ink)
  if k=='rain':
   for u in [-35,0,35]:ln([(u,15),(u-12,45)],blue,5)
 if k=='ice':
  for a,b in [(-35,-15),(20,12)]:rect(d,(x+(a-25)*s,y+(b-25)*s,x+(a+25)*s,y+(b+25)*s),'#a4d5ef')
 if k=='liquid':e(-65,-17,65,32,'#88c9eb')
 if k=='glass':
  d.rectangle((x-45*s,y-5*s,x+45*s,y+50*s),fill='#8ac9e5')
  ln([(-45,-55),(-45,55),(45,55),(45,-55)],ink,4);ln([(-45,-5),(45,-5)],blue,3)
 if k=='leaf':
  e(-55,-27,55,28,brown);ln([(-60,36),(49,-23)],ink,3)
 if k in ('right','left','up','down'):
  a={'right':0,'left':math.pi,'up':-math.pi/2,'down':math.pi/2}[k];co,si=math.cos(a),math.sin(a)
  def rot(p):u,v=p;return(x+(u*co-v*si)*s,y+(u*si+v*co)*s)
  d.polygon([rot(p)for p in [(-58,-9),(18,-9),(18,-28),(61,0),(18,28),(18,9),(-58,9)]],fill=blue,outline=ink)
 if k=='?':tx(d,x,y,'?',52)
def symbols(n,title,ks,ans,desc,labels=None):
 w=1140;im,d=base(w,340,title);cw=(w-43)/len(ks)
 for i,k in enumerate(ks):
  x=20+i*cw;rect(d,(x,76,x+cw-10,317));symbol(d,x+(cw-10)/2,176,k)
  if labels:tx(d,x+(cw-10)/2,265,labels[i],21)
  tx(d,x+(cw-10)/2,295,'PQRS'[i],22)
 save(n,im,ans,desc)
def grid(n,title,heads,rows,ans,desc):
 w=1080;h=120+95*len(rows);im,d=base(w,h,title);rect(d,(20,70,w-20,h-8));cw=(w-60)/len(heads)
 for j,t in enumerate(heads):tx(d,30+cw*(j+.5),95,t,21)
 for i,row in enumerate(rows):
  y=120+i*95;line(d,[(30,y),(w-30,y)],'#a7bcc9',2)
  for j,v in enumerate(row):
   x=30+cw*(j+.5)
   if v in ('sun','cloud','rain','suncloud','right','left','up','down','?'):symbol(d,x,y+47,v,.65)
   else:tx(d,x,y+47,v,23)
 save(n,im,ans,desc)
def arrow(d,x1,y1,x2,y2,col=blue,w=5):
 line(d,[(x1,y1),(x2,y2)],col,w)
 a=math.atan2(y2-y1,x2-x1);delx=math.cos(a);dely=math.sin(a)
 d.polygon([(x2,y2),(x2-15*delx-8*dely,y2-15*dely+8*delx),(x2-15*delx+8*dely,y2-15*dely-8*delx)],fill=col)
def hand(d,x,y,side):
 # Simplified hand palm with extended fingers, no literal child action instructions.
 dr=1 if side=='right'else -1
 d.rounded_rectangle((x-24,y-20,x+24,y+20),12,fill='#eac29c',outline=ink,width=2)
 for j in range(3):
  x2=x+dr*37;d.line((x,y-12+12*j,x2,y-12+12*j),fill='#b88863',width=5)
def interaction(d,x,y,k):
 rect(d,(x-47,y-30,x+47,y+30),green)
 if k=='pushR':
  hand(d,x-83,y,'right');arrow(d,x-67,y-50,x+34,y-50,red)
 elif k=='pushL':
  hand(d,x+83,y,'left');arrow(d,x+67,y-50,x-34,y-50,red)
 elif k=='pullR':
  line(d,[(x+47,y),(x+103,y)],ink,4);hand(d,x+108,y,'left');arrow(d,x+20,y-50,x+100,y-50,red)
 elif k=='pullL':
  line(d,[(x-47,y),(x-103,y)],ink,4);hand(d,x-108,y,'right');arrow(d,x-20,y-50,x-100,y-50,red)
 elif k=='moveR':arrow(d,x-55,y+62,x+55,y+62,blue)
def interact_grid(n,ks,ans,desc,labels):
 w,h=1200,480;im,d=base(w,h,'Kotak dan tangan — panah merah = arah gaya')
 for i,k in enumerate(ks):
  x=20+i*295;rect(d,(x,76,x+282,460));interaction(d,x+141,240,k);tx(d,x+141,385,labels[i],19);tx(d,x+141,430,'PQRS'[i],25)
 save(n,im,ans,desc)
im,d=base(950,450,'Sketsa helai daun')
# Leaf tip right, petiole left. Outline and veins.
leaf=[(200,230),(310,150),(430,116),(565,140),(690,230),(565,310),(430,344),(310,310)]
d.polygon(leaf,fill='#a9d5a0',outline='#477a48');line(d,[(200,230),(690,230)],'#477a48',5);line(d,[(110,230),(200,230)],'#477a48',9)
for x in [300,390,480,565]:
 line(d,[(x,230),(x+45,166 if x<480 else 190)],'#609b5d',3);line(d,[(x,230),(x+45,294 if x<480 else 270)],'#609b5d',3)
for lab,x,y,xx,yy in [('A',100,337,145,230),('B',827,230,690,230),('C',520,395,565,310),('D',350,73,340,230)]:
 tx(d,x,y,lab,27);arrow(d,x,y+(15 if y<yy else -15),xx,yy,ink,3)
save(4,im,'B','Tip B, stalk A, edge C, midrib D')
im,d=base(880,300,'Catatan panjang balok')
rect(d,(240,109,640,204),green);tx(d,440,157,'Balok',26);line(d,[(240,235),(640,235)],ink,3);line(d,[(240,223),(240,247)],ink,4);line(d,[(640,223),(640,247)],ink,4);tx(d,440,264,'6 cm',24)
save(8,im,'sentimeter','cm unit')
table(12,'Catatan burung terlihat (tanda hitung)',['Waktu','Tanda'],[['Pagi','I I I I'],['Siang','I I'],['Sore','I I I']],'empat','Four tally marks')
im,d=base(1100,380,'Dua kartu catatan')
for x,lab,day in [(30,'P','Senin, 6 Mei'),(570,'Q','—')]:
 rect(d,(x,78,x+500,355));rect(d,(x+25,142,x+160,220),green);tx(d,x+300,145,'Benda: Balok',24);tx(d,x+300,200,'Kode: B1',24);tx(d,x+250,270,'Tanggal: '+day,23);tx(d,x+250,327,lab,25)
save(17,im,'tanggal pengamatan','Q date missing')
im,d=base(1130,410,'Empat alat pencatat')
for i,(lab,k)in enumerate(zip('PQRS',['ruler','clock','thermo','scale'])):
 x=150+i*277;rect(d,(x-125,76,x+125,390))
 if k=='ruler':
  d.rectangle((x-90,178,x+90,230),fill=yellow,outline=ink,width=3)
  for j in range(10):line(d,[(x-80+j*17,178),(x-80+j*17,202 if j%2==0 else 190)],ink,2)
 elif k=='clock':
  ellipse(d,(x-60,148,x+60,268),'white');tx(d,x,169,'12',18);tx(d,x+42,208,'3',18);tx(d,x,249,'6',18);tx(d,x-42,208,'9',18);line(d,[(x,208),(x,178)],ink,4);line(d,[(x,208),(x+30,208)],ink,4)
 elif k=='thermo':
  d.rounded_rectangle((x-16,115,x+16,260),16,fill='white',outline=ink,width=3);ellipse(d,(x-30,238,x+30,298),red);d.rectangle((x-8,173,x+8,265),fill=red)
  for j in range(4):line(d,[(x+16,135+j*31),(x+27,135+j*31)],ink,2)
  tx(d,x+55,170,'°C',22)
 else:
  rect(d,(x-85,175,x+85,260),grey);rect(d,(x-70,145,x+70,174),green);rect(d,(x-42,201,x+42,239),'white');tx(d,x,220,'20 g',19)
 tx(d,x,350,lab,27)
save(23,im,'R','Thermometer °C')
def ruler(d,x,y,st,en,label,sz=92):
 x1=x+st*sz;x2=x+en*sz
 rect(d,(x1,y-70,x2,y-12),green)
 line(d,[(x1,y-10),(x1,y+55)],blue,4);line(d,[(x2,y-10),(x2,y+55)],blue,4)
 d.rectangle((x-15,y+7,x+9*sz+15,y+85),fill='#f1d998',outline=ink,width=2)
 for j in range(10):
  px=x+j*sz;line(d,[(px,y+8),(px,y+37)],ink,3);tx(d,px,y+62,j,21)
 tx(d,x+9*sz+52,y+59,'cm',19)
 if label:tx(d,x-60,y-40,label,24)
im,d=base(1100,300,'Bacaan kedua ujung balok')
ruler(d,100,150,2,7,None,95)
save(31,im,'5 cm','End7 start2')
table(35,'Keadaan langit',['Hari','Catatan'],[['Senin','Berawan'],['Selasa','Cerah'],['Rabu','Belum dicatat'],['Kamis','Berawan']],'dua hari','Monday Thursday')
table(40,'Catatan posisi pada garis petak',['Kartu','Awal','Akhir'],[['P','Petak 1','Petak 3'],['Q','Petak 2','Petak 2']],'benda di P berpindah, benda di Q tetap pada posisi yang sama di kedua catatan','P positions differ, Q same')
table(46,'Salinan catatan yang belum diperiksa',['Benda','Panjang','Waktu'],[['P','6 cm','2 menit'],['Q','4 cm','3 menit'],['R','5 menit','—'],['S','7 cm','4 menit']],'5 menit','Minutes in length column')
im,d=base(950,300,'Sketsa sumber')
for j,col in enumerate([green,green,green,yellow,yellow]):
 x=115+j*180;ellipse(d,(x-50,115,x+50,215),col)
save(51,im,'jumlah hijau menjadi tiga; kuning tetap dua','3 green 2 yellow')
table(56,'Tiga pembacaan panjang',['Pembacaan','Panjang'],[['1','5 cm'],['2','5 cm'],['3','6 cm']],'catat ketiganya dan periksa pembacaan yang berbeda','5,5,6')
im,d=base(1150,530,'Dua balok dan penggaris')
ruler(d,130,170,1,7,'P',95);ruler(d,130,405,3,8,'Q',95)
save(61,im,'P lebih panjang satu sentimeter','P6 Q5')
table(63,'Empat kartu laporan',['Kartu','Kode benda','Tanggal','Ukuran'],[['P','B1','—','6 cm'],['Q','B2','6 Mei','5'],['R','B3','6 Mei','6 cm'],['S','—','7 Mei','7 cm']],'R','code date measurement unit')
im,d=base(1100,340,'Empat benda contoh')
for i,(lab,col,shape,r)in enumerate([('P',blue,'c',70),('Q',blue,'c',37),('R',blue,'s',37),('S',red,'c',37)]):
 x=145+i*270;rect(d,(x-125,76,x+125,315))
 if shape=='c':ellipse(d,(x-r,173-r,x+r,173+r),col)
 else:rect(d,(x-r,173-r,x+r,173+r),col)
 tx(d,x,286,lab,25)
save(67,im,'Q','blue round small')
table(71,'Catatan panjang daun',['Kartu','Daun','Tanggal','Yang diukur','Panjang'],[['P','A','6 Mei','Daun asli','4 cm'],['Q','A','7 Mei','Gambar','5 cm'],['R','B','7 Mei','Daun asli','5 cm'],['S','A','8 Mei','Daun asli','6 cm']],'P dan S','same A actual cm',widths=[.6,.6,1,1.3,1])
table(75,'Catatan putaran roda',['Kartu','Putaran A','Waktu A','Putaran B','Waktu B'],[['P',6,'2 menit',4,'2 menit'],['Q',3,'2 menit',5,'2 menit'],['R',5,'3 menit',4,'3 menit'],['S',4,'1 menit',5,'2 menit']],'Q','A3 B5 same time')
im,d=base(1100,550,'Sketsa sumber dan salinan')
rect(d,(20,75,1080,258))
for j in range(7):
 x=95+j*150
 if j<4:ellipse(d,(x-35,125,x+35,195),blue)
 else:d.polygon([(x,119),(x-42,199),(x+42,199)],fill=yellow,outline=ink)
rect(d,(20,278,1080,529));tx(d,180,305,'Kartu',21);tx(d,550,305,'Seluruh tanda',21);tx(d,905,305,'Bulat',21)
for j,(lab,alln,rn)in enumerate([('P',7,3),('Q',6,4),('R',8,4),('S',7,4)]):
 y=340+j*48;line(d,[(30,y-20),(1070,y-20)],'#a7bcc9',2);tx(d,180,y,lab,24);tx(d,550,y,alln,24);tx(d,905,y,rn,24)
save(78,im,'S','4 round 3 triangle total7')
table(81,'Catatan bayangan benda yang sama',['Kartu','Posisi benda','Waktu','Panjang bayangan'],[['P','X','08.00','8 cm'],['Q','X','10.00','5 cm'],['R','Y','08.00','7 cm'],['S','Z','10.00','4 cm']],'P dan Q','same X different time')
table(85,'Catatan rekaan',['Kartu','Hasil pengamatan','Dugaan','Tempat'],[['P','Daun bergerak','Mungkin karena angin','Taman'],['Q','Pasti karena angin','—','—'],['R','Daun bergerak','Mungkin karena angin','—'],['S','—','Mungkin karena angin','Taman']],'R','Result conjecture separated location missing',widths=[.5,1.7,1.8,.8])
im,d=base(1000,430,'Dua kartu sumber')
for i,(lab,nr) in enumerate([('P',2),('Q',4)]):
 y=88+i*165;rect(d,(25,y,975,y+150));tx(d,85,y+75,lab,25)
 for j in range(5):
  x=210+150*j;ellipse(d,(x-39,y+36,x+39,y+114),red if j<nr else blue)
save(91,im,'Q merah lebih banyak, tetapi jumlah tanda P dan Q sama','P 2+3, Q4+1')
table(95,'Tiga hasil hitung',['Kartu','Yang dihitung','1','2','3'],[['P','Lingkaran',4,4,4],['Q','Lingkaran',4,5,4],['R','Lingkaran',4,'—',4],['S','—',4,4,4]],'P','category known no missing consistent',widths=[.6,1.6,1,1,1])
table(100,'Empat laporan kelas',['Kartu','Dugaan awal','Hasil 1, 2, 3','Kesimpulan'],[['P','Terus naik','2, 4, 3','Terus naik'],['Q','Terus naik','2, 4, 3','Naik lalu turun'],['R','Terus naik','2, —, 3','Naik terus'],['S','—','2, 4, 3','Naik lalu turun']],'Q','prediction 3 records honest summary',widths=[.6,1.4,1.3,1.6])
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'sa1-08.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'88','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original diagrams and fictional data for basic evidence, measurements and observations.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
