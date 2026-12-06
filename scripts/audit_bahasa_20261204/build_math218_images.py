"""Original arithmetic array and sum grid; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-218';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/matematika/02-operasi-bilangan-cacah';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'math3-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-math3-operasi-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)













im,d=base(730,'Susunan kartu')
for j in range(8):
 y=104+75*j
 for i in range(4):
  x=344+i*158;card(d,(x-60,y,x+60,y+56),[blue,warm,green,'#e8def0'][i])
save(21,im,'Eight horizontal rows each four blank cards.')
im,d=base(590,'Empat rak buku')
for j in range(4):
 y=106+115*j;card(d,(100,y,1060,y+96),'#e1caa9')
 for i in range(9):
  x=142+i*99;d.rounded_rectangle((x,y+12,x+60,y+82),radius=4,fill=[blue,green,warm,'#e8def0'][i%4],outline=ink,width=3)
  d.line((x+11,y+17,x+11,y+78),fill=ink,width=2)
save(25,im,'Four shelves, nine upright books per shelf.')
im,d=base(610,'Tabel jumlah')
X=304;Y=130;cw=230;ch=166
for j in range(2):
 for i in range(2):
  x=X+i*cw;y=Y+j*ch
  card(d,(x,y,x+cw-8,y+ch-8),blue if (i,j)==(0,0)else 'white')
  text(d,x+(cw-8)/2,y+(ch-8)/2,'28' if (i,j)==(0,0)else '?' if (i,j)==(1,1)else '□',48)
text(d,902,Y+79,'Jumlah: 73',30);text(d,902,Y+245,'Jumlah: 81',30);text(d,X+111,515,'Jumlah: 69',30)
save(91,im,'2x2 grid top left28, top row73, bottom row81, left column69; queried bottom right.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='218',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='218',cards=cards),ensure_ascii=False,indent=2)+'\n')
