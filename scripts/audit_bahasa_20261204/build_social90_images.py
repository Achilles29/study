"""Original illustrations and fictional records of ordinary materials, no real-world safety certification."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-90';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sosial-olimpiade-ips/02-sekolah-komunitas';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'so1-02.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-sosial-sekolah-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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
im,d=base(1140,350,'Tanda ruang sekolah rekaan')
for i,(lab,n) in enumerate(zip('PQRS',['Kantin','Perpustakaan','Kelas','Ruang seni'])):
 x=150+i*278;rect(d,(x-125,80,x+125,325))
 if i==0:
  ellipse(d,(x-55,132,x+55,244),'white');ellipse(d,(x-35,152,x+35,224),yellow)
 elif i==1:
  d.polygon([(x-65,150),(x,163),(x,239),(x-65,225)],fill=blue,outline=ink);d.polygon([(x+65,150),(x,163),(x,239),(x+65,225)],fill=green,outline=ink)
 elif i==2:
  rect(d,(x-68,144,x+68,219),green);line(d,[(x-80,236),(x+80,236)],brown,8)
 else:
  for j,col in enumerate([red,yellow,blue]):rect(d,(x-51+j*41,145,x-21+j*41,234),col)
 tx(d,x,275,n,20);tx(d,x,306,lab,23)
save(4,im,'Q','Library label and book icon')
im,d=base(1120,370,'Tanda kegiatan di sekolah rekaan')
for i,(lab,t,k)in enumerate(zip('PQRS',['Suara pelan','Simpan buku','Jalan pelan','Tunggu giliran'],['talk','book','walk','queue'])):
 x=150+i*270;rect(d,(x-125,76,x+125,350))
 if k=='talk':
  rect(d,(x-65,145,x+65,211),'white');tx(d,x,175,'...',35)
 elif k=='book':
  rect(d,(x-55,146,x+55,225),blue);line(d,[(x,149),(x,222)],ink,3)
 elif k=='walk':
  ellipse(d,(x-12,120,x+12,144),yellow);line(d,[(x,145),(x,189),(x-24,226)],ink,7);line(d,[(x,189),(x+29,215)],ink,7);line(d,[(x,157),(x-26,181)],ink,5);line(d,[(x,157),(x+24,175)],ink,5)
 else:
  for j in range(3):ellipse(d,(x-65+j*47,150,x-35+j*47,180),yellow);rect(d,(x-65+j*47,185,x-35+j*47,223),green)
 tx(d,x,285,t,20);tx(d,x,325,lab,24)
save(8,im,'R','Jalan pelan')
im,d=base(1080,340,'Urutan menuju loket')
rect(d,(780,105,1025,285),grey);tx(d,902,195,'Loket',27)
for x,n in [(160,'Citra'),(370,'Bimo'),(580,'Ayu')]:
 rect(d,(x-85,125,x+85,246),'#dbe8ee');tx(d,x,185,n,24)
arrow(d,85,96,748,96);tx(d,415,64,'Arah menuju loket',21)
save(13,im,'Bimo','Ayu first Bimo next Citra third')
im,d=base(1120,380,'Label pemilahan sekolah rekaan')
for x,lab,col in [(192,'Kertas bersih',blue),(560,'Sisa makanan',green),(928,'Sampah lain',grey)]:
 rect(d,(x-135,120,x+135,345),col);rect(d,(x-155,100,x+155,135),col);rect(d,(x-117,183,x+117,253),'white');tx(d,x,218,lab,22)
save(17,im,'Kertas bersih','label')
table(21,'Jadwal perpustakaan',['Waktu','Kelas'],[['08.00','Kelas 1A'],['09.00','Kelas 1B'],['10.00','Kelas 2A']],'Kelas 1B','After 1A')
table(31,'Aturan empat ruang',['Kode','Ruang','Kegiatan diizinkan'],[['P','Ruang makan','Makan bekal'],['Q','Ruang baca tenang','Membaca sendiri tanpa diskusi'],['R','Ruang gerak','Kegiatan gerak'],['S','Ruang diskusi baca','Baca dan diskusi pelan']],'S','reading and quiet discussion',widths=[.5,1.25,2])
table(36,'Jadwal kegiatan',['Kegiatan','Sebelum perubahan','Sesudah perubahan'],[['Membaca','Ruang baca','Ruang baca'],['Bernyanyi','Kelas','Aula'],['Menggambar','Ruang seni','Ruang seni']],'bernyanyi','Class to hall')
table(40,'Giliran kotak alat',['Rencana','1','2','3'],[['P','A','A','B'],['Q','A','B','B'],['R','A','B','C'],['S','B','A','A']],'R','ABC once each')
table(44,'Aturan dua koleksi',['Buku','Label','Aturan'],[['A','Boleh pulang','Catat pinjaman sebelum dibawa'],['B','Baca di tempat','Tetap di ruang baca']],'pinjam buku bertanda boleh pulang setelah dicatat; baca buku lain di tempat','two distinct rules',widths=[.6,1.4,2])
table(48,'Pembagian peran',['Murid','Tugas'],[['Roni','Menulis judul'],['Ayu','Menyusun kartu'],['Dina','Menyiapkan lembar gambar'],['Beni','Membaca pesan']],'Dina','picture sheet')
im,d=base(1060,420,'Kebutuhan dan persediaan penggaris')
for i,(lab,n)in enumerate([('A',2),('B',1),('C',1),('Kotak',4)]):
 y=90+i*79;tx(d,130,y+31,lab,23)
 for j in range(n):
  x=270+j*175;d.rectangle((x,y+10,x+148,y+50),fill=yellow,outline=ink,width=2)
  for k in range(6):line(d,[(x+12+k*23,y+10),(x+12+k*23,y+28 if k%2==0 else y+21)],ink,2)
save(52,im,'ya, empat tepat cukup','2+1+1 vs4')
table(55,'Layanan ruang baca',['Waktu','Keadaan'],[['Pagi','Buka'],['Siang','Tutup sementara: penataan koleksi']],'pagi','morning open',widths=[.7,2])
table(61,'Ketersediaan kelompok',['Kelompok','Waktu yang tersedia'],[['A','Pagi saja'],['B','Pagi atau siang'],['C','Pagi, siang, sore']],'A, B, C','A morning B noon C afternoon')
table(63,'Ketersediaan empat ruang',['Ruang','Ada meja','Tersedia pukul 10','Diskusi diizinkan'],[['P','Ya','Tidak','Ya'],['Q','Ya','Ya','Ya'],['R','Tidak','Ya','Ya'],['S','Ya','Ya','Tidak']],'Q','3 yes',widths=[.6,.8,1.4,1.4])
table(66,'Empat giliran',['Rencana','1','2','3','4'],[['P','D','C','A','B'],['Q','A','C','D','B'],['R','A','D','C','B'],['S','A','D','B','C']],'R','A first D then C B last')
table(69,'Jadwal perpustakaan',['Rencana','08.00','09.00','10.00'],[['P','1A','2A','1B'],['Q','1A','1B','2A'],['R','1B','1A','2A'],['S','1A','2A','1A']],'Q','1A 8 / 1B9 / 2A10')
table(73,'Pilihan peran kelompok',['Murid','Peran yang dipilih','Sudah bersedia'],[['P','Pembaca petunjuk','Ya'],['Q','Penata kartu','Belum'],['R','Penggambar','Ya'],['S','Penata kartu','Ya']],'P dan S','reader and arranger agreed')
table(77,'Ruang untuk membaca bersama',['Ruang','Baca pelan diizinkan','Tersedia','Akses semua'],[['P','Ya','Tidak','Ya'],['Q','Tidak','Ya','Ya'],['R','Ya','Ya','Belum sesuai'],['S','Ya','Ya','Ya']],'S','all three criteria',widths=[.6,1.5,1,1.2])
table(81,'Catatan buku kelas',['Buku','Sudah dikembalikan','Dipesan kelompok lain'],[['P','Ya','Ya'],['Q','Tidak','Tidak'],['R','Ya','Tidak'],['S','Belum dikonfirmasi','Tidak']],'R','returned not reserved')
table(85,'Rencana perpindahan ruang',['Rencana','Ruang tersedia','Izin guru','Sudah diumumkan'],[['P','Ya','Ya','Ya'],['Q','Ya','Ya','Tidak'],['R','Ya','Belum','Ya'],['S','Tidak','Ya','Ya']],'P','all3 yes')
table(89,'Catatan empat kotak',['Kotak','Pemilik','Izin penggunaan','Tersedia'],[['P','Pribadi','Belum diketahui','Ya'],['Q','Kelas','Ya','Ya'],['R','Kelas','Belum','Ya'],['S','Kelas','Ya','Tidak']],'Q','class permitted available')
table(93,'Contoh pengumuman fiktif',['Kartu','Waktu','Ruang','Kontak pribadi'],[['P','09.00','—','Tidak dicantumkan'],['Q','—','Ruang seni','Tidak dicantumkan'],['R','09.00','Ruang seni','Dicantumkan'],['S','09.00','Ruang seni','Tidak dicantumkan']],'S','time place no personal contact',widths=[.5,.8,1.2,1.5])
table(95,'Pilihan pembagian peran',['Rencana','Penulis','Penggambar','Pembaca','Semua setuju'],[['P','Ayu','Bima','—','Ya'],['Q','Ayu','Ayu','Citra','Ya'],['R','Ayu','Bima','Citra','Ya'],['S','Ayu','Bima','Citra','Belum']],'R','3 distinct all agreed',widths=[.8,1,1,1,1.2])
table(100,'Rencana membaca',['Rencana','Waktu','Akses semua','Izin guru'],[['P','20 menit','Ya','Ya'],['Q','10 menit','Ya','Ya'],['R','10 menit','Belum sesuai','Ya'],['S','15 menit','Ya','Belum']],'Q','duration<=15 accessible approved')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'so1-02.txt').read_text().splitlines()if '[GAMBAR:1]'in x}-{65}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'90','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original fictional school roles, rules, signage, schedules and choices. Original clear #65 chart retained.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
