"""Original SD2 geometry, measure and time diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-119';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/matematika/07-bangun-posisi-pengukuran-dan-waktu';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#283d51';blue='#4690b8';yellow='#efc85b';green='#6da781';red='#c9625d';pale='#fffdf6';bg='#eff5f8';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def tx(d,x,y,t,z=24,c=ink):d.multiline_text((x,y),str(t),font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=4)
def rect(d,b,c=pale):d.rounded_rectangle(b,radius=9,fill=c,outline='#a0b7c7',width=3)
def line(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def base(w,h,t):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);tx(d,w/2,36,t,29);return im,d
def shape(d,x,y,k,r=36):
 if k=='c':d.ellipse((x-r,y-r,x+r,y+r),fill=blue,outline=ink,width=2)
 elif k=='q':d.rectangle((x-r,y-r,x+r,y+r),fill=green,outline=ink,width=3)
 elif k=='t':d.polygon([(x,y-r),(x+r,y+r),(x-r,y+r)],fill=red,outline=ink)
 elif k=='s':
  pts=[(x+(r if j%2==0 else .43*r)*math.cos(j*math.pi/5-math.pi/2),y+(r if j%2==0 else .43*r)*math.sin(j*math.pi/5-math.pi/2))for j in range(10)]
  d.polygon(pts,fill=yellow,outline=ink)
 else:tx(d,x,y,k,42)
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'math2-07.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-mat2-ukur-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():assert p.read_bytes()==data,fn
 else:p.write_bytes(data)
 files[fn]=hashlib.sha256(data).hexdigest();cards[str(n)]={'file':fn,'answer':ans,'description':desc}
im,d=base(1160,310,'Empat bingkai')
for i,k in enumerate(['q','c','t','r']):
 x=145+i*290
 if k=='r':d.rectangle((x-92,100,x+92,220),fill=yellow,outline=ink,width=3)
 else:shape(d,x,160,k,63)
 tx(d,x,267,'ABCD'[i],30)
save(1,im,'C','C triangle; A square, B circle, D rectangle')
im,d=base(1160,325,'Susunan di atas meja')
for i,(lab,kind) in enumerate([('Penghapus','erase'),('Buku','book'),('Pensil','pencil'),('Bola','ball')]):
 x=145+290*i;rect(d,(x-132,83,x+132,310));tx(d,x,277,lab,25)
 if kind=='erase':d.rounded_rectangle((x-77,144,x+77,200),radius=9,fill=red,outline=ink,width=3)
 elif kind=='book':d.rectangle((x-66,104,x+66,229),fill=green,outline=ink,width=3);line(d,[(x-50,104),(x-50,229)])
 elif kind=='pencil':d.rectangle((x-88,157,x+62,187),fill=yellow,outline=ink,width=3);d.polygon([(x+62,157),(x+87,172),(x+62,187)],fill='#b79a76',outline=ink)
 else:shape(d,x,164,'c',58)
save(9,im,'Pensil','eraser book pencil ball left to right')
def ruler(n,first,last,title,kind):
 im,d=base(1160,330,title);start=115;gap=103
 x1=start+(first- first)*gap;x2=start+(last-first)*gap
 if kind=='pencil':
  d.rectangle((x1,95,x2-45,144),fill=yellow,outline=ink,width=3);d.polygon([(x2-45,95),(x2,119),(x2-45,144)],fill='#ba9e75',outline=ink);d.polygon([(x2-10,114),(x2,119),(x2-10,124)],fill=ink)
 else:d.rectangle((x1,96,x2,144),fill=blue,outline=ink,width=3)
 d.rectangle((60,174,1100,310),fill='#fff2cc',outline=ink,width=3)
 for i in range(first,first+10):
  x=start+(i-first)*gap;line(d,[(x,174),(x,221)],ink,3);tx(d,x,269,i,27)
 for k in range(9):
  for j in range(1,10):
   x=start+(k+j/10)*gap;line(d,[(x,174),(x,194 if j==5 else 186)],ink,1)
 for x in (x1,x2):line(d,[(x,145),(x,174)],red,3)
 tx(d,1070,288,'cm',20);save(n,im,author[n],f'endpoint {first}–{last}; length {last-first} cm')
ruler(12,0,7,'Pensil di atas penggaris','pencil');ruler(46,2,9,'Pita biru di atas penggaris','ribbon')
im,d=base(1160,510,'Jam dinding')
cx,cy,r=580,285,195;d.ellipse((cx-r,cy-r,cx+r,cy+r),fill='white',outline=ink,width=6)
for n in range(1,13):
 a=n*math.pi/6-math.pi/2;tx(d,cx+158*math.cos(a),cy+158*math.sin(a),str(n),31)
line(d,[(cx,cy),(cx,cy-124)],blue,8);line(d,[(cx,cy),(cx-88,cy)],ink,13);d.ellipse((cx-9,cy-9,cx+9,cy+9),fill=ink);save(19,im,'09.00','minute upward on12, hour left on9')
im,d=base(1160,440,'Timbangan buku dan pensil')
d.polygon([(580,250),(495,410),(665,410)],fill='#bed1df',outline=ink);line(d,[(245,310),(915,190)],ink,7)
for x,y,lab in [(245,310,'Buku'),(915,190,'Pensil')]:
 line(d,[(x,y),(x-125,y+56)],ink,3);line(d,[(x,y),(x+125,y+56)],ink,3);rect(d,(x-142,y+53,x+142,y+76),'#b6c5cf')
 if lab=='Buku':d.rectangle((x-75,y+14,x+75,y+53),fill=green,outline=ink,width=2)
 else:d.rectangle((x-75,y+31,x+57,y+53),fill=yellow,outline=ink,width=2);d.polygon([(x+57,y+31),(x+79,y+42),(x+57,y+53)],fill=ink)
 tx(d,x,y-65,lab,29)
save(23,im,'Buku','book pan lower on equal-arm beam')
im,d=base(1160,390,'Dua potongan kertas');x=420;y=95
for j,c in enumerate([blue,green]):
 d.rectangle((x,y+110*j,x+220,y+110*(j+1)),fill=c,outline=ink,width=3)
tx(d,530,75,'4 cm',22);tx(d,690,150,'2 cm',22);tx(d,690,260,'2 cm',22)
save(34,im,'Persegi','stacked 4 by2 full shared 4cm side')
im,d=base(1160,380,'Kertas P dan Q');x,y=330,85;w,h=500,250
d.polygon([(x,y),(x+w,y),(x+w,y+h)],fill=blue,outline=ink);d.polygon([(x,y),(x,y+h),(x+w,y+h)],fill=green,outline=ink);line(d,[(x,y),(x+w,y+h)],ink,4);tx(d,690,143,'Q',34);tx(d,470,277,'P',34);save(38,im,'Segitiga','diagonal cut rectangle, P lower-left triangle')
def grid(d,x,y,r,c,cell,missing=set()):
 for j in range(r):
  for i in range(c):
   if (j,i)not in missing:d.rectangle((x+i*cell,y+j*cell,x+(i+1)*cell,y+(j+1)*cell),fill=pale,outline=ink,width=3)
im,d=base(1160,380,'Posisi tiga petak')
grid(d,435,86,2,2,130)
for r,c,k in [(0,0,'A'),(1,0,'B'),(1,1,'C')]:tx(d,500+c*130,151+r*130,k,40)
tx(d,280,110,'Utara ↑',25);save(42,im,'Tenggara','C one column right one row below A')
im,d=base(1160,340,'Sambungan pita')
x=105;y=111;g=80
d.rectangle((x,y,x+8*g,y+68),fill=blue,outline=ink,width=3)
d.rectangle((x+6*g,y+75,x+11*g,y+143),fill=yellow,outline=ink,width=3)
for xx in range(x+6*g,x+8*g,12):line(d,[(xx,y+2),(min(xx+62,x+8*g),y+66)],ink,2)
for xx in range(x+6*g,x+8*g,12):line(d,[(xx,y+77),(min(xx+62,x+8*g),y+141)],ink,2)
tx(d,x+3*g,y-21,'8 cm',25);tx(d,x+9*g,y+171,'5 cm',25);tx(d,x+7*g,y+204,'2 cm bertumpuk',22)
save(47,im,'11 cm','two strips offset vertically for visibility; horizontal projection overlaps 2cm')
def gridcard(n,r,c):
 im,d=base(1160,440,'Papan petak');cell=110;grid(d,(1160-c*cell)/2,85,r,c,cell);save(n,im,author[n],f'{r} rows {c} columns grid')
gridcard(61,3,3);gridcard(62,2,3)
im,d=base(1160,400,'Dua papan dengan satu petak hilang')
for i,(lab,miss)in enumerate([('P',{(0,0)}),('Q',{(0,1)})]):
 x=145+i*570;y=130;tx(d,x+135,96,lab,28);grid(d,x,y,2,3,90,miss)
save(64,im,'2 cm','P 2x3 missing upper-left, Q missing upper-middle')
im,d=base(1160,460,'Papan P dan Q')
for x,r,lab in [(180,2,'P'),(695,3,'Q')]:
 tx(d,x+r*90/2,97,lab,32);grid(d,x,140,r,r,90)
save(65,im,'12','P 2x2, Q 3x3')
def route(n,c,r,blocked=None):
 im,d=base(1160,440,'Papan titik dan garis');x=580-c*135/2;y=90
 for j in range(r+1):line(d,[(x,y+j*135),(x+c*135,y+j*135)],ink,3)
 for i in range(c+1):line(d,[(x+i*135,y),(x+i*135,y+r*135)],ink,3)
 for j in range(r+1):
  for i in range(c+1):
   a=x+i*135;b=y+j*135;d.ellipse((a-6,b-6,a+6,b+6),fill=ink)
 for a,b,lab,col in [(x,y+r*135,'P',blue),(x+c*135,y,'Q',green)]:
  d.ellipse((a-27,b-27,a+27,b+27),fill=col,outline=ink,width=2);tx(d,a,b,lab,25,'white')
 if blocked:
  a=x+blocked[0]*135;b=y+blocked[1]*135;line(d,[(a-18,b-18),(a+18,b+18)],red,7);line(d,[(a-18,b+18),(a+18,b-18)],red,7)
 save(n,im,author[n],f'P bottom-left Q top-right, {c} right and {r} up, blocked {blocked}')
route(68,2,2);route(69,2,2,(1,1));route(70,3,2)
im,d=base(1160,440,'Lima petak');grid(d,430,90,3,3,100,{(0,0),(0,2),(2,0),(2,2)});save(81,im,'12 cm','plus shape 5 squares')
im,d=base(1160,420,'Papan dengan satu ruas hilang');x,y,g=435,100,145
for j in range(3):line(d,[(x,y+j*g),(x+2*g,y+j*g)],ink,5)
for i in (0,2):line(d,[(x+i*g,y),(x+i*g,y+2*g)],ink,5)
line(d,[(x+g,y+g),(x+g,y+2*g)],ink,5)
save(82,im,'3','top interior vertical segment missing')
im,d=base(1160,455,'Sisi dan diagonal persegi');x,y,g=410,88,340
d.rectangle((x,y,x+g,y+g),fill=pale,outline=ink,width=4);line(d,[(x,y),(x+g,y+g)],ink,4);line(d,[(x+g,y),(x,y+g)],ink,4);save(83,im,'8','square with both diagonals')
im,d=base(1160,330,'Dua penanda pada garis bilangan');x=90;y=225;g=98
line(d,[(x,y),(x+10*g,y)],ink,4)
for i in range(11):
 a=x+i*g;line(d,[(a,y-14),(a,y+14)],ink,3);tx(d,a,y+48,i,27)
for i,lab,col,dd in [(0,'P',blue,1),(10,'Q',red,-1)]:
 a=x+i*g;d.ellipse((a-26,121,a+26,173),fill=col,outline=ink,width=2);tx(d,a,147,lab,27,'white')
 b=a+dd*(2 if lab=='P'else 1)*g;line(d,[(a+dd*30,147),(b,147)],col,4);d.polygon([(b,147),(b-dd*16,135),(b-dd*16,159)],fill=col)
save(86,im,'Giliran ke-4','P0 moves+2 Q10 moves−1')
im,d=base(1160,370,'Waktu dua acara')
x=160;y=255;g=57;line(d,[(x,y),(x+14*g,y)],ink,4)
for i in range(15):
 a=x+i*g;line(d,[(a,y-11),(a,y+11)],ink,2)
 if i%2==0:tx(d,a,y+36,f'{8+(20+5*i)//60:02}.{(20+5*i)%60:02}',20)
for j,(start,end,lab,col)in enumerate([(0,10,'A',blue),(5,14,'B',green)]):
 yy=102+j*70;d.rectangle((x+start*g,yy,x+end*g,yy+38),fill=col,outline=ink,width=2);tx(d,90,yy+19,lab,28)
 for k in (start,end):line(d,[(x+k*g,yy+38),(x+k*g,y)],'#7c8e9b',2)
tx(d,x+5*g,222,'08.45',20)
save(91,im,'25 menit','A08:20–09:10 B08:45–09:30, shared25 minutes')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'math2-07.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'119','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original geometric and measurement models.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
