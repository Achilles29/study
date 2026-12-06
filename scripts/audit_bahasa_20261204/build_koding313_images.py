"""Original diagrams for social studies grade 3."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-313';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/01-dekomposisi-dan-pola-masalah'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'koding3-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-koding3-dekomposisi-{n:03}-v{2 if n==74 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)









im,d=base('Ketergantungan lima tahap',650,1400)
pos={'A':(170,300),'B':(460,170),'C':(460,465),'D':(810,170),'E':(1210,300)}
dur={'A':2,'B':3,'C':2,'D':2,'E':1}
for a,b in [('A','B'),('A','C'),('B','D'),('C','E'),('D','E')]:
 x,y=pos[a];xx,yy=pos[b];dx=xx-x;dy=yy-y;ll=math.hypot(dx,dy);ux=dx/ll;uy=dy/ll
 arrow(d,x+82*ux,y+61*uy,xx-82*ux,yy-61*uy)
for t,(x,y)in pos.items():
 rr(d,(x-77,y-60,x+77,y+60),blue);label(d,x,y-17,t,34);label(d,x,y+26,f'{dur[t]} menit',25)
label(d,700,595,'Panah berarti tahap berikut menunggu hasil tahap sebelumnya.',27)
save(69,im,'Exactly A→B,A→C,B→D,C→E,D→E; node durations 2,3,2,2,1.')
im,d=base('Tiga kartu dan papan pajangan',850,1400)
# 18×6 board at 40px per cm; original cards separate.
scale=40;bx=340;by=120
d.rectangle((bx,by,bx+18*scale,by+6*scale),outline=ink,width=4,fill='white');label(d,700,240,'Papan 18 × 6 cm',33)
for x,y,w,h,t,color in [(85,465,6,4,'A',blue),(500,425,7,6,'B',green),(1070,445,5,5,'C',warm)]:
 d.rectangle((x,y,x+w*scale,y+h*scale),outline=ink,width=4,fill=color);label(d,x+w*scale/2,y+h*scale/2,t,36);label(d,x+w*scale/2,y+h*scale+36,f'{w} × {h} cm',26)
label(d,700,805,'Celah 1 cm di antara dua kartu. Boleh memutar satu kartu.',25)
save(74,im,'Scaled empty board 18×6 and individual cards A6×4 B7×6 C5×5, no arrangement shown.')
im,d=base('Tiga rancangan unit pola',650,1400)
schemes=[('P','MB'),('Q','MBMBK'),('R','MBMBH')]
colors={'M':'#e7a8a7','B':'#a9c7ed','K':'#f4d789','H':'#a9cba0'}
for j,(name,pattern)in enumerate(schemes):
 y=105+j*150;label(d,160,y+45,'Unit '+name,36)
 for i,k in enumerate(pattern):
  x=345+ i*150;rr(d,(x,y,x+120,y+90),colors[k]);label(d,x+60,y+44,k,35)
 label(d,1160,y+45,'ulang',28);arrow(d,1060,y+75,1250,y+75)
label(d,700,594,'Setiap unit diulang utuh. Empat posisi awal sama.',27)
save(82,im,'P MB, Q MBMBK, R MBMBH; unit display only, not position5/10 answer.')
im,d=base('Bagan urutan wajib lima tahap',680,1460)
pos={'A':(130,330),'B':(410,155),'C':(410,500),'D':(810,330),'E':(1250,330)}
# Redundant edges use lower/upper detours.
def line_arrow(path):
 d.line(path,fill=ink,width=6,joint='curve');arrow(d,*path[-2],*path[-1])
line_arrow([(190,296),(350,190)])
line_arrow([(190,365),(350,465)])
line_arrow([(470,184),(750,300)])
line_arrow([(470,470),(750,360)])
line_arrow([(875,330),(1185,330)])
line_arrow([(195,330),(745,330)])
line_arrow([(470,130),(1250,130),(1250,272)])
line_arrow([(470,535),(1250,535),(1250,388)])
for t,(x,y) in pos.items():
 rr(d,(x-65,y-58,x+65,y+58),blue);label(d,x,y,t,35)
label(d,730,625,'Setiap panah menyatakan urutan wajib.',28)
save(94,im,'Eight edges A-B A-C B-D C-D D-E A-D B-E C-E; no highlighted redundant edges.')
assert set(map(int,cards))=={69,74,82,94}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='313',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='313',cards=cards),ensure_ascii=False,indent=2)+'\n')

sheet=Image.new('RGB',(1400,980),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,445));x=i%2*700;y=i//2*490;sheet.paste(im,(x+(700-im.width)//2,y));label(ImageDraw.Draw(sheet),x+350,y+468,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
