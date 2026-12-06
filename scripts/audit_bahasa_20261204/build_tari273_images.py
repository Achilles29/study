"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-273';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-tari/01-unsur-ruang-waktu-dan-tenaga'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'tari3-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-tari3-unsur-{n:03}-v{2 if n==63 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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



def stick(d,x,y,head=33,body=90,arms='wide',low=False):
 col='#286b98';w=14
 if low:
  dot(d,x,y+105,head,col);neck=y+143;hips=y+215
  d.line((x,neck,x,hips),fill=ink,width=w)
  d.line((x,neck+25,x-55,neck+52,x-105,neck+30),fill=ink,width=w,joint='curve')
  d.line((x,neck+25,x+55,neck+52,x+105,neck+30),fill=ink,width=w,joint='curve')
  d.line((x,hips,x-65,hips+25,x-95,hips+60),fill=ink,width=w,joint='curve')
  d.line((x,hips,x+65,hips+25,x+95,hips+60),fill=ink,width=w,joint='curve')
 else:
  dot(d,x,y,head,col);neck=y+40;hips=neck+body
  d.line((x,neck,x,hips),fill=ink,width=w)
  d.line((x,hips,x-55,hips+100),fill=ink,width=w);d.line((x,hips,x+55,hips+100),fill=ink,width=w)
  if arms=='wide':d.line((x-165,neck+25,x+165,neck+25),fill=ink,width=w)
  else:
   d.line((x-70,neck+55,x-48,neck+25,x,neck+25,x+48,neck+25,x+70,neck+55),fill=ink,width=w,joint='curve')
im,d=base('Dua jangkauan',590,1320)
for x,n in [(330,'A'),(990,'B')]:
 rr(d,(x-275,95,x+275,515),'white');stick(d,x,190,arms='small' if n=='A' else 'wide')
 label(d,x,550,n,29)
save(1,im,'Two schematic stick figures with narrow vs broad arm span, same pose otherwise.')
im,d=base('Dua level pose',600,1320)
for x,n in [(330,'A'),(990,'B')]:
 rr(d,(x-275,95,x+275,520),'white')
 stick(d,x,190 if n=='A' else 155,low=n=='B')
 d.line((x-215,435,x+215,435),fill='#9cabb1',width=3)
 label(d,x,560,n,29)
save(5,im,'Standing and lower seated/crouched schematic poses share a ground line; conceptual, not instruction.')
im,d=base('Dua acuan kiri dan kanan',610,1300)
# Viewing schematic (top view): facing arrows point toward one another.
for y,n,dy in [(180,'Penari',1),(465,'Pengamat',-1)]:
 rr(d,(535,y-50,765,y+50),'white');label(d,650,y,n,28);arrow(d,(650,y+58*dy),(650,y+108*dy),ink,6)
label(d,995,180,'Kiri penari',28);label(d,305,180,'Kanan penari',28)
label(d,995,465,'Kanan pengamat',28);label(d,305,465,'Kiri pengamat',28)
d.line((780,180,825,180),fill='#2c8296',width=5);d.line((780,465,825,465),fill='#2c8296',width=5)
save(35,im,'Two opposing facing directions with body-relative side labels.')
im,d=base('Rentangan dua penanda',425,1250)
x0=250;k=225;y=200
for i in range(4):
 x=x0+i*k;d.line((x,y-45,x,y+45),fill=ink,width=3);label(d,x,y+100,str(i),25)
d.line((x0,y,x0+k,y),fill='#307da0',width=15);d.line((x0+2*k,y,x0+3*k,y),fill='#d79c4b',width=15)
dot(d,x0,y,26,'#286b98');dot(d,x0+3*k,y,26,'#d79c4b')
label(d,x0,115,'Pusat A',26);label(d,x0+3*k,115,'Pusat B',26)
save(45,im,'Centers at 0 and 3, spans toward other by one from each side.')
im,d=base('Acuan arah untuk panah',550)
cx=550;cy=280
for x,y,t in [(cx,90,'Depan'),(cx,475,'Belakang'),(260,cy,'Kiri'),(840,cy,'Kanan')]:
 label(d,x,y,t,32)
d.ellipse((cx-98,cy-98,cx+98,cy+98),fill='white',outline=ink,width=3);arrow(d,(cx,cy+52),(cx,cy-73),'#286b98',10)
save(49,im,'Initial arrow pointing front only.')
im,d=base('Acuan petak penanda',740,1250)
k=100;x0=625;y0=390
for i in range(-2,3):
 for j in range(-2,3):
  x=x0+i*k;y=y0+j*k;d.rectangle((x-k/2,y-k/2,x+k/2,y+k/2),fill='white',outline='#a5bfc4',width=2)
label(d,x0,105,'Utara',28);label(d,x0,680,'Selatan',28);label(d,230,y0,'Barat',28);label(d,1020,y0,'Timur',28)
dot(d,x0,y0,20,'#286b98');arrow(d,(x0,y0-8),(x0,y0-75),ink,6);label(d,x0+36,y0+30,'O',26)
save(63,im,'Initial center O and arrow north; no route drawn.')
im,d=base('Model pola lantai',620,1200)
k=130;x0=365;y0=470
for i,j in product(range(3),repeat=2):
 x=x0+i*k;y=y0-j*k;d.ellipse((x-7,y-7,x+7,y+7),fill='#a0b7b8')
for u,v in [((0,0),(2,0)),((2,0),(2,2)),((2,2),(0,2)),((0,2),(0,0))]:
 a=(x0+u[0]*k,y0-u[1]*k);b=(x0+v[0]*k,y0-v[1]*k);arrow(d,a,b,'#286b98',6)
label(d,x0-115,y0,'O',32);label(d,870,155,'U',29);arrow(d,(870,235),(870,178),ink,4)
label(d,870,390,'Timur',29);arrow(d,(820,440),(925,440),ink,4)
save(82,im,'Closed square abstract floor-pattern diagram, each edge 2 grid intervals.')
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'tari3-01.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='273',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='273',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,math.ceil(len(cards)/3)*270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=(i%3)*400;y=(i//3)*270;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
