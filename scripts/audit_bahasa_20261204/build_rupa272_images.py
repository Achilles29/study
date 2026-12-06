"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-272';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-rupa/08-apresiasi-karya-teman'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'rupa3-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-rupa3-apresiasi-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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


im,d=base('Garis air',490)
d.rectangle((100,105,1000,415),fill='#dbeef5',outline=ink,width=3)
for y in [190,260,330]:
 pts=[(x,y+19*math.sin((x-135)*math.pi/95))for x in range(140,961)]
 d.line(pts,fill='#307da0',width=6)
save(4,im,'Three smooth wave lines.')
im,d=base('Susunan bentuk',535)
d.rectangle((105,105,995,470),fill='#edf3e6',outline=ink,width=3)
for x,y in [(220,190),(330,400),(860,160),(855,390),(480,160)]:
 dot(d,x,y,21,'#689eab')
flower(d,605,290,140,7,'#df9d59')
save(25,im,'Large flower set among small blue dots.')
im,d=base('Dua tampak model kucing',650,1440)
# Front and side silhouettes of fictional clay cat, same pale body.
for x,n in [(365,'Depan'),(1075,'Samping')]:
 rr(d,(x-315,105,x+315,560),'white')
 label(d,x,601,n,30)
 d.line((x-220,520,x+220,520),fill='#abb5ba',width=4)
if True:
 x=365
 d.ellipse((x-120,300,x+120,518),fill='#d7b890',outline=ink,width=4)
 for cx in [x-67,x+67]:d.ellipse((cx-32,477,cx+32,518),fill='#d7b890',outline=ink,width=3)
 d.ellipse((x-125,175,x+125,350),fill='#d7b890',outline=ink,width=4)
 for cx in [x-76,x+76]:polygon(d,[(cx-45,220),(cx,128),(cx+43,211)],'#d7b890')
 for cx in [x-48,x+48]:dot(d,cx,260,9)
 polygon(d,[(x-12,293),(x+12,293),(x,307)],'#a67556')
 x=1045
 d.arc((x+52,283,x+234,479),265,110,fill=ink,width=33)
 d.arc((x+52,283,x+234,479),265,110,fill='#d7b890',width=24)
 d.ellipse((x-155,335,x+120,494),fill='#d7b890',outline=ink,width=4)
 for cx in [x-100,x+65]:rr(d,(cx-24,430,cx+24,520),'#d7b890',16)
 d.ellipse((x-205,229,x-70,362),fill='#d7b890',outline=ink,width=4)
 polygon(d,[(x-170,256),(x-145,157),(x-103,251)],'#d7b890')
 dot(d,x-168,283,8);dot(d,x-205,306,7,'#a67556')
save(37,im,'Front obscures tail; side exposes tail behind body.')
im,d=base('Dua gambar laut',550,1440)
for x,n in [(365,'A'),(1075,'B')]:
 rr(d,(x-315,105,x+315,460),'#dbeef5')
 label(d,x,490,n,32)
 for y in ([180,225,270,315,360,405] if n=='A' else [207,287,367]):
  if n=='A':
   pts=[(x-270+i*45,y+(13 if i%2 else -13))for i in range(13)]
  else:
   pts=[(xx,y+20*math.sin((xx-x)*math.pi/170))for xx in range(x-270,x+271)]
  d.line(pts,fill='#307da0',width=5)
save(42,im,'A dense sharp zigzag lines, B more spaced smooth waves.')
im,d=base('Ruang di sekitar pohon',650,1440)
def tree(d,x,y,r):
 d.rectangle((x-r*.13,y+r*.4,x+r*.13,y+r),fill='#a88b72')
 d.ellipse((x-r,y-r,x+r,y+r*.52),fill='#87b489',outline=ink,width=4)
for x,n in [(365,'A'),(1075,'B')]:
 d.rectangle((x-300,105,x+300,555),fill='#eef4e9',outline=ink,width=4);label(d,x,600,n,30)
 if n=='A':tree(d,x,325,87)
 else:
  for dx in [-170,0,170]:
   tree(d,x+dx,245,119)
   tree(d,x+dx+(-20 if dx>0 else 20),410,116)
save(54,im,'Equal fields: one smaller central tree vs trees filling edges and much less open room.')
im,d=base('Skema posisi pengamat',675,1300)
label(d,650,100,'Utara',28);label(d,650,595,'Selatan',28);label(d,110,350,'Barat',28);label(d,1190,350,'Timur',28)
dot(d,345,350,57,'#b9414d');dot(d,955,350,57,'#2a70a4')
label(d,345,430,'Merah',26);label(d,955,430,'Biru',26)
for y,n,dy in [(165,'Nala',1),(530,'Beni',-1)]:
 rr(d,(560,y-32,740,y+32),'white')
 label(d,650,y,n,26)
 arrow(d,(650,y+45*dy),(650,y+105*dy))
save(66,im,'Abstract overhead scheme with north and south facing opposite directions; west red east blue.')
im,d=base('Jendela persegi pada bidang',650,1300)
# Show two crops within same window; boundary separate from shapes.
d.rectangle((425,125,875,575),fill='#bec5cb',outline=ink,width=4)
# Crop huge circle at left and triangle at right to rectangular viewing range, using mask.
layer=Image.new('RGB',(450,450),'#f9f8ef');p=ImageDraw.Draw(layer)
p.ellipse((-225,-140,265,520),fill='#efc578',outline='#8b6537',width=5)
p.polygon([(400,-180),(235,630),(685,630)],fill='#92bbc8')
im.paste(layer,(425,125));d=ImageDraw.Draw(im);d.rectangle((425,125,875,575),outline=ink,width=8)
label(d,650,610,'Batas jendela',28)
save(76,im,'View window truncates both colored shapes; no external outline shown as observed.')
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'rupa3-08.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='272',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='272',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,math.ceil(len(cards)/3)*270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=(i%3)*400;y=(i//3)*270;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
