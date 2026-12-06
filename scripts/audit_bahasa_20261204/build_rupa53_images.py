"""Original collage-like geometric cutout diagrams; schematic artworks, not photos."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,math,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-53';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-rupa/05-kolase-bahan-aman';out=ROOT/folder/'gambar'
ink='#324452';gold='#ffcd58';red='#e98c86';blue='#74b6e0';green='#83cb98';purple='#ab9ed3';white='#ffffff';bg='#fbf4e6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def rect(d,b,c):d.rectangle(b,fill=c,outline=ink,width=3)
def ellipse(d,b,c):d.ellipse(b,fill=c,outline=ink,width=3)
def poly(d,pts,c):d.polygon(pts,fill=c,outline=ink,width=3)
def star(d,x,y,r,c):
 pts=[(x+(r if i%2==0 else r*.46)*math.cos(-math.pi/2+i*math.pi/5),y+(r if i%2==0 else r*.46)*math.sin(-math.pi/2+i*math.pi/5))for i in range(10)]
 poly(d,pts,c)
def triangle(d,x,y,r,c):poly(d,[(x,y-r),(x-r,y+r),(x+r,y+r)],c)
def house(d,x,y,k='normal'):
 rect(d,(x-72,y-24,x+72,y+74),blue)
 if k=='roofdown':poly(d,[(x-83,y+75),(x+83,y+75),(x,y+133)],red)
 else:poly(d,[(x-84,y-24),(x,y-94),(x+84,y-24)],red)
 rect(d,(x-52,y-4,x-21,y+25),gold)
 if k!='onewindow':rect(d,(x+21,y-4,x+52,y+25),gold)
 rect(d,(x-15,y+28,x+15,y+74),purple)
def fish(d,x,y,side='right',count=0,cover=False):
 sign=1 if side=='right' else -1
 poly(d,[(x+sign*65,y),(x+sign*140,y-48),(x+sign*140,y+48)],red)
 ellipse(d,(x-84,y-58,x+84,y+58),blue)
 ex=x-sign*56;ellipse(d,(ex-9,y-14,ex+9,y+4),white);ellipse(d,(ex-4,y-9,ex+4,y-1),ink)
 for i,(dx,dy) in enumerate([(-18,-19),(12,18),(43,-13)][:count]):
  px=ex if cover and i==0 else x+dx*sign;py=y-5 if cover and i==0 else y+dy
  ellipse(d,(px-15,py-15,px+15,py+15),gold)
def butterfly(d,x,y,one=False):
 ellipse(d,(x-76,y-55,x-5,y+49),red)
 if one:ellipse(d,(x-88,y-41,x-17,y+63),purple)
 else:ellipse(d,(x+5,y-55,x+76,y+49),red)
 rect(d,(x-9,y-34,x+9,y+56),purple)
def boat(d,x,y):
 poly(d,[(x-85,y+18),(x+85,y+18),(x+54,y+60),(x-54,y+60)],red)
 poly(d,[(x,y-82),(x-64,y+13),(x,y+13)],blue)
def mountain(d,x,y):poly(d,[(x-90,y+50),(x,y-72),(x+90,y+50)],green)
def circle(d,x,y,r,c):ellipse(d,(x-r,y-r,x+r,y+r),c)
def labelbox(d,x,y,w=86,h=35):rect(d,(x,y,x+w,y+h),white)
def scene(n,k):
 im=Image.new('RGB',(380,270),bg);d=ImageDraw.Draw(im)
 if n==4:
  rect(d,(132,101,248,217),blue)
  if k=='P':poly(d,[(120,101),(190,35),(260,101)],red)
  else:poly(d,[(120,217),(190,255),(260,217)],red)
 elif n==8:
  circle(d,185,123,43,gold)
  if k=='P':rect(d,(173,20,197,80),green)
  elif k=='Q':rect(d,(173,165,197,239),green)
  else:rect(d,(268,139,292,214),green)
 elif n==12:
  if k=='P':star(d,170,137,73,gold);circle(d,231,132,62,blue)
  else:circle(d,231,132,62,blue);star(d,170,137,73,gold)
 elif n==16:fish(d,175,135,count=3 if k=='P' else 0)
 elif n==20:
  if k=='P':labelbox(d,264,205);boat(d,270,160)
  elif k=='Q':boat(d,230,145);labelbox(d,231,149)
  else:boat(d,145,130);labelbox(d,270,213)
 elif n==25:
  rect(d,(37,95,117,175),red);triangle(d,182,137,43,green);circle(d,250 if k=='P' else 325,137,31,gold)
 elif n==29:butterfly(d,190,132,k=='P')
 elif n==34:
  if k=='P':mountain(d,190,156);circle(d,190,143,43,gold)
  elif k=='Q':mountain(d,190,177);circle(d,303,48,30,gold)
  elif k=='R':circle(d,190,87,47,gold);mountain(d,190,156)
  else:circle(d,190,161,32,gold);mountain(d,190,156)
 elif n==43:
  # Draw on clipped frame, red border marks actual edge.
  panel=Image.new('RGB',(300,205),'#e9f4fb');e=ImageDraw.Draw(panel)
  mountain(e,54 if k in 'PR' else 151,132);circle(e,282 if k in 'QR' else 235,46,34,gold)
  im.paste(panel,(40,35));d.rectangle((40,35,339,239),outline='#993d42',width=5)
 elif n==64:fish(d,190,135,'left' if k=='R' else 'right',2 if k=='P' else 3,cover=k=='Q')
 elif n==82:
  house(d,137,103,'roofdown' if k=='P' else 'onewindow' if k=='Q' else 'normal')
  labelbox(d,275,215)
  if k=='S':star(d,318,228,38,gold)
 elif n==96:
  seq={'P':'CTSCST','Q':'CTSCTS','R':'CTSCTS','S':'CTSTCS'}[k]
  for i,s in enumerate(seq):
   x=42+i*59;rect(d,(x-26,19,x+26,71),white)
   if s=='C':circle(d,x,45,18,gold)
   elif s=='T':triangle(d,x,45,17,green)
   else:rect(d,(x-17,28,x+17,62),blue)
  butterfly(d,190,170)
  if k=='R':rect(d,(175,126,273,209),gold)
 else:raise ValueError(n)
 return im
files={};records={}
def card(n,title,labels,ans,desc):
 cols=2 if len(labels) in (2,4) else 3;rows=math.ceil(len(labels)/cols)
 im=Image.new('RGB',(1000,86+rows*350),'#edf4f8');d=ImageDraw.Draw(im);d.text((28,20),title,font=ImageFont.truetype(font,32),fill=ink)
 for i,k in enumerate(labels):
  cw=(950-(cols-1)*15)//cols;x=25+i%cols*(cw+15);y=81+i//cols*350
  d.rounded_rectangle((x,y,x+cw,y+328),radius=15,fill=white,outline='#a0b8c7',width=3);d.text((x+14,y+8),k,font=ImageFont.truetype(font,30),fill=ink)
  pic=scene(n,k);pic.thumbnail((cw-16,270),Image.LANCZOS);im.paste(pic,(x+(cw-pic.width)//2,y+48))
 name=f'revisi-kolase-{n:03}.png';p=out/name;b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue()
 if p.exists():assert p.read_bytes()==data,name
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();records[str(n)]=dict(file=name,description=desc,answer=ans)
card(4,'Dua susunan rumah','PQ','P','P segitiga di atas persegi; Q segitiga di bawah persegi.')
card(8,'Tiga susunan bunga','PQR','Q','P batang di atas lingkaran, Q batang di bawah, R batang di samping terpisah.')
card(12,'Dua lapisan bentuk','PQ','Q','P lingkaran menutupi sebagian bintang; Q bintang di atas lingkaran.')
card(16,'Dua rancangan ikan','PQ','P','P badan dengan tiga kepingan bulat, Q badan polos.')
card(20,'Perahu dan label nama','PQR','R','P perahu menutup kotak; Q kotak menutupi perahu; R perahu dan kotak terpisah utuh.')
card(25,'Dua susunan tiga keping','PQ','persegi dan segitiga','P dan Q persegi serta segitiga tetap, hanya lingkaran berpindah.')
card(29,'Dua susunan kupu-kupu','PQ','Q','P kedua sayap bertumpuk di kiri; Q dua sayap kiri dan kanan.')
card(34,'Empat susunan gunung','PQRS','R','P matahari di depan gunung; Q terpisah; R sebagian tertutup gunung; S tertutup seluruhnya.')
card(43,'Batas alas kolase','PQRS','S','P gunung terpotong; Q matahari terpotong; R keduanya terpotong; S kedua bentuk utuh.')
card(64,'Empat kolase ikan','PQRS','S','P dua sisik; Q tiga sisik tetapi mata tertutup; R tiga sisik dengan ekor kiri; S tiga sisik, mata utuh, ekor kanan.')
card(82,'Empat kolase rumah','PQRS','R','P atap di bawah; Q satu jendela; R semua benar; S kotak nama tertutup hiasan.')
card(96,'Motif pinggiran dan gambar','PQRS','Q','P C T S C S T; Q C T S C T S dan kupu-kupu utuh; R pola benar tetapi kupu-kupu tertutup; S C T S T C S.')
assert len(records)==12
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='53',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original schematic collage elements',cards=records),ensure_ascii=False,indent=2)+'\n')
for j,ns in enumerate([[4,8,12,16,20,25],[29,34,43],[64,82,96]]):
 sheet=Image.new('RGB',(1200,((len(ns)+1)//2)*460),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns):
  a=Image.open(out/records[str(n)]['file']);a.thumbnail((590,435));x=i%2*600;y=i//2*460;sheet.paste(a,(x,y+20));sd.text((x+10,y+3),str(n),fill='black')
 sheet.save(S/f'kontak-{j+1}.png')
print(len(records))
