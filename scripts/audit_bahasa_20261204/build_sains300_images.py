"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-300';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/04-tumbuhan-penyerbukan-dan-penyebaran-biji'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'sains3-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sains3-tumbuhan-{n:03}-v{2 if n==91 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



import itertools
im,d=base('Jarak lorong pameran',680,1220)
pos={'O':(185,335),'P':(570,125),'Q':(1010,335),'R':(570,545)}
edges=[('O','P',3,(335,185)),('O','Q',4,(345,300)),('O','R',5,(335,493)),('P','Q',2,(785,185)),('Q','R',2,(790,490)),('P','R',4,(625,420))]
# The two crossing paths O-Q and P-R should not suggest a connecting corridor.
for a,b,n,loc in edges:
 x,y=pos[a];xx,yy=pos[b]
 if (a,b)==('P','R'):
  # Two segments and a small bridge gap at the crossing with O-Q.
  d.line((x,y,x,310),fill=ink,width=6);d.line((x,360,x,yy),fill=ink,width=6)
  d.arc((x-22,308,x+22,362),270,90,fill=ink,width=5)
 else:d.line((x,y,xx,yy),fill=ink,width=6)
for a,b,n,(x,y) in edges:
 rr(d,(x-42,y-21,x+42,y+21),'white',6);label(d,x,y,str(n)+' m',24)
for a,(x,y) in pos.items():
 d.ellipse((x-47,y-47,x+47,y+47),fill=blue,outline=ink,width=4);label(d,x,y,a,35)
label(d,610,633,'Garis yang berpotongan bukan meja tambahan.',25)
save(91,im,'Complete graph with six labeled edges, no route emphasized; crossing not a stop.')
# Additional conceptual image avoids dependence on text-only recall.
im,d=base('Bagian bunga pada ilustrasi',580,1100)
# Use simple petals, central pistil and paired stamens. No reproduction procedure shown.
for x,y in [(415,170),(560,135),(700,170),(430,330),(690,330)]:
 d.ellipse((x-100,y-65,x+100,y+65),fill='#f5c9d4',outline='#97586a',width=3)
d.line((550,340,550,525),fill='#568d62',width=18)
for x,y in [(440,235),(660,235)]:
 d.line((550,365,x,y),fill='#759267',width=8);d.ellipse((x-35,y-25,x+35,y+25),fill='#e4b44d',outline=ink,width=3)
d.line((550,365,550,185),fill='#517f52',width=17);d.ellipse((523,163,577,206),fill='#8ebd77',outline=ink,width=3)
d.line((475,235,360,105,120,105),fill=ink,width=3);label(d,185,70,'Kepala sari',27)
d.line((577,180,755,95,1000,95),fill=ink,width=3);label(d,897,60,'Kepala putik',27)
save(24,im,'Original conceptual organ diagram showing distinct locations, no procedure.')
assert set(map(int,cards))=={24,91}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='300',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='300',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,490),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,445));x=i*700;sheet.paste(im,(x+(700-im.width)//2,0));label(ImageDraw.Draw(sheet),x+350,468,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
