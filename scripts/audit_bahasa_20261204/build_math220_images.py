"""Original fraction diagrams with equal and unequal parts; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-220';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/matematika/04-pecahan-satuan-dan-pecahan-senilai';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'math3-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-math3-pecahan-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)













def grid(d,x,y,rows,cols,s,paint):
 for r in range(rows):
  for c in range(cols):
   d.rectangle((x+c*s,y+r*s,x+(c+1)*s,y+(r+1)*s),fill=paint(r,c),outline=ink,width=3)
im,d=base(520,'Pecahan papan')
grid(d,260,124,2,4,160,lambda r,c:'#8ac1d9' if (c<2)else 'white')
save(9,im,'2x4 equal cells left two columns colored, four of eight.')
im,d=base(610,'Bagian lingkaran')
bbox=(355,125,805,575)
for j in range(5):
 a=-90+j*72
 d.pieslice(bbox,a,a+72,fill='#8cc2db' if j<3 else 'white',outline=ink,width=4)
save(26,im,'Five equal-angle 72-degree sectors, three blue.')
im,d=base(610,'Baris dan kolom berwarna')
grid(d,300,130,3,4,140,lambda r,c:'#8bc5df' if r==0 or c==0 else 'white')
# dot in common cell to clarify both row and column
d.ellipse((355,185,385,215),fill='#315b75')
save(61,im,'3x4 equal cells colored top row and left column, overlap one top left, 6 of12.')
im,d=base(670,'Sebelum dan sesudah dibagi')
for x,lab in [(320,'Awal'),(840,'Sesudah')]:
 text(d,x,140,lab,29)
 grid(d,x-180,205,3,3,120,lambda r,c:'#8bc5df' if r==0 else 'white')
 if lab=='Sesudah':
  for j in range(3):
   xx=x-180+j*120
   d.line((xx+60,205,xx+60,325),fill=ink,width=4)
text(d,320,606,'3 petak warna, 6 putih',23)
text(d,840,606,'6 potong warna, 6 putih',23)
save(74,im,'Same area two 3x3 boards, top row blue, each colored cell split in half right only.')
im,d=base(430,'Pita dengan panjang berbeda-beda')
x=130;y=165;s=150
for n,col in [(1,'#8bc5df'),(1,'#8bc5df'),(2,'white'),(2,'white')]:
 d.rectangle((x,y,x+n*s,y+105),fill=col,outline=ink,width=4)
 text(d,x+n*s/2,y+163,f'{n} cm',27)
 x+=n*s
save(97,im,'Four contiguous segments proportionally 1,1,2,2 cm, first two blue.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='220',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='220',cards=cards),ensure_ascii=False,indent=2)+'\n')
