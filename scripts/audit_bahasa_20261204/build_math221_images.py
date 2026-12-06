"""Original pattern diagrams; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-221';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/matematika/05-pola-bilangan-dan-hubungan-operasi';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'math3-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-math3-pola-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)













import math
im,d=base(390,'Satu kelompok manik')
for j,c in enumerate(['#d95451','#4e96cf','#4e96cf']):
 x=360+j*220; d.ellipse((x-76,132,x+76,284),fill=c,outline=ink,width=4)
 d.ellipse((x-18,190,x+18,226),fill=bg,outline=ink,width=3)
save(7,im,'Red, blue, blue group.')
im,d=base(380,'Susunan pertama')
for i in range(3):
 x=360+220*i;card(d,(x-87,118,x+87,292),blue)
save(12,im,'Three blocks for pattern start.')
im,d=base(390,'Garis bilangan')
y=214
d.line((125,y,1035,y),fill=ink,width=5)
for j,l in enumerate(['0','6','12','?','24']):
 x=170+205*j;d.line((x,y-22,x,y+22),fill=ink,width=4);text(d,x,y+67,l,27)
for i in range(3):
 x=170+205*i;d.arc((x,125,x+205,215),185,355,fill='#3b829e',width=5);text(d,x+102,96,'+6',23)
save(17,im,'Start0, three jumps of6, unknown third mark.')
im,d=base(395,'Kelompok empat bentuk')
for i,shape in enumerate(['circle','square','triangle','square']):
 x=220+240*i;y=220
 if shape=='circle':d.ellipse((x-70,y-70,x+70,y+70),fill=blue,outline=ink,width=4)
 elif shape=='square':d.rectangle((x-64,y-64,x+64,y+64),fill=warm,outline=ink,width=4)
 else:d.polygon([(x,y-77),(x-77,y+70),(x+77,y+70)],fill=green,outline=ink)
save(33,im,'Circle square triangle square repeated group.')
im,d=base(520,'Perubahan banyak titik')
for x,lab,k in [(310,'Tahap 1',2),(850,'Tahap 2',4)]:
 card(d,(x-238,110,x+238,464),'white');text(d,x,159,lab,27)
 for y,n in [(260,4),(365,k)]:
  for j in range(n):
   xx=x+(j-(n-1)/2)*92;d.ellipse((xx-28,y-28,xx+28,y+28),fill='#4e96cf' if y==260 else '#e6a24f',outline=ink,width=3)
save(48,im,'Stage1 top4 bottom2, stage2 top4 bottom4.')
im,d=base(720,'Papan bilangan melingkar')
cx,cy,R=580,394,246
d.ellipse((cx-R,cy-R,cx+R,cy+R),outline='#91aab5',width=5)
for i in range(10):
 a=-math.pi/2+2*math.pi*i/10;x=cx+R*math.cos(a);y=cy+R*math.sin(a)
 d.ellipse((x-42,y-42,x+42,y+42),fill=warm if i==2 else 'white',outline=ink,width=4)
 text(d,x,y,str(i+1),27)
text(d,cx,cy-27,'Maju searah',24);text(d,cx,cy+17,'jarum jam',24)
d.arc((cx-115,cy-115,cx+115,cy+115),215,305,fill='#317f9c',width=7)
d.polygon([(cx+66,cy-96),(cx+78,cy-69),(cx+48,cy-73)],fill='#317f9c')
save(79,im,'Ten numbered locations clockwise, start3 highlighted, direction clockwise. Abstract board.')
im,d=base(665,'Jumlah setiap baris dan kolom = 30')
vals=[['8','□','10'],['15','6','9'],['7','△','○']]
for j,row in enumerate(vals):
 for i,t in enumerate(row):
  x=325+170*i;y=117+170*j;card(d,(x,y,x+158,y+158),blue if t in ['□','△','○']else 'white');text(d,x+79,y+79,t,51)
save(81,im,'3x3 grid 8 square10;15 6 9;7 triangle circle, every row and column sum30.')
im,d=base(405,'Contoh tiga persegi segaris')
x=235;y=136;step=230
for i in range(4):d.line((x+i*step,y,x+i*step,y+step),fill='#a96944',width=12)
for i in range(3):
 for yy in [y,y+step]:d.line((x+i*step,yy,x+(i+1)*step,yy),fill='#a96944',width=12)
save(99,im,'Three squares in a straight row, adjacent squares share one vertical side only.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='221',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='221',cards=cards),ensure_ascii=False,indent=2)+'\n')
