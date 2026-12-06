"""Original diagrams for social studies grade 3."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-306';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sosial-olimpiade-ips/02-sejarah-lokal-dan-perubahan-tempat'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'sosial3-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sosial3-sejarah-{n:03}-v2.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)


im,d=base('Dua salinan denah balai',680,1300)
for x,title,w,g in [(350,'Denah lama',360,120),(940,'Denah baru',540,180)]:
 label(d,x,118,title,30)
 y=185;h=170;d.line((x-w//2,y+h,x+w//2,y+h),fill='#8fb4c0',width=14)
 label(d,x,y+h//2,'SISI DEPAN BALAI',27)
 d.line((x-w//2,y+h+32,x+w//2,y+h+32),fill=ink,width=5)
 for x0 in (x-w//2,x+w//2):d.line((x0,y+h+16,x0,y+h+48),fill=ink,width=4)
 label(d,x,y+h+78,('6 cm' if w==360 else '9 cm'),30)
 gy=505;d.line((x-g//2,gy,x+g//2,gy),fill='#a96a20',width=8)
 for gx in (x-g//2,x+g//2):d.line((gx,gy-26,gx,gy+26),fill='#a96a20',width=5)
 label(d,x,gy+63,('Gerbang 2 cm' if g==120 else 'Gerbang 3 cm'),27)
save(74,im,'Uniform relative widths 360/120 and 540/180; measurements clearly labelled.')
im,d=base('Lima catatan urutan pembukaan',680,1400)
pos={'Balai':(190,340),'Pasar':(560,340),'Perpustakaan':(1100,135),'Jembatan':(1100,530)}
# Two independent return edges placed as routed lines to avoid crossings.
arrow(d,340,340,410,340);label(d,375,308,'A',26)
arrow(d,700,307,935,173);label(d,810,210,'B',27)
arrow(d,700,373,955,492);label(d,810,474,'D',27)
d.line((945,135,190,135,190,277),fill=ink,width=6);arrow(d,190,235,190,285);label(d,535,105,'C',27)
d.line((955,530,190,530,190,402),fill=ink,width=6);arrow(d,190,442,190,395);label(d,535,560,'E',27)
for t,(x,y) in pos.items():
 w=165 if t=='Perpustakaan' else 145;rr(d,(x-w,y-53,x+w,y+53),blue);label(d,x,y,t,28)
label(d,700,645,'Pangkal panah = lebih dahulu',27)
save(75,im,'Edges A Balai→Pasar B Pasar→Perpustakaan C Perpustakaan→Balai D Pasar→Jembatan E Jembatan→Balai.')
assert set(map(int,cards))=={74,75}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='306',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='306',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,490),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,445));x=i*700;sheet.paste(im,(x+(700-im.width)//2,0));label(ImageDraw.Draw(sheet),x+350,468,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
