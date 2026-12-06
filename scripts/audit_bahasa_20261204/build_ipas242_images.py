"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-242';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/ipas/02-ciri-makhluk-hidup-dan-kebutuhan'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'ipas3-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-ipas3-hidup-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
def fish(d,x,y,s=1,c='#e3ad51'):
 d.ellipse((x-100*s,y-53*s,x+100*s,y+53*s),fill=c,outline=ink,width=3)
 d.polygon([(x+90*s,y),(x+160*s,y-60*s),(x+160*s,y+60*s)],fill=c,outline=ink,width=3)
 d.ellipse((x-70*s,y-20*s,x-55*s,y-5*s),fill=ink)
 d.arc((x-40*s,y-40*s,x+25*s,y+40*s),-70,70,fill=ink,width=3)
def cat(d,x,y,s=1,c='#d2a269'):
 d.ellipse((x-65*s,y-55*s,x+65*s,y+90*s),fill=c,outline=ink,width=3)
 d.polygon([(x-61*s,y-38*s),(x-63*s,y-105*s),(x-19*s,y-53*s)],fill=c,outline=ink,width=3)
 d.polygon([(x+61*s,y-38*s),(x+63*s,y-105*s),(x+19*s,y-53*s)],fill=c,outline=ink,width=3)
 for dx in [-24,24]:d.ellipse((x+(dx-5)*s,y-11*s,x+(dx+5)*s,y-1*s),fill=ink)
 d.polygon([(x-6*s,y+12*s),(x+6*s,y+12*s),(x,y+21*s)],fill=ink)
def plant(d,x,y,s=1):
 d.line((x,y+70*s,x,y-76*s),fill='#438251',width=max(2,int(7*s)))
 for j,dx in enumerate([-1,1,-1,1]):
  yy=y-62*s+j*32*s;xx=x+dx*65*s;d.ellipse((min(xx,x),yy-13*s,max(xx,x),yy+13*s),fill='#76a96d',outline=ink,width=2)
 d.polygon([(x-45*s,y+65*s),(x+45*s,y+65*s),(x+31*s,y+116*s),(x-31*s,y+116*s)],fill=warm,outline=ink,width=3)
im,d=base('Ikan mas',480)
d.rounded_rectangle((130,104,970,410),radius=32,fill='#a9dbf0',outline=ink,width=4)
fish(d,375,248,1);fish(d,690,278,.76,'#e68d72')
save(4,im,'Two goldfish illustrated in water; no care conditions or apparatus.')
im,d=base('Induk dan anak kucing',470)
cat(d,330,246,1.45);cat(d,640,310,.8,'#ebd5aa');cat(d,815,310,.8,'#b9ac9c')
save(12,im,'Mother cat and two smaller kittens.')
im,d=base('Tahap awal tumbuhan',520)
for x,i,t in [(220,0,'Biji'),(550,1,'Akar kecil'),(880,2,'Kecambah')]:
 d.ellipse((x-52,255,x+52,322),fill='#c7a368',outline=ink,width=3)
 if i>=1:d.line((x,311,x-9,358,x+9,390),fill='#897551',width=8)
 if i==2:
  d.line((x,263,x,151),fill='#47814d',width=7)
  d.ellipse((x-72,124,x,167),fill='#79b572',outline=ink,width=2);d.ellipse((x,123,x+72,168),fill='#79b572',outline=ink,width=2)
 label(d,x,466,t,29)
for x in [385,715]:label(d,x,282,'→',48)
save(18,im,'Seed, emerging root, seedling; conceptual sequence without cultivation instructions.')
im,d=base('Dua catatan tinggi',500)
for x,num,t,height in [(310,110,'Catatan 1',275),(790,116,'Catatan 2',290)]:
 bottom=405;top=bottom-height
 d.ellipse((x-42,top,x+42,top+84),fill='#f1d4b7',outline=ink,width=3)
 d.rectangle((x-45,top+84,x+45,bottom-74),fill=blue,outline=ink,width=3)
 for dx in [-23,23]:d.line((x+dx,bottom-74,x+dx,bottom),fill=ink,width=22)
 d.line((x+62,top,x+160,top),fill=ink,width=4);d.line((x+130,top,x+130,bottom),fill=ink,width=3)
 label(d,x+197,top+28,str(num)+' cm',27)
 label(d,x,456,t,27)
save(22,im,'Same child illustration; heights 110 and116 cm, not personal data.')
im,d=base('Empat objek',530,1200)
for x,t in [(155,'Daun mati'),(450,'Pohon hidup'),(750,'Kerikil'),(1045,'Kucing tidur')]:
 if t=='Daun mati':
  d.ellipse((x-80,185,x+80,285),fill='#bb956a',outline=ink,width=3);d.line((x-60,272,x+54,201),fill=ink,width=4)
 elif t=='Pohon hidup':
  d.rectangle((x-16,195,x+16,344),fill='#9c7547',outline=ink,width=2);d.ellipse((x-104,115,x+104,266),fill='#82b47a',outline=ink,width=3)
 elif t=='Kerikil':d.ellipse((x-92,225,x+92,330),fill='#a3adb2',outline=ink,width=3)
 else:
  d.ellipse((x-95,245,x+95,338),fill='#d5b78d',outline=ink,width=3);cat(d,x-46,247,.65)
  label(d,x+78,181,'Z z',24)
 label(d,x,439,t,26)
save(27,im,'Dead leaf, living tree, pebble and sleeping cat.')
def butterfly(d,x,y,s=1):
 for dx in [-1,1]:
  a=x+dx*95*s
  d.ellipse((min(a,x),y-83*s,max(a,x),y+21*s),fill='#e8b878',outline=ink,width=3)
  d.ellipse((min(a,x),y-3*s,max(a,x),y+81*s),fill='#79b5cc',outline=ink,width=3)
 d.ellipse((x-11*s,y-75*s,x+11*s,y+80*s),fill=ink)
im,d=base('Tiga tahap daur hidup',480)
for i in range(5):
 x=125+i*47;d.ellipse((x,220,x+67,281),fill='#8fbd76',outline=ink,width=3)
d.ellipse((534,160,594,312),fill='#8dba75',outline=ink,width=3);d.line((564,126,564,160),fill=ink,width=4)
butterfly(d,880,235,1.06)
for x,t in [(220,'Ulat'),(564,'Kepompong'),(880,'Kupu-kupu')]:label(d,x,416,t,29)
for x in [412,720]:label(d,x,240,'→',47)
save(41,im,'Caterpillar, chrysalis and adult butterfly.')
table(62,'Sepuluh kartu',[('Kelompok','Jumlah'),('Hewan hidup','4'),('Tumbuhan hidup','3'),('Benda buatan','2'),('Daun yang sudah mati','1')],'4 animals,3 plants,2 artificial,1 dead leaf.')
im,d=base('Biji sampai tumbuhan muda',545,1240)
d.ellipse((106,170,348,357),fill=warm,outline=ink,width=4);d.ellipse((145,204,309,329),fill='#e8cf92',outline=ink,width=3);d.arc((205,239,262,307),0,270,fill='#537e4d',width=9)
label(d,227,394,'Biji dengan\ncadangan makanan',28)
d.ellipse((574,254,676,325),fill=warm,outline=ink,width=3);d.line((625,324,606,380),fill='#8f7557',width=7);d.line((625,255,625,173),fill='#438251',width=7);d.ellipse((570,150,625,183),fill='#6eac6a',outline=ink,width=2)
label(d,625,448,'Kecambah',29)
plant(d,1020,252,1.15);label(d,1020,449,'Tumbuhan berdaun',28)
for x in [425,817]:label(d,x,267,'→',48)
save(71,im,'Conceptual seed/cadangan, seedling and leafy plant stages.')
table(79,'Empat kartu satwa',[('Kode','Satwa','Habitat','Alat napas'),('P','Ikan laut','Laut','Insang'),('Q','Ikan tawar','Air tawar','Insang'),('R','Lumba-lumba','Laut','Paru-paru'),('S','Kucing','Darat','Paru-paru')],'P and Q gills, P/R marine, S terrestrial.',1400,27)
im,d=base('Berudu dan katak dewasa',520)
d.rounded_rectangle((75,115,510,379),radius=20,fill='#b4dfed',outline=ink,width=3)
for x,y in [(205,203),(350,288)]:
 d.ellipse((x-36,y-27,x+36,y+27),fill='#6c8b68',outline=ink,width=3);d.line((x+30,y,x+100,y+35,x+122,y+10),fill='#6c8b68',width=12)
d.rounded_rectangle((590,115,1025,379),radius=20,fill='#d8ecd2',outline=ink,width=3)
d.ellipse((695,285,993,354),fill='#b4dfed',outline=ink,width=3)
d.ellipse((720,201,879,307),fill='#74a96e',outline=ink,width=3)
for x in [756,843]:
 d.ellipse((x-26,170,x+26,222),fill='#74a96e',outline=ink,width=3);d.ellipse((x-10,184,x+10,204),fill=ink)
label(d,292,440,'Berudu: air',29);label(d,808,440,'Katak: darat lembap dan air',25)
save(80,im,'Conceptual lifecycle habitat categories, without husbandry detail.')
table(85,'Catatan tinggi (cm)',[('Tumbuhan rekaan','Awal','Akhir'),('P','12','16'),('Q','20','22')],'P12→16 Q20→22 equal observation interval.')
im,d=base('Dua daftar dari 15 kartu',550,1200)
for x,t,c,num in [(150,'Daun baru',blue,'8 kartu'),(760,'Bunga',warm,'6 kartu')]:
 rr(d,(x,135,x+290,375),c,20);label(d,x+145,194,t,30);label(d,x+145,292,num,39)
rr(d,(464,240,736,373),green,18);label(d,600,305,'3 kartu\ndi kedua daftar',26)
d.line((440,308,464,308),fill=ink,width=4);d.line((736,308,760,308),fill=ink,width=4)
label(d,600,477,'Jumlah seluruh kartu: 15',30)
save(92,im,'Separate totals8 and6 plus shared3; whole15.')
table(98,'Empat kartu gerak',[('Kode','Satwa','Gerak pada gambar'),('P','Kupu-kupu','Terbang'),('Q','Ikan','Berenang'),('R','Penguin','Berenang'),('S','Pipit','Terbang')],'P butterfly fly, Q fish swim, R penguin swim, S sparrow fly.')
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'ipas3-02.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='242',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='242',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,5*225),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,204));x=(i%3)*400;y=(i//3)*225;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+215,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
