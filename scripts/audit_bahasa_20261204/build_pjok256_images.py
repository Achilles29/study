"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-256';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/pjok/08-aturan-aman-dan-sportivitas'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'pjok3-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pjok3-sportif-{n:03}-v{2 if n==88 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
im,d=base('Papan permainan model',560)
d.rounded_rectangle((240,115,860,475),radius=23,fill='white',outline='#4b91c4',width=12)
for x,y,c in [(410,245,warm),(670,345,green),(630,215,warm),(460,370,green)]:
 d.ellipse((x-35,y-35,x+35,y+35),fill=c,outline=ink,width=3)
label(d,550,518,'Garis biru = batas model',27)
save(3,im,'Abstract game board blue border and four colored counters, no real layout or measurements.')
table(31,'Catatan kesiapan',[('Kode','Tanda siap?','Izin guru?'),('P','Ya','Tidak'),('Q','Tidak','Ya'),('R','Ya','Ya')],'Only R has both requirements.',1250,30)
table(62,'Tabel angka akhir',[('Regu','Pertandingan','Angka'),('P','2','4'),('Q','2','3'),('R','2','1')],'Three team league model standings 4,3,1, two games each.',1200,30)
table(67,'Catatan empat kejadian',[('Detik','Tanda sah?'),('3','Ya'),('6','Ya'),('9','Tidak'),('10','Ya')],'Given active until before5 and from8; scoring at3 and10 only.',1100,32)
table(74,'Daftar topik yang dibaca',[('Penyunting','Topik'),('A','1 dan 2'),('B','2 dan 3'),('C','3 dan 4'),('D','4 dan 1')],'Each topic occurs exactly twice so all reviewers required.',1200,30)
table(93,'Waktu menurut jam video',[('Catatan','Detik'),('Kejadian 1','11'),('Kejadian 2','12'),('Kejadian 3','13')],'Subtract offset2 to compare with petugas stop10; only first scored.',1150,30)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'pjok3-08.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='256',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='256',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,2*250),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,228));x=(i%3)*400;y=(i//3)*250;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+239,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
