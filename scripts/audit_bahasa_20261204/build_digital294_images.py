"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-294';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/informatika-dan-literasi-digital/06-data-dan-visualisasi-dasar'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'digital3-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-digital3-data-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)


def table(n,title,rows,desc,width=1400,height=650,widths=None):
 im,d=base(title,height,width)
 widths=widths or [(width-100)//len(rows[0])]*len(rows[0]);rh=(height-150)//len(rows)
 for ri,row in enumerate(rows):
  x=50;y=100+ri*rh
  for ci,v in enumerate(row):
   cw=widths[ci];d.rectangle((x,y,x+cw,y+rh),fill=blue if ri==0 else 'white',outline=ink,width=2);label(d,x+cw//2,y+rh//2,str(v),29);x+=cw
 save(n,im,desc)

im,d=base('Draf awal grafik: nilai mengikuti tinggi',610,1200)
x=130;bottom=490;step=36
d.line((x,100,x,bottom,1100,bottom),fill=ink,width=4)
for v in range(0,11,2):
 y=bottom-v*step;label(d,85,y,str(v),25);d.line((x,y,1095,y),fill='#cbd6df',width=2)
for x0,x1,v,k,c in [(275,595,8,'A','#67aabb'),(800,960,10,'B','#e3a356')]:
 y=bottom-v*step;d.rectangle((x0,y,x1,bottom),fill=c,outline=ink,width=3);label(d,(x0+x1)//2,y-25,str(v),31);label(d,(x0+x1)//2,bottom+45,k,30)
save(44,im,'Deliberately unequal-width bars in marked draft, exact heights 8 and 10, no corrected design shown.')
im,d=base('Tiga panel dengan legenda masing-masing',650,1400)
for i,(n,scale) in enumerate([(4,1),(6,1),(5,2)]):
 xo=60+i*440;label(d,xo+200,110,'Panel '+chr(65+i),34)
 for j in range(n):
  y=475-(j+1)*52;d.rectangle((xo+119,y,xo+282,y+52),fill=blue,outline=ink,width=2)
 label(d,xo+200,550,f'1 petak = {scale} jawaban',27)
save(89,im,'Panel A four, B six, C five equal-sized cells, legends one/one/two; converted counts not displayed.')
assert set(map(int,cards))=={44,89}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='294',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='294',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=i*400;sheet.paste(im,(x+(400-im.width)//2,0));label(ImageDraw.Draw(sheet),x+200,259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
