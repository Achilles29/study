"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-304';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/08-makhluk-hidup-dan-kelestarian-lokal'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'sains3-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sains3-habitat-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)
im,d=base('Hubungan makanan pada model kebun',625,1350)
pos={'Daun':(160,230),'Ulat':(670,230),'Burung':(1150,340),'Biji':(350,475)}
for a,b in [('Daun','Ulat'),('Ulat','Burung'),('Biji','Burung')]:
 x,y=pos[a];xx,yy=pos[b];dx=xx-x;dy=yy-y;length=math.hypot(dx,dy);ux=dx/length;uy=dy/length
 arrow(d,x+116*ux,y+65*uy,xx-116*ux,yy-65*uy)
for t,(x,y) in pos.items():
 rr(d,(x-112,y-65,x+112,y+65),green if t in ('Daun','Biji')else blue);label(d,x,y,t,34)
label(d,675,580,'Panah berarti “dimakan oleh”',27)
save(56,im,'Two food-web paths and correct legend, no real habitat information.')
# Add pictorial data for hard #61 without displaying solution.
im,d=base('Paket ilustrasi komponen habitat',700,1400)
labels=[['Paket','Isi ilustrasi','Biaya'],['A','Pangan','3'],['B','Pangan + perlindungan','4'],['C','Air','2'],['D','Perlindungan + penghubung','3'],['E','Penghubung','2']]
widths=[180,800,290]
for j,row in enumerate(labels):
 x=60;y=95+j*93
 for i,v in enumerate(row):
  w=widths[i];d.rectangle((x,y,x+w,y+93),fill=blue if j==0 else 'white',outline=ink,width=3);label(d,x+w//2,y+46,v,29);x+=w
save(61,im,'Five educational illustration packages and coupon costs, no selected package.')
assert set(map(int,cards))=={56,61}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='304',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='304',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,490),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,445));x=i*700;sheet.paste(im,(x+(700-im.width)//2,0));label(ImageDraw.Draw(sheet),x+350,468,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
