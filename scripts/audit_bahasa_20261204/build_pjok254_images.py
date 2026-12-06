"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-254';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/pjok/06-kebugaran-dan-denyut-nadi-awal'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'pjok3-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pjok3-nadi-{n:03}-v{2 if n==88 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
im,d=base('Empat organ tubuh',580,1440)
for i,t in enumerate(['Jantung','Paru-paru','Lambung','Ginjal']):
 x=30+i*355;rr(d,(x,115,x+325,500),'white',20);cx=x+162
 if i==0:
  d.ellipse((cx-75,210,cx+8,285),fill='#c86b76')
  d.ellipse((cx-8,210,cx+75,285),fill='#c86b76')
  d.polygon([(cx-75,251),(cx+75,251),(cx,355)],fill='#c86b76')
 elif i==1:
  d.ellipse((cx-100,215,cx-10,355),fill='#a5cce5',outline=ink,width=3);d.ellipse((cx+10,215,cx+100,355),fill='#a5cce5',outline=ink,width=3);d.line((cx,185,cx,246,cx-42,265),fill=ink,width=9);d.line((cx,246,cx+42,265),fill=ink,width=9)
 elif i==2:
  d.ellipse((cx-64,205,cx+92,351),fill=warm,outline=ink,width=3);d.rectangle((cx-25,172,cx+8,223),fill=warm,outline=ink,width=3);d.arc((cx-94,220,cx+10,365),80,280,fill=ink,width=6)
 else:
  d.ellipse((cx-90,218,cx-8,350),fill='#b68b9b',outline=ink,width=3);d.ellipse((cx+8,218,cx+90,350),fill='#b68b9b',outline=ink,width=3);d.ellipse((cx-29,265,cx,311),fill='white');d.ellipse((cx,265,cx+29,311),fill='white')
 label(d,cx,445,t,28)
save(2,im,'Four stylized labelled organ icons, conceptual recognition of heart.')
table(8,'Kartu pengamatan nadi',[('Jumlah denyut','Lama pengamatan'),('24','?')],'Count 24; duration unknown.',1100,32)
im,d=base('Garis waktu jurnal model',560,1440)
x0=290;dx=58;y0=120
for k in range(19):
 x=x0+dx*k;d.line((x,132,x,463),fill='#d2dfe7',width=2);label(d,x,109,str(k),22)
for i,(t,a,c,color) in enumerate([('Berjalan',0,10,blue),('Gerak musik',5,15,warm),('Permainan',14,18,green)]):
 y=160+i*112;label(d,145,y+36,t,27);rr(d,(x0+dx*a,y,x0+dx*c,y+73),color,10)
label(d,860,515,'Menit',29)
save(65,im,'Timeline 0–10 walking,5–15 music,14–18 play; 18 union and 6 overlap.')
table(69,'Empat catatan model',[('Kode','Jumlah','Durasi','Per menit','Keadaan'),('P','24','15 detik','96','?'),('Q','48','30 detik','192','Tenang'),('R','92','60 detik','92','Tenang'),('S','24','15 detik','96','Tenang')],'P missing state, Q conversion error, R/S all correct.',1400,27)
table(71,'Label durasi hilang',[('Kode','Jumlah','Per menit'),('P','24','96'),('Q','45','90'),('R','90','90')],'Ratios 4,2,1 imply duration 15,30,60 in fixed-rate model.',1200,30)
table(90,'Nadi pada tabel rekaan',[('Tokoh','Awal','Sesudah','Jeda 1','Jeda 2'),('Rani','20','28','22','21'),('Tio','24','30','25','24')],'Tio exact return in model; Rani remains +1, no health inference.',1350,27)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'pjok3-06.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='254',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='254',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,2*250),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,228));x=(i%3)*400;y=(i//3)*250;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+239,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
