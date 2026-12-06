"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-249';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/pjok/01-kombinasi-gerak-dasar'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'pjok3-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pjok3-dasar-{n:03}-v{2 if n in {16,69,91} else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
def arrow(d,a,b,c=ink,width=6):
 d.line((*a,*b),fill=c,width=width);ang=math.atan2(b[1]-a[1],b[0]-a[0])
 d.polygon([b,(b[0]-20*math.cos(ang-.48),b[1]-20*math.sin(ang-.48)),(b[0]-20*math.cos(ang+.48),b[1]-20*math.sin(ang+.48))],fill=c)
def human(d,x,y,pose='stand',bag=False):
 # Stylized still illustrations of motion, not training instructions
 head=(x,y-150);hip=(x,y-60);shoulder=(x,y-117)
 if pose=='bend':head=(x+48,y-126);shoulder=(x+33,y-100)
 d.ellipse((head[0]-27,head[1]-27,head[0]+27,head[1]+27),fill='#edc7a5',outline=ink,width=3)
 d.line((*shoulder,*hip),fill='#4d8dae',width=35)
 if pose=='walk':
  for dx,dy in [(-55,0),(51,0)]:d.line((*hip,x+dx*.5,y-26,x+dx,y),fill=ink,width=13)
  d.line((*shoulder,x-48,y-80),fill='#be936d',width=13)
  d.line((*shoulder,x+57,y-78),fill='#be936d',width=13)
 elif pose=='bend':
  d.line((*hip,x-25,y),fill=ink,width=13);d.line((*hip,x+25,y),fill=ink,width=13)
  d.line((*shoulder,x+62,y-57),fill='#be936d',width=12)
 else:
  for dx in [-25,25]:d.line((*hip,x+dx,y),fill=ink,width=13)
  d.line((*shoulder,x-43,y-60),fill='#be936d',width=13);d.line((*shoulder,x+43,y-60),fill='#be936d',width=13)
 if bag:rr(d,(x+39,y-78,x+91,y-32),warm,10)
im,d=base('Dua tanda dan posisi tokoh',540,1250)
for x,t in [(320,'Tanda 1'),(930,'Tanda 2')]:
 d.rounded_rectangle((x-125,390,x+125,420),radius=15,fill='#b9d4d9',outline=ink,width=2);human(d,x,390,'walk',True);label(d,x,476,t,30)
arrow(d,(460,318),(790,318),'#538aa7')
save(7,im,'Stylized child with cloth pouch, two positions at separate model marks; no physical distances.')
im,d=base('Tiga posisi pada gambar',540,1320)
for i,(pose,t)in enumerate([('stand','I'),('bend','II'),('stand','III')]):
 x=230+i*430;d.rounded_rectangle((x-113,389,x+113,415),radius=12,fill='#b9d4d9',outline=ink,width=2);human(d,x,389,pose);label(d,x,477,t,31)
save(15,im,'Three stills same foot area, standing/bent/standing.')
def foot(d,x,y,c='#6d9db7',s=1):
 d.ellipse((x-30*s,y-67*s,x+30*s,y+67*s),fill=c,outline=ink,width=3)
 for j in range(5):d.ellipse((x-29*s+j*12*s,y-77*s,x-19*s+j*12*s,y-60*s),fill=c,outline=ink,width=2)
im,d=base('Tanda tumpuan pada gambar',530)
for x,t,n in [(300,'P',2),(800,'Q',1)]:
 rr(d,(x-165,130,x+165,405),green,18)
 for o in ([-57,57]if n==2 else [0]):foot(d,x+o,264)
 label(d,x,460,t,33)
save(16,im,'P has2 foot symbols, Q1, no jump depiction.')
table(49,'Dua catatan hasil model',[('Kode','Area yang dicapai'),('P','Lingkaran dekat'),('Q','Lingkaran lebih jauh')],'P nearer area, Q farther area; no real measuring or targeting setup.')
table(62,'Empat catatan video',[('Kode','Tiba','Stabil','Gulir','Kedudukan'),('A','4','6','5','Di tanda'),('B','5','6','4','Di tanda'),('C','4','5','6','Di luar tanda'),('D','4','5','6','Di tanda')],'A stabil6 after5; B gulir4 before tiba5; C correct order wrong location; D correct order at mark.',1450,27)
im,d=base('Tiga posisi akhir bola pada diagram',570,1370)
for i,(t,offset,caption)in enumerate([('L',-110,'Sebelum area'),('N',0,'Di dalam area'),('M',110,'Melewati area')]):
 x=240+i*445;rr(d,(x-198,143,x+198,355),'white',22)
 rr(d,(x-49,188,x+49,284),green,16)
 d.ellipse((x+offset-27,210,x+offset+27,264),fill='#e7b756',outline=ink,width=3);label(d,x+offset,237,t,22)
 label(d,x,418,caption,29)
label(d,685,508,'Hijau = area sasaran pada diagram.',25)
save(69,im,'Separate panels with green area and L left outside, N inside, M right outside; only endpoint labels.')
table(70,'Kartu tumpuan',[('Kartu','Awal','Akhir'),('A','Dua kaki','Dua kaki'),('B','Satu kaki','Dua kaki'),('C','Satu kaki','Satu kaki yang sama')],'A2→2 B1→2 C1→same1.',1400,27)
table(85,'Tabel klip simulasi',[('Kode','Bola','Alas'),('P','A','Licin'),('Q','A','Bertekstur'),('R','B','Bertekstur')],'P/Q same ball, Q/R same surface; simulated data.')
im,d=base('Tiga sisi pada kartu gerak',570)
pts={'A':(365,433),'B':(365,153),'C':(745,153),'D':(745,433)}
for a,b in [('A','B'),('B','C'),('C','D')]:
 ax,ay=pts[a];bx,by=pts[b];length=math.hypot(bx-ax,by-ay);dx=(bx-ax)/length;dy=(by-ay)/length;arrow(d,(ax+27*dx,ay+27*dy),(bx-34*dx,by-34*dy),'#4a8fa8')
for t,(x,y)in pts.items():
 d.ellipse((x-26,y-26,x+26,y+26),fill=warm,outline=ink,width=3);label(d,x,y,t,27)
label(d,140,290,'3 langkah',26);label(d,555,105,'3 langkah',26);label(d,950,290,'3 langkah',26)
save(91,im,'A→B→C→D three symbolic frame sides3 each; no body orientation.')
table(100,'Empat pengulangan animasi',[('Kode','Urutan tepat','Tanda tepat'),('P','4','3'),('Q','4','4'),('R','3','4')],'P4/3, Q4/4, R3/4 across4 repetitions.')
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'pjok3-01.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='249',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='249',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,4*225),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,204));x=(i%3)*400;y=(i//3)*225;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+215,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
