"""Original illustrations and fictional records of ordinary materials, no real-world safety certification."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-91';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sosial-olimpiade-ips/03-urutan-waktu-perubahan';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'so1-03.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-sosial-waktu-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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
# Four time cards, symbols are illustrative rather than exact astronomical observations.
im,d=base(1140,340,'Urutan waktu dalam satu hari')
for i,(label,k)in enumerate(zip(['Pagi','Siang','Sore','Malam'],['sun','sun','sun','moon'])):
 x=150+i*278;rect(d,(x-125,76,x+125,320))
 if k=='moon':
  ellipse(d,(x-48,119,x+48,215),yellow);d.ellipse((x-15,106,x+65,190),fill=pale)
  tx(d,x-75,131,'★',24,blue)
 else:
  yy=172 if i==1 else 190
  symbol(d,x,yy,'sun',.75)
  if i!=1:line(d,[(x-85,215),(x+85,215)],green,5)
 tx(d,x,281,label,25)
save(3,im,'sore','pagi siang sore malam')
def calendar(n,title,markers,ans,desc):
 im,d=base(1140,330,title)
 names=['Senin','Selasa','Rabu','Kamis','Jumat','Sabtu','Minggu'];w=156
 for j,label in enumerate(names):
  x=25+j*w;rect(d,(x,80,x+w-5,295));tx(d,x+(w-5)/2,115,label,19)
  if j in markers:
   tx(d,x+(w-5)/2,199,markers[j],39,red if markers[j]=='★'else blue)
 save(n,im,ans,desc)
calendar(7,'Kalender kegiatan rekaan',{1:'★'},'Selasa','star Tue')
im,d=base(1120,380,'Tiga tahap kegiatan membaca')
for i,k in enumerate(['Memilih buku','Membaca buku','Mengembalikan buku']):
 x=200+i*360;rect(d,(x-165,80,x+155,360));tx(d,x,111,i+1,25)
 if i==0:
  for j,col in enumerate([red,green,blue]):rect(d,(x-69+j*49,153,x-25+j*49,230),col)
 elif i==1:
  d.polygon([(x-80,152),(x,169),(x,244),(x-80,229)],fill=blue,outline=ink);d.polygon([(x+80,152),(x,169),(x,244),(x+80,229)],fill=green,outline=ink)
 else:
  rect(d,(x-82,151,x+82,245),'#ddc5a2')
  for j,col in enumerate([blue,green,yellow]):rect(d,(x-67+j*45,159,x-28+j*45,229),col)
 tx(d,x,307,k,22)
save(10,im,'membaca buku','middle reading')
table(13,'Jadwal kegiatan rekaan',['Waktu','Kegiatan'],[['08.00','Membaca'],['09.00','Menggambar'],['10.00','Bernyanyi']],'membaca','earliest')
def timeline(n,title,days,events,ans,desc,w=1140):
 h=320;im,d=base(w,h,title);xs=[100+i*(w-200)/(len(events)-1)for i in range(len(events))]
 line(d,[(xs[0],162),(xs[-1]+22,162)],blue,7);arrow(d,xs[-1]-10,162,xs[-1]+37,162,blue,5)
 for x,lab,event in zip(xs,days,events):
  ellipse(d,(x-14,148,x+14,176),yellow);tx(d,x,111,lab,21);tx(d,x,218,event,21)
 save(n,im,ans,desc)
timeline(17,'Garis waktu kegiatan kelas',['1','2','3','4'],['Membahas\nusul','Menyusun\nrencana','Menggambar\nkarya','Pameran\nkarya'],'pameran karya','last event')
table(21,'Dua tanggal ulang tahun rekaan',['Nama','Tanggal (tahun sama)'],[['Dita','3 Agustus'],['Raka','8 Agustus']],'Dita','3 before8')
def clock(d,x,y,hour,minute,r=95):
 ellipse(d,(x-r,y-r,x+r,y+r),'white')
 for j in range(1,13):
  a=math.radians(30*j-90);tx(d,x+math.cos(a)*(r-19),y+math.sin(a)*(r-19),j,18)
 # 12 = top.
 a=math.radians((hour%12+minute/60)*30-90);line(d,[(x,y),(x+math.cos(a)*r*.50,y+math.sin(a)*r*.50)],ink,8);a=math.radians(minute*6-90);line(d,[(x,y),(x+math.cos(a)*r*.72,y+math.sin(a)*r*.72)],blue,5);ellipse(d,(x-5,y-5,x+5,y+5),ink)
im,d=base(900,380,'Dua gambar jam pagi')
for x,lab,hour in [(230,'P',7),(670,'Q',9)]:
 rect(d,(x-190,76,x+190,362));clock(d,x,210,hour,0,100);tx(d,x,333,lab)
save(24,im,'P','7:00 and9:00')
im,d=base(1140,410,'Ruang baca yang sama (gambar rekaan)')
for x,yr,num in [(30,2019,1),(580,2025,2)]:
 rect(d,(x,80,x+530,390));tx(d,x+265,107,yr,25)
 d.rectangle((x+370,139,x+480,238),fill='#b4d9f1',outline=ink,width=3);line(d,[(x+425,139),(x+425,238)],ink,3);line(d,[(x+370,188),(x+480,188)],ink,3)
 for j in range(num):
  xx=x+46+j*160;rect(d,(xx,147,xx+145,340),'#dfc69e')
  for k in range(2):
   y=163+k*83;line(d,[(xx+8,y+65),(xx+137,y+65)],brown,4)
   for l,col in enumerate([blue,red,green]):rect(d,(xx+15+l*38,y,xx+46+l*38,y+62),col)
 line(d,[(x+20,359),(x+510,359)],ink,3)
save(31,im,'jumlah rak bertambah; jendela tetap di tempat sama','1 then2 shelves, window same')
table(34,'Tiga kartu bertanggal (tahun sama)',['Kode','Tanggal'],[['P','5 Mei'],['Q','2 Mei'],['R','9 Mei']],'Q, P, R','2,5,9')
table(37,'Catatan jumlah bangku',['Hari','Bangku terlihat'],[['Senin',2],['Selasa',2],['Rabu',3],['Kamis',3]],'Rabu','first 3')
im,d=base(1140,350,'Perubahan jadwal pameran')
names=['Senin','Selasa','Rabu','Kamis','Jumat','Sabtu','Minggu'];w=156
for j,label in enumerate(names):
 x=25+j*w;rect(d,(x,80,x+w-5,315));tx(d,x+(w-5)/2,115,label,19)
 if j==2:tx(d,x+75,197,'★',45,red);tx(d,x+75,270,'Jadwal lama',17)
 if j==4:tx(d,x+75,270,'Jadwal baru',17)
arrow(d,25+2*w+98,197,25+4*w+75,197,blue,6)
save(41,im,'dari Rabu ke Jumat','arrow Wed to Friday')
timeline(45,'Urutan kartu kegiatan',['1','2','3','4'],['Memilih\nkertas','Menggambar\nkartu','Menulis\npesan','Siap\ndipajang'],'menulis pesan','step3 before4')
im,d=base(1120,440,'Jam pagi dan jadwal mulai')
rect(d,(25,78,395,419));clock(d,210,230,9,0,125)
rect(d,(415,78,1095,419))
for i,(t,k)in enumerate([('08.00','Membaca'),('09.00','Menggambar'),('10.00','Bernyanyi')]):
 y=140+i*100;tx(d,565,y,t,25);tx(d,820,y,k,26)
 if i<2:line(d,[(435,y+50),(1075,y+50)],'#a7bcc9',2)
save(48,im,'menggambar','clock9 matches schedule drawing')
table(51,'Waktu dua kegiatan',['Kegiatan','Mulai','Selesai'],[['P','08.00','08.30'],['Q','08.00','08.20']],'P','30 vs20')
table(55,'Jadwal dan catatan aktual',['Kegiatan','Jadwal','Catatan aktual'],[['Membaca','08.00','Selesai'],['Menggambar','09.00','Belum dicatat']],'membaca','only reading actual completed')
timeline(58,'Garis waktu kegiatan',['Senin','Rabu','Jumat'],['Menyusun buku','? (tidak terbaca)','Pameran'],'ada kegiatan tercatat di antara Senin dan Jumat, tetapi namanya belum diketahui','middle label unknown')
table(61,'Empat pilihan urutan kegiatan',['Rencana','1','2','3','4'],[['P','A','B','C','D'],['Q','B','C','A','D'],['R','B','A','C','D'],['S','B','A','D','C']],'R','B first A<C<D')
im,d=base(1120,390,'Dua catatan lokasi ruang baca')
for x,day,sign in [(30,'Senin, 08.00',False),(580,'Kamis, 09.00',True)]:
 rect(d,(x,76,x+530,370));tx(d,x+265,107,day,23);d.rectangle((x+180,172,x+350,340),fill='#b8d2df',outline=ink,width=4);ellipse(d,(x+315,249,x+325,259),ink)
 if sign:rect(d,(x+145,135,x+385,164),yellow);tx(d,x+265,150,'Ruang baca',17)
save(63,im,'setelah catatan Senin dan paling lambat saat catatan Kamis','same site sign absent→present')
table(65,'Empat catatan kegiatan (tahun sama)',['Kartu','Tanggal','Status'],[['P','3 Mei','Terlaksana'],['Q','5 Mei','Terlaksana'],['R','8 Mei','Terlaksana'],['S','6 Mei','Rencana']],'Q','3<date<8 and actual')
table(69,'Dua catatan pembukaan ruang baca',['Kartu','Jam buka','Tanggal'],[['P','08.00','Belum ditulis'],['Q','10.00','Belum ditulis']],'tanggal lengkap setiap catatan','date missing')
table(73,'Perubahan tiga jadwal',['Kegiatan','Waktu lama','Waktu baru','Tempat lama','Tempat baru'],[['Membaca','10.00','09.00','Ruang baca','Ruang baca'],['Menggambar','08.00','10.00','Kelas','Ruang seni'],['Bernyanyi','11.00','11.00','Aula','Aula']],'membaca','earlier and room same',widths=[1.2,.8,.8,1.15,1.15])
table(75,'Empat pilihan garis waktu',['Garis','1','2','3','4'],[['P','B','A','C','D'],['Q','A','B','D','C'],['R','A','C','B','D'],['S','A','B','C','D']],'S','A B C D')
table(79,'Dua peristiwa pada empat ruang',['Ruang','Rak dipasang','Meja dipindah'],[['P','Kamis','Selasa'],['Q','Rabu','Rabu'],['R','Selasa','Kamis'],['S','Senin','Belum dicatat']],'R','Tuesday before Thursday complete')
table(81,'Rencana kegiatan membaca',['Rencana','Siapkan buku','Waktu membaca'],[['P','09.10','09.00–09.15'],['Q','09.00','09.05–09.20'],['R','09.05','09.15–09.30'],['S','09.00','09.05–09.15']],'Q','15 min before 09:30 preparation first')
table(85,'Catatan empat kejadian (tahun sama)',['Kode','Tanggal'],[['P','2 Juni'],['Q','4 Juni'],['R','6 Juni'],['S','Belum dicatat']],'P terjadi sebelum R; waktu S belum dapat ditempatkan','2<6 S unknown')
table(89,'Hari kegiatan',['Rencana','Sesi 1','Sesi 2','Sesi 3'],[['Awal','Senin','Selasa','Jumat'],['P','Senin','Kamis','Jumat'],['Q','Senin','Rabu','Jumat'],['R','Selasa','Kamis','Jumat'],['S','Senin','Kamis','Sabtu']],'P','Tue +2 Thu others unchanged')
table(93,'Dua kegiatan (waktu mulai–selesai)',['Rencana','Membaca','Membuat kartu'],[['P','09.20–09.35','09.00–09.15'],['Q','09.30–09.45','09.45–10.15'],['R','09.00–09.15','09.20–09.45'],['S','09.00–09.25','09.15–09.40']],'R','read before card, end<=10')
table(97,'Tiga catatan waktu',['Kartu','Cerita mulai','Komentar','Cerita selesai'],[['P','08.00','07.55','08.20'],['Q','08.00','08.10','08.20'],['R','08.00','08.25','08.20'],['S','08.00','Belum dicatat','08.20']],'Q','08:00<08:10<08:20')
table(100,'Rangkaian persiapan pameran',['Rencana','Pilih karya','Tulis keterangan','Tata pajangan','Buka pameran'],[['P','Senin','Rabu','Selasa','Jumat'],['Q','Senin','Selasa','Selasa','Jumat'],['R','Senin','Selasa','Jumat','Kamis'],['S','Senin','Selasa','Rabu','Jumat']],'S','choose first, write before display, open last, distinct days',widths=[.6,1,1.3,1.2,1.2])
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'so1-03.txt').read_text().splitlines()if '[GAMBAR:1]'in x}-{70}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'91','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original fictional calendars, clocks, timelines, and before/after scenes; original #70 timeline retained.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
