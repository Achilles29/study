"""Original visual-art diagrams for class 3 object observation."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-267';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-rupa/03-warna-dan-suasana'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'rupa3-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-rupa3-warna-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
 d.polygon([b,(b[0]-47*math.cos(ang-.60),b[1]-47*math.sin(ang-.60)),(b[0]-47*math.cos(ang+.60),b[1]-47*math.sin(ang+.60))],fill=c)
def star(cx,cy,r,inner=None):
 return [(cx+(r if i%2==0 else (inner or r*.42))*math.cos(-math.pi/2+i*math.pi/5),cy+(r if i%2==0 else (inner or r*.42))*math.sin(-math.pi/2+i*math.pi/5))for i in range(10)]
def polygon(d,pts,c,ol=ink):
 d.polygon(pts,fill=c)
 if ol:d.line([*pts,pts[0]],fill=ol,width=4,joint='curve')
def tri(d,cx,cy,r,c):
 polygon(d,[(cx,cy-r),(cx-r,cy+r),(cx+r,cy+r)],c)
def card_grid(title,labels,w=1440,h=600):
 im,d=base(title,h,w);width=(w-60)/len(labels)
 for i,t in enumerate(labels):
  x=28+i*width;rr(d,(x,105,x+width-12,h-72),'white',14);label(d,x+(width-12)/2,h-42,t,30)
 return im,d,[(28+i*width+(width-12)/2)for i in range(len(labels))]
red='#cb454b';yellow='#f4d45d';bluecol='#3d79b5';green='#5c9967';orange='#ec9846'
im,d=base('Kartu model warna cat',560,1250)
for cx,c,t in [(220,red,'Merah'),(625,yellow,'Kuning'),(1030,'white','?')]:
 rr(d,(cx-130,125,cx+130,385),c,18);label(d,cx,445,t,35)
label(d,423,255,'+',60);label(d,829,255,'=',60)
save(2,im,'Red + yellow in traditional model, result blank.')
im,d=base('Dua contoh biru',570,1200)
for cx,c,t in [(320,'#214b87','P'),(880,'#8cbddf','Q')]:
 rr(d,(cx-215,125,cx+215,440),c,16);label(d,cx,492,t,32)
save(10,im,'Both blue and same rectangle size; P darker than Q.')
im,d=base('Dua latar tulisan',580,1300)
for cx,c,t in [(330,'#394963','P'),(970,'#e9e1b5','Q')]:
 rr(d,(cx-275,125,cx+275,440),c,14);label(d,cx,282,'TAMAN',75,'#f9e38c');label(d,cx,490,t,35)
save(28,im,'Same light yellow word. P dark background with clear contrast; Q light background barely distinct.')
table(32,'Catatan contoh biru',[('Sampel','Biru dasar','Putih tambahan'),('P','Sama','Sedikit'),('Q','Sama','Lebih banyak'),('R','Sama','Tidak ada')],'Biru base fixed; P some, Q more, R none.',1350,29)
im,d=base('Objek dan latar',595,1450)
for i,(tag,bgcol,fgcol,desc)in enumerate([('P','#315471','#abd3eb','Objek terang'),('Q','#abd3eb','#315471','Objek gelap'),('R','#6395bc','#6395bc','Nilai sama')]):
 cx=260+i*465
 d.rectangle((cx-205,120,cx+205,445),fill=bgcol,outline=ink,width=4)
 d.ellipse((cx-92,197,cx+92,381),fill=fgcol,outline='#233e4d' if tag=='R'else fgcol,width=3)
 label(d,cx,500,tag,34)
save(39,im,'P light blue circle on dark field, Q dark on light, R same fill with thin contour for localization.')
im,d=base('Dua susunan warna',610,1280)
for i,(a,b,t)in enumerate([(bluecol,yellow,'P'),(yellow,bluecol,'Q')]):
 cx=320+i*640;d.rectangle((cx-255,115,cx+255,480),fill=a,outline=ink,width=4);polygon(d,star(cx,296,120),b,None);label(d,cx,529,t,33)
save(44,im,'Same background/foreground shapes in swapped blue and yellow.')
im,d=base('Tiga kartu biru',560,1350)
for i,(c,t)in enumerate([('#244d82','A'),('#5489ba','B'),('#a2cce5','C')]):
 cx=250+425*i;rr(d,(cx-170,125,cx+170,410),c,15);label(d,cx,460,t,33)
save(63,im,'A dark, B medium, C light; no constructed final rows given.')
table(69,'Dua resep model',[('Resep','Kuning','Biru','Merah'),('P','2','1','0'),('Q','1','0','1')],'One P = 2 yellow +1 blue; one Q=1 yellow+1 red. Both used twice.',1320,30)
im,d=base('Petak warna 3 × 3',720,1100);x0=270;y0=130;cw=185
cols={'M':(red,'Merah'),'K':(yellow,'Kuning'),'B':(bluecol,'Biru')}
for j,r in enumerate(['MMB','BKK','KBM']):
 for i,t in enumerate(r):
  c,name=cols[t];d.rectangle((x0+i*cw,y0+j*cw,x0+(i+1)*cw,y0+(j+1)*cw),fill=c,outline=ink,width=4)
  label(d,x0+(i+.5)*cw,y0+(j+.5)*cw,name,29,'#1b3344'if t=='K'else 'white')
save(79,im,'Rows MMB/BKK/KBM, labels supplement hue.')
table(83,'Tiga resep model biru-putih',[('Resep','Biru','Putih'),('P','1','1'),('Q','2','2'),('R','3','3')],'All are 1:1 ratio.',1220,30)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'rupa3-03.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='267',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='267',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,math.ceil(len(cards)/3)*270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=(i%3)*400;y=(i//3)*270;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
