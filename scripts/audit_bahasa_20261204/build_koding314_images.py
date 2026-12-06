"""Original diagrams for social studies grade 3."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-314';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/02-algoritma-urutan-dan-pengulangan'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'koding3-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-koding3-algoritma-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)









def board(title,nx,ny,block=None,target=None):
 im,d=base(title,760,1120);sz=min(105,520//max(nx,ny));bx=(1120-(nx+1)*sz)//2;by=125
 for y in range(ny+1):
  for x in range(nx+1):
   px=bx+x*sz;py=by+(ny-y)*sz
   d.rectangle((px,py,px+sz,py+sz),outline=ink,width=3,fill=warm if (x,y)==block else green if (x,y)==target else blue if (x,y)==(0,0) else 'white')
   label(d,px+sz/2,py+sz/2,('×\n' if (x,y)==block else '')+f'({x},{y})',22)
 label(d,560,710,'Angka pertama ke kanan, angka kedua ke atas.',29)
 return im,d
im,d=board('Papan permainan: titik awal, tujuan, dan petak tertutup',4,2,(2,1),(4,2))
label(d,560,545,'Awal: (0,0)     Tujuan: (4,2)     ×: petak tertutup',27)
save(68,im,'Grid coordinates 0–4, 0–2, start (0,0), target (4,2), blocked (2,1). No path shown.')
im,d=base('Tiga pita perintah',630,1200)
for j,(name,seq) in enumerate([('P','↑→→↑'),('Q','→↑↑→'),('R','→→↑↑')]):
 y=115+145*j;label(d,150,y+45,name,38)
 for i,a in enumerate(seq):
  x=270+i*210;rr(d,(x,y,x+145,y+90),blue);label(d,x+72,y+45,a,50);label(d,x+72,y+111,str(i+1),21)
label(d,600,586,'↑ naik satu petak. → ke kanan satu petak.',28)
save(81,im,'Three program strips P URRU, Q RUUR, R RRUU, numbered 1–4, no positions shown.')
im,d=board('Papan 6 × 6 petak dan posisi akhir',5,5,target=(3,4))
# start not necessarily (0,0); erase blue cell and use white
sz=104;bx=(1120-6*sz)//2;by=125;py=by+5*sz
# adjust y extent: 125+624 exceeds 710 footer, regenerate below instead
im,d=base('Papan 6 × 6 petak: posisi akhir (3,4)',780,1100)
sz=91;bx=(1100-6*sz)//2;by=110
for y in range(6):
 for x in range(6):
  px=bx+x*sz;py=by+(5-y)*sz
  d.rectangle((px,py,px+sz,py+sz),outline=ink,width=3,fill=green if (x,y)==(3,4) else 'white')
  label(d,px+sz/2,py+sz/2,f'({x},{y})',22)
label(d,550,718,'Petak hijau: posisi akhir. Posisi awal belum diketahui.',27)
save(91,im,'All 36 coordinate cells 0–5 both axes; only known finish (3,4) green, no start or path.')
assert set(map(int,cards))=={68,81,91}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='314',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='314',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,900),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((590,430));x=i%2*600;y=i//2*450;sheet.paste(im,(x+(600-im.width)//2,y))
sheet.save(S/'contact.jpg')
