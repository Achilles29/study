"""Original illustrations and fictional records of ordinary materials, no real-world safety certification."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-87';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sains-olimpiade-ipa/07-gerak-dorongan-dan-tarikan';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'sa1-07.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-sains-gerak-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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
interact_grid(2,['pushR','pullL','still','moveR'],'Q','Pull left via handle',['Tangan menyentuh','Tangan memegang tali','Diam','Berpindah'])
def track(d,x,y,poss,labels=None,length=6,sz=60):
 for i in range(length):
  d.rectangle((x+i*sz,y,x+(i+1)*sz,y+sz),fill='white',outline='#a6b7c6',width=2)
  if labels:tx(d,x+(i+.5)*sz,y+sz+20,labels[i],17)
 for i,c in poss:
  rect(d,(x+i*sz+7,y+8,x+(i+1)*sz-7,y+sz-8),c)
im,d=base(1040,350,'Posisi penghapus pada dua waktu')
for x,pos,lab in [(100,1,'Awal'),(580,3,'Akhir')]:
 rect(d,(x-40,80,x+400,327));track(d,x,160,[(pos,green)],list(range(6)));tx(d,x+180,285,lab)
save(5,im,'ke kanan','1 to3')
symbols(8,'Empat panah gerak',['right','up','left','down'],'S','Down arrow')
im,d=base(1120,350,'Empat jenis gerak')
for i,k in enumerate(['rotate','left','right','down']):
 x=150+i*270;rect(d,(x-125,75,x+125,330))
 if k=='rotate':
  ellipse(d,(x-23,169,x+23,215),green);d.arc((x-65,125,x+65,255),30,330,fill=blue,width=7);arrow(d,x+54,158,x+62,173)
 else:rect(d,(x-30,165,x+30,220),green);symbol(d,x,244,k,.57)
 tx(d,x,305,'PQRS'[i],22)
save(11,im,'P','Rotation about fixed center')
im,d=base(1000,520,'Langkah satu petak dari tanda mulai')
for y,lab,end in [(115,'P',2),(315,'Q',4)]:
 tx(d,65,y+30,lab);track(d,160,y,[(0,'#e7c66e'),(end,green)],['Mulai','1','2','3','4','5'],6,115);arrow(d,218,y-10,218+end*115,y-10)
save(14,im,'Q','4 steps vs2')
def pathpanel(d,x,y,w,h,seq,start=(0,0),label=None,ends=None,step=55):
 cx=x+w/2;cy=y+h/2;rect(d,(x,y,x+w,y+h))
 for i in range(-3,4):
  line(d,[(cx+i*step,cy-3*step),(cx+i*step,cy+3*step)],'#d2dfe6',1)
  line(d,[(cx-3*step,cy+i*step),(cx+3*step,cy+i*step)],'#d2dfe6',1)
 pts=[(cx+start[0]*step,cy-start[1]*step)];deltas={'R':(step,0),'L':(-step,0),'U':(0,-step),'D':(0,step)}
 for k in seq:
  a,b=pts[-1];u,v=deltas[k];pts.append((a+u,b+v))
 for a,b in zip(pts,pts[1:]):arrow(d,*a,*b)
 ellipse(d,(pts[0][0]-7,pts[0][1]-7,pts[0][0]+7,pts[0][1]+7),yellow);ellipse(d,(pts[-1][0]-7,pts[-1][1]-7,pts[-1][0]+7,pts[-1][1]+7),green)
 if label:tx(d,cx,y+h-18,label,21)
 if ends:
  for j,t in ends.items():tx(d,pts[j][0]+14,pts[j][1]-17,t,20)
def path_cards(n,title,seqs,ans,desc,starts=None):
 w=1160;h=930;im,d=base(w,h,title)
 for i,(lab,seq) in enumerate(seqs):
  pathpanel(d,18+i%2*574,76+i//2*420,556,408,seq,starts[i]if starts else(0,0),lab,step=50)
 save(n,im,ans,desc)
im,d=base(750,540,'Jejak A → B → C')
pathpanel(d,45,76,660,450,'RRUU',(-1,-1),ends={0:'A',2:'B',4:'C'},step=65)
save(17,im,'ke atas','A right to B then up to C')
im,d=base(1000,300,'Posisi awal dan akhir')
track(d,100,135,[(1,yellow),(4,green)],list(range(6)),6,132);arrow(d,298,108,694,108);tx(d,298,85,'Awal',21);tx(d,694,85,'Akhir',21)
save(20,im,'tiga langkah','4−1=3')
symbols(23,'Panah gerak benda',['left','up','right','down'],'R','Right opposite left')
table(26,'Posisi pada dua waktu',['Kartu','Awal','Akhir'],[['P','Kiri','Kanan'],['Q','Kanan','Kiri'],['R','Kiri','Kiri'],['S','Kanan','Kanan']],'P','Left then right')
path_cards(29,'Jejak pada petak: kuning awal, hijau akhir',[('P','RR'),('Q','RU'),('R','LLD'),('S','RULD')],'S','Closed square')
table(31,'Nomor petak pada garis',['Mainan','Awal','Akhir'],[['A',1,2],['B',1,3],['C',3,2]],'B','+2')
path_cards(34,'Jejak dari titik kuning',[('P','RRU'),('Q','RUU'),('R','RUL'),('S','RL')],'R','End directly one up')
table(37,'Posisi petak pada tiga waktu',['Benda','Awal','Kedua','Ketiga'],[['P',1,2,4],['Q',1,3,3],['R',2,2,2],['S',3,3,4]],'Q','Changed then same')
table(40,'Jarak per cuplikan (petak)',['Benda','Cuplikan 1','Cuplikan 2'],[['P',2,4],['Q',4,2]],'P','Increases')
grid(43,'Tiap panah satu langkah',['Jejak','Langkah 1','Langkah 2'],[['P','right','right'],['Q','up','left'],['R','down','right'],['S','left','right']],'S','Opposite')
table(46,'Keadaan benda',['Kartu','Awal','Berikutnya','Akhir'],[['P','Bergerak','Diam','Bergerak'],['Q','Diam','Diam','Bergerak'],['R','Diam','Bergerak','Diam'],['S','Bergerak','Bergerak','Diam']],'R','Rest motion rest')
# Explicitly label fixed B end relative to each start; P endpoint C, Q/R B, S C.
im,d=base(1160,930,'Empat jalur dari A')
for i,(lab,seq,bname) in enumerate([('P','RR','C'),('Q','RRU','B'),('R','URR','B'),('S','UUR','C')]):
 # R has two turns, same B endpoint as Q: R U R.
 if lab=='R':seq='RUR'
 pathpanel(d,18+i%2*574,76+i//2*420,556,408,seq,(-1,-1),lab,{0:'A',len(seq):bname},step=55)
save(49,im,'Q','One 90deg turn, endpoint B; R two')
table(52,'Jarak dan waktu',['Benda','Jarak (petak)','Waktu (ketukan)'],[['P',3,2],['Q',5,'Belum dicatat']],'Q menempuh jarak lebih panjang, tetapi laju rata-ratanya belum dapat dibandingkan','Distance differs time missing')
im,d=base(1100,610,'Posisi pada dua garis')
for y,lab,start,finish in [(115,'P',0,4),(365,'Q',2,5)]:
 tx(d,65,y+30,lab);track(d,150,y,[(start,yellow),(finish,green)],list(range(6)),6,145);arrow(d,150+(start+.5)*145,y-10,150+(finish+.5)*145,y-10)
save(55,im,'P','4 vs3')
table(58,'Catatan awal',['Kartu','Benda','Permukaan','Posisi awal'],[['P','Balok A','Ubin',0],['Q','Balok A','Kain',2],['R','Balok A','Kain',0],['S','Balok B','Kain',0]],'P dan R','Same A and 0, different surface')
im,d=base(1060,410,'Dua jalur dari A ke B')
# Two distinct colored paths on grid with identical endpoints.
for x in range(170,890,140):
 for y in [155,295]:ellipse(d,(x-4,y-4,x+4,y+4),'#b3c8d4')
for x in range(170,730,140):arrow(d,x,295,x+140,295,blue)
arrow(d,170,295,170,155,red)
for x in range(170,730,140):arrow(d,x,155,x+140,155,red)
arrow(d,730,155,730,295,red)
ellipse(d,(161,286,179,304),yellow);ellipse(d,(721,286,739,304),green)
tx(d,170,330,'A',24);tx(d,730,330,'B',24);tx(d,420,125,'Q (merah)',23,red);tx(d,420,335,'P (biru)',23,blue);tx(d,530,385,'Setiap ruas antartanda = satu langkah',21)
save(61,im,'dua langkah','P4 Q6')
table(63,'Posisi petak pada empat waktu',['Mainan','1','2','3','4'],[['P',2,4,3,2],['Q',2,4,3,1],['R',2,4,2,1],['S',2,2,2,1]],'R','Leave return leave')
table(65,'Arah gaya dan gerak tercatat',['Kartu','Arah dorongan','Gerak sesudah dorongan'],[['P','Kanan','Kanan, makin pelan'],['Q','Kiri','Kanan, makin pelan'],['R','Kiri','Berhenti'],['S','Kiri','Kanan, makin cepat']],'Q','Force left movement right slowing')
# Directions explicit ordered sequence, rather than overlaid paths which can hide steps.
grid(67,'Tiap panah satu petak',['Jejak','1','2','3','4'],[['P','right','up','right','up'],['Q','right','right','left','down'],['R','up','up','right','left'],['S','right','right','up','left']],'S','R R U L, two direction turns; Q also R R L U ends same but reversal')
table(69,'Jarak dan waktu',['Laporan','Jarak (petak)','Waktu (ketukan)'],[['P',4,3],['Q',5,'Belum dicatat'],['R',6,2],['S',6,3]],'P dan S','Same duration 3')
table(71,'Posisi petak per ketukan',['Kereta','1','2','3','4'],[['P',1,4,4,2],['Q',1,4,4,5],['R',1,4,3,2],['S',1,4,4,4]],'P','Second stay third left')
grid(73,'Tiga langkah kembali ke titik awal',['Kartu','1','2','3'],[['P','left','up','up'],['Q','left','left','up'],['R','right','left','up'],['S','left','left','down']],'Q','L L U')
table(75,'Jarak dan waktu A serta B',['Kartu','Jarak A','Jarak B','Waktu A','Waktu B'],[['P',6,3,2,3],['Q',4,4,2,2],['R',6,3,2,2],['S',5,3,2,2]],'R','6=2*3 time equal')
interact_grid(77,['pushR','pushL','pullL','pullR'],'P dan S','P push right, S pull right',['Dorongan','Dorongan','Tarikan','Tarikan'])
table(79,'Catatan balok',['Kartu','Benda','Alas','Posisi awal','Arah gerak'],[['P','Balok A','Ubin',0,'Kanan'],['Q','Balok B','Kain',0,'Kanan'],['R','Balok A','Kain',4,'Kiri'],['S','Balok B','Kain',4,'Kiri']],'Q dan S','Same B and cloth, different start and direction')
grid(81,'Setiap panah satu langkah',['Jejak','1','2','3','4','5'],[['P','right','right','right','right','left'],['Q','right','up','up','left','down'],['R','right','right','right','left','left'],['S','left','left','right','right','left']],'R','5 steps net +1')
table(83,'Kondisi awal',['Kartu','Benda','Posisi','Laju awal\n(petak/ketukan)','Alas'],[['P','Balok A',0,2,'Ubin'],['Q','Balok A',0,2,'Kain'],['R','Balok A',0,3,'Kain'],['S','Balok B',0,2,'Kain']],'P dan Q','Same A 0 2 different surface')
# Label units in header, no asterisk without footnote.
table(85,'Posisi petak pada garis',['Waktu','1','2','3','4'],[['Posisi',0,2,'?',1]],'tiga petak','Minimum 2+1')
table(87,'Arah dan jarak dua cuplikan',['Kartu','Cuplikan 1','Cuplikan 2'],[['P','Kanan, 3 petak','Kanan, 3 petak'],['Q','Kanan, 3 petak','Kiri, 2 petak'],['R','Kiri, 3 petak','Kanan, 3 petak'],['S','Kanan, 3 petak','Kiri, 3 petak']],'S','Opposite direction same distance')
table(89,'Posisi petak',['Benda','1','2','3'],[['P',1,5,1],['Q',1,5,3],['R',1,3,5],['S',1,1,3]],'Q','Right then left, final above start')
grid(91,'Setiap panah satu petak, — = tidak ada langkah',['Jejak','1','2','3','4'],[['P','right','right','—','—'],['Q','up','right','—','—'],['R','up','right','right','down'],['S','left','down','—','—']],'P dan R','Same displacement different length')
table(93,'Panah dan keterangan tujuan',['Kartu','Waktu 1','Waktu 2','Waktu 3'],[['P','→ Kanan','↑ Atas','↓ Bawah'],['Q','→ Kiri','↑ Atas','↓ Bawah'],['R','→ Kanan','↑ Atas','↓ Kiri'],['S','→ Kiri','↑ Bawah','↓ Bawah']],'R','First two true third false')
table(95,'Posisi petak per ketukan',['Benda','1','2','3','4'],[['P',1,3,2,1],['Q',1,3,3,1],['R',1,3,2,4],['S',1,1,2,4]],'P','All change, return')
table(97,'Keadaan dari tiga catatan',['Laporan','Awal','Tindakan','Akhir'],[['P','Diam','Didorong','Bergerak'],['Q','Diam','Didorong','Diam'],['R','Bergerak','Didorong','Diam'],['S','Diam','Belum dicatat','Diam']],'Q','Rest push rest')
table(100,'Posisi saat berbelok; — = tidak ada belokan lagi',['Mainan','Awal','Berikutnya','Berikutnya','Akhir'],[['P',4,7,'—',4],['Q',4,6,3,4],['R',4,5,'—',2],['S',4,6,'—',2]],'S','2 right + 4 left, 1 reversal end2')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'sa1-07.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'87','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original schematic motion and position cards, fictional records only; no real projectile or force optimization.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
