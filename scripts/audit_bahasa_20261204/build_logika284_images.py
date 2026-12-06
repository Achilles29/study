"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-284';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/logika-dan-berpikir-kritis/04-tabel-kemungkinan-dan-eliminasi'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'logika3-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-logika3-eliminasi-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
im,d=base('Pilih satu pita dan satu penjepit',430,1240)
label(d,320,104,'Pita',32);label(d,930,104,'Penjepit',32)
for x,c,name in [(170,'#b9364f','merah'),(470,'#eec34d','kuning')]:
 d.rectangle((x-105,165,x+105,245),fill=c,outline=ink,width=3);label(d,x,300,name,30)
d.ellipse((725,145,875,295),fill=blue,outline=ink,width=4);label(d,800,348,'bulat',30)
d.rectangle((1000,145,1150,295),fill=blue,outline=ink,width=4);label(d,1075,348,'persegi',30)
save(2,im,'Two labeled ribbon colors and two clip shapes, not combined.')
im,d=base('Lima kotak sejajar',370,1200)
for i in range(5):
 x=35+i*233;rr(d,(x,105,x+215,300),blue)
 label(d,x+107,199,str(i+1),57)
save(41,im,'Five equal boxes numbered1–5 left-to-right with contents hidden.')
im,d=base('Catatan jumlah bintang tiap pasangan',565,1220)
xs=[175,465,755,1045]
for i,x in enumerate(xs):
 rr(d,(x-105,120,x+105,295),'white')
 label(d,x,190,'?',50);label(d,x,264,f'Petak {i+1}',29)
for i,y in enumerate([360,435,510]):
 x1,x2=xs[i],xs[i+1]
 d.line((x1,y-30,x1,y,x2,y,x2,y-30),fill=ink,width=4)
 label(d,(x1+x2)//2,y+24,'Jumlah 1',28)
save(93,im,'Four unknown slots; overlapping pairs 1/2,2/3,3/4 each report one star.')
assert set(map(int,cards))=={2,41,93}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='284',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='284',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=i*400;sheet.paste(im,(x+(400-im.width)//2,0));label(ImageDraw.Draw(sheet),x+200,259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
