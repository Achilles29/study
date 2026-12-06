"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-252';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/pjok/04-senam-dan-keseimbangan'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'pjok3-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pjok3-senam-{n:03}-v{2 if n in {8,38,91} else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
im,d=base('Dua bentuk lengan',550,1300)
for i,(cap,pts) in enumerate([('A',[(160,260),(340,260),(515,260)]),('B',[(810,260),(990,260),(990,105)])]):
 x=60+i*650
 rr(d,(x,90,x+550,484),'white',20)
 # use clear joints and modest stylized hand
 if i==1:pts=[(810,340),(990,340),(990,185)]
 d.line((*pts[0],*pts[1],*pts[2]),fill='#4c91b0',width=44,joint='curve')
 for q in pts[:2]:d.ellipse((q[0]-24,q[1]-24,q[0]+24,q[1]+24),fill=warm,outline=ink,width=3)
 q=pts[-1];rr(d,(q[0]-25,q[1]-35,q[0]+37,q[1]+31),warm,12);label(d,pts[0][0],pts[0][1]+67,'Bahu',23);label(d,q[0],q[1]+70 if i==0 else q[1]-53,'Tangan',23)
 label(d,x+275,445,cap,36)
save(8,im,'Stylized arm: shoulder and wrist hand ends, middle elbow forms bend in B.')
im,d=base('Ilustrasi tumpuan',590)
d.line((255,490,850,490),fill=ink,width=6)
d.ellipse((508,105,592,189),fill=warm,outline=ink,width=3)
d.line((550,188,550,329),fill='#476f89',width=35)
d.line((550,225,450,265),fill='#476f89',width=23)
d.line((550,225,650,265),fill='#476f89',width=23)
d.line((550,329,550,466),fill='#476f89',width=28)
d.line((550,329,635,363,615,430),fill='#476f89',width=28)
rr(d,(531,461,599,489),warm,10);rr(d,(600,412,660,442),warm,10)
save(13,im,'One foot contacts flat floor, other foot above floor; descriptive picture only.')
im,d=base('Arah panah mula-mula',500)
rr(d,(390,110,710,425),'white',18)
arrow(d,(550,355),(550,185),'#3f829b',15)
save(38,im,'Single arrow up in square; question gives half-turn.')
table(61,'Catatan tiga rekaman',[('Kode','Bentuk sesuai?','Hitungan utuh','Bantuan?'),('T','Ya','2','Tidak'),('R','Ya','3','Tidak'),('M','Ya','3','Ya')],'Only R all three criteria; T duration and M assistance.',1350,28)
im,d=base('Tanda tumpuan pada diagram',420,1440)
for i,(title,marks) in enumerate([('Panel 1',{'TK','TL','KK','KL'}),('Panel 2',{'TK','KK','KL'}),('Panel 3',{'TK','KL'})]):
 x=30+i*475;rr(d,(x,100,x+440,370),'white',19);label(d,x+220,136,title,28)
 for j,t in enumerate(['TK','TL','KK','KL']):
  z=x+60+j*105
  label(d,z,204,t,27)
  d.ellipse((z-25,254,z+25,304),fill='#458c79' if t in marks else 'white',outline=ink,width=3)
save(72,im,'Filled dots initially all four, then remove TL then KK; final TK and KL.')
im,d=base('Tokoh tampak atas',510)
d.ellipse((450,125,650,385),fill=blue,outline=ink,width=4)
arrow(d,(550,190),(550,330),'#416f86',13)
label(d,550,424,'Arah hadap',29)
label(d,290,245,'Kiri kertas',29)
label(d,810,245,'Kanan kertas',29)
save(91,im,'Top view symbol arrow points down, paper-side labels left and right.')
table(99,'Empat cuplikan',[('Kode','Awal','Akhir','Jenis gerak','Jeda akhir?'),('P','A','B','Berjalan','Tidak'),('Q','A','A','Putar','Ya'),('R','B','A','Berjalan','Ya'),('S','B','B','Putar','Ya')],'P and S satisfy all required labels, end B with pause; Q-P-S longer.',1400,27)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'pjok3-04.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='252',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='252',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,3*250),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,228));x=(i%3)*400;y=(i//3)*250;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+239,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
