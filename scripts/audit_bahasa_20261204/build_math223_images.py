"""Original geometric teaching diagrams, no change to existing image assets."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-223';S.mkdir(exist_ok=True)
assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/matematika/07-bangun-datar-keliling-dan-luas-awal'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#243e50';bg='#f3f7f8';blue='#7bbad5';pale='#dbeef5';orange='#f7b86a';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=26):d.text((x,y),t,font=ImageFont.truetype(font,z),fill=ink,anchor='mm')
def base(title,h=530):
 im=Image.new('RGB',(900,h),bg);d=ImageDraw.Draw(im);label(d,450,39,title,30);return im,d
def save(n,im,desc):
 name=f'revisi-math3-bangun-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def grid(d,w,h,filled,p=86,y=106,empty=None):
 x=(900-w*p)//2
 for r in range(h):
  for c in range(w):
   box=(x+c*p,y+r*p,x+(c+1)*p,y+(r+1)*p)
   if (r,c) in filled:d.rectangle(box,fill=filled[r,c],outline=ink,width=3)
   elif empty:d.rectangle(box,fill=empty,outline=ink,width=3)
 return x,y,p
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in (H/'math3-07.txt').read_text().splitlines()}
im,d=base('Persegi dan diagonal',480)
x,y,s=300,110,300;d.rectangle((x,y,x+s,y+s),fill=pale,outline=ink,width=5)
for u in range(0,s,30):d.line((x+u,y+u,x+min(u+16,s),y+min(u+16,s)),fill='#b25d34',width=5)
save(15,im,'Square with dashed corner-to-opposite-corner diagonal.')
im,d=base('Dua persegi berdampingan',430)
x,y,p=grid(d,2,1,{(0,0):pale,(0,1):pale},p=230,y=118)
label(d,x+p//2,y-23,'3 cm',24);label(d,x+p+p//2,y-23,'3 cm',24);label(d,x-58,y+p//2,'3 cm',24)
save(34,im,'Two adjacent equal squares, each labelled 3 cm.')
im,d=base('Bangun L',450)
grid(d,2,2,{(0,0):blue,(1,0):blue,(1,1):blue},p=146)
save(47,im,'L of three cells, missing upper right.')
def cut(n,title,w,h,removed,desc):
 im,d=base(title,530);grid(d,w,h,{(r,c):blue for r in range(h) for c in range(w) if (r,c) not in removed});save(n,im,desc)
cut(65,'Petak sudut diambil',4,4,{(0,3)},'4×4, missing upper-right corner.')
cut(66,'Satu petak di tepi atas diambil',4,4,{(0,1)},'4×4 missing top row column2.')
cut(67,'Petak tengah diambil',3,3,{(1,1)},'3×3 ring missing center.')
im,d=base('Papan catur dengan dua sudut diambil',550)
x,y,p=grid(d,4,4,{(r,c):('#28333c' if (r+c)%2==0 else '#ffffff') for r in range(4) for c in range(4) if (r,c) not in {(0,0),(3,3)}})
# show removed places with dashed corners, cross
for r,c in [(0,0),(3,3)]:
 a=x+c*p;b=y+r*p
 for k in range(0,p,16):
  e=min(k+9,p)
  d.line((a+k,b,a+e,b),fill='#9ba8b0',width=2);d.line((a+k,b+p,a+e,b+p),fill='#9ba8b0',width=2)
  d.line((a,b+k,a,b+e),fill='#9ba8b0',width=2);d.line((a+p,b+k,a+p,b+e),fill='#9ba8b0',width=2)
 d.line((a+25,b+25,a+p-25,b+p-25),fill='#9ba8b0',width=3);d.line((a+p-25,b+25,a+25,b+p-25),fill='#9ba8b0',width=3)
label(d,450,487,'Tanda × = petak yang diambil',24)
save(70,im,'4×4 checkerboard, black same-color corners upper left and lower right missing.')
im,d=base('Dua diagonal dan baris atas',620)
grid(d,5,5,{(r,c):blue if r==c or r+c==4 else orange for r in range(5) for c in range(5) if r==c or r+c==4 or r==0},empty='white',y=104)
save(76,im,'5×5 diagonal blue, top nonblue cells orange, remaining white.')
im,d=base('Pola dan garis cermin',440)
x,y,p=grid(d,3,3,{(0,0):blue,(0,2):blue,(1,0):blue},p=100,empty='white',y=86)
for v in range(y-15,y+3*p+12,18):d.line((450,v,450,v+8),fill='#ba5c38',width=4)
save(85,im,'3×3 row1 col1,col3 and row2 col1 filled; vertical dashed center.')
im,d=base('Irisan satu baris dan satu kolom',560)
grid(d,4,4,{(r,c):blue for r in range(4) for c in range(4) if r==1 or c==2},empty='white')
save(99,im,'4×4 with row2 and column3 blue.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='223',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='223',cards=cards),ensure_ascii=False,indent=2)+'\n')
print(len(files))
