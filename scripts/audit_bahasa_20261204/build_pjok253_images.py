"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-253';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/pjok/05-gerak-berirama'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'pjok3-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pjok3-irama-{n:03}-v{2 if n==88 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
im,d=base('Arah awal pada kartu',570)
d.ellipse((390,125,710,445),fill='white',outline=ink,width=4)
label(d,550,95,'U',31);label(d,755,285,'T',31);label(d,550,475,'S',31);label(d,345,285,'B',31)
arrow(d,(550,390),(550,167),'#438ba4',15)
save(8,im,'Compass U top T right S bottom B left; arrow initially U.')
table(23,'Empat ketukan',[('Ketukan','1','2','3','4'),('Gerak kaki','Langkah','Langkah','Diam','Langkah')],'Steps 1,2,4 and rest at 3.',1300,29)
table(82,'Dua pola gerak',[('Ketukan','1','2','3','4','5','6','7','8'),('P','M','M','D','D','K','K','D','D'),('Q','M','K','D','D','M','K','D','D')],'P reaches 2 during second beat, Q repeatedly returns to 0; M+1 K-1 D0.',1450,29)
im,d=base('Kartu sumber dan bayangan',565,1360)
for i,title in enumerate(['1: Tangan','2: Kaki']):
 x=46+i*670;rr(d,(x,110,x+610,500),'white',18);label(d,x+305,151,title,30)
 label(d,x+305,217,'Tokoh A',30)
 label(d,x+305,275,'Kanan' if i==0 else 'Kiri',42)
 d.line((x+100,327,x+510,327),fill='#b5c7cf',width=4)
 label(d,x+305,365,'Tokoh B (bayangan A)',29)
 label(d,x+305,433,'?',49)
save(88,im,'Two panels A hand right beat1, foot left beat2; B labels unknown.')
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'pjok3-05.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='253',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='253',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,2*250),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,228));x=(i%3)*400;y=(i//3)*250;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+239,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
