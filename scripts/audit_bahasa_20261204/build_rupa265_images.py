"""Original visual-art diagrams for class 3 composition and line studies."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-265';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-rupa/01-unsur-rupa-dan-komposisi'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'rupa3-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-rupa3-komposisi-{n:03}-v{2 if n in (31,68,80) else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
im,d,x=card_grid('Empat contoh garis',['P','Q','R','S'],1440,540)
for i,cx in enumerate(x):
 if i==0:d.line((cx-112,270,cx+112,270),fill=ink,width=15)
 if i==1:d.line((cx,165,cx,375),fill=ink,width=15)
 if i==2:d.line((cx-100,371,cx+100,170),fill=ink,width=15)
 if i==3:d.arc((cx-110,160,cx+110,370),180,355,fill=ink,width=15)
save(2,im,'P horizontal, Q vertical, R diagonal, S curved.')
im,d=base('Contoh garis',425,1100)
d.line([(140+i*136,137 if i%2 else 320)for i in range(7)],fill=ink,width=15,joint='curve')
save(5,im,'Alternating straight slants creating zigzag.')
im,d=base('Bintang pada latar',600,1000);d.rectangle((210,96,790,548),fill='#151619');polygon(d,star(500,322,180),'white',None);save(11,im,'White star sharply contrasted against black field.')
im,d,x=card_grid('Empat bidang',['P','Q','R','S'],1440,575)
for i,cx in enumerate(x):
 if i==0:
  polygon(d,[(cx-120,280),(cx-80,190),(cx-10,202),(cx+25,160),(cx+110,200),(cx+78,290),(cx+113,345),(cx+25,390),(cx-32,359),(cx-120,374)],green)
 if i==1:polygon(d,[(cx-110,210),(cx-22,166),(cx+78,202),(cx+118,310),(cx+32,390),(cx-102,347)],blue)
 if i==2:d.rectangle((cx-108,174,cx+108,390),fill=warm,outline=ink,width=4)
 if i==3:polygon(d,[(cx-103,300),(cx-50,165),(cx+60,218),(cx+112,342),(cx+14,390),(cx-40,327)],'#e8c6cf')
save(16,im,'R alone has square shape, four equal sides and four right angles.')
im,d=base('Sketsa rumah',610,1000)
d.rectangle((310,295,690,540),fill=warm,outline=ink,width=5);polygon(d,[(260,295),(500,110),(740,295)],'#b5d0e5');d.line((260,295,740,295),fill=ink,width=5);save(23,im,'Original simple house with triangular roof, rectangular wall.')
im,d=base('Dua daerah dengan ukuran sama',560,1200)
for cx,key,n in [(320,'P',3),(880,'Q',7)]:
 d.rectangle((cx-220,105,cx+220,475),fill='white',outline=ink,width=4)
 for i in range(n):
  for j in range(n):
   xx=cx-178+i*(356/(n-1));yy=151+j*(278/(n-1));d.ellipse((xx-9,yy-9,xx+9,yy+9),fill=ink)
 label(d,cx,515,key,32)
save(25,im,'Equal sized fields, P 9 dots, Q 49 dots.')
im,d=base('Komposisi kebun',660,1200)
d.rectangle((50,95,1150,605),fill='#f3faee',outline=ink,width=4)
for cx,cy,a in [(155,185,-.1),(325,150,.65),(515,190,-.8),(750,145,.15),(970,190,-.9),(205,480,.3),(420,545,.8),(705,535,-.3),(925,480,.4),(1080,330,1.0)]:
 pts=[(cx+60*math.cos(a),cy+60*math.sin(a)),(cx-12*math.cos(a)+27*math.sin(a),cy-12*math.sin(a)-27*math.cos(a)),(cx-60*math.cos(a),cy-60*math.sin(a)),(cx-12*math.cos(a)-27*math.sin(a),cy-12*math.sin(a)+27*math.cos(a))]
 polygon(d,pts,'#679e63');d.line((pts[0],pts[2]),fill='#d8eccb',width=3)
cx,cy=600,343
for a,b in [((cx-185,cy-140,cx+8,cy+20),'#efa64d'),((cx-142,cy-4,cx-5,cy+130),'#efa64d'),((cx-8,cy-140,cx+185,cy+20),'#efa64d'),((cx+5,cy-4,cx+142,cy+130),'#efa64d')]:d.ellipse(a,fill=b,outline=ink,width=4)
d.ellipse((cx-22,cy-100,cx+22,cy+112),fill='#8b5a33',outline=ink,width=4);d.line((cx-5,cy-80,cx-40,cy-131),fill=ink,width=4);d.line((cx+5,cy-80,cx+40,cy-131),fill=ink,width=4)
save(31,im,'Large orange butterfly among small green leaves; original schematic composition.')
im,d=base('Dua bidang bertumpuk',600,1100)
d.rectangle((230,156,705,487),fill='#f0c978',outline=ink,width=6)
d.ellipse((510,108,905,522),fill='#95c3da',outline=ink,width=6)
label(d,360,320,'A',45);label(d,710,320,'B',45);save(38,im,'A rectangular contour hidden by circular B placed in front.')
im,d=base('Dua jejak garis',580,1250)
d.line([(80+i*86,180 if i%2 else 360)for i in range(6)],fill=ink,width=12,joint='curve')
pts=[(695+i*4,275+100*math.sin(i/14))for i in range(120)]
d.line(pts,fill=ink,width=12)
label(d,300,492,'P',32);label(d,950,492,'Q',32);save(41,im,'P is angular zigzag, Q smooth sinusoidal curve, equal colour and width.')
im,d=base('Petak rencana',650,950);x0,y0,cw=250,125,150
for r in range(3):
 for c in range(3):
  d.rectangle((x0+c*cw,y0+r*cw,x0+(c+1)*cw,y0+(r+1)*cw),fill='white',outline=ink,width=4)
polygon(d,star(x0+1.5*cw,y0+1.5*cw,55),warm)
label(d,475,102,'Baris atas',25);label(d,110,350,'Kolom\nkiri',25);save(63,im,'3 by 3 grid with focus center. Top row and left column intersect at only one corner.')
im,d=base('Tampak depan dan dua lapisan',670,1510)
# Both model appearances are identical; each lower panel shows component order with clear labels.
for cx,t in [(390,'P'),(1120,'Q')]:
 label(d,cx,91,t,34)
 d.rectangle((cx-155,133,cx+155,312),fill='#5489b1',outline=ink,width=3);polygon(d,star(cx,222,72),'white',None)
 label(d,cx-218,223,'Depan',23)
 # baseline two panels, separate top and bottom
 x=cx-120;y=390
 if t=='P':
  polygon(d,star(x,y+71,67),'white',ink)
  d.rectangle((cx+35,y-1,cx+220,y+145),fill='#5489b1',outline=ink,width=3)
 else:
  d.rectangle((x-92,y-1,x+92,y+145),fill='#5489b1',outline=ink,width=3)
  mask=Image.new('L',im.size,0);md=ImageDraw.Draw(mask);md.polygon(star(x,y+72,58),fill=255)
  check=Image.new('RGB',im.size,'#f8f8f8');ch=ImageDraw.Draw(check)
  for a in range(int(x-70),int(x+90),14):
   for b in range(y+8,y+145,14):
    if ((a-(int(x-70)))//14+(b-(y+8))//14)%2==0:ch.rectangle((a,b,a+13,b+13),fill='#aeb5bc')
  im.paste(check,(0,0),mask);d=ImageDraw.Draw(im);d.line([*star(x,y+72,58),star(x,y+72,58)[0]],fill=ink,width=3)
  d.rectangle((cx+35,y-1,cx+220,y+145),fill='white',outline=ink,width=3)
 label(d,x,590,'Lapisan atas',25);label(d,cx+126,590,'Lapisan bawah',25)
label(d,750,638,'Pola kotak-kotak menunjukkan ruang kosong.',26);save(68,im,'P: separate white star upper, blue unbroken lower. Q: blue upper with star cutout, white unbroken lower. Front identical.')
im,d=base('Bingkai jendela',600,1000);x0,y0,c=275,115,220
for r in range(2):
 for k in range(2):d.rectangle((x0+k*c,y0+r*c,x0+(k+1)*c,y0+(r+1)*c),fill=blue,outline=ink,width=5)
save(69,im,'2x2 four-square shared edge grid, 12 unit edges.')
# Four abstract butterfly silhouettes, original vector geometry; alterations represented by white regions only.
im,d=base('Empat rancangan siluet',900,1500)
def butterfly(d,cx,cy,kind):
 # contiguous wing/body union
 col='#426c8c'
 for side in (-1,1):
  wx=cx+side*100
  d.ellipse((wx-120,cy-129,wx+120,cy+32),fill=col)
  d.ellipse((wx-101,cy-8,wx+101,cy+115),fill=col)
 d.rounded_rectangle((cx-30,cy-107,cx+30,cy+134),radius=24,fill=col)
 # A: separates left and right and includes one internal hole
 if kind=='A':
  d.rectangle((cx-12,cy-150,cx+12,cy+150),fill='white')
  d.ellipse((cx-130,cy-77,cx-77,cy-24),fill='white')
 elif kind=='B':
  # separate both wings from body, plus two enclosed holes
  d.rectangle((cx-54,cy-150,cx-34,cy+150),fill='white')
  d.rectangle((cx+34,cy-150,cx+54,cy+150),fill='white')
  for sx in (-105,105):d.ellipse((cx+sx-27,cy-67,cx+sx+27,cy-13),fill='white')
 elif kind=='C':
  for sx in (-105,105):d.ellipse((cx+sx-30,cy-73,cx+sx+30,cy-13),fill='white')
 elif kind=='D':
  d.ellipse((cx-135,cy-73,cx-75,cy-13),fill='white')
  d.ellipse((cx+151,cy-75,cx+239,cy+13),fill='white')
for idx,t in enumerate('ABCD'):
 cx=385+(idx%2)*725;cy=265+(idx//2)*410;rr(d,(cx-300,cy-155,cx+300,cy+160),'white',18)
 butterfly(d,cx,cy,t)
 label(d,cx,cy+185,t,32)
save(79,im,'A central split and one hole. B two wing/body separations and holes. C contiguous with two internal holes. D one internal hole and a notch to outer boundary.')
im,d=base('Arah pandangan pada poster rekaan',660,1450)
pts={1:(170,155),2:(470,155),3:(780,155),4:(780,465),5:(1180,465)}
for a,b in [(1,2),(1,4),(2,3),(3,4),(4,5)]:
 # 1→4 diagonal avoiding node2 and 3
 xa,ya=pts[a];xb,yb=pts[b];ang=math.atan2(yb-ya,xb-xa);u=(math.cos(ang),math.sin(ang))
 arrow(d,(xa+80*u[0],ya+80*u[1]),(xb-80*u[0],yb-80*u[1]),ink,6)
for a,(x,y)in pts.items():
 d.ellipse((x-65,y-65,x+65,y+65),fill=blue if a in [2,4]else warm,outline=ink,width=4)
 label(d,x,y,str(a),36)
label(d,170,253,'Judul',27);label(d,930,155,'Kupu-kupu',25);label(d,1180,565,'Bunga',27)
save(80,im,'Fictional art viewing arrows 1→2,1→4,2→3,3→4,4→5, no real-world movement.')
im,d=base('Motif 2 × 2',650,1000)
x0,y0,c=260,112,240
for r in range(2):
 for k in range(2):d.rectangle((x0+k*c,y0+r*c,x0+(k+1)*c,y0+(r+1)*c),fill='white',outline=ink,width=4)
d.ellipse((x0+53,y0+53,x0+187,y0+187),fill=blue,outline=ink,width=4)
tri(d,x0+c+120,y0+120,70,warm)
d.rectangle((x0+49,y0+c+49,x0+191,y0+c+191),fill=green,outline=ink,width=4)
polygon(d,star(x0+c+120,y0+c+120,79),'#e2a9b2')
save(87,im,'Top circle triangle; bottom square star, original pattern.')
im,d=base('Garis dan lingkaran',620,1000)
d.ellipse((285,100,715,530),fill='white',outline=ink,width=5)
d.line((175,315,825,315),fill='#326f93',width=8)
d.line((305,70,695,560),fill='#9d6147',width=8)
save(88,im,'Two secant lines, each crossing circle boundary twice at distinct points; one inner crossing.')
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'rupa3-01.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='265',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='265',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,math.ceil(len(cards)/3)*270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=(i%3)*400;y=(i//3)*270;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
