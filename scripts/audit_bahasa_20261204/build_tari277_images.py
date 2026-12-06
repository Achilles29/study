"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-277';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-tari/05-ekspresi-serta-karakter'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'tari3-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-tari3-ekspresi-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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







im,d=base('Ilustrasi perhatian pada bunga',630,1200)
# schematic seated figure, no actual pose instruction
x,y=390,250
dot(d,x,y,48,'#d7b890')
d.line((x,y+55,x,y+235),fill='#5c8290',width=28)
d.line((x,y+145,530,y+173,630,y+152),fill='#5c8290',width=20,joint='curve')
d.line((x,y+145,335,y+206,300,y+180),fill='#5c8290',width=20,joint='curve')
d.line((x,y+235,x-75,y+280,x-110,y+310),fill='#5c8290',width=23,joint='curve')
d.line((x,y+235,x+75,y+280,x+110,y+310),fill='#5c8290',width=23,joint='curve')
dot(d,x+24,y-7,8,ink)
d.line((x+45,y+5,730,408),fill='#c0c9bf',width=3)
d.line((825,425,825,568),fill='#609a70',width=10)
flower(d,825,398,62,6,'#e5b16a')
leaf(d,855,493,0.0,45,col='#85b389')
save(18,im,'Original symbolic figure attending toward flower while one arm reaches; no forced gaze instruction.')
im,d=base('Tiga cuplikan cerita',620,1440)
for i,(x,n) in enumerate([(245,'A'),(720,'B'),(1195,'C')]):
 rr(d,(x-205,105,x+205,545),'white');label(d,x,578,n,31)
 if n=='A':
  d.polygon([(x-130,300),(x+130,300),(x+95,455),(x-95,455)],fill='#d6b790',outline=ink)
  d.rectangle((x-125,247,x+125,300),fill='#ffebc9',outline=ink,width=3)
  label(d,x,381,'Kosong',28)
 else:
  d.rectangle((x-123,214,x+123,450),fill='#e7eff3',outline=ink,width=4)
  polygon(d,[(x,245),(x+76,330),(x,410),(x-76,330)],'#d8a95d')
  d.line((x,410,x+35,437),fill=ink,width=4)
  if n=='B':label(d,x,170,'Di rak',26)
  else:
   label(d,x,170,'Ditunjukkan',26)
   dot(d,x+150,493,17,'#6c969e');dot(d,x-150,493,17,'#6c969e')
save(46,im,'Three symbolic cards: empty box, found kite-picture on shelf, shared picture.')
table(64,'Data uji adegan',[('Versi','Tangan','Perhatian','Terbaca\ntawaran'),('I','Lama','Lama','Belum'),('II','Baru','Lama','Belum'),('III','Lama','Baru','Ya'),('IV','Baru','Baru','Ya')],'Four hypothetical observations, context held fixed.',1250,29)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'tari3-05.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='277',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='277',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,math.ceil(len(cards)/3)*270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=(i%3)*400;y=(i//3)*270;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
