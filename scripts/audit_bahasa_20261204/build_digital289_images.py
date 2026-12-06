"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-289';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/informatika-dan-literasi-digital/01-sistem-komputer-dan-periferal'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'digital3-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-digital3-periferal-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)

im,d=base('Tiga kartu alat',450,1200)
for i,(letter,device) in enumerate(zip('PQR',['Kamera','Printer','Mikrofon'])):
 x=50+i*380;rr(d,(x,110,x+340,400),blue);label(d,x+170,145,letter,32);label(d,x+170,360,device,30)
 if i==0:
  rr(d,(x+75,200,x+265,292),'#afc9cd');d.ellipse((x+132,210,x+208,286),fill='white',outline=ink,width=5);rr(d,(x+100,180,x+165,208),warm)
 elif i==1:
  d.rectangle((x+110,182,x+230,250),fill='white',outline=ink,width=3);rr(d,(x+75,220,x+265,287),'#afc9cd');d.rectangle((x+110,270,x+230,320),fill='white',outline=ink,width=3)
 else:
  rr(d,(x+145,180,x+195,260),'#afc9cd');d.arc((x+122,208,x+218,291),0,180,fill=ink,width=6);d.line((x+170,290,x+170,320),fill=ink,width=5);d.line((x+140,320,x+200,320),fill=ink,width=5)
save(34,im,'Three icons with P Q R labels; illustrates the three devices without selecting an answer.')
im,d=base('Waktu setiap tahap',440,1300)
for i,(title,t) in enumerate(zip(['Masukan','Pemrosesan','Keluaran'],[2,3,1])):
 x=60+i*440;rr(d,(x,120,x+300,350),blue);label(d,x+150,190,title,30);label(d,x+150,270,f'{t} detik',38)
 if i<2:d.line((x+313,235,x+411,235),fill=ink,width=5);d.polygon([(x+411,235),(x+390,219),(x+390,251)],fill=ink)
save(69,im,'Three stages with their per-image durations; no completion times shown.')
im,d=base('Susunan awal kotak masukan',420,1200)
for i,device in enumerate(['Kamera','Keyboard','Mikrofon']):
 x=50+i*380;rr(d,(x,100,x+340,355),blue);label(d,x+170,155,f'Kotak {i+1}',32);rr(d,(x+34,215,x+306,312),'white');label(d,x+170,265,device,32)
save(99,im,'Initial locations of three labels only, before the two swaps.')
assert set(map(int,cards))=={34,69,99}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='289',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='289',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=i*400;sheet.paste(im,(x+(400-im.width)//2,0));label(ImageDraw.Draw(sheet),x+200,259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
