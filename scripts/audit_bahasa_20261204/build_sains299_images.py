"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-299';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/03-siklus-hidup-dan-variasi'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'sains3-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sains3-daur-{n:03}-v{2 if n==23 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def icon(d,cx,cy,stage,k=1):
 def box(x,y,w,h):return (cx+x*k,cy+y*k,cx+(x+w)*k,cy+(y+h)*k)
 if stage=='Telur':
  d.ellipse(box(-68,-40,136,80),fill=green,outline=ink,width=3)
  for x,y in [(-43,-18),(-6,5),(26,-21)]:d.ellipse(box(x,y,21,25),fill=warm,outline=ink,width=2)
 elif stage=='Ulat':
  for i in range(5):d.ellipse(box(-82+31*i,-25-(i%2)*10,42,48),fill='#8cb979',outline=ink,width=2)
  d.ellipse(box(66,-32,34,42),fill=green,outline=ink,width=3);d.ellipse(box(83,-22,7,7),fill=ink)
 elif stage=='Pupa':
  d.line((cx,cy-85*k,cx,cy-62*k),fill=ink,width=4);d.ellipse(box(-35,-61,70,123),fill='#b6ac68',outline=ink,width=3)
  for yy in [-25,-5,15]:d.arc(box(-31,yy-14,62,37),0,180,fill=ink,width=2)
 elif stage=='Dewasa':
  for x,y in [(-98,-70),(2,-70),(-82,5),(2,5)]:
   d.ellipse(box(x,y,96 if y<0 else 80,80 if y<0 else 56),fill='#f2aa62',outline=ink,width=3)
  d.ellipse(box(-12,-45,24,98),fill=ink)
  d.line((cx,cy-35*k,cx-24*k,cy-70*k),fill=ink,width=3);d.line((cx,cy-35*k,cx+24*k,cy-70*k),fill=ink,width=3)
 elif stage=='Berudu':
  d.ellipse(box(-52,-35,73,70),fill='#7fad91',outline=ink,width=3)
  d.polygon([(cx+8*k,cy-10*k),(cx+100*k,cy-34*k),(cx+62*k,cy+14*k),(cx+12*k,cy+24*k)],fill='#7fad91',outline=ink)
  d.ellipse(box(-37,-15,11,11),fill=ink)
 elif stage=='Katak muda':
  d.ellipse(box(-57,-39,114,78),fill='#9cc47d',outline=ink,width=3)
  d.ellipse(box(-50,-56,30,30),fill='#9cc47d',outline=ink,width=2);d.ellipse(box(20,-56,30,30),fill='#9cc47d',outline=ink,width=2)
  for x in [-36,36]:d.ellipse(box(x-5,-47,10,10),fill=ink)
  for x in [-68,32]:d.ellipse(box(x,15,40,30),fill='#9cc47d',outline=ink,width=2)
  d.line((cx+35*k,cy+15*k,cx+85*k,cy+45*k),fill=ink,width=4)
im,d=base('Empat ilustrasi tahap kupu-kupu',500,1320)
for i,st in enumerate(['Pupa','Telur','Dewasa','Ulat']):
 x=45+i*315;rr(d,(x,105,x+285,430),blue);icon(d,x+142,245,st,.95);label(d,x+142,380,st,31)
save(2,im,'Four shuffled original drawings with stage labels, not the ordered answer.')
im,d=base('Tiga bentuk dalam daur katak kolam',480,1230)
for i,st in enumerate(['Telur','Berudu','Katak muda']):
 x=50+i*400;rr(d,(x,110,x+325,410),blue)
 if i==0:
  for dx,dy in [(-43,-30),(0,-35),(43,-24),(-23,15),(24,18)]:
   cx=x+160+dx;cy=245+dy;d.ellipse((cx-25,cy-25,cx+25,cy+25),fill='#c6e7ee',outline=ink,width=2);d.ellipse((cx-9,cy-9,cx+9,cy+9),fill='#3c413b')
 else:icon(d,x+158,245,st,1.25)
 label(d,x+162,365,['Telur','?','Katak muda'][i],29)
 if i<2:
  d.line((x+332,260,x+390,260),fill=ink,width=5);d.polygon([(x+390,260),(x+376,249),(x+376,271)],fill=ink)
save(23,im,'Three simplified stages, middle aquatic larva unlabeled.')
im,d=base('Jumlah pada awal animasi',580,1340)
for i,(st,n) in enumerate([('Telur',6),('Ulat',4),('Pupa',2),('Dewasa',0)]):
 x=45+i*325;rr(d,(x,100,x+280,485),blue);icon(d,x+140,245,st,.85);label(d,x+140,150,st,28);label(d,x+140,414,str(n)+' individu',34)
save(61,im,'Initial 6 eggs, 4 larvae, 2 pupae, 0 adults; no final counts.')
im,d=base('Pertambahan tinggi (data rekaan)',620,1280)
rows=[['Kondisi air','Cahaya kurang','Cahaya cukup'],['Cukup','3 cm','6 cm'],['Kurang','1 cm','2 cm']]
for j,row in enumerate(rows):
 for i,v in enumerate(row):
  x=48+393*i;y=115+145*j;d.rectangle((x,y,x+393,y+145),fill=blue if j==0 else 'white',outline=ink,width=3);label(d,x+196,y+72,v,27)
save(64,im,'Four hypothetical observations, no derived differences.')
assert set(map(int,cards))=={2,23,61,64}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='299',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='299',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,650),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,290));x=(i%2)*700;y=(i//2)*325;sheet.paste(im,(x+(700-im.width)//2,y));label(ImageDraw.Draw(sheet),x+350,y+310,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
