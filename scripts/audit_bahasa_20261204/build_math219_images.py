"""Original factor arrays and multiples diagram; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-219';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/matematika/03-kelipatan-dan-faktor-awal';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'math3-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-math3-faktor-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)













im,d=base(510,'Susunan awal')
for j in range(4):
 for i in range(3):
  x=425+155*i;y=127+86*j
  card(d,(x-58,y,x+58,y+61),blue)
save(20,im,'Four rows of three cards before quarter-turn.')
im,d=base(705,'Dua susunan kartu')
for x,heading,rows,cols,color in [(305,'Susunan A',8,3,blue),(855,'Susunan B',6,4,warm)]:
 card(d,(x-245,100,x+245,655),'white')
 text(d,x,148,heading,28)
 for j in range(rows):
  for i in range(cols):
   xx=x+(i-(cols-1)/2)*93;y=203+j*52
   card(d,(int(xx-35),y,int(xx+35),y+38),color)
save(60,im,'A eight rows three cards; B six rows four cards; both 24.')
im,d=base(470,'Penanda waktu berulang')
for y,lab,v,c in [(175,'A',6,'#3c81aa'),(335,'B',8,'#b56d3a')]:
 text(d,94,y,lab,34)
 d.line((154,y,1070,y),fill=ink,width=4)
 for n in range(0,25,v):
  x=175+36*n
  d.ellipse((x-13,y-13,x+13,y+13),fill=c,outline=ink,width=2)
  if n<24:text(d,x,y+45,str(n),25)
  else:text(d,x,y+45,'?',25)
 text(d,1100,y,'...',24)
save(61,im,'A marks 0,6,12,18 and common tick unknown; B marks 0,8,16 and common tick unknown; first common24.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='219',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='219',cards=cards),ensure_ascii=False,indent=2)+'\n')
