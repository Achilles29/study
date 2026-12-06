"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-276';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-tari/04-pola-lantai'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'tari3-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-tari3-pola-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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






im,d=base('Contoh skema dari atas',600,1120)
# dash border as explicitly labeled, single model route arrow
x0,y0,x1,y1=170,125,950,452
for x in range(x0,x1,35):
 d.line((x,y0,min(x+20,x1),y0),fill=ink,width=4);d.line((x,y1,min(x+20,x1),y1),fill=ink,width=4)
for y in range(y0,y1,35):
 d.line((x0,y,x0,min(y+20,y1)),fill=ink,width=4);d.line((x1,y,x1,min(y+20,y1)),fill=ink,width=4)
dot(d,365,335,24,'#2d7896');arrow(d,(390,335),(745,225),'#2d7896',8)
label(d,555,505,'Garis putus: batas panggung',29);label(d,555,550,'Panah: lintasan model',29)
save(9,im,'Dashed border and separate arrow, labels from stated legend.')
im,d=base('Susunan lengkung',530,1100)
cx,cy,r=550,340,225;pts=[(cx+r*math.cos(a),cy+r*math.sin(a))for a in [-math.pi+i*math.pi/180 for i in range(181)]]
d.line(pts,fill='#a0b3b6',width=4)
for i in range(7):
 a=-math.pi+i*math.pi/6;dot(d,cx+r*math.cos(a),cy+r*math.sin(a),25,'#2d7896')
save(19,im,'Seven dots on open semicircle; ends at same height distinct.')
im,d=base('Susunan berbentuk V',530,1100)
pts=[(270,155),(365,230),(460,305),(550,380),(640,305),(735,230),(830,155)]
d.line(pts,fill='#a0b3b6',width=4)
for x,y in pts:dot(d,x,y,24,'#2d7896')
label(d,550,470,'PENONTON',29)
save(22,im,'Seven markers forming V with central vertex near audience.')
im,d=base('Rancangan awal dan berikutnya',500,1320)
for x,n in [(330,'Awal'),(990,'Berikutnya')]:
 rr(d,(x-295,100,x+295,410),'white')
 for i,dx in enumerate([-200,-100,0,100,200]):
  y=225 if n=='Awal' or i!=2 else 322
  dot(d,x+dx,y,24,'#d79c4b' if i==2 else '#2d7896')
 label(d,x,373,'Penonton',24)
 label(d,x,450,n,30)
save(24,im,'Five marker row; central marker color and displacement toward audience in next diagram.')
im,d=base('Dua susunan pada satu garis',535,1280)
x0=160;k=120
for y,seq,name in [(165,[0,2,4,6,8],'Awal'),(365,[0,1,2,3,4],'Baru')]:
 label(d,92,y-45,name,24)
 for i in range(9):
  x=x0+i*k;d.line((x,y-31,x,y+31),fill='#9eadaf',width=3);label(d,x,y+62,str(i),26)
 d.line((x0,y,x0+8*k,y),fill='#9eadaf',width=3)
 for i in seq:dot(d,x0+i*k,y,24,'#2d7896')
save(45,im,'Initial markers 0,2,4,6,8 and final 0,1,2,3,4.')
im,d=base('Susunan pada petak',655,1050)
x0=300;y0=145;k=150
for i,j in product(range(3),repeat=2):
 x=x0+j*k;y=y0+i*k;d.rectangle((x,y,x+k,y+k),fill='white',outline=ink,width=3)
 if i==j:dot(d,x+k/2,y+k/2,30,'#2d7896')
for i in range(3):
 label(d,x0+i*k+k/2,112,str(i+1),29);label(d,x0-65,y0+i*k+k/2,'ABC'[i],29)
save(56,im,'Grid positions A1 B2 C3, diagonal from top left to bottom right.')
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'tari3-04.txt').read_text().splitlines()if '[GAMBAR:1]' in l and int(l.split('|')[0])not in {63,67,90}}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='276',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='276',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,math.ceil(len(cards)/3)*270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=(i%3)*400;y=(i//3)*270;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
