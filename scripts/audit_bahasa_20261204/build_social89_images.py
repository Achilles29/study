"""Original illustrations and fictional records of ordinary materials, no real-world safety certification."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-89';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sosial-olimpiade-ips/01-aku-keluarga-peran';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'so1-01.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-sosial-keluarga-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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
table(4,'Tugas pada hari ini',['Anggota keluarga','Tugas'],[['Nia','Menata krayon'],['Bibi','Menyiapkan kartu'],['Paman','Menyiapkan buku cerita'],['Kakek','Memilih tempat duduk']],'Paman','Paman books')
im,d=base(1140,390,'Empat tugas ringan')
for i,(lab,k)in enumerate(zip('PQRS',['buku','kain','pensil','sepatu'])):
 x=150+i*278;rect(d,(x-125,76,x+125,375))
 if k=='buku':
  for j,col in enumerate([blue,yellow,green]):rect(d,(x-70+j*47,146,x-30+j*47,250),col)
  line(d,[(x-94,256),(x+94,256)],brown,8)
 elif k=='kain':
  for j,col in enumerate([blue,green,yellow]):rect(d,(x-76+j*8,219-j*27,x+76-j*8,246-j*27),col)
 elif k=='pensil':
  for j,col in enumerate([yellow,red,blue]):
   xx=x-50+j*45;d.polygon([(xx,130),(xx-9,150),(xx-9,249),(xx+9,249),(xx+9,150)],fill=col,outline=ink)
 else:
  for xx in [x-55,x+30]:d.rounded_rectangle((xx-34,202,xx+42,246),15,fill=brown,outline=ink,width=2)
 tx(d,x,300,{'buku':'Susun buku','kain':'Lipat kain','pensil':'Tata pensil','sepatu':'Tata sepatu'}[k],20);tx(d,x,345,lab,23)
save(10,im,'P','Books on shelf')
im,d=base(1100,520,'Pembagian empat kartu')
for i,(lab,counts)in enumerate(zip('PQRS',[(3,1),(4,0),(2,2),(1,3)])):
 x=20+i*270;rect(d,(x,75,x+260,500));tx(d,x+130,107,lab,25)
 for r,(tit,v)in enumerate(zip(['Anak 1','Anak 2'],counts)):
  yy=153+r*160;tx(d,x+130,yy,tit,21)
  for j in range(v):rect(d,(x+25+j%2*100,yy+26+j//2*48,x+105+j%2*100,yy+65+j//2*48),yellow)
  if v==0:tx(d,x+130,yy+69,'0 kartu',22)
save(16,im,'R','2 and2')
table(21,'Giliran menyusun kartu',['Hari','Petugas'],[['Senin','Reno'],['Selasa','Danu'],['Rabu','Lia'],['Kamis','Reno']],'Lia','Wed Lia')
table(35,'Empat paket bacaan',['Paket','Barang 1','Barang 2'],[['P','Buku','Kartu gambar'],['Q','Buku','Kacamata baca'],['R','Kacamata baca','Penanda'],['S','Penanda','Kartu gambar']],'Q','Both needed')
table(39,'Jadwal menata buku',['Hari','Lama','Baru'],[['Senin','Rani','Rani'],['Selasa','Dito','Nia']],'Senin tetap Rani; Selasa berganti dari Dito ke Nia','Changed Tues only')
def family(n,title,parents,kids,ans,desc):
 im,d=base(1050,430,title)
 # horizontal sibling line and vertical lines indicating parent-child relations, labeled.
 for x,(label,childs)in zip([270,780],zip(parents,kids)):
  rect(d,(x-208,110,x+208,175),pale);tx(d,x,142,label,22)
  for j,kid in enumerate(childs):
   xx=x if len(childs)==1 else x+(j-.5)*220
   line(d,[(x,175),(x,230),(xx,230),(xx,305)],ink,3)
   rect(d,(xx-100,305,xx+100,374),'#dfeee0');tx(d,xx,339,kid,24)
 line(d,[(270,110),(270,90),(780,90),(780,110)],blue,3)
 tx(d,525,73,'bersaudara',19,blue)
 tx(d,525,405,'Garis ke bawah = orang tua dan anak',19)
 save(n,im,ans,desc)
family(45,'Bagan keluarga rekaan',['Ibu Nia','Paman Dito'],[['Nia'],['Raka']],'sepupu','two siblings, children Nia Raka')
table(49,'Catatan gambar untuk papan bersama',['Kartu','Gambar siap','Persetujuan'],[['P','Ya','Belum ada jawaban'],['Q','Ya','Tidak setuju'],['R','Ya','Ya'],['S','Tidak','Ya']],'R','ready and consent')
table(55,'Papan tugas ringan',['Tugas','Petugas'],[['Menata buku','Sita'],['Menyusun kartu','Danu'],['Melipat kain kecil','Belum disepakati']],'melipat kain kecil','unassigned')
table(61,'Catatan giliran memilih buku',['Anak','Kesepakatan'],[['Ayu','Tidak bisa giliran pertama'],['Bima','Giliran terakhir'],['Citra','Bisa kapan saja']],'Citra, Ayu, Bima','C A B')
table(63,'Pilihan kegiatan keluarga',['Kegiatan','Waktu mulai','Tempat duduk semua','Peserta ketiga tersedia'],[['P','Pukul 3','Ya','Ya'],['Q','Pukul 4','Ya','Ya'],['R','Pukul 4','Tidak','Ya'],['S','Pukul 4','Ya','Tidak']],'Q','time 4 seated available',widths=[.6,1,1.5,1.7])
table(66,'Jadwal menata buku',['Rencana','Senin','Selasa','Rabu','Kamis'],[['P','Rina','Sari','Bimo','Rina'],['Q','Rina','Bimo','Bimo','Sari'],['R','Sari','Rina','Bimo','Rina'],['S','Rina','Rina','Bimo','Sari']],'S','Rina Mon, Bimo once, Sari not Tues')
family(69,'Hubungan keluarga Lani',['Ibu Lani','Bibi Rini'],[['Lani','Tio'],['Mira']],'Tio; Mira','Tio sibling, Mira cousin')
table(73,'Tugas Rabu: awal dan pilihan sesudah tukar',['Rencana','Dita','Raka','Nia'],[['Awal','Buku','Kartu','Kain kecil'],['P','Buku','Kartu','Kain kecil'],['Q','Kartu','Kain kecil','Buku'],['R','Kartu','Buku','Kain kecil'],['S','Kain kecil','Buku','Kartu']],'R','swap Dita and Raka only')
table(77,'Urutan kegiatan bersama',['Rencana','1','2','3','4'],[['P','Baca','Pilih buku','Buat kartu','Simpan bahan'],['Q','Pilih buku','Baca','Buat kartu','Simpan bahan'],['R','Pilih buku','Buat kartu','Baca','Simpan bahan'],['S','Pilih buku','Baca','Simpan bahan','Buat kartu']],'Q','all constraints',widths=[.65,1.2,1.2,1.2,1.4])
table(81,'Usul permainan',['Anak','Kartu','Balok'],[['Dita','Suka','Tidak memilih'],['Raka','Suka','Tidak memilih'],['Lia','Belum tercatat','Belum tercatat']],'belum, pendapat Lia mengenai permainan kartu dan balok belum tercatat','Lia missing')
table(85,'Pilihan kegiatan bersama',['Kegiatan','Selesai','Semua setuju','Bahan tersedia'],[['P','5.30','Ya','Ya'],['Q','6.30','Ya','Ya'],['R','5.30','Belum','Ya'],['S','5.30','Ya','Tidak']],'P','before6 agreed and available')
table(89,'Tanda pada kotak',['Kartu','Pemilik','Izin dipakai bersama hari ini'],[['P','Pribadi Nia','Tidak'],['Q','Pribadi Raka','Belum diketahui'],['R','Keluarga','Ya'],['S','Keluarga','Tidak']],'R','family and permission',widths=[.6,1.1,2])
table(95,'Pilihan waktu membaca',['Waktu','Semua tersedia','Tempat tenang'],[['Pagi','Tidak','Ya'],['Siang','Ya','Tidak'],['Sore','Ya','Ya'],['Malam','Tidak','Ya']],'Sore','Both yes')
table(100,'Pembagian tugas ringan (Rina beristirahat)',['Rencana','Buku','Kartu','Kain kecil','Semua setuju'],[['P','Dita','Rina','Raka','Ya'],['Q','Dita','Danu','Raka','Ya'],['R','Dita','—','Raka','Ya'],['S','Dita','Danu','Raka','Belum']],'Q','all tasks no Rina approved',widths=[.65,1,1,1,1.4])
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'so1-01.txt').read_text().splitlines()if '[GAMBAR:1]'in x}-{31}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'89','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original fictional family task and relationship cards; no real personal data. Original #31 kept after review.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
