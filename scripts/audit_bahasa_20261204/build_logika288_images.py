"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-288';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/logika-dan-berpikir-kritis/08-kesalahan-nalar-sehari-hari'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'logika3-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-logika3-nalar-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
im,d=base('Bagian tumpukan yang diperiksa',480,1350)
label(d,400,105,'Empat kartu teratas',29)
for i in range(4):
 x=80+i*165;rr(d,(x,155,x+145,350),'#2877b0');label(d,x+72,250,'Biru',32,'white')
d.line((760,128,760,395),fill=ink,width=3)
label(d,1030,105,'Bagian lain',29)
for i in range(3):
 x=820+i*32;y=162+i*30;rr(d,(x,y,x+300,y+162),'#e8e9ed')
label(d,1030,280,'?',50);label(d,1030,420,'Belum diperiksa',27)
save(31,im,'Four sampled blue cards and other cards hidden, no assertion of their colors.')
def table(n,title,rows,desc,w=1250,h=650):
 im,d=base(title,h,w)
 cols=len(rows[0]);x0=50;y0=105;rh=(h-150)//len(rows);cw=(w-100)//cols
 for ri,row in enumerate(rows):
  for ci,v in enumerate(row):
   x=x0+ci*cw;y=y0+ri*rh
   d.rectangle((x,y,x+cw,y+rh),fill=blue if ri==0 else 'white',outline=ink,width=2)
   label(d,x+cw//2,y+rh//2,str(v),30)
 save(n,im,desc)
table(67,'Pilihan wadah model',[('Jenis','Kapasitas','Biaya','Petak'),('Kecil',2,1,1),('Besar',5,2,2)],'Two types with capacity, coupon cost and abstract grid cells; no combination evaluated.',1350,480)
im,d=base('Dua catatan pada waktu berbeda',620,1400)
for x0,title in [(65,'Sebelum'),(745,'Sesudah')]:
 label(d,x0+290,100,title,35)
 for i,key in enumerate('PQR'):
  x=x0+i*200;rr(d,(x,160,x+175,335),blue);label(d,x+87,200,key,34);label(d,x+87,278,'?',49)
label(d,355,410,'Total P+Q+R = 14\nP+Q = 10',30)
label(d,1035,410,'Q+R = 10',30)
label(d,700,563,'Perubahan: 2 buku dari P ke Q, lainnya tetap',30)
save(84,im,'Before and after labeled unknowns, given sums and two transferred only; does not reveal counts.')
assert set(map(int,cards))=={31,67,84}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='288',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='288',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=i*400;sheet.paste(im,(x+(400-im.width)//2,0));label(ImageDraw.Draw(sheet),x+200,259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
