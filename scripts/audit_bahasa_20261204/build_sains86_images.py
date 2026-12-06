"""Original illustrations and fictional records of ordinary materials, no real-world safety certification."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-86';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sains-olimpiade-ipa/06-air-udara-dan-cuaca-harian';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'sa1-06.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-sains-cuaca-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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
symbols(2,'Kartu cuaca kelas',['sun','cloud','suncloud','rain'],'P','P sun without cloud or rain')
symbols(5,'Air pada dua waktu',['ice','liquid'],'mencair','Es ke air cair',['Awal: es','Akhir: air cair'])
# For two-stage panels the labels P/Q are incidental identifiers.
symbols(8,'Kartu cuaca kelas',['sun','cloud','rain','suncloud'],'Q','Cloud without rain')
symbols(11,'Empat gambar',['glass','cloud','ice','leaf'],'R','Ice cubes')
symbols(14,'Kartu cuaca kelas',['sun','cloud','suncloud','rain'],'S','Rain icon')
table(17,'Suhu udara',['Waktu','Suhu (°C)'],[['Pagi',24],['Siang',30],['Sore',27]],'siang','30 highest')
im,d=base(900,340,'Permukaan air')
for x,lab,level in [(250,'P',130),(650,'Q',195)]:
 rect(d,(x-160,76,x+160,315));d.rectangle((x-75,level,x+75,255),fill='#98d0e6');line(d,[(x-75,98),(x-75,255),(x+75,255),(x+75,98)],ink,4);line(d,[(x-75,level),(x+75,level)],blue,3);tx(d,x,287,lab)
save(20,im,'P','Same size container P higher')
symbols(23,'Panah gerak udara',['up','right','down','left'],'Q','Right')
table(26,'Perubahan wujud air',['Kartu','Awal','Akhir'],[['P','Air cair','Es'],['Q','Es','Air cair'],['R','Air cair','Uap air (gas, tidak terlihat)'],['S','Uap air (gas, tidak terlihat)','Air cair']],'R','Liquid to gas',widths=[.5,1.6,1.6])
grid(29,'Kalender: tanda tetes di bawah awan = hujan',['Hari','Catatan'],[['Senin','sun'],['Selasa','rain'],['Rabu','cloud'],['Kamis','sun']],'Selasa','Tuesday rain')
grid(31,'Catatan cuaca kelas',['Pagi','Siang','Sore'],[['sun','cloud','rain']],'cerah, berawan, hujan','Sun cloud rain')
im,d=base(900,360,'Suhu dua tempat')
for x,lab,v in [(250,'P',24),(650,'Q',28)]:
 rect(d,(x-160,75,x+160,342));d.rounded_rectangle((x-15,105,x+15,245),15,fill='white',outline=ink,width=3);d.ellipse((x-33,226,x+33,292),fill=red,outline=ink,width=3);d.rectangle((x-9,245-(v-15)*8,x+9,250),fill=red);tx(d,x+80,190,f'{v}°C',23);tx(d,x,318,lab)
save(34,im,'empat derajat Celsius','28−24')
grid(37,'Arah gerak pita',['Pita','Pagi','Siang','Sore'],[['P','left','right','right'],['Q','right','right','left'],['R','right','left','right'],['S','left','left','left']],'R','Right left right')
table(40,'Catatan empat hari',['Hari','Hujan','Suhu (°C)'],[['Senin','Ya',29],['Selasa','Tidak',27],['Rabu','Ya',28],['Kamis','Tidak',29]],'Kamis','No rain and 29')
table(43,'Dua kejadian terpisah',['Kartu','Kejadian 1','Kejadian 2'],[['P','Es → air cair','Air cair → gas'],['Q','Es → air cair','Uap air gas → air cair'],['R','Air cair → es','Uap air gas → air cair'],['S','Air cair → gas','Air cair → es']],'Q','Both end liquid',widths=[.5,1.5,1.7])
grid(46,'Catatan empat hari: matahari = tidak hujan',['Deret','1','2','3','4'],[['P','rain','rain','sun','rain'],['Q','rain','sun','rain','sun'],['R','sun','rain','sun','sun'],['S','sun','sun','sun','sun']],'Q','Two rain two no')
table(49,'Keadaan langit',['Tempat','Pagi','Sore'],[['P','Hujan','Cerah'],['Q','Cerah','Cerah'],['R','Berawan','Hujan'],['S','Cerah','Hujan']],'S','Clear to rain')
table(52,'Catatan suhu',['Waktu','Suhu (°C)'],[['Pagi',23],['Siang','— belum dicatat'],['Sore',27]],'suhu sore tercatat lebih tinggi daripada pagi; angka siang belum diketahui','27>23, noon missing')
grid(55,'Tiga catatan cuaca',['Kartu','1','2','3'],[['P','cloud','rain','cloud'],['Q','sun','sun','cloud'],['R','cloud','sun','cloud'],['S','cloud','cloud','cloud']],'R','Cloud sun cloud')
table(58,'Tinggi permukaan air (satuan)',['Wadah','Awal','Akhir'],[['P',6,4],['Q',5,5]],'P','6 to4')
table(61,'Catatan empat hari',['Hari','Pagi','Siang','Sore'],[['Senin','Cerah','Cerah','Hujan'],['Selasa','Hujan','Berawan','Hujan'],['Rabu','Cerah','Berawan','Hujan'],['Kamis','Cerah','Berawan','Berawan']],'Rabu','Clear clouds rain')
table(63,'Urutan wujud air',['Kartu','Awal','Berikutnya','Akhir'],[['P','Es','Air cair','Es'],['Q','Es','Uap air gas','Air cair'],['R','Es','Es','Air cair'],['S','Es','Air cair','Uap air gas']],'S','Solid liquid gas')
table(65,'Suhu udara (°C)',['Hari','Pagi','Siang','Sore'],[['P',24,30,24],['Q',24,30,27],['R',27,26,28],['S',24,29,31]],'Q','24<27<30')
grid(67,'Catatan cuaca dan gerak pita',['Tempat','Hujan','Arah pita','Suhu (°C)'],[['P','Tidak','right',26],['Q','Ya','left',26],['R','Ya','right',26],['S','Ya','right',28]],'R','Rain right 26')
table(69,'H = hujan; N = tidak hujan',['Hari','Pagi','Siang','Sore'],[['P','H','N','H'],['Q','H','H','N'],['R','N','H','H'],['S','N','H','N']],'P','H N H')
grid(71,'Cuaca dan suhu udara',['Lokasi','Cuaca','Suhu (°C)'],[['P','cloud',25],['Q','cloud',29],['R','sun',31],['S','rain',28]],'Q','Cloud 29')
table(73,'Jumlah bagian air dalam model',['Kartu','Awal','Akhir'],[['P','Es: 4','Es: 4'],['Q','Air cair: 4','Es: 4'],['R','Es: 4','Air cair: 4'],['S','Es: 4','Air cair: 3']],'R','Solid to liquid same amount')
table(75,'Jadwal kelas dari dalam ruang',['Waktu','Hujan','Izin','Kartu suhu'],[['Pagi','Tidak','Ya','Tidak ada'],['Siang','Ya','Ya','Ada'],['Sore','Tidak','Ya','Ada']],'Sore','All 3 rules')
grid(77,'Arah gerak pita',['Kartu','Pagi','Siang','Sore'],[['P','right','right','left'],['Q','right','left','up'],['R','right','left','right'],['S','right','right','right']],'Q','Two changes and different final')
table(79,'Jumlah bagian air',['Wadah','Awal','Tengah','Akhir'],[['P',7,4,5],['Q',6,6,6],['R',6,7,4],['S',7,5,3]],'S','Strictly decreasing')
table(81,'Dua perubahan wujud',['Kartu','Awal','Setelah perubahan 1','Setelah perubahan 2'],[['P','Es','Air cair','Uap air gas'],['Q','Air cair','Es','Air cair'],['R','Air cair','Uap air gas','Air cair'],['S','Uap air gas','Air cair','Uap air gas']],'R','Liquid gas liquid',widths=[.5,1,1.4,1.4])
grid(83,'Kalender lima hari',['Senin','Selasa','Rabu','Kamis','Jumat'],[['rain','sun','?','rain','sun']],'dua hari','Two confirmed rain')
table(85,'Laporan rekaan',['Kartu','Langit sekarang','Cuaca berikutnya'],[['P','Awan gelap','Pasti hujan dalam 5 menit'],['Q','Awan gelap','Mungkin hujan'],['R','Awan gelap','Hujan sudah turun'],['S','Awan gelap','Pasti cerah']],'Q','Not guaranteed',widths=[.5,1,1.8])
table(87,'Ketentuan jadwal guru',['Rencana','Prakiraan','Kondisi saat ini','Izin guru'],[['P','Mungkin hujan','Dinilai aman','Tidak'],['Q','Mungkin hujan','Belum dinilai','Ya'],['R','Cerah','Dinilai aman','Ya'],['S','Mungkin hujan','Dinilai aman','Ya']],'S','Forecast and current checked and permission',widths=[.6,1.3,1.5,1])
grid(89,'Panah menuju arah gerak',['Kartu','Pagi','Sore'],[['P','right','up'],['Q','left','down'],['R','left','up'],['S','up','left']],'R','From right and below')
table(91,'Waktu dan suhu terukur',['Tempat','Waktu','Suhu (°C)'],[['P','08.00',24],['Q','10.00',26],['R','09.00',27],['S','08.00',27]],'P dan S','Same time different temperatures')
table(93,'Catatan suhu dan hujan',['Hari','Pagi (°C)','Sore (°C)','Hujan sore'],[['P',24,28,'Ya'],['Q',24,28,'Tidak'],['R','Belum dicatat',28,'Tidak'],['S',28,24,'Tidak']],'Q','Complete warmer no rain')
grid(95,'Catatan dua tempat',['Tempat','Pagi','Sore'],[['A','sun','cloud'],['B','rain','rain']],'pagi dan sore di A berbeda; di B kedua catatan sama','A changes, B same')
table(97,'Empat urutan model siklus air',['Kartu','1','2','3','4'],[['P','Permukaan air','Uap air gas\n(tidak terlihat)','Awan: tetes cair','Hujan turun'],['Q','Permukaan air','Hujan turun','Uap air gas','Awan: tetes cair'],['R','Awan: tetes cair','Permukaan air','Hujan turun','Uap air gas'],['S','Permukaan air','Membeku','Awan: tetes cair','Hujan turun']],'P','Evaporation condensation rain',w=1350,widths=[.45,1,1.45,1.35,1.1])
table(100,'Catatan hujan dan suhu (°C)',['Hari','Pagi','Siang','Sore'],[['P','Hujan, 24','Cerah, 30','Hujan, 27'],['Q','Cerah, 24','Cerah, 28','Hujan, 30'],['R','Cerah, 24','Cerah, 30','Hujan, 27'],['S','Hujan, 24','Cerah, 30','Berawan, 27']],'R','One rain, noon highest, morning no rain')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'sa1-06.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'86','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original weather pictograms, hypothetical records, schematic phase changes. Not official weather symbols or real forecast.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
