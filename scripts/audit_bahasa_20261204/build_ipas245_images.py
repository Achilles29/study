"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-245';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/ipas/05-energi-cahaya-dan-bunyi-sekitar'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'ipas3-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-ipas3-energi-{n:03}-v{2 if n in {7,49} else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
def note(n,title,t,desc,color='white',h=510):
 im,d=base(title,h);rr(d,(135,105,965,h-65),color,22);label(d,550,(h+40)//2,t,35);save(n,im,desc)
def table(n,title,rows,desc,w=1250,z=29):
 h=155+len(rows)*85
 im,d=base(title,h,w)
 cell=(w-100)/len(rows[0])
 for r,row in enumerate(rows):
  for c,t in enumerate(row):
   x=50+c*cell;y=100+r*85
   d.rectangle((x,y,x+cell,y+85),fill=blue if r==0 else 'white',outline=ink,width=3)
   label(d,x+cell/2,y+42,t,z)
 save(n,im,desc)
def arrow(d,a,b,c=ink,width=5):
 d.line((*a,*b),fill=c,width=width);ang=math.atan2(b[1]-a[1],b[0]-a[0])
 d.polygon([b,(b[0]-20*math.cos(ang-.48),b[1]-20*math.sin(ang-.48)),(b[0]-20*math.cos(ang+.48),b[1]-20*math.sin(ang+.48))],fill=c)
def node(d,x,y,t,c=blue,w=260,h=90):
 rr(d,(x-w/2,y-h/2,x+w/2,y+h/2),c,14);label(d,x,y,t,29)
im,d=base('Bagian senter pada kartu',500)
rr(d,(145,165,516,325),'#c9dbe3',20);d.rectangle((516,190,553,300),fill='#8fa1aa',outline=ink,width=3);label(d,330,245,'Baterai',34)
rr(d,(690,167,930,330),warm,18);d.ellipse((753,175,867,280),fill='#f9de8b',outline=ink,width=3);d.rectangle((785,278,835,312),fill='#a3afb5',outline=ink,width=3)
label(d,810,385,'Lampu kecil',30)
save(7,im,'Battery and light bulb as conceptual component icons; no wiring.')
im,d=base('Tiga posisi dalam animasi',530,1350)
for i,(k,t)in enumerate([(-50,'Atas'),(0,'Tengah'),(50,'Bawah')]):
 x=70+i*445;y=269
 d.rectangle((x,y-25,x+80,y+35),fill='#b4bfc5',outline=ink,width=3)
 d.line((x+75,y,x+195,y+k*.4,x+310,y+k),fill='#4d92af',width=16)
 d.line((x+80,y,x+335,y),fill='#bec7ca',width=2)
 label(d,x+175,430,t,30)
save(15,im,'Three illustrated positions of an animated ruler end, above/middle/below; no manipulation procedure.')
im,d=base('Model cahaya dan kartu',500,1280)
node(d,170,260,'Lampu',warm,250)
d.rectangle((590,150,640,365),fill='#8796a4',outline=ink,width=3);label(d,615,405,'Kartu buram',27)
d.rectangle((1060,142,1090,375),fill='#d9dce1',outline=ink,width=3);label(d,1075,405,'Layar',27)
arrow(d,(295,260),(583,260),'#be8d33')
save(24,im,'Conceptual lamp arrow ends at opaque card; screen beyond card.')
im,d=base('Dua panel pertunjukan boneka',575,1280)
for i,t in enumerate(['P','Q']):
 x=40+i*640
 rr(d,(x,116,x+600,487),'white',18);label(d,x+300,151,t,32)
 # screen icon with shadow in P, Q blank
 d.rectangle((x+300,210,x+552,405),fill='#e9e3d1',outline=ink,width=3)
 if i==0:
  d.ellipse((x+388,242,x+465,310),fill='#7a848b');d.rectangle((x+400,300,x+454,376),fill='#7a848b')
 # simple arrow labeled light, avoids real setup
 arrow(d,(x+65,305),(x+275,305),'#c59a4f')
 label(d,x+158,350,'Cahaya',25)
 label(d,x+426,444,'Bayangan tampak' if i==0 else 'Tanpa bayangan',25)
save(35,im,'Model P visible puppet shadow on screen; Q no shadow; conceptual panels.')
im,d=base('Daerah P pada diagram',500)
arrow(d,(110,228),(465,228),'#bb8833');label(d,275,174,'Cahaya',30)
d.rectangle((490,131,570,344),fill='#647886',outline=ink,width=3)
rr(d,(610,145,1000,337),'#bac1c5',20);label(d,805,242,'P',45)
label(d,530,402,'Benda buram',27)
save(49,im,'Arrow from left stopped by opaque object; P marked region beyond in concept diagram.')
im,d=base('Contoh pantulan pada bagan',575,1250)
node(d,205,350,'Lampu',warm);node(d,625,155,'Cermin',blue);node(d,1045,350,'Kartu',green)
arrow(d,(345,324),(490,185),'#b99a3b');arrow(d,(760,185),(905,324),'#b99a3b')
save(53,im,'Conceptual arrows lamp→mirror→card, not physical arrangement or angles.')
im,d=base('Tiga kartu lintasan gambar',570,1380)
for i,t in enumerate('ABC'):
 x=40+i*450
 rr(d,(x,110,x+420,465),'white',16);label(d,x+210,145,t,36)
 a=(x+70,300);b=(x+350,300)
 if t=='A':d.line((*a,*b),fill='#c19b40',width=8)
 if t=='B':d.line((*a,x+150,235,x+240,340,*b),fill='#c19b40',width=8)
 if t=='C':
  pts=[(x+70+i*2.8,300-85*math.sin(math.pi*i/100))for i in range(101)]
  d.line(pts,fill='#c19b40',width=8)
 for xx,yy in [a,b]:d.ellipse((xx-10,yy-10,xx+10,yy+10),fill=ink)
 label(d,a[0],360,'P',27);label(d,b[0],360,'Q',27)
save(62,im,'A straight drawn segment P-Q; B bent; C curved, no optical apparatus.')
table(64,'Empat kartu pengamatan model',[('Kode','Warna wadah','Pencahayaan'),('P','Biru','Terang'),('Q','Putih','Terang'),('R','Biru','Teduh'),('S','Putih','Teduh')],'Pairs P/Q same terang, R/S same teduh.')
def grid(d,x,y,cols,rows,filled,sz=46):
 for r in range(rows):
  for c in range(cols):
   xx=x+c*sz;yy=y+r*sz;d.rectangle((xx,yy,xx+sz,yy+sz),fill='#6c7a86' if (r,c) in filled else 'white',outline=ink,width=2)
im,d=base('Lebar daerah pada tiga gambar',470,1350)
for i,(t,n)in enumerate([('P',6),('Q',4),('R',5)]):
 x=75+i*450
 grid(d,x,190,7,2,{(r,c)for r in range(2)for c in range(n)},44);label(d,x+154,348,t,34)
save(69,im,'P shadow width6 cells, Q4, R5; identical grid scales.')
table(78,'Jumlah getaran dalam model',[('Kode','Getaran','Jumlah selang'),('P','6','1'),('Q','6','2'),('R','8','1'),('S','8','2')],'P6/1,Q6/2,R8/1,S8/2 equal interval length.')
table(85,'Tiga animasi nada',[('Kode','Getaran','Simpangan'),('P','5','Kecil'),('Q','8','Kecil'),('R','8','Besar')],'P5 small, Q8 small, R8 large; same observation duration.')
im,d=base('Luas tiga daerah pada kartu',510,1330)
for i,(t,n)in enumerate([('P',9),('Q',6),('R',3)]):
 x=147+i*443
 grid(d,x,150,3,3,{(r,c)for r in range(3)for c in range(3)if r*3+c<n},65);label(d,x+97,410,t,34)
save(86,im,'P9 filled cells, Q6, R3.')
im,d=base('Cap simbol pada dua kartu',550,1440)
for i,(t,cells)in enumerate([('A',{1,2,3}),('B',{3,4})]):
 y=145+i*185;label(d,86,y+55,t,37)
 for k in range(1,7):
  x=185+(k-1)*198
  d.rectangle((x,y,x+165,y+113),fill=warm if k in cells else 'white',outline=ink,width=3);label(d,x+82,y+93,str(k),26)
  if k in cells:
   d.ellipse((x+61,y+13,x+104,y+55),fill='#e0b44b',outline=ink,width=2);d.line((x+70,y+57,x+95,y+57),fill=ink,width=5)
save(91,im,'A stamps1,2,3; B stamps3,4; six same-number paper cells.')
im,d=base('Dua jalur konsep',565,1510)
for i,(t,ls)in enumerate([('P',['Sumber','Listrik','?','Cahaya']),('Q',['Sumber','Listrik','Kipas','Gerak'])]):
 y=177+i*220;label(d,90,y,t,37)
 xs=[300,650,1000,1350]
 for x,txt in zip(xs,ls):node(d,x,y,txt,w=235,c=warm if txt=='?' else blue)
 for a,b in zip(xs,xs[1:]):arrow(d,(a+118,y),(b-118,y))
save(96,im,'P source-electricity-missing-cahaya; Q source-electricity-kipas-gerak.')
table(100,'Tiga model alat belajar',[('Model','Tampilan','Bunyi','Durasi'),('P','8','3','5'),('Q','6','5','7'),('R','7','4','6')],'Scores P8/3/5, Q6/5/7, R7/4/6; table contains fictional scores.')
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'ipas3-05.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='245',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='245',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,5*225),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,204));x=(i%3)*400;y=(i//3)*225;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+215,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
