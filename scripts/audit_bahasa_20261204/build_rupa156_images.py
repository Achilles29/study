"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-156';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-rupa/04-cetak-dan-kolase';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'rupa2-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-rupa2-kolase-{n:03}'+('-v2' if n==99 else '')+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
  y=156+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d












red='#c85151';yellow='#ebc35c';bcolor='#367ca6';leaf='#76ad76';greenline='#477348'
def shape(d,x,y,k,c=blue,r=32):
 if k=='circle':d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
 elif k=='triangle':d.polygon([(x,y-r),(x-r,y+r),(x+r,y+r)],fill=c,outline=ink,width=3)
 elif k=='square':d.rectangle((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
 elif k=='rect':d.rectangle((x-r*1.45,y-r*.7,x+r*1.45,y+r*.7),fill=c,outline=ink,width=3)
def leafshape(d,x,y,direction,r=56):
 s=1 if direction=='R' else -1
 pts=[(x+s*r,y),(x+s*r*.36,y-r*.54),(x-s*r*.25,y-r*.55),(x-s*r*.68,y-r*.20),(x-s*r*.78,y),(x-s*r*.68,y+r*.20),(x-s*r*.25,y+r*.55),(x+s*r*.36,y+r*.54)]
 d.polygon(pts,fill=leaf,outline=greenline,width=3)
 d.line((x-s*r,y,x+s*r*.7,y),fill=greenline,width=4)
def leafstrip(title,seq):
 im,d=base(340,title)
 w=1080/len(seq)
 for i,l in enumerate(seq):
  x=40+i*w;cx=x+w/2;card(d,(x,112,x+w-12,305),blue);text(d,cx,150,str(i+1),26)
  if l=='?':text(d,cx,237,'?',42)
  else:leafshape(d,cx,236,l,min(56,w*.34))
 return im,d
im,d=leafstrip('Pita cap daun',[ 'L','R','L','R','?','?'])
save(6,im,'leaf direction L R L R, 5&6 empty')
im,d=base(385,'Tiga badan rumah')
for i in range(3):
 x=40+i*373;cx=x+180
 d.rectangle((cx-110,180,cx+110,350),fill='#dcb78e',outline=ink,width=3)
 d.rectangle((cx-35,270,cx+35,350),fill='#c6945e',outline=ink,width=3)
 d.rectangle((cx-85,210,cx-40,255),fill='#9ac9df',outline=ink,width=3)
 # dashed roof outline
 for a,b in [((cx-125,180),(cx,72)),((cx,72),(cx+125,180))]:
  for k in range(0,10,2):
   d.line((a[0]+(b[0]-a[0])*k/10,a[1]+(b[1]-a[1])*k/10,a[0]+(b[0]-a[0])*(k+1)/10,a[1]+(b[1]-a[1])*(k+1)/10),fill='#718492',width=3)
save(9,im,'three rectangular house bodies, triangular roof outlines')
im,d=base(550,'Rancangan bunga lima kelopak')
import math
cx,cy=580,300
for i in range(5):
 ang=-math.pi/2+i*2*math.pi/5;x=cx+147*math.cos(ang);y=cy+147*math.sin(ang)
 if i in [0,1,2]:d.ellipse((x-65,y-65,x+65,y+65),fill='#d89db1',outline=ink,width=3)
 else:
  d.ellipse((x-65,y-65,x+65,y+65),fill='#f7f9fa',outline='#91a5b1',width=3);text(d,x,y,'?',38)
d.ellipse((cx-75,cy-75,cx+75,cy+75),fill=yellow,outline=ink,width=3)
save(14,im,'three colored petals, two unfilled placeholders, central circle')
im,d=base(470,'Atap dan pilihan keping')
d.rectangle((150,230,440,420),fill='#dcb78e',outline=ink,width=3)
d.polygon([(130,230),(295,90),(460,230)],outline=ink,width=4)
text(d,295,320,'Badan rumah',25)
for i,(lab,k)in enumerate([('P','triangle'),('Q','circle'),('R','square'),('S','rect')]):
 x=540+(i%2)*295;y=100+(i//2)*180;card(d,(x,y,x+270,y+160),blue);text(d,x+42,y+80,lab,30);shape(d,x+155,y+80,k,'#d7ad75',53)
save(24,im,'triangle roof outline P triangle Q circle R square S rectangle')
im,d=base(390,'Empat hasil cap titik')
for i,n in enumerate([3,3,2,3]):
 x=25+i*284;cx=x+132;card(d,(x,105,x+265,350),blue);text(d,cx,146,str(i+1),30)
 for dx,dy in [(-54,-20),(54,-20),(0,70)][:n]:
  d.ellipse((cx+dx-23,235+dy-23,cx+dx+23,235+dy+23),fill=bcolor,outline=ink,width=2)
save(31,im,'3,3,2,3 dots = 11; third lacks bottom dot')
im,d=base(390,'Garis pembagi pada satu persegi panjang')
d.rectangle((250,115,910,330),fill='#e2bf8b',outline=ink,width=4);d.line((580,115,580,330),fill='#486d80',width=5)
text(d,415,220,'Bagian kiri',30);text(d,745,220,'Bagian kanan',30)
save(38,im,'one rectangle divided vertically at midpoint')
im,d=base(365,'Hasil yang tampak setelah lima cap')
for i in range(4):
 x=60+i*270;cx=x+115;card(d,(x,110,x+230,325),blue);shape(d,cx,208,'circle',bcolor,65)
 text(d,cx,292,'Cap 1 dan 2' if i==0 else f'Cap {i+2}',22)
save(42,im,'first exact overlay caps1,2; three other distinct 3,4,5')
im,d=leafstrip('Lima cap daun',['L','R','L','L','R'])
save(50,im,'L R L L R, first mismatch4')
im,d=base(450,'Dua lingkaran sepusat')
d.rounded_rectangle((300,100,860,410),radius=16,fill='#8297a8',outline=ink,width=3)
shape(d,580,255,'circle','#ffffff',136);shape(d,580,255,'circle',red,85)
save(55,im,'small red circle centered on larger white, white ring visible')
im,d=base(490,'Tiga lapisan penutup')
for i,lab in enumerate(['Kiri','Tengah','Kanan']):text(d,465+i*250,110,lab,27)
for i,(lab,c,ps)in enumerate([('P',red,{0,1}),('Q',bcolor,{1,2}),('R',yellow,{0,2})]):
 y=150+i*105;card(d,(25,y,1135,y+95),blue);text(d,125,y+47,lab,32)
 for k in range(3):
  x=390+k*250;d.rectangle((x,y+13,x+150,y+82),fill=c if k in ps else bg,outline='#91a5b1',width=2)
  if k in ps:text(d,x+75,y+47,{red:'Merah',bcolor:'Biru',yellow:'Kuning'}[c],21,c='white' if c in (red,bcolor) else ink)
save(64,im,'P red left/mid; Q blue mid/right; R yellow left/right')
im,d=table('Hasil empat percobaan cap',['Lapisan cat','Cara menekan','Jejak'],[('Tipis','1','Jelas'),('Tipis','2','Jelas'),('Tebal','1','Kabur'),('Tebal','2','Kabur')],[240,600,970],27,28)
save(66,im,'thin two clear; thick two blurred')
im,d=base(540,'Dua cap pada petak dengan acuan sama')
for i,(lab,ps)in enumerate([('P',{(0,0),(1,1)}),('Q',{(0,0),(1,0),(0,1),(1,1)})]):
 x=55+i*575;card(d,(x,95,x+505,460),blue);text(d,x+252,140,lab,31)
 for row in range(2):
  for col in range(2):
   xx=x+115+col*145;yy=185+row*120;d.rectangle((xx,yy,xx+105,yy+105),fill=bg,outline=ink,width=3)
   if (col,row) in ps:shape(d,xx+52,yy+52,'circle',bcolor,26)
  # orientation marker explicit same layout
text(d,580,505,'Satu petak = satu posisi tanda pola',23)
save(70,im,'P diagonal pair, Q all four, intersection2 union4')
im,d=table('Empat catatan hasil uji',['Cat','Kertas','Jejak tertulis'],[('Tipis','Halus','Jelas'),('Tipis','Kasar','Jelas'),('Tebal','Halus','Jelas'),('Tebal','Kasar','Kabur')],[200,580,965],27,28)
save(76,im,'HH outcomes clear clear clear blurred in listed order')
im,d=table('Bidang yang cocok bagi tiap potongan',['Potongan','Posisi yang sesuai'],[('P','1 atau 2'),('Q','2 atau 3'),('R','3 atau 4'),('S','1 atau 4')],[300,870],27,28)
save(78,im,'P1/2 Q2/3 R3/4 S1/4')
im,d=base(380,'Sebagian motif pita masih tertutup')
for i in range(8):
 x=43+i*137;card(d,(x,110,x+118,305),blue);text(d,x+59,145,str(i+1),28)
 if i+1 in [2,5]:shape(d,x+59,231,'circle',bcolor,32)
 else:
  d.rounded_rectangle((x+9,180,x+109,286),radius=8,fill='#aebbc3',outline=ink,width=2);text(d,x+59,232,'?',34)
text(d,580,348,'Acuan cermin: lipatan di antara 4 dan 5',23)
save(79,im,'2 and5 have circles, other positions covered; exact four + mirror rule')
im,d=base(620,'Dua tampilan tahap kolase')
for i,lab in enumerate(['I','II']):
 x=25+i*575;card(d,(x,100,x+550,580),blue);text(d,x+275,140,lab,31)
 cy=395
 d.rectangle((x+75,cy-25,x+475,cy+25),fill=red,outline=ink,width=3)
 shape(d,x+275,cy if i==0 else 245,'circle',bcolor,83)
 if i==1:text(d,x+275,530,'Lingkaran diangkat',24)
save(99,im,'I circle covers red ribbon center; II circle separate and whole ribbon visible')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='156',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original cap, collage, opaque layer, visual symmetry and observation drawings.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
