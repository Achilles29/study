"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-292';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/informatika-dan-literasi-digital/04-mengecek-informasi-dan-sumber'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'digital3-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-digital3-sumber-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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

table(72,'Keterangan empat kartu yang memiliki bukti',[('Ciri','Jumlah kartu'),('Bukti dapat dibuka',4),('Di antaranya bertanggal',3),('Di antaranya bernama pembuat',2)],'Aggregated counts with no overlap shown; no result highlighted.',1450,500,[1030,320])
im,d=base('Dua grafik dengan data yang sama',710,1400)
for xo,start in [(70,0),(750,8)]:
 label(d,xo+270,102,'Grafik A' if start==0 else 'Grafik B',34)
 x=xo+100;bottom=570;top=167
 d.line((x,top,x,bottom,x+500,bottom),fill=ink,width=4)
 step=(bottom-top)/(12-start)
 for v in range(start,13,1 if start==8 else 2):
  y=bottom-(v-start)*step
  label(d,x-42,y,str(v),24);d.line((x-6,y,x+490,y),fill='#c9d5dc',width=2)
 for i,v in enumerate([9,12]):
  xx=x+80+i*210;y=bottom-(v-start)*step
  d.rectangle((xx,y,xx+125,bottom),fill=['#64adbd','#4a8fa7'][i],outline=ink,width=3)
  label(d,xx+62,y-30,str(v),26)
  label(d,xx+62,bottom+38,['Kemarin','Hari ini'][i],24)
label(d,700,662,'Satuan: buku',27)
save(88,im,'Same values 9 and 12 on scales starting 0 vs 8; axes/ticks explicitly labeled.')
im,d=base('Tinggi gelas pada ilustrasi',650,1200)
for i,(n,txt) in enumerate([(6,'2 petak = 1 cm'),(4,'1 petak = 1 cm')]):
 xo=60+i*580;label(d,xo+280,95,['Gelas A','Gelas B'][i],34)
 x=xo+135;y=510;u=55
 d.rectangle((x,y-n*u,x+215,y),fill=blue,outline=ink,width=4)
 for k in range(1,n):d.line((x,y-k*u,x+215,y-k*u),fill=ink,width=2)
 for k in range(n):label(d,x+267,y-(k+.5)*u,str(k+1),22)
 label(d,xo+280,575,txt,30)
save(96,im,'Six and four grid units with different labeled scales; no cm heights printed.')
assert set(map(int,cards))=={72,88,96}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='292',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='292',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=i*400;sheet.paste(im,(x+(400-im.width)//2,0));label(ImageDraw.Draw(sheet),x+200,259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
