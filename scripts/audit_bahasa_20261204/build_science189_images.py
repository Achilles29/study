"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-189';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sains-olimpiade-ipa/05-cahaya-dan-bayangan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'science2-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sains2-cahaya-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)



import math
def symbol(d,x,y,k):
 if k=='sun':
  for i in range(12):
   a=i*math.pi/6;d.line((x+64*math.cos(a),y+64*math.sin(a),x+85*math.cos(a),y+85*math.sin(a)),fill='#dc962f',width=6)
  d.ellipse((x-53,y-53,x+53,y+53),fill='#f6bd4c',outline='#dc962f',width=4)
 elif k=='moon':
  d.ellipse((x-60,y-60,x+60,y+60),fill='#e3d7a6',outline='#9d916d',width=3)
  for dx,dy,r in [(-18,-18,11),(19,25,13),(25,-25,8)]:d.ellipse((x+dx-r,y+dy-r,x+dx+r,y+dy+r),fill='#c3b78a')
 elif k=='mirror':
  d.rounded_rectangle((x-54,y-70,x+54,y+70),radius=12,fill='#85a5b6',outline=ink,width=4)
  d.rounded_rectangle((x-43,y-58,x+43,y+58),radius=8,fill='#e3f3fc',outline='#acc7d2',width=2)
  d.line((x-25,y+35,x+27,y-27),fill='white',width=9)
 elif k=='book':
  d.rounded_rectangle((x-64,y-58,x+64,y+58),radius=7,fill='#8ba9df',outline=ink,width=3)
  d.line((x-48,y-42,x-48,y+42),fill='#536dba',width=6)
  d.rounded_rectangle((x-26,y-35,x+43,y+4),radius=5,fill='white')
  text(d,x+8,y-16,'Buku',19)
 elif k=='lamp':
  d.ellipse((x-45,y-68,x+45,y+22),fill='#ffe49d',outline='#b28a37',width=4)
  d.rounded_rectangle((x-24,y+10,x+24,y+48),radius=4,fill='#8c9caa',outline=ink,width=3)
  for yy in [20,30,40]:d.line((x-20,y+yy,x+20,y+yy),fill=ink,width=2)
  for a in [-math.pi/2,-math.pi/4,0,math.pi,math.pi*1.25]:
   d.line((x+60*math.cos(a),y-20+60*math.sin(a),x+73*math.cos(a),y-20+73*math.sin(a)),fill='#eebd62',width=4)
def panels(title,items):
 im,d=base(422,title);w=1060/len(items)
 for i,(k,name)in enumerate(items):
  x=int(50+(i+.5)*w);card(d,(int(x-w/2+7),91,int(x+w/2-7),387),'white')
  symbol(d,x,229,k);text(d,x,342,name,25)
 return im
save(9,panels('Empat contoh benda',[('sun','Matahari'),('moon','Bulan'),('mirror','Cermin'),('book','Buku')]),'Sun natural light source; moon, mirror and book reflect.')
im,d=base(470,'Bunga dan bayangan pada ilustrasi')
# two graphic elements with distinct labels; schematic, no rays, angles or distances
card(d,(55,95,565,420),'white');card(d,(595,95,1105,420),'white')
def flower(d,x,y,mono=False):
 col='#354b5c' if mono else '#f5bd60';stem='#354b5c' if mono else '#6e9a65'
 d.line((x,y+35,x,y+140),fill=stem,width=14)
 d.ellipse((x-70,y+77,x,y+115),fill=stem)
 for a in range(6):
  a=a*math.pi/3;cx=x+43*math.cos(a);cy=y+43*math.sin(a);d.ellipse((cx-31,cy-31,cx+31,cy+31),fill=col)
 d.ellipse((x-30,y-30,x+30,y+30),fill=stem if mono else '#cd8541')
flower(d,310,216);flower(d,850,216,True);text(d,310,380,'Bunga',28);text(d,850,380,'Siluet bayangan',28)
save(10,im,'Flower and separate shadow silhouette example, not setup or dimensions.')
save(18,panels('Tiga benda',[('mirror','Cermin'),('lamp','Lampu menyala'),('sun','Matahari')]),'Mirror reflector, lit lamp and sun emit light.')
im,d=base(510,'Keterangan sifat tiga bahan')
for i,(lab,desc) in enumerate([('P','Tulisan di baliknya jelas'),('Q','Tulisan di baliknya samar'),('R','Tidak tembus cahaya')]):
 y=105+i*120;card(d,(45,y,1115,y+95),blue);text(d,170,y+47,lab,33);text(d,680,y+47,desc,29)
save(27,im,'P clear Q translucent R opaque.')
save(32,panels('Tiga benda terang',[('moon','Bulan'),('sun','Matahari'),('lamp','Lampu menyala')]),'Sun and lit lamp emit; moon reflects.')
im,d=base(405,'Dua siluet daun')
for x,lab in [(310,'A'),(850,'B')]:
 card(d,(x-245,90,x+245,367),'white')
 d.polygon([(x-120,210),(x-70,163),(x-5,153),(x+120,210),(x+20,252),(x-70,256)],fill='#354b5c')
 text(d,x,318,lab,31)
save(46,im,'Two identically shaped pointed dark leaf silhouettes, colors not shown.')
im,d=base(405,'Dua garis luar pada gambar')
for x,lab in [(310,'I'),(850,'II')]:card(d,(x-245,90,x+245,367),'white');text(d,x,318,lab,31)
d.ellipse((240,140,380,280),outline=ink,width=8)
d.polygon([(850,140),(770,280),(930,280)],outline=ink,width=8)
save(58,im,'First circle outline, second triangle outline.')
save(61,panels('Pilihan benda',[('sun','Matahari'),('moon','Bulan'),('lamp','Lampu menyala'),('mirror','Cermin')]),'Moon natural non-source, lit lamp artificial source.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='189',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='189',cards=cards),ensure_ascii=False,indent=2)+'\n')
