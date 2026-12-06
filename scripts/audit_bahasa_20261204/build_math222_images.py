"""Original measurement diagrams; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-222';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/matematika/06-pengukuran-panjang-massa-dan-waktu';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'math3-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-math3-ukur-{n:03}-v2'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)













import math
def clock(d,x,y,R,h,m):
 d.ellipse((x-R,y-R,x+R,y+R),fill='white',outline=ink,width=5)
 for i in range(12):
  a=math.pi/6*i-math.pi/2;xx=x+(R-37)*math.cos(a);yy=y+(R-37)*math.sin(a)
  text(d,xx,yy,str(i if i else 12),25)
 def hand(v,den,L,c,w):
  a=2*math.pi*v/den-math.pi/2;xx=x+L*math.cos(a);yy=y+L*math.sin(a)
  d.line((x,y,xx,yy),fill=c,width=w)
 hand(h+m/60,12,R*.49,'#394e5e',13);hand(m,60,R*.70,'#337dac',8)
 d.ellipse((x-10,y-10,x+10,y+10),fill=ink)
im,d=base(620,'Jam analog')
clock(d,580,348,218,4,0)
save(11,im,'Hour at4; minute at12.')
def ruler(n,end,start,title,kind):
 im,d=base(440,title);x=135;y=235;step=890/end
 d.rounded_rectangle((x-40,y,x+end*step+40,y+124),radius=8,fill='#f6d991',outline=ink,width=3)
 for i in range(end+1):
  xx=x+i*step;d.line((xx,y,xx,y+43),fill=ink,width=3);text(d,xx,y+83,str(i),22)
 d.line((x+start[0]*step,153,x+start[1]*step,153),fill='#477d9f',width=20)
 for a in start:
  xx=x+a*step;d.line((xx,160,xx,y),fill='#477d9f',width=3)
 text(d,1080,y+84,'cm',19)
 save(n,im,kind)
ruler(18,10,(0,8),'Panjang pita','Ruler0..10, blue strip from0 to8 cm.')
ruler(32,20,(3,17),'Panjang tali','Ruler0..20, blue strip from3 to17 cm.')
def book(d,x,y,label,c):
 card(d,(x-103,y-72,x+103,y+72),c)
 d.line((x-84,y-67,x-84,y+67),fill=ink,width=3)
 text(d,x+12,y,label,24)
def balance(d,y,tilt):
 d.polygon([(580,y),(514,y+258),(646,y+258)],fill='#b8c2c7',outline=ink)
 d.line((240,y+tilt,920,y-tilt),fill=ink,width=9)
 d.ellipse((568,y-12,592,y+12),fill=ink)
 for x,t in [(240,tilt),(920,-tilt)]:
  d.line((x,y+t,x-205,y+t+230),fill='#9eafb7',width=3)
  d.line((x,y+t,x+205,y+t+230),fill='#9eafb7',width=3)
  d.line((x-205,y+t+230,x+205,y+t+230),fill=ink,width=6)
im,d=base(600,'Menyeimbangkan dua buku')
balance(d,245,25)
book(d,240,428,'A: 450 g',blue);book(d,920,378,'B: 375 g',warm)
# blocks are drawn above beams, labels clear; tilt indicates left heavier, no extra weights.
save(42,im,'A450g, B375g, left heavier illustrative balance.')
im,d=base(565,'Perubahan posisi jarum panjang')
clock(d,305,315,185,4,0);clock(d,855,315,185,4,20)
text(d,580,314,'→',45)
save(48,im,'4:00 to4:20, long hand from12 to4, short hand accordingly.')
im,d=base(670,'Neraca seimbang')
balance(d,252,0)
card(d,(90,302,390,482),blue);text(d,240,392,'Benda A',31)
# weights displayed in two rows above right tray; all distinct.
for j,(x,y,m) in enumerate([(770,450,200),(870,450,200),(970,450,200),(1070,450,50)]):
 card(d,(x-48,y-32,x+48,y+32),warm);text(d,x,y,f'{m} g',17)
save(59,im,'Balanced left A, right three 200g blocks and one50g.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='222',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='222',cards=cards),ensure_ascii=False,indent=2)+'\n')
