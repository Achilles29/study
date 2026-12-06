"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-255';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/pjok/07-gizi-seimbang-serta-kebersihan'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'pjok3-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pjok3-gizi-{n:03}-v{2 if n==88 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
im,d=base('Sesudah menggunakan toilet',540)
rr(d,(225,105,875,450),'white',23)
# simple sign: toilet pictogram and soap bottle, no people
d.rounded_rectangle((310,174,420,268),radius=12,fill=blue,outline=ink,width=4)
d.ellipse((335,240,514,332),fill=blue,outline=ink,width=4)
d.rectangle((398,300,472,380),fill=blue,outline=ink,width=4)
arrow(d,(545,281),(625,281),'#558c9e',8)
rr(d,(660,241,785,365),green,14)
d.rectangle((705,210,743,240),fill=ink);d.line((724,210,775,210),fill=ink,width=12)
label(d,723,305,'Sabun',22)
save(8,im,'Toilet symbol and soap icon connected; hygiene cue, no actual movement instruction.')
im,d=base('Dua kelompok pada model piring',570,1350)
box=(455,100,895,540)
d.pieslice(box,90,270,fill=green,outline=ink,width=4)
d.pieslice(box,270,90,fill=warm,outline=ink,width=4)
label(d,560,334,'Sayur\n+ buah',34)
label(d,787,334,'Pokok\n+ lauk',34)
save(34,im,'Circle divided into equal halves with labels, not individual dietary prescription.')
im,d=base('Empat bahan pangan',485,1440)
for i,t in enumerate(['Jagung','Singkong','Ikan','Telur']):
 x=30+i*356;rr(d,(x,105,x+326,433),'white',18);cx=x+163
 if i==0:
  d.ellipse((cx-65,158,cx+65,328),fill='#ecc255',outline=ink,width=3)
  for j in range(4):
   for k in range(5):d.ellipse((cx-48+j*25,178+k*27,cx-26+j*25,200+k*27),fill='#f9d976',outline='#c79d37')
  d.polygon([(cx-70,222),(cx-65,327),(cx,347),(cx-20,293)],fill='#74a06d')
 elif i==1:
  d.rounded_rectangle((cx-88,186,cx+88,253),radius=28,fill='#b38a61',outline=ink,width=4);d.ellipse((cx+43,186,cx+90,253),fill='#f9ead1',outline=ink,width=3)
  d.rounded_rectangle((cx-55,267,cx+95,319),radius=25,fill='#c09a73',outline=ink,width=4)
 elif i==2:
  d.ellipse((cx-104,191,cx+55,306),fill=blue,outline=ink,width=4)
  d.polygon([(cx+45,247),(cx+113,185),(cx+113,309)],fill=blue,outline=ink)
  d.ellipse((cx-75,226,cx-59,242),fill=ink)
 else:d.ellipse((cx-68,162,cx+68,329),fill=warm,outline=ink,width=4)
 label(d,cx,389,t,30)
save(35,im,'Four labelled food icons; corn and cassava staples, fish and egg side dishes.')
table(66,'Kartu waktu rekaan',[('Kode','Waktu awal','Lama ke batas 1','Batas 2'),('A','Senin 08.00','24 jam','Selasa 18.00'),('B','Senin 12.00','18 jam','Selasa 10.00'),('C','Senin 10.00','24 jam','Selasa 07.00')],'Hypothetical time cards; first bound A Tue08, B Tue06, C Tue10; second C Tue07.',1500,26)
table(69,'Empat menu contoh',[('Kode','Pokok','Lauk','Sayur','Buah'),('P','Nasi','Tempe','Wortel','—'),('Q','Jagung','Ikan','—','Pepaya'),('R','Singkong','Tahu','Bayam','—'),('S','Nasi','Telur','—','Pisang')],'P/R have vegetable, no fruit; Q/S fruit no vegetable.',1450,26)
table(90,'Tiga kelompok pada 6 kartu',[('Kelompok','Banyak kartu yang memuat'),('Buah','4'),('Sayur','4'),('Lauk','5')],'Six cards, 4 contain fruit, 4 vegetables, 5 side dishes; overlap minimum 1.',1300,29)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'pjok3-07.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='255',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='255',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,2*250),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,228));x=(i%3)*400;y=(i//3)*250;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+239,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
