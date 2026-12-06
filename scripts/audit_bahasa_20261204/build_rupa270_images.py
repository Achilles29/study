"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-270';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-rupa/06-karya-tiga-dimensi'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'rupa3-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-rupa3-3d-{n:03}-v{2 if n in (19,50,69,81) else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
def note(n,title,t,desc,color='white',h=510):
 im,d=base(title,h);rr(d,(135,105,965,h-65),color,22);label(d,550,(h+40)//2,t,35);save(n,im,desc)
def table(n,title,rows,desc,w=1250,z=29):
 h=155+len(rows)*85
 im,d=base(title,h,w)
 cell=(w-100)/len(rows[0])
 for r,row in enumerate(rows):
  for c,t in enumerate(row):
   x=50+c*cell;y=100+r*85
   d.rectangle((x,y,x+cell,y+85),fill=blue if r==0 else 'white',outline=ink,width=3)
   label(d,x+cell/2,y+42,t,z)
 save(n,im,desc)
def arrow(d,a,b,c=ink,width=5):
 d.line((*a,*b),fill=c,width=width);ang=math.atan2(b[1]-a[1],b[0]-a[0])
 d.polygon([b,(b[0]-47*math.cos(ang-.60),b[1]-47*math.sin(ang-.60)),(b[0]-47*math.cos(ang+.60),b[1]-47*math.sin(ang+.60))],fill=c)
def star(cx,cy,r,inner=None):
 return [(cx+(r if i%2==0 else (inner or r*.42))*math.cos(-math.pi/2+i*math.pi/5),cy+(r if i%2==0 else (inner or r*.42))*math.sin(-math.pi/2+i*math.pi/5))for i in range(10)]
def polygon(d,pts,c,ol=ink):
 d.polygon(pts,fill=c)
 if ol:d.line([*pts,pts[0]],fill=ol,width=4,joint='curve')
def tri(d,cx,cy,r,c):
 polygon(d,[(cx,cy-r),(cx-r,cy+r),(cx+r,cy+r)],c)
def card_grid(title,labels,w=1440,h=600):
 im,d=base(title,h,w);width=(w-60)/len(labels)
 for i,t in enumerate(labels):
  x=28+i*width;rr(d,(x,105,x+width-12,h-72),'white',14);label(d,x+(width-12)/2,h-42,t,30)
 return im,d,[(28+i*width+(width-12)/2)for i in range(len(labels))]
def leaf(d,cx,cy,angle=-math.pi/2,r=80,col='#77aa7a',notch=None,rounded=False,stem=False):
 # unit points expressed in local axes; tip points angle. side notches in local lateral direction
 u=(math.cos(angle),math.sin(angle));v=(-u[1],u[0])
 # y local along axis, x transverse
 shape=[(0,1),(0.50,.40),(0.54,-.05),(0.32,-.55),(0,-.90),(-.32,-.55),(-.54,-.05),(-.5,.40)]
 if rounded:shape=[(.50*math.cos(a),.40+.52*math.sin(a))for a in [i*math.pi/24 for i in range(24,-1,-1)]]+[(.54,-.05),(.32,-.55),(0,-.90),(-.32,-.55),(-.54,-.05)]
 if notch=='right':
  k=shape.index((.54,-.05));shape[k:k+1]=[(.54,.10),(.17,-.08),(.46,-.26)]
 if notch=='left':
  k=shape.index((-.54,-.05));shape[k:k+1]=[(-.46,-.26),(-.17,-.08),(-.54,.10)]
 pts=[(cx+r*(a*v[0]+b*u[0]),cy+r*(a*v[1]+b*u[1]))for a,b in shape]
 polygon(d,pts,col)
 if stem:d.line((cx-r*.86*u[0],cy-r*.86*u[1],cx-r*1.15*u[0],cy-r*1.15*u[1]),fill=ink,width=7)
 d.line((cx-r*.60*u[0],cy-r*.60*u[1],cx+r*.65*u[0],cy+r*.65*u[1]),fill='#385e54',width=3)
def flower(d,cx,cy,r=62,n=5,col='#dfab59',center='#5f7280'):
 for i in range(n):
  a=2*math.pi*i/n;xx=cx+r*.64*math.cos(a);yy=cy+r*.64*math.sin(a)
  d.ellipse((xx-r*.40,yy-r*.40,xx+r*.40,yy+r*.40),fill=col,outline=ink,width=3)
 d.ellipse((cx-r*.23,cy-r*.23,cx+r*.23,cy+r*.23),fill=center,outline=ink,width=3)
def dot(d,cx,cy,r=20,col=ink):d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col)
def sphere(im,cx,cy,r,col=(112,165,194)):
 # shaded original sphere graphic, no photograph
 import math
 d=ImageDraw.Draw(im);pixels=im.load()
 for y in range(cy-r,cy+r+1):
  for x in range(cx-r,cx+r+1):
   xx=(x-cx)/r;yy=(y-cy)/r
   if xx*xx+yy*yy>1:continue
   z=math.sqrt(max(0,1-xx*xx-yy*yy))
   lum=max(0,-.5*xx-.45*yy+.74*z)
   fac=.50+.72*lum
   pixels[x,y]=tuple(min(255,max(0,int(c*fac+12)))for c in col)
 d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=ink,width=4)
def bird(im,d,cx,cy,scale=1):
 # original generic sculpted bird: body, wing, head, beak
 r=int(122*scale)
 sphere(im,int(cx-15*scale),int(cy+32*scale),r,(125,177,171))
 d=ImageDraw.Draw(im)
 d.ellipse((cx-98*scale,cy+7*scale,cx+40*scale,cy+98*scale),fill='#5e918d',outline=ink,width=3)
 sphere(im,int(cx+76*scale),int(cy-70*scale),int(66*scale),(136,189,178))
 d=ImageDraw.Draw(im)
 polygon(d,[(cx+134*scale,cy-76*scale),(cx+183*scale,cy-52*scale),(cx+137*scale,cy-36*scale)],'#e6b56b')
 dot(d,int(cx+100*scale),int(cy-82*scale),int(7*scale))
 return d
im,d,x=card_grid('Model dan gambar datar',['Model patung','Gambar pada kertas'],1500,710)
# pedestal and shadow left; framed picture right
cx=x[0];d.ellipse((cx-165,485,cx+165,528),fill='#b2bec3')
polygon(d,[(cx-200,465),(cx+150,465),(cx+190,530),(cx-170,530)],'#d1b493')
d=bird(im,d,cx,350,.94)
cx=x[1];d.rectangle((cx-235,135,cx+235,555),fill='#d1bda2',outline=ink,width=5)
d.rectangle((cx-203,163,cx+203,523),fill='white',outline=ink,width=2)
d=bird(im,d,cx,343,.79)
save(1,im,'Original stylized sculpted bird on plinth and separate framed flat image of same bird.')
im,d=base('Salah satu bentuk ruang',640,1080);d.ellipse((350,485,750,548),fill='#c5cbd0')
sphere(im,540,320,205);save(5,im,'Shaded sphere with highlight and shadow.')
im,d=base('Kerucut dalam ruang',650,1080)
d.ellipse((340,458,740,570),fill='#d6b88b',outline=ink,width=5)
polygon(d,[(340,514),(540,133),(740,514)],'#dfb66b')
d.arc((340,458,740,570),0,180,fill=ink,width=5);label(d,840,250,'Puncak',29);arrow(d,(775,240),(560,147),ink,4)
save(8,im,'Cone has pointed apex and elliptical view of circular base.')
im,d=base('Model dengan bukaan',650,1080)
# shaded 3D ring-like sculpture, shadow with rear offset
d.ellipse((342,105,762,525),fill='#799bba',outline=ink,width=5)
d.ellipse((275,120,695,540),fill='#b6d4e6',outline=ink,width=5)
d.ellipse((398,242,574,418),fill=bg,outline=ink,width=5)
label(d,835,340,'Bukaan',29);arrow(d,(761,340),(580,330),ink,4)
save(18,im,'Stylized ring sculpture with visible central negative space.')
im,d=base('Model robot rekaan',850,1200)
# box torso isometric illusion, cylinders arms, cube head
def box3(d,cx,cy,w,h,depth,col='#b2d0e3'):
 x=cx-w/2;y=cy-h/2;dx=depth;dy=-depth*.58
 d.rectangle((x,y,x+w,y+h),fill=col,outline=ink,width=4)
 polygon(d,[(x,y),(x+dx,y+dy),(x+w+dx,y+dy),(x+w,y)],'#d9e8ee')
 polygon(d,[(x+w,y),(x+w+dx,y+dy),(x+w+dx,y+h+dy),(x+w,y+h)],'#709bb7')
def cyl(d,cx,cy,w,h,col='#9bbdd4'):
 top=cy-h/2;bot=cy+h/2
 d.rectangle((cx-w/2,top+18,cx+w/2,bot-18),fill=col,outline=ink,width=4)
 d.ellipse((cx-w/2,top,cx+w/2,top+36),fill='#d2e3ec',outline=ink,width=4)
 d.ellipse((cx-w/2,bot-38,cx+w/2,bot),fill=col,outline=ink,width=4)
cyl(d,385,435,138,290);cyl(d,815,435,138,290)
box3(d,600,450,290,310,80);box3(d,600,200,210,160,62,'#b4d7c4')
dot(d,550,195,10);dot(d,645,195,10)
box3(d,520,703,118,165,40);box3(d,680,703,118,165,40)
label(d,155,418,'Lengan:\ntabung',28);arrow(d,(255,421),(310,421),ink,4)
label(d,1020,326,'Badan:\nbalok',28);arrow(d,(932,365),(750,400),ink,4)
save(19,im,'Original robot toy with block torso and cylindrical arms.')
im,d=base('Sketsa dua telinga',670,1080)
d.ellipse((328,215,752,593),fill='#e6c8a6',outline=ink,width=5)
d.ellipse((275,168,392,303),fill='#dbb89b',outline=ink,width=4)
d.ellipse((688,240,805,375),fill='#dbb89b',outline=ink,width=4)
for y in range(100,630,24):d.line((540,y,540,y+11),fill='#7595a8',width=3)
dot(d,460,390,13);dot(d,620,390,13)
label(d,540,95,'Sumbu tegak',25)
save(38,im,'Equal-size ears at unequal heights along vertical mirror axis, left image ear higher.')
# Reusable isometric cubes, hidden faces omitted; visible top/right/front facets.
def iso_model(d,blocks,cx,cy,s=105):
 B=set(blocks)
 def proj(v):
  x,y,z=v;return (cx+(x-y)*s,cy+(x+y)*s*.48-z*s)
 faces=[]
 for x,y,z in B:
  # viewer toward positive x and positive y, top
  if (x+1,y,z)not in B:faces.append(((x+y+z+.10),[(x+1,y,z),(x+1,y+1,z),(x+1,y+1,z+1),(x+1,y,z+1)],'#729bb7'))
  if (x,y+1,z)not in B:faces.append(((x+y+z+.11),[(x,y+1,z),(x+1,y+1,z),(x+1,y+1,z+1),(x,y+1,z+1)],'#98bed9'))
  if (x,y,z+1)not in B:faces.append(((x+y+z+.12),[(x,y,z+1),(x+1,y,z+1),(x+1,y+1,z+1),(x,y+1,z+1)],'#d5e6ef'))
 for _,v,c in sorted(faces,key=lambda z:z[0]):polygon(d,[proj(p)for p in v],c)
im,d=base('Susunan kubus berbentuk tangga',630,1150)
iso_model(d,{(0,0,0),(1,0,0),(0,0,1)},475,390,145)
save(50,im,'Two base cubes side-by-side and one above left cube.')
im,d=base('Kelompok bagian model',700,1450)
# one large rectangle showing body/head/neck/two legs, three separated cards
rr(d,(75,100,940,615),'white',15);label(d,505,145,'Sudah terhubung',30)
rr(d,(415,190,595,275),blue,10);label(d,505,232,'Kepala',24)
rr(d,(472,291,538,350),warm,10)
rr(d,(340,368,670,480),green,10);label(d,505,422,'Badan',27)
for x in [405,605]:rr(d,(x-44,500,x+44,585),blue,10)
for a,b in [((505,275),(505,291)),((505,350),(505,368)),((405,480),(405,500)),((605,480),(605,500))]:d.line((*a,*b),fill=ink,width=5)
for i,t in enumerate(['Kaki 3','Kaki 4','Ekor']):
 y=103+i*180;rr(d,(1000,y,1380,y+140),warm,14);label(d,1190,y+70,t,28)
save(65,im,'One group head/neck/body/two legs connected by diagram links; three isolated parts, no physical fabrication.')
im,d=base('Model skor visual',620,1280)
rr(d,(100,135,605,520),blue,20);rr(d,(675,135,1180,520),warm,20)
label(d,350,180,'Kiri',32);label(d,925,180,'Kanan',32)
for x,v in [(250,'3'),(455,'4')]:rr(d,(x-68,252,x+68,388),'white',15);label(d,x,320,v,44)
rr(d,(857,252,993,388),'white',15);label(d,925,320,'2',44)
label(d,925,465,'Tambahkan 2 kartu',26)
save(68,im,'Abstract visual scores left3+4, right2, no physical weights.')
im,d,x=card_grid('Dua susunan empat kubus',['P','Q'],1550,660)
iso_model(d,{(a,b,0)for a,b in product((0,1),repeat=2)},int(x[0]),314,112)
iso_model(d,{(a,0,0)for a in range(4)},int(x[1]-174),314,100)
save(69,im,'P two by two one layer, Q row of four one layer.')
table(70,'Catatan tampak bentuk',[('Bentuk','Tampak depan','Tampak atas'),('Kubus','Persegi','Persegi'),('Tabung','Persegi','Lingkaran'),('Kerucut','Segitiga','Lingkaran')],'Chosen geometry: each pair unique; one view alone ambiguous.',1380,29)
im,d=base('Arah lengan pada model digital',680,1380)
cx,cy=430,380
d.line((cx-250,cy,cx+250,cy),fill='#a8bcc6',width=3)
d.line((cx,cy-250,cx,cy+250),fill='#a8bcc6',width=3)
for t,x,y in [('U',cx,97),('T',cx+280,cy),('S',cx,650),('B',cx-280,cy)]:label(d,x,y,t,34)
arrow(d,(cx,cy),(cx,cy-213),'#bf4e52',11)
arrow(d,(cx,cy),(cx+213,cy),'#447ead',11)
dot(d,cx,cy,22,ink);label(d,cx-100,cy-126,'Merah',27,'#9d4345');label(d,cx+130,cy+45,'Biru',27,'#2f6e9c')
rr(d,(835,155,1285,566),'white',18);arrow(d,(1060,470),(1060,245),'#558c70',11);label(d,1060,200,'Atas',31);label(d,1060,510,'Hijau (vertikal)',26)
save(72,im,'Red north, blue east on abstract compass; green vertical separately.')
im,d,x=card_grid('Dua skema petak',['P','Q'],1290,660)
for cx,v in zip(x,[[2,2,3,3],[2,3,3,2]]):
 for i,t in enumerate(v):
  xx=cx-180+(i%2)*180;yy=150+(i//2)*180
  d.rectangle((xx,yy,xx+180,yy+180),fill=warm if t==2 else blue,outline=ink,width=4);label(d,xx+90,yy+90,str(t),42)
save(73,im,'P two low values adjacent in top row; Q low values on diagonal.')
table(76,'Catatan tiga sudut kotak',[('Sudut','Bidang 1','Bidang 2','Bidang 3'),('I','Merah','Biru','Kuning'),('II','Merah','Biru','Hijau'),('III','Merah','Kuning','Ungu')],'Opposite red/orange and blue/purple derived from adjacency.',1450,29)
im,d,x=card_grid('Susunan kubus ruang',['Awal','Satu kubus sudut hilang'],1480,740)
blocks=set(product(range(2),repeat=3))
iso_model(d,blocks,int(x[0]),393,112)
iso_model(d,blocks-{(1,1,1)},int(x[1]),393,112)
save(81,im,'2x2x2 full and same block with top-front-near corner cube removed.')
table(85,'Ukuran ruang dalam kotak (cm)',[('Kotak','Tinggi','Lebar','Kedalaman'),('A','6','4','2'),('B','5','5','4'),('C','7','3','2'),('D','6','4','3')],'Only D fits required 6,4,3.',1320,29)
im,d=base('Tampak depan tokoh',680,1050)
d.ellipse((335,155,715,455),fill='#edc79a',outline=ink,width=5)
d.ellipse((272,188,377,305),fill='#478bbe',outline=ink,width=4);d.ellipse((673,188,778,305),fill='#cb5b5d',outline=ink,width=4)
d.rounded_rectangle((403,451,649,645),radius=22,fill='#93b7ce',outline=ink,width=4)
polygon(d,star(525,530,52),'#ebc66b');dot(d,459,291,12);dot(d,590,291,12)
d.arc((479,311,571,373),0,180,fill=ink,width=4)
label(d,180,245,'Biru',26);label(d,875,245,'Merah',26)
save(86,im,'Front view: blue left viewer, red right viewer, star on chest.')
table(93,'Ukuran kartu penghubung (cm)',[('Kartu','Lebar','Tinggi'),('P','4','2'),('Q','2','3'),('R','3','1'),('S','3','2')],'P width reduction and S exact. No rotation or enlargement.',1200,29)
im,d=base('Tinggi model (skema)',850,1250)
# 2+8+4 height with one overlapped unit. Scale 48 px/cm, baseline710.
x0,x1=420,810;b=735;k=44
d.rectangle((x0-30,b-2*k,x1+30,b),fill='#d4c5a9',outline=ink,width=4)
d.rectangle((x0,b-10*k,x1,b-2*k),fill='#b5cee0',outline=ink,width=4)
# roof extends 1 into body; draw translucent outline overlap stripe and full height bracket
top=b-13*k;overbottom=b-9*k
polygon(d,[(x0,overbottom),(x1,overbottom),((x0+x1)/2,top)],'#e6bb75')
d.rectangle((x0,b-10*k,x1,b-9*k),outline='#9a6746',width=4)
label(d,170,b-k,'Alas 2 cm',28);label(d,170,b-6*k,'Badan 8 cm',28);label(d,170,b-11*k,'Atap 4 cm',28)
arrow(d,(1000,b-9.5*k),(815,b-9.5*k),ink,4);label(d,1045,b-10.6*k,'Tumpang\n1 cm',26)
save(98,im,'Side schematic with 2 cm base, 8 cm body, 4 cm roof, overlap marked 1 cm.')
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'rupa3-06.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='270',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='270',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,math.ceil(len(cards)/3)*270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=(i%3)*400;y=(i//3)*270;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
