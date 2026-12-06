"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-243';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/ipas/03-bagian-tumbuhan-serta-fungsinya'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'ipas3-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-ipas3-organ-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
def leaf(d,x,y,s=1,flip=False):
 x1=x+(-1 if flip else 1)*105*s
 d.ellipse((min(x,x1),y-34*s,max(x,x1),y+34*s),fill='#79ac6e',outline=ink,width=3)
 d.line((x,y,x1,y),fill='#537f4f',width=3)
def modelplant(d,x,y,s=1):
 # stem centered; roots below soil
 h=round(180*s);d.line((x,y,x,y-h),fill='#497c4a',width=max(4,int(12*s)))
 for i in range(4):leaf(d,x,y-h+int(37*s*i),s,i%2==0)
 for j,dx in enumerate([-90,-40,42,93]):
  d.line((x,y,x+dx*s*.55,y+40*s,x+dx*s,y+92*s),fill='#a78651',width=max(3,int(5*s)))
def point(d,text,x,y,a,b):
 label(d,x,y,text,31);arrow(d,a,b)
im,d=base('Bagian tumbuhan',570)
d.line((285,395,815,395),fill='#a68c63',width=4);modelplant(d,550,395,1.35)
point(d,'D',825,198,(790,201),(660,220))
save(2,im,'Plant diagram, D arrow points to leafy organ.')
im,d=base('Daun dan ranting',520)
d.line((270,130,270,370),fill='#8f734c',width=27)
d.line((270,265,432,265),fill='#4a8752',width=13)
d.ellipse((432,175,865,355),fill='#7caf70',outline=ink,width=4);d.line((432,265,840,265),fill='#4a8752',width=5)
for x in [520,625,730]:d.line((x,265,x+62,205),fill='#4a8752',width=3);d.line((x,265,x+62,325),fill='#4a8752',width=3)
arrow(d,(352,405),(352,284));label(d,352,440,'Bagian yang ditunjuk',27)
save(8,im,'Arrow points to petiole between twig and broad blade.')
im,d=base('Bagian bunga',540)
for i in range(6):
 a=math.pi*i/3;x=550+112*math.cos(a);y=260+112*math.sin(a);d.ellipse((x-72,y-72,x+72,y+72),fill='#eaa2a7',outline=ink,width=3)
d.ellipse((491,201,609,319),fill='#e6bd58',outline=ink,width=4)
point(d,'P',870,168,(835,180),(685,209))
save(11,im,'P points to pink petal, not central flower disk.')
im,d=base('Irisan jeruk',540)
d.ellipse((315,92,785,480),fill='#e9ae43',outline=ink,width=4)
d.ellipse((337,114,763,458),fill='#ffcf6a',outline='white',width=7)
for i in range(8):
 a=math.pi*i/4;d.line((550,286,550+211*math.cos(a),286+168*math.sin(a)),fill='#fff0cd',width=6)
for x,y in [(568,242),(479,303),(599,338)]:d.ellipse((x-11,y-20,x+11,y+20),fill='#fff8df',outline=ink,width=2)
arrow(d,(880,220),(581,240));label(d,920,190,'?',35)
save(15,im,'Orange cross section, arrow points to pale seed at upper right.')
im,d=base('Model tumbuhan',580)
d.line((270,407,830,407),fill='#a68c63',width=5);modelplant(d,550,407,1.38)
save(25,im,'Root connected to stem and leaves; no labels supplied.')
def node(d,x,y,t,c=blue,w=280,h=95):
 rr(d,(x-w/2,y-h/2,x+w/2,y+h/2),c,14);label(d,x,y,t,29)
def flow(n,title,labels,desc):
 im,d=base(title,400,1300);xs=[170,650,1130]
 for x,t in zip(xs,labels):node(d,x,210,t)
 for a,b in zip(xs,xs[1:]):arrow(d,(a+140,210),(b-140,210),'#3b7da9')
 save(n,im,desc)
flow(32,'Jalur pada model tumbuhan',['Akar','Batang','Daun'],'Arrows root→stem→leaf.')
im,d=base('Tumbuhan muda',585)
d.line((260,403,830,403),fill='#a68c63',width=5);modelplant(d,530,403,1.3)
point(d,'P',795,491,(760,490),(615,485))
point(d,'Q',815,350,(780,350),(538,350))
point(d,'R',300,143,(330,150),(442,184))
save(56,im,'P roots, Q stem, R leaf.')
table(63,'Kartu fungsi',[('Kode','Keterangan'),('P','Mengambil air'),('Q','Menyalurkan air'),('R','Menangkap cahaya'),('S','Melindungi biji')],'Four function labels P/Q/R/S.',1300,28)
im,d=base('Bagan sebagian jalur air',470)
node(d,310,260,'Batang bawah');node(d,790,260,'Daun',green);arrow(d,(450,260),(650,260),'#3b7da9')
save(66,im,'Only lower stem→leaf; no root shown.')
im,d=base('Tanah dan akar',575)
for x,t,roots in [(70,'Dengan jaringan akar',True),(600,'Tanpa jaringan akar',False)]:
 d.rectangle((x,133,x+430,411),fill='#dac39c',outline=ink,width=3)
 for i in range(6):
  for j in range(4):
   xx=x+30+68*i;yy=163+66*j;d.ellipse((xx-8,yy-7,xx+8,yy+7),fill='#a68c63')
 if roots:
  for dx in [-160,-80,-15,78,160]:
   d.line((x+215,133,x+215+dx*.4,238,x+215+dx,394),fill='#7e6747',width=6)
   d.line((x+215+dx*.4,238,x+215+dx*.7+38,316),fill='#7e6747',width=3)
 label(d,x+215,472,t,27)
save(72,im,'Conceptual cross sections soil with/without root network; no test conditions.')
im,d=base('Dua kelompok buah pada kartu',575,1360)
for y,n,k,t,c in [(155,2,3,'A','#eabf69'),(390,3,2,'B','#e9a87e')]:
 label(d,100,y+64,t,32)
 for i in range(n):
  x=310+i*350
  d.ellipse((x-110,y-32,x+110,y+148),fill=c,outline=ink,width=3)
  for j in range(k):
   xx=x+(j-(k-1)/2)*42;d.ellipse((xx-12,y+36,xx+12,y+80),fill='#f9efd7',outline=ink,width=2)
save(78,im,'Group A two fruit with3 seeds each, B three fruit with2 each.')
table(85,'Kelompok buah pada kartu',[('Kelompok','Jumlah buah','Biji per buah'),('A','3','1'),('B','4','2'),('C','2','5')],'A3x1, B4x2, C2x5.')
im,d=base('Cabang jalur pada model',585,1300)
node(d,170,300,'P: akar');node(d,650,300,'Q: batang');node(d,1130,160,'R: daun',green);node(d,1130,440,'S: bunga',warm)
arrow(d,(310,300),(510,300),'#3b7da9')
for a,b in [((790,300),(990,160)),((790,300),(990,440))]:arrow(d,a,b,'#3b7da9')
save(94,im,'P→Q, Q→R and Q→S; arrow directions.')
im,d=base('Model potongan biji',590,1230)
d.ellipse((260,107,850,492),fill='#8f764d',outline=ink,width=4)
d.ellipse((282,130,828,469),fill='#eed8aa',outline=ink,width=4)
d.line((560,331,579,272,610,240),fill='#6f9d60',width=22)
d.ellipse((510,231,583,276),fill='#82b573',outline=ink,width=3);d.ellipse((585,218,660,260),fill='#82b573',outline=ink,width=3)
point(d,'1',160,190,(190,210),(273,223))
point(d,'2',1040,418,(1010,410),(771,385))
point(d,'3',1035,182,(1000,191),(648,238))
save(98,im,'1 outer seed coat;2 reserve interior;3 embryo icon.')
im,d=base('Hubungan pada diagram',430,1450)
xs=[170,540,910,1280];texts=['Akar','Batang bawah','Batang atas','Daun']
for x,t in zip(xs,texts):node(d,x,235,t,w=260)
arrow(d,(300,235),(410,235),'#3b7da9');arrow(d,(1040,235),(1150,235),'#3b7da9')
d.line((670,235,780,235),fill='#c7d0d3',width=3);label(d,725,174,'?',38)
save(100,im,'Root→lower stem, upper stem→leaf, unknown missing arrow between lower and upper.')
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'ipas3-03.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='243',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='243',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,5*225),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,204));x=(i%3)*400;y=(i//3)*225;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+215,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
