"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-274';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-tari/02-eksplorasi-gerak-alam'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'tari3-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-tari3-alam-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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




im,d=base('Aliran pada sketsa',550,1240)
pts=[(x,270+85*math.sin((x-80)*math.pi/260))for x in range(75,1166)]
d.line(pts,fill='#a9d1e0',width=72)
d.line(pts,fill='#4e94ae',width=4)
save(3,im,'Flowing curved river-like path, original schematic.')
im,d=base('Tiga pose simbolik',510,1440)
for i,h in enumerate([75,150,230]):
 x=245+475*i;y=400
 rr(d,(x-190,105,x+190,440),'white')
 d.line((x-150,y,x+150,y),fill='#a9b1a7',width=3)
 d.line((x,y,x,y-h),fill=ink,width=14)
 leaf(d,x,y-h,-math.pi/2,40,col='#87b58a')
 label(d,x,470,['Rendah','Sedang','Tinggi'][i],27)
save(5,im,'Three plant-inspired symbolic position cards rising in height, no physical instruction.')
im,d=base('Dua keadaan batang pada kartu',565,1360)
for x,n in [(340,'Awal'),(1020,'Berikutnya')]:
 rr(d,(x-270,100,x+270,480),'white')
 d.line((x-200,428,x+200,428),fill='#a9b1a7',width=4)
 if n=='Awal':
  pts=[(x,428),(x,370),(x,300),(x,220),(x,160)]
 else:
  pts=[(x,428),(x,370),(x+35,300),(x+88,230),(x+145,170)]
 d.line(pts,fill='#896948',width=24,joint='curve')
 for xx,yy,a in [(pts[-1][0],pts[-1][1],-math.pi/2),(pts[-2][0],pts[-2][1],-0.4),(pts[-3][0],pts[-3][1],-2.4)]:
  leaf(d,xx,yy,a,44,col='#90bc90')
 label(d,x,520,n,29)
save(27,im,'Plant stem upright and bent on the same baseline, illustrative not botanical claim.')
im,d=base('Aliran bercabang dan bergabung',570,1300)
# Abstract waterway source diagram, two curves separating and meeting again.
paths=[[(x,285+dy*140*math.sin(math.pi*(x-100)/1100))for x in range(100,1201)] for dy in (-1,1)]
for p in paths:d.line(p,fill='#82b6ca',width=32);d.line(p,fill='#327e9a',width=3)
label(d,115,420,'Awal',25);label(d,1185,420,'Akhir',25)
save(71,im,'One source splits into two curves then merges, with shared endpoints.')
im,d=base('Empat posisi ujung pada model',580,1100)
cx=550;cy=285;r=145
d.ellipse((cx-r,cy-r,cx+r,cy+r),outline='#a0b3b6',width=3)
for x,y,t,dx,dy in [(cx,cy-r,'Atas',0,-48),(cx+r,cy,'Kanan',115,0),(cx,cy+r,'Bawah',0,51),(cx-r,cy,'Kiri',-95,0)]:
 dot(d,x,y,18,'#2d7896');label(d,x+dx,y+dy,t,28)
# Arrow only on upper right quarter to indicate original clockwise direction.
ang=[-math.pi/2+i*math.pi/2/60 for i in range(61)];pts=[(cx+(r+23)*math.cos(a),cy+(r+23)*math.sin(a)) for a in ang]
d.line(pts,fill='#265e4f',width=5);arrow(d,pts[-8],pts[-1],ink,5)
save(86,im,'Four positions with first clockwise direction indicated.')
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'tari3-02.txt').read_text().splitlines()if '[GAMBAR:1]' in l and int(l.split('|')[0])!=61}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='274',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='274',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,math.ceil(len(cards)/3)*270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=(i%3)*400;y=(i//3)*270;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
