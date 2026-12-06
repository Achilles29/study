"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-283';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/logika-dan-berpikir-kritis/03-pola-aturan-dan-generalisasi'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'logika3-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-logika3-pola-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
im,d=base('Empat manik pertama',380,1200)
for i,(c,name)in enumerate([('#b9334e','merah'),('white','putih'),('white','putih'),('#b9334e','merah')]):
 x=170+i*285;d.ellipse((x-70,105,x+70,245),fill=c,outline=ink,width=4);label(d,x,280,name,32);label(d,x,336,str(i+1),25)
save(2,im,'Four beads red, white, white, red, labels visible; no answer shown.')
im,d=base('Empat kartu awal',430,1360)
for i,(c,kind,word)in enumerate([('#bb3750','lingkaran','merah'),('#2877b0','persegi','biru'),('#bb3750','segitiga','merah'),('#2877b0','lingkaran','biru')]):
 x=170+i*340;rr(d,(x-140,95,x+140,390),'white')
 if kind=='lingkaran':d.ellipse((x-65,135,x+65,265),fill=c)
 elif kind=='persegi':d.rectangle((x-65,135,x+65,265),fill=c)
 else:d.polygon([(x,130),(x-80,265),(x+80,265)],fill=c)
 label(d,x,310,word+' · '+kind,23);label(d,x,360,str(i+1),23)
save(36,im,'Four cards red circle, blue square, red triangle, blue circle.')
im,d=base('Contoh dua tangga pada tahap 3',530,1200)
label(d,340,112,'Kiri',30);label(d,850,112,'Kanan',30)
for x0,counts in [(180,[1,2,3]),(710,[0,1,2])]:
 for row,n in enumerate(counts):
  y=168+row*108
  for k in range(n):
   x=x0+k*102;d.ellipse((x,y,x+70,y+70),fill='#4d899e',outline=ink,width=3)
  if n==0:
   label(d,x0+90,y+35,'baris kosong',27)
save(76,im,'Illustrative stage3, left rows1,2,3; right rows0,1,2. Does not show stage5.')
assert set(map(int,cards))=={2,36,76}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='283',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='283',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=i*400;sheet.paste(im,(x+(400-im.width)//2,0));label(ImageDraw.Draw(sheet),x+200,259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
