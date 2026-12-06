"""Original illustrations and fictional records of ordinary materials, no real-world safety certification."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-92';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sosial-olimpiade-ips/04-tempat-dan-arah';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'so1-04.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-sosial-denah-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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
def mapcell(d,x,y,label,col='#e6f0f6',w=150,h=62):
 rect(d,(x-w/2,y-h/2,x+w/2,y+h/2),col);tx(d,x,y,label,22)
def compass(d,x,y,n='up',size=58,all_dirs=False):
 # Mapping of N and clockwise E in page coordinates.
 dv={'up':(0,-1),'right':(1,0),'down':(0,1),'left':(-1,0)};u,v=dv[n];dirs=[(u,v,'U'),(-v,u,'T'),(-u,-v,'S'),(v,-u,'B')]
 if not all_dirs:dirs=dirs[:1]
 for a,b,t in dirs:
  arrow(d,x,y,x+a*size,y+b*size,ink,4);tx(d,x+a*(size+23),y+b*(size+23),t,22)
def gridmap(n,title,items,ans,desc,cols=4,rows=4,orient='up',w=1080,h=740):
 im,d=base(w,h,title);sz=min((w-220)/cols,(h-180)/rows);ox=70;oy=120
 for j in range(cols):tx(d,ox+(j+.5)*sz,oy-22,chr(65+j),22)
 for i in range(rows):tx(d,ox-24,oy+(i+.5)*sz,i+1,22)
 for i in range(rows):
  for j in range(cols):
   x=ox+j*sz;y=oy+i*sz;d.rectangle((x,y,x+sz,y+sz),fill='white',outline='#b2c8d4',width=2)
   val=items.get((j,i))
   if val:
    if isinstance(val,tuple):
     typ,lab=val;cx=x+sz/2;cy=y+sz/2;rad=sz*.21
     if typ=='circle':ellipse(d,(cx-rad,cy-rad,cx+rad,cy+rad),blue)
     elif typ=='square':rect(d,(cx-rad,cy-rad,cx+rad,cy+rad),brown)
     elif typ=='x':tx(d,cx,cy,'×',50,red)
     elif typ=='star':tx(d,cx,cy,'★',50,'#c39038')
     else:tx(d,cx,cy,lab,22)
     if typ not in ('text','x','star'):tx(d,cx,cy+rad+18,lab,18)
    else:
     t=str(val)
     if ' ' in t and ImageFont.truetype(font,22).getlength(t)>sz-14:t=t.replace(' ','\n',1)
     z=22
     while max(ImageFont.truetype(font,z).getlength(k) for k in t.splitlines())>sz-12 and z>13:z-=1
     tx(d,x+sz/2,y+sz/2,t,z)
 compass(d,w-85,180,orient,45,False)
 save(n,im,ans,desc)
def network(n,title,nodes,edges,ans,desc,w=1100,h=540,lists=None,dashed=set(),compass_dir=None):
 if lists:h+=235
 im,d=base(w,h,title)
 for a,b in edges:
  x,y=nodes[a];xx,yy=nodes[b]
  if (a,b)in dashed or(b,a)in dashed:
   for j in range(0,12,2):line(d,[(x+(xx-x)*j/12,y+(yy-y)*j/12),(x+(xx-x)*(j+1)/12,y+(yy-y)*(j+1)/12)],red,7)
  else:line(d,[(x,y),(xx,yy)],blue,8)
 for k,(x,y)in nodes.items():mapcell(d,x,y,k,'#deebdf'if k not in ('X','×')else '#f5c9c4',max(86,min(185,27*len(k))),60)
 if compass_dir:compass(d,w-85,110,compass_dir,42)
 if lists:
  y=h-225;rect(d,(20,y,w-20,h-12))
  for i,(lab,t)in enumerate(lists):tx(d,85,y+30+i*49,lab,23);tx(d,w/2,y+30+i*49,t,23)
 save(n,im,ans,desc)
im,d=base(1000,430,'Denah benda dilihat dari atas')
mapcell(d,200,210,'Meja kecil');mapcell(d,500,210,'Kursi','#d9ebd9');mapcell(d,800,210,'Rak buku');mapcell(d,500,342,'Pintu')
save(2,im,'rak buku','right of chair')
im,d=base(1000,420,'Batas kotak')
rect(d,(335,100,665,360));ellipse(d,(465,175,535,245),green);tx(d,500,263,'Bola hijau',19)
tx(d,168,180,'★',65,'#d7a340');tx(d,168,230,'Bintang kuning',20);rect(d,(760,150,850,220),blue);tx(d,805,244,'Balok biru',20);ellipse(d,(125,292,197,364),red);tx(d,161,382,'Lingkaran merah',19)
save(4,im,'bola hijau','green inside')
im,d=base(1100,500,'Legenda denah taman rekaan')
for i,(k,lab,col)in enumerate([('rect','Bangku',brown),('circle','Kolam',blue),('tri','Pohon',green),('square','Papan',red)]):
 x=270;y=105+i*99
 if k=='rect':rect(d,(x-55,y-23,x+55,y+23),col)
 elif k=='circle':ellipse(d,(x-30,y-30,x+30,y+30),col)
 elif k=='tri':d.polygon([(x,y-32),(x-34,y+25),(x+34,y+25)],fill=col,outline=ink)
 else:rect(d,(x-29,y-29,x+29,y+29),col)
 tx(d,700,y,lab,26)
save(6,im,'persegi panjang cokelat','legend bench')
im,d=base(760,470,'Empat arah mata angin');compass(d,380,247,'up',135,True);save(9,im,'B','west B')
im,d=base(840,440,'Dua benda pada satu kolom')
mapcell(d,420,145,'Pohon','#daecd5');mapcell(d,420,315,'Bangku','#e7cfb3');line(d,[(420,180),(420,280)],'#b7c8d4',3)
save(11,im,'pohon','higher on page')
gridmap(13,'Denah petak: P = ruang pameran',{(1,1):'P',(0,0):'R',(2,0):'K',(0,2):'T'},'B2','P at B2',cols=3,rows=3,h=590)
im,d=base(1120,830,'Empat jalur pada kertas')
for i,(lab,seq)in enumerate(zip('PQRS',['RU','RDL','RULD','RRR'])):
 x=25+i%2*552;y=78+i//2*369;rect(d,(x,y,x+535,y+354));pts=[(x+160,y+180)]
 for k in seq:
  dx,dy={'R':(68,0),'L':(-68,0),'U':(0,-68),'D':(0,68)}[k];a,b=pts[-1];pts.append((a+dx,b+dy))
 for a,b in zip(pts,pts[1:]):arrow(d,*a,*b)
 ellipse(d,(pts[0][0]-8,pts[0][1]-8,pts[0][0]+8,pts[0][1]+8),yellow);ellipse(d,(pts[-1][0]-8,pts[-1][1]-8,pts[-1][0]+8,pts[-1][1]+8),green);tx(d,x+267,y+324,lab,25)
save(16,im,'S','straight only')
network(19,'Hubungan tempat pada denah model',{'Taman':(180,220),'Bangku':(440,220),'P':(690,220),'Pojok baca':(930,130),'Pameran':(930,340)},[('Taman','Bangku'),('Bangku','P'),('P','Pojok baca'),('P','Pameran')],'bangku','direct only')
im,d=base(1040,330,'Arah jalur pada papan')
for x,k in [(170,'A'),(510,'B'),(850,'C')]:mapcell(d,x,193,k,w=120)
arrow(d,230,193,450,193);arrow(d,570,193,790,193)
save(22,im,'C','arrow terminates C')
gridmap(25,'Petak benda dan tanda bintang',{(1,1):('star',''),(0,1):'Kotak biru',(2,1):'Lingkaran merah',(1,0):'Segitiga hijau',(1,2):'Buku kuning'},'kotak biru','left of star',cols=3,rows=3,h=620)
gridmap(31,'Denah taman rekaan',{(0,1):'Pohon',(1,1):'Bangku',(2,1):'Kolam',(1,0):'Taman bunga'},'kolam','right bench',cols=3,rows=3,h=620)
im,d=base(850,490,'Arah utara menuju kanan halaman');compass(d,425,255,'right',135,False);tx(d,425,398,'Tengah denah',24)
save(34,im,'barat','north right west up')
network(37,'Garis penghubung pada papan',{'A':(140,270),'B':(480,135),'C':(480,405),'D':(880,270)},[('A','B'),('B','D'),('A','C'),('C','D')],'A, B, D','via B')
gridmap(40,'Denah taman (U = utara)',{(1,1):'Taman',(0,1):'Bangku',(2,1):'Kolam',(1,0):'Pojok baca',(1,2):'Pohon'},'bangku','A2 west B2',cols=3,rows=3,h=620)
im,d=base(1000,480,'Belokan kanan pada model')
compass(d,210,255,'up',115,True);symbol(d,210,255,'right',.64)
rect(d,(460,100,955,435));tx(d,707,165,'Hadap awal: timur',25);d.arc((610,195,800,385),270,360,fill=blue,width=8);arrow(d,800,281,800,305,blue,5);tx(d,707,403,'Belok kanan ¼ putaran',23)
save(43,im,'selatan','East R→South')
network(46,'Urutan melalui penanda',{'Mulai':(140,230),'Bangku':(405,230),'Pohon':(675,230),'Kolam':(940,230)},[('Mulai','Bangku'),('Bangku','Pohon'),('Pohon','Kolam')],'pohon','last before pond')
gridmap(48,'Denah taman rekaan',{(0,1):'Pohon',(1,1):'Bangku',(1,0):'Kolam',(0,2):'Bunga',(2,2):'Papan'},'bangku','east of tree in row2',cols=3,rows=3,h=620)
network(51,'Garis yang tersedia pada model',{'A':(140,270),'B':(510,145),'C':(510,400),'D':(920,145)},[('A','B'),('A','C'),('B','D')],'tidak, A terhubung ke B dan C, tetapi tidak langsung ke D','no A-D')
network(54,'Garis utuh = datar; putus-putus = tangga model',{'A':(140,270),'B':(510,140),'D':(510,400),'C':(920,270)},[('A','B'),('B','C'),('A','D'),('D','C')],'A, B, C','both solid',dashed={('A','D'),('D','C')})
im,d=base(1000,420,'Dua belokan pada model')
compass(d,200,225,'up',105,True);symbol(d,200,225,'up',.65)
for i in range(2):
 x=500+i*235;rect(d,(x-104,95,x+104,375));tx(d,x,125,f'Belok {i+1}',22);d.arc((x-64,178,x+64,306),270,360,fill=blue,width=8);arrow(d,x+64,238,x+64,260);tx(d,x,333,'¼ ke kanan',20)
save(57,im,'selatan','north right right')
network(61,'Garis penghubung papan',{'A':(135,250),'B':(405,250),'C':(675,250),'D':(945,250)},[('A','B'),('B','C'),('C','D')],'A, B, C, D','ordered edges')
im,d=base(1080,570,'Denah dengan utara ke bawah')
mapcell(d,480,300,'Taman');mapcell(d,770,300,'Bangku');mapcell(d,480,138,'Kolam');compass(d,940,400,'down',65,False)
save(63,im,'barat dan selatan','north down so right west and upper south')
im,d=base(1110,500,'Dua arah hadap, U = utara')
for i,(lab,k)in enumerate([('P','up'),('Q','down')]):
 x=32+i*535;rect(d,(x,78,x+515,480));compass(d,x+422,170,'up',45);symbol(d,x+195,285,k,.85);tx(d,x+360,285,'★',55,'#c69735');tx(d,x+195,402,lab,27)
save(65,im,'kanan P dan kiri Q','east is right facing N left facing S')
gridmap(67,'Denah taman rekaan',{(1,2):'Bangku',(1,1):'Kolam',(0,1):'Pohon',(2,1):'Pojok baca',(1,0):'Papan informasi',(2,0):'Taman bunga'},'kolam','B2 N of B3 E of A2',cols=3,rows=3,h=640)
network(68,'Denah permainan rekaan',{'S':(300,425),'Taman':(300,240),'Pameran':(750,240),'Ruang baca':(750,110)},[('S','Taman'),('Taman','Pameran'),('Pameran','Ruang baca')],'utara, timur, utara','N E N',compass_dir='up')
network(71,'Rute pada papan dan usul urutan',{'A':(130,250),'B':(450,135),'D':(930,135),'C':(400,400),'E':(710,400)},[('A','B'),('B','D'),('A','C'),('C','E'),('E','D')],'P dan R','P2 R3 end D',lists=[('P','A → B → D'),('Q','A → C → E'),('R','A → C → E → D'),('S','A → B → E → D')])
gridmap(73,'Denah simbol: bulat biru = kolam; persegi cokelat = bangku',{(1,1):('circle','Kolam'),(2,2):('square','Bangku')},'B3','south of B2 west of C3',cols=3,rows=3,h=640)
network(75,'Papan permainan: X = petak yang tidak dipakai',{'A':(120,260),'B':(350,135),'C':(625,135),'F':(940,260),'X':(530,425),'D':(530,260)},[('A','B'),('B','C'),('C','F'),('A','X'),('X','F'),('A','D'),('D','F')],'R','via B no X permitted links',lists=[('P','A → X → F'),('Q','A → D → F'),('R','A → B → C → F'),('S','A → B → F')])
im,d=base(1050,480,'Utara ke kiri halaman')
compass(d,275,235,'left',100,False);symbol(d,480,245,'up',.85);tx(d,480,343,'Hadap awal',22)
rect(d,(670,115,1005,410));d.arc((755,170,925,340),270,360,fill=blue,width=8);arrow(d,925,249,925,270);tx(d,838,370,'¼ ke kanan',23)
save(77,im,'selatan','north left east up south right')
gridmap(79,'Tanda pada petak (U = utara)',{(2,1):('star',''),(0,0):'P',(1,1):'Q',(2,2):'R',(1,2):'S'},'Q','B2 west C2 north B3',cols=3,rows=3,h=640)
gridmap(81,'Denah titik awal',{(3,2):'A'},'B2','D3 west2 north1',cols=4,rows=4,h=710)
gridmap(83,'Denah empat tujuan',{(0,2):'Mulai',(2,0):'Pojok baca',(1,1):'Bangku',(2,2):'Kolam',(0,0):'Taman bunga'},'pojok baca','A3 east1 north2 east1 C1',cols=3,rows=3,h=640)
im,d=base(1130,720,'Denah dan empat laporan arah')
mapcell(d,555,231,'Taman');mapcell(d,555,128,'Bangku');mapcell(d,270,231,'Pohon');mapcell(d,840,231,'Kolam');compass(d,1025,180,'up',50)
rect(d,(20,340,1110,700))
for i,(lab,a,b,c)in enumerate([('P','Utara','Timur','Timur'),('Q','Selatan','Barat','Timur'),('R','Utara','Barat','Selatan'),('S','Utara','Barat','Timur')]):
 if i==0:
  for x,t in [(80,'Kode'),(355,'Bangku'),(660,'Pohon'),(960,'Kolam')]:tx(d,x,372,t,22)
 y=416+i*70;line(d,[(30,y-31),(1100,y-31)],'#b2c8d4',2)
 for x,t in [(80,lab),(355,a),(660,b),(960,c)]:tx(d,x,y,t,23)
save(85,im,'S','N W E')
network(87,'Garis dan empat usul rute',{'A':(135,270),'B':(390,130),'C':(390,400),'D':(690,130),'E':(690,400),'F':(975,270)},[('A','B'),('B','D'),('D','F'),('A','C'),('C','D'),('C','E'),('E','D')],'Q','via C 3 edges no repeat',lists=[('P','A → B → D → F'),('Q','A → C → D → F'),('R','A → C → E → D → F'),('S','A → C → A → B')])
im,d=base(1120,590,'Dua orientasi denah')
for i,(lab,orient,tree)in enumerate([('P','up',(0,-130)),('Q','left',(-150,0))]):
 x=28+i*550;rect(d,(x,78,x+530,560));cx=x+260;cy=320;mapcell(d,cx,cy,'Taman',w=132);mapcell(d,cx+tree[0],cy+tree[1],'Pohon',w=132);compass(d,x+440,170,orient,53);tx(d,cx,515,lab,25)
save(89,im,'ya, keduanya di utara','tree N for both rotated maps')
im,d=base(1100,500,'Denah sebelum dan sesudah')
for i,lab in enumerate(['Lama','Baru']):
 x=30+i*540;rect(d,(x,75,x+510,480));tx(d,x+255,108,lab,25)
 coords=[(x+120,220),(x+390,220),(x+390,370),(x+120,370)]
 for j in range(3):
  if not(i==1 and j==1):line(d,[coords[j],coords[j+1]],blue,7)
 for v,k in zip(coords,'ABCD'):mapcell(d,*v,k,w=80,h=58)
save(91,im,'B ke C','new edge B-C absent')
gridmap(93,'Denah: lingkaran = tanda tujuan',{(0,1):'Mulai',(2,2):('circle','Tujuan'),(2,0):('square','Lain'),(1,2):'P',(3,1):'Q'},'C3','A2 E2 S1 C3 circle',cols=4,rows=3,h=620)
gridmap(95,'Denah tiga tempat',{(0,1):'Bangku',(1,1):'Taman',(2,1):'Kolam'},'timur; taman berada di depan','facing east from A2',cols=3,rows=3,h=620)
network(97,'Rute A menuju D pada papan',{'A':(120,425),'B':(420,425),'C':(420,175),'D':(780,175)},[('A','B'),('B','C'),('C','D')],'barat, selatan, barat','reverse W S W',compass_dir='up')
im,d=base(1120,790,'Denah petak dan pilihan tiga langkah')
ox=50;oy=115;sz=140
for j in range(4):tx(d,ox+(j+.5)*sz,oy-20,chr(65+j),23)
for i in range(3):
 tx(d,ox-25,oy+(i+.5)*sz,i+1,23)
 for j in range(4):
  x=ox+j*sz;y=oy+i*sz;d.rectangle((x,y,x+sz,y+sz),fill='white',outline='#aec2d0',width=2)
  if (j,i)==(0,1):tx(d,x+sz/2,y+sz/2,'Mulai',24)
  if (j,i)==(1,0):tx(d,x+sz/2,y+sz/2,'×',58,red)
  if (j,i)==(2,0):tx(d,x+sz/2,y+sz/2,'Tujuan',24,green)
compass(d,940,185,'up',55,True)
rect(d,(660,300,1100,758))
for i,(lab,seq)in enumerate([('P',['right','up','right']),('Q',['up','right','right']),('R',['right','right','right']),('S',['right','right','up'])]):
 y=355+i*105;tx(d,705,y,lab,24)
 for j,k in enumerate(seq):symbol(d,790+j*110,y,k,.7)
save(100,im,'S','E E N via B2 avoids X')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'so1-04.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'92','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original fictional tabletop maps, grids, legends and directions. No actual target locations or physical routes.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
