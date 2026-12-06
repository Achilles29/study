"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-159';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-rupa/07-berbagi-cerita-karya';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'rupa2-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-rupa2-cerita-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def foot(d,x,y,t,c):
 d.rounded_rectangle((x-28,y-55,x+28,y+55),radius=22,fill=c,outline=ink,width=3);text(d,x,y,t,27)
def table(title,heads,rows,xs=None,headz=26,z=29):
 if xs is None:xs=[int(1160*(i+.5)/len(heads))for i in range(len(heads))]
 im,d=base(180+len(rows)*91,title)
 for x,t in zip(xs,heads):text(d,x,105,t,headz)
 for i,row in enumerate(rows):
  y=159+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d














import math,itertools as it
red='#c85151';yellow='#eac763';orange='#ed9e57';bcolor='#367ca6';leaf='#77ac71';greenline='#477348';pink='#d99ab3'
def leaficon(d,x,y,r=36):
 pts=[(x,y-r),(x+r*.65,y-r*.25),(x+r*.6,y+r*.25),(x,y+r*.85),(x-r*.6,y+r*.25),(x-r*.65,y-r*.25)]
 d.polygon(pts,fill=leaf,outline=greenline,width=3)
 d.line((x,y-r*.8,x,y+r*1.1),fill=greenline,width=3)
 for k in [-.25,.15]:d.line((x-r*.48,y+r*k,x,y+r*(k+.23),x+r*.48,y+r*k),fill=greenline,width=2)
def flower(d,x,y,r=35,c=orange):
 for dx,dy in [(0,-1),(1,0),(0,1),(-1,0)]:
  cx=x+dx*r*.55;cy=y+dy*r*.55
  d.ellipse((cx-r*.45,cy-r*.45,cx+r*.45,cy+r*.45),fill=c,outline=ink,width=2)
 d.ellipse((x-r*.25,y-r*.25,x+r*.25,y+r*.25),fill=yellow,outline=ink,width=2)
def symbol(d,x,y,s,r=36):
 if s=='D':leaficon(d,x,y,r)
 elif s=='F':flower(d,x,y,r)
 elif s=='T':d.ellipse((x-r*.33,y-r*.33,x+r*.33,y+r*.33),fill=bcolor,outline=ink,width=2)
 elif s=='C':
  d.ellipse((x-r,y-r,x+r,y+r),fill='#efd7a8',outline=ink,width=2)
  pts=[]
  for k in range(100):
   a=.15*k;t=r*.80*k/100;pts.append((x+t*math.cos(a),y+t*math.sin(a)))
  d.line(pts,fill='#826448',width=3)
 elif s=='W':
  pts=[(x-r+2*r*i/80,y+r*.38*math.sin(4*math.pi*i/80))for i in range(81)]
  d.line(pts,fill=bcolor,width=5)
 elif s=='?':text(d,x,y,'?',35)
def bands(title,rows,cols,rs=None):
 im,d=base(125+len(rows)*110,title)
 w=890/cols
 for i,(lab,seq)in enumerate(rows):
  y=90+i*110;card(d,(25,y,1135,y+100),blue);text(d,95,y+50,lab,28)
  for k,s in enumerate(seq):
   x=210+w*(k+.5)
   symbol(d,x,y+52,s,min(35,w*.34) if rs is None else rs)
 return im,d
def single(title,seq):
 im,d=base(350,title);w=1085/len(seq)
 for i,s in enumerate(seq):
  x=35+i*w;cx=x+w/2;card(d,(x,110,x+w-12,310),blue);text(d,cx,147,str(i+1),27);symbol(d,cx,237,s,min(44,w*.34))
 return im,d

def panels(title,labels,h=425):
 im,d=base(h,title);w=1100/len(labels);coords=[]
 for i,lab in enumerate(labels):
  x=30+i*w;card(d,(x,100,x+w-15,h-28),'#ffffff');text(d,x+(w-15)/2,137,lab,27);coords.append((x+(w-15)/2, h/2+68))
 return im,d,coords
im,d=base(455,'Sketsa rumah Mila')
d.rectangle((400,175,765,405),fill='#f2dca4',outline=ink,width=5)
d.polygon([(365,175),(582,85),(800,175)],fill='#d19475',outline=ink,width=4)
d.rectangle((485,240,600,405),fill='#d8bc99',outline=ink,width=5)
d.rectangle((607,240,705,334),fill='#cce8f1',outline=ink,width=5)
d.line((656,240,656,334),fill=ink,width=3)
save(22,im,'Door right border and window left border very close; boundaries visually cramped')
im,d,c=panels('Dua foto dan kartu keterangan',['Awal','Akhir'],450)
for (x,y),n in zip(c,[4,5]):
 for k in range(n):flower(d,x+(k-(n-1)/2)*82,y-35,31)
 text(d,x,390,'4 bunga',29)
save(33,im,'Four flowers initial and five final, both captions read 4 bunga.')
def fish(d,x,y,col,w=4):
 d.ellipse((x-92,y-55,x+92,y+55),fill='#c4d5d9',outline=col,width=w)
 d.polygon([(x-92,y),(x-143,y-45),(x-143,y+45)],fill='#c4d5d9',outline=col,width=w)
 d.ellipse((x+45,y-12,x+55,y-2),fill=ink)
im,d,c=panels('Gambar ikan dan dua gagasan revisi',['Awal','P','Q'],440)
for i,(x,y)in enumerate(c):
 fish(d,x,y-20,'#bcced1'if i!=1 else '#436c86',7 if i==1 else 3)
 text(d,x,380,'Ikan kecil',25,'#9f7558'if i==2 else ink)
save(46,im,'Original pale fish boundary, P clearer boundary, Q title color change only.')
im,d,c=panels('Dokumentasi titik hias',['Foto 1','Foto 2','Foto 3'],420)
for (x,y),n in zip(c,[6,3,5]):
 for i in range(n):
  xx=x+(i%3-1)*80;yy=y-37+(i//3)*76
  d.ellipse((xx-20,yy-20,xx+20,yy+20),fill=bcolor if i<3 else orange,outline=ink,width=2)
save(48,im,'Six dots, three dots, five dots; last two new orange in third (first three blue).')
def cloud(d,x,y,line,w):
 pts=[(x-115,y+25),(x-129,y-10),(x-111,y-48),(x-70,y-57),(x-42,y-91),(x+8,y-102),(x+50,y-76),(x+87,y-72),(x+117,y-42),(x+131,y-5),(x+110,y+25),(x-115,y+25)]
 d.line(pts,fill=line,width=w,joint='curve')
im,d,c=panels('Dua pilihan latar gambar awan',['Latar pertama','Latar kedua'],425)
for i,(x,y)in enumerate(c):
 d.rectangle((x-225,175,x+225,394),fill='#f4eee2'if i==0 else '#476077')
 cloud(d,x,y+35,'#e7ddc5',8)
save(49,im,'Same pale cloud line in two backgrounds, first barely distinct, second clearly visible.')
im,d,c=panels('Tiga versi gambar awan',['Versi 1','Versi 2','Versi 3'],440)
for i,(x,y)in enumerate(c):
 d.rectangle((x-160,174,x+160,405),fill='white')
 if i==2:
  for xx in range(int(x-149),int(x+150),24):
   for yy in range(184,396,24):d.ellipse((xx-7,yy-7,xx+7,yy+7),fill='#345672')
 cloud(d,x,y+18,'#e6dca7'if i==0 else '#345672',7)
save(66,im,'Yellow pale line, dark blue line, same blue line with dense blue background dots.')
im,d,c=panels('Dua versi garis pembatas',['Awal','Versi baru'],425)
for i,(x,y)in enumerate(c):
 d.rectangle((x-225,175,x+225,395),fill='#f5f2eb')
 cloud(d,x,y+23,'#e8d58a'if i==0 else '#345672',3 if i==0 else 12)
save(74,im,'Same shape/background; original thin yellow line vs thick blue.')
im,d,c=panels('Dua potongan foto motif',['Foto 1','Foto 2'],435)
for i,(x,y)in enumerate(c):
 y+=5
 if i==0:
  pts=[(x,y-117),(x-125,y+70),(x+125,y+70)];dot=(x-70,y+27)
 else:
  pts=[(x,y+117),(x+125,y-70),(x-125,y-70)];dot=(x+70,y-27)
 d.polygon(pts,fill='#e6e7e8',outline=ink,width=4)
 d.ellipse((dot[0]-17,dot[1]-17,dot[0]+17,dot[1]+17),fill=red,outline=ink,width=2)
save(87,im,'Half-turn of the same triangular motif, red dot moves left to right; fixed reference not visible in crop.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='159',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original paper artwork and documentation diagrams, no real student works or photos.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
