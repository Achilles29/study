"""Original visual prompts for describing and reflecting on artworks."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,math,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-55';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-rupa/07-menceritakan-karya';out=ROOT/folder/'gambar'
ink='#253851';gold='#ffd254';green='#61a66e';lightgreen='#a9d9a5';blue='#4f9ad3';red='#d95056';pink='#ee9ca8';navy='#536b92';white='#ffffff';bg='#f9f4e8';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def rect(d,b,c):d.rectangle(b,fill=c,outline=ink,width=4)
def circle(d,x,y,r,c):d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
def line(d,pts,c=ink,w=5):d.line(pts,fill=c,width=w,joint='curve')
def poly(d,pts,c):d.polygon(pts,fill=c,outline=ink,width=3)
def tri(d,x,y,r,c):poly(d,[(x,y-r),(x-r,y+r),(x+r,y+r)],c)
def star(d,x,y,r,c=gold):
 pts=[(x+r*(1 if i%2==0 else .43)*math.cos(-math.pi/2+i*math.pi/5),y+r*(1 if i%2==0 else .43)*math.sin(-math.pi/2+i*math.pi/5))for i in range(10)]
 poly(d,pts,c)
def flower(d,x,y,scale=1):
 s=scale
 line(d,[(x,y+20*s),(x,y+125*s)],green,max(4,int(9*s)))
 for sign in [-1,1]:
  poly(d,[(x,y+85*s),(x+sign*51*s,y+59*s),(x+sign*48*s,y+90*s),(x,y+106*s)],green)
 for i in range(5):
  a=2*math.pi*i/5-math.pi/2;circle(d,x+27*s*math.cos(a),y+27*s*math.sin(a),21*s,red)
 circle(d,x,y,14*s,gold)
def bird(d,x,y):
 d.ellipse((x-60,y-26,x+55,y+42),fill=blue,outline=ink,width=4)
 circle(d,x+42,y-34,26,blue);poly(d,[(x+67,y-41),(x+94,y-26),(x+65,y-18)],gold)
 poly(d,[(x-55,y-2),(x-95,y-36),(x-72,y+20)],blue)
 d.ellipse((x-36,y-7,x+23,y+23),fill='#9ecde9',outline=ink,width=3)
 circle(d,x+50,y-40,4,ink)
def stripes(d,x,y,r,orientation='vertical',shape='square'):
 if shape=='square':
  rect(d,(x-r,y-r,x+r,y+r),lightgreen)
  for p in [-r/2,0,r/2]:
   if orientation=='vertical':line(d,[(x+p,y-r+4),(x+p,y+r-4)],ink,4)
   else:line(d,[(x-r+4,y+p),(x+r-4,y+p)],ink,4)
 else:
  circle(d,x,y,r,'#d1e8fa')
  for p in [-r*.55,0,r*.55]:
   length=math.sqrt(r*r-p*p)-4
   line(d,[(x-length,y+p),(x+length,y+p)],ink,4)
def dots(d,x,y,r):
 circle(d,x,y,r,'#deeefa')
 for dx,dy in [(0,0),(-.45,-.45),(.45,-.45),(-.45,.45),(.45,.45)]:
  circle(d,x+dx*r,y+dy*r,max(4,r*.105),navy)
def basic(n,k):
 im=Image.new('RGB',(380,270),bg);d=ImageDraw.Draw(im)
 if n==20:
  if k=='P':
   d.rectangle((23,23,357,247),fill='#d9eafb',outline=ink,width=4)
   for x,y in [(70,68),(310,210)]:circle(d,x,y,18,blue)
  else:
   d.rounded_rectangle((23,23,357,247),radius=43,fill='#f7ddc3',outline=ink,width=4)
   for x,y in [(70,68),(310,210),(310,68)]:circle(d,x,y,18,green)
  star(d,190,135,50)
 elif n==43:
  if k=='R':
   stripes(d,272,135,60);circle(d,92,85,29,blue);circle(d,92,187,29,blue)
  else:
   stripes(d,100,135,60,'horizontal' if k=='S' else 'vertical')
   circle(d,278,87 if k!='P' else 135,29,blue)
   if k!='P':circle(d,278,187,29,blue)
 elif n==52:
  flower(d,126,110,.91);circle(d,202 if k=='Awal' else 305,72,32,gold)
 elif n==82:
  bird(d,190,133);y=149 if k=='Awal' else 216
  line(d,[(63,y),(318,y)],'#754d3c',15)
  line(d,[(270,y),(303,y-19)],'#754d3c',6)
 elif n==96:
  if k=='S':dots(d,195,135,48)
  else:stripes(d,195,135,48,shape='circle')
  tri(d,195,39,19,red)
  tri(d,282 if k=='R' else 195,231,19,red)
  x=300 if k=='P' else 76;rect(d,(x-25,110,x+25,160),green)
 else:raise ValueError(n)
 return im
files={};records={}
def save(n,im,ans,desc):
 name=f'revisi-cerita-{n:03}.png';p=out/name;b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue()
 if p.exists():assert p.read_bytes()==data,name
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();records[str(n)]=dict(file=name,description=desc,answer=ans)
def single(n,title,ans,desc):
 im=Image.new('RGB',(780,430),'#edf4f8');d=ImageDraw.Draw(im);d.text((27,21),title,font=ImageFont.truetype(font,32),fill=ink)
 d.rounded_rectangle((25,82,755,405),radius=16,fill=bg,outline='#adc0cd',width=3)
 if n==4:flower(d,390,188,1.39)
 elif n==8:
  line(d,[(230,126),(230,361)],blue,11)
  line(d,[(525+48*math.sin(y/37),y)for y in range(125,362,3)],blue,11)
 elif n==12:dots(d,231,245,98);stripes(d,549,245,98,'horizontal')
 elif n==16:
  d.pieslice((247,125,533,411),180,360,fill=red,outline=ink,width=4)
  line(d,[(390,125),(390,337),(411,358),(433,341)],ink,9)
  for x,y in [(155,143),(205,108),(577,115),(615,198),(169,250),(575,284)]:line(d,[(x,y),(x-15,y+42)],blue,8)
 elif n==25:
  for x,r in [(187,39),(376,64),(593,89)]:circle(d,x,248,r,blue)
 elif n==29:
  tri(d,390,158,57,red);rect(d,(327,242,453,368),blue)
 elif n==34:
  circle(d,132,245,48,blue);tri(d,307,245,42,red);rect(d,(436,198,530,292),green);circle(d,650,245,48,gold)
 else:raise ValueError(n)
 save(n,im,ans,desc)
def card(n,title,labels,ans,desc):
 cols=2;rows=math.ceil(len(labels)/cols);top=86
 im=Image.new('RGB',(1000,top+rows*340),'#edf4f8');d=ImageDraw.Draw(im);d.text((28,20),title,font=ImageFont.truetype(font,32),fill=ink)
 for i,k in enumerate(labels):
  cw=467;x=25+i%cols*(cw+15);y=top-5+i//cols*340
  d.rounded_rectangle((x,y,x+cw,y+323),radius=14,fill=white,outline='#a0b8c7',width=3);d.text((x+14,y+8),k,font=ImageFont.truetype(font,28),fill=ink)
  pic=basic(n,k);pic.thumbnail((cw-16,266),Image.LANCZOS);im.paste(pic,(x+(cw-pic.width)//2,y+48))
 save(n,im,ans,desc)
single(4,'Warna pada karya','“Kelopaknya merah, daunnya hijau.”','Kelopak merah dan daun hijau.')
single(8,'Garis pada karya','“Ada garis tegak di sebelah kiri dan garis bergelombang di kanan.”','Garis tegak di kiri, garis bergelombang di kanan.')
single(12,'Dua bidang berpola','“Lingkaran berisi titik-titik, persegi memiliki garis-garis.”','Lingkaran bertitik dan persegi bergaris mendatar.')
single(16,'Satu gambar','Payung dan Tetes Hujan','Payung merah dan garis-garis biru hujan.')
card(20,'Bandingkan dua karya','PQ','bintang di tengah','P dan Q memiliki bintang di tengah; latar, bentuk bingkai dan jumlah lingkaran berbeda.')
single(25,'Bentuk dan ukuran','“Ada tiga lingkaran dengan ukuran berbeda.”','Tiga lingkaran biru dengan ukuran berbeda.')
single(29,'Letak dua bentuk','“Segitiga berada di atas persegi.”','Segitiga merah di atas persegi biru.')
single(34,'Susunan dari kiri ke kanan','“Lingkaran biru, segitiga merah, persegi hijau, lalu lingkaran kuning.”','Lingkaran biru, segitiga merah, persegi hijau, lingkaran kuning.')
card(43,'Empat susunan','PQRS','Q','P satu lingkaran; Q kotak bergaris tegak di kiri dan dua lingkaran kanan; R letak terbalik; S kotak garis mendatar.')
card(52,'Cerita perubahan karya',['Awal','Revisi'],'“Aku memindahkan matahari lebih jauh dari bunga; bentuk dan warna bunga tetap sama.”','Bunga tetap, matahari berpindah ke kanan menjauh setelah revisi.')
card(82,'Karya awal dan revisi',['Awal','Revisi'],'“Burung tetap biru di tengah; ranting dipindahkan ke bawah sehingga bentuk burung lebih utuh.”','Burung biru tetap, ranting menutupi sebagian burung pada awal lalu pindah ke bawah.')
card(96,'Empat rancangan hiasan','PQRS','Q','Q lingkaran bergaris tengah, segitiga merah di atas dan bawah, persegi hijau kiri; P persegi kanan, R segitiga bawah bergeser, S titik bukan garis.')
assert len(records)==12
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='55',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original artwork-description diagrams',cards=records),ensure_ascii=False,indent=2)+'\n')
for j,ns in enumerate([[4,8,12,16],[20,25,29,34],[43,52,82,96]]):
 sheet=Image.new('RGB',(1200,1060),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns):
  a=Image.open(out/records[str(n)]['file']);a.thumbnail((590,505));x=i%2*600;y=i//2*530;sheet.paste(a,(x+(600-a.width)//2,y+19));sd.text((x+10,y+3),str(n),fill='black')
 sheet.save(S/f'kontak-{j+1}.png')
print(len(records))
