"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-271';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-rupa/07-proses-revisi'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'rupa3-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-rupa3-revisi-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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

im,d=base('Dua rancangan judul',510)
for i,(y,sz) in enumerate([(150,41),(340,72)]):
 label(d,126,y+64,('Awal','Baru')[i],27)
 d.rectangle((245,y,1025,y+130),fill='white',outline=ink,width=3)
 label(d,635,y+65,'B E R S I H' if i==0 else 'BERSIH',sz)
save(37,im,'Same field, changed letter size and spacing.')
im,d=base('Susunan titik',530)
for x,t in [(285,'Awal'),(815,'Baru')]:
 rr(d,(x-230,105,x+230,460),'white')
 label(d,x,490,t,28)
 dot(d,x,280,37,'#b9414d')
 if x==815:
  for a in range(5):
   dot(d,x+123*math.cos(2*math.pi*a/5),280+123*math.sin(2*math.pi*a/5),37,'#b9414d')
save(39,im,'Central red dot alone vs six equal dots.')
im,d=base('Posisi awal panah',410,1250)
x0=625;k=110;y=203
for j in range(-4,5):
 x=x0+j*k;d.rectangle((x-k/2,y-55,x+k/2,y+55),fill='white',outline=ink,width=2);label(d,x,y+92,str(j),25)
d.line((x0,92,x0,278),fill='#b9414d',width=5);arrow(d,(x0-k-32,y),(x0-k+37,y),'#265e4f',7)
label(d,x0,342,'Garis cermin di titik 0',27)
save(62,im,'Initial arrow at -1 pointing right, mirror axis x=0.')
im,d=base('Ruang di dalam bingkai',420,1400)
for i in range(12):
 x=100+i*100;d.rectangle((x,125,x+100,225),fill='white',outline=ink,width=3);label(d,x+50,175,str(i+1),29)
label(d,700,310,'Satu huruf: 2 petak. Satu sela: 1 petak.',30)
save(74,im,'Twelve interior indexed cells.')
im,d=base('Empat panel cerita',500,1440)
for i,n in enumerate([0,3,1,4]):
 x=195+350*i
 rr(d,(x-150,105,x+150,410),'white')
 d.rectangle((x-13,250,x+13,385),fill='#aa8869')
 d.ellipse((x-107,135,x+107,325),fill='#95bb93',outline=ink,width=4)
 for j in range(n):
  dx,dy=[(-47,-30),(47,-30),(-43,43),(43,43)][j];flower(d,x+dx,225+dy,25,5,'#e5b460')
 label(d,x,450,'Panel '+str(i+1),28)
save(75,im,'Four fictional panels, blossom counts 0,3,1,4; diagram represents counts only.')
im,d=base('Riwayat salinan',660,1400)
for name,x,y,n,col in [('A',250,180,2,'#b9414d'),('B',700,180,3,'#b9414d'),('C',1150,180,3,'#286b98'),('D',700,495,2,'#286b98')]:
 rr(d,(x-140,y-80,x+140,y+80),'white');label(d,x,y-43,'Sketsa '+name,27);label(d,x,y+1,str(n)+' burung',28);d.rectangle((x-69,y+31,x+69,y+52),fill=col)
arrow(d,(396,180),(548,180));arrow(d,(846,180),(998,180));arrow(d,(250,270),(250,495));arrow(d,(250,495),(548,495))
label(d,475,135,'Salin',24);label(d,925,135,'Salin',24);label(d,401,454,'Salin',24);label(d,700,630,'Warna garis bawah menunjukkan warna judul.',25)
save(81,im,'Copy genealogy A→B→C and A→D, current counts and color labels encoded.')
im,d=base('Sela pada kisi',535,1440)
for i in range(10):
 x=120+120*i;d.rectangle((x,135,x+120,255),fill='white',outline=ink,width=3)
for i,col in [(0,'#b1b7bd'),(2,'#e3ba81'),(3,'#e3ba81'),(4,'#e3ba81'),(5,'#e3ba81'),(8,'#95bb93')]:
 x=120+120*i;d.rectangle((x+4,139,x+116,251),fill=col)
label(d,180,300,'Bingkai',24);label(d,600,300,'Rumah',29);label(d,1140,300,'Pohon',24)
label(d,300,365,'Sela 1',24);label(d,960,365,'Sela 2',24)
save(89,im,'Initial house spans cells 3–6; left one gap and right two gaps; last cell beyond tree not relevant.')
im,d=base('Warna huruf dan latar pada model',510,1400)
for i,ch in enumerate('BERSIH'):
 x=100+200*i;d.rectangle((x,125,x+200,305),fill='white' if i<3 else '#101010',outline='#777777',width=3)
 label(d,x+100,215,ch,80,'#101010')
 label(d,x+100,350,str(i+1),29)
label(d,700,425,'Semua huruf berwarna hitam.',29)
save(90,im,'Six black characters; first three backgrounds white, last three black, position labels below.')
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'rupa3-07.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='271',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='271',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,math.ceil(len(cards)/3)*270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=(i%3)*400;y=(i//3)*270;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
