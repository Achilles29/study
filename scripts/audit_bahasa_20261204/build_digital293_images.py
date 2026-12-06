"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-293';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/informatika-dan-literasi-digital/05-jaringan-dan-berbagi-secara-aman'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'digital3-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-digital3-jaringan-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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

im,d=base('Peta permainan kartu',550,1300)
for x,y,k in [(110,265,'A'),(540,265,'H'),(1040,140,'B'),(1040,410,'C')]:
 rr(d,(x-70,y-50,x+70,y+50),blue);label(d,x,y,k,38)
for x1,y1,x2,y2,t,tx,ty in [(180,265,470,265,'2 kartu per ronde',325,210),(610,245,970,140,'2 kartu per ronde',775,135),(610,285,970,410,'1 kartu per ronde',775,395)]:
 d.line((x1,y1,x2,y2),fill=ink,width=5)
 label(d,tx,ty,t,24)
save(82,im,'Abstract game links with capacity per round only, no schedule or real devices.')
table(96,'Pilihan cakupan ringkasan kelompok',[('Ringkasan','Kelompok yang dicakup'),('P','A, B, C'),('Q','D, E, F, G'),('R','A, D, E'),('S','B, C, F, G'),('T','A, B, F'),('U','C, D, E, G')],'Seven fictional groups, six possible aggregate scopes only, no individual data or values.',1350,715,[300,950])
table(98,'Bahan untuk papan pengiriman',[('Bahan','Tempat','Topik tambahan'),('P','2','wajib'),('R','3','A, B'),('S','2','B, C'),('T','1','C'),('U','2','D')],'Slot costs and topic coverage for authorized fictional cards, no combination marked.',1300,650)
assert set(map(int,cards))=={82,96,98}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='293',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='293',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=i*400;sheet.paste(im,(x+(400-im.width)//2,0));label(ImageDraw.Draw(sheet),x+200,259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
