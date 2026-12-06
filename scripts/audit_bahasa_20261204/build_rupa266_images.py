"""Original visual-art diagrams for class 3 object observation."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-266';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-rupa/02-gambar-pengamatan'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'rupa3-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-rupa3-pengamatan-{n:03}-v{2 if n in (25,65,79) else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
def bottle(d,cx,basey,h,w,col='#bad6e5',cap='#557a92',outline=ink):
 top=basey-h;neck=w*.30
 pts=[(cx-neck/2,top+h*.14),(cx+neck/2,top+h*.14),(cx+w/2,top+h*.33),(cx+w/2,basey),(cx-w/2,basey),(cx-w/2,top+h*.33)]
 polygon(d,pts,col,outline);rr(d,(cx-neck*.72,top,cx+neck*.72,top+h*.14),cap,5)
def glass(d,cx,b,h,w,col='#d3e7ef'):
 top=b-h;polygon(d,[(cx-w/2,top),(cx+w/2,top),(cx+w*.4,b),(cx-w*.4,b)],col)
 d.ellipse((cx-w/2,top-15,cx+w/2,top+15),fill='#eaf3f7',outline=ink,width=3)
def cup(d,cx,cy,w=310,h=230,highlight=False):
 b=cy+h//2;top=cy-h//2
 # handle first, body masks root
 d.ellipse((cx+w*.36,cy-60,cx+w*.80,cy+74),fill='#a3c4e2',outline=ink,width=5)
 d.ellipse((cx+w*.46,cy-36,cx+w*.70,cy+49),fill=bg,outline=ink,width=3)
 d.rounded_rectangle((cx-w/2,top,cx+w/2,b),radius=38,fill='#99bad5',outline=ink,width=5)
 if highlight:
  d.rounded_rectangle((cx-w/2+18,top+45,cx-w/2+83,b-25),radius=20,fill='#e5f1f7')
 d.ellipse((cx-w/2,top-30,cx+w/2,top+45),fill='#dceaf1',outline=ink,width=5)
 d.ellipse((cx-w/2+18,top-15,cx+w/2-18,top+29),fill='#6e8ea8',outline=ink,width=3)
def apple(d,cx,cy,r=125,bright='left'):
 # colour gradient in original rounded stylized fruit silhouette
 im=Image.new('RGB',(2*r+12,2*r+12),'#b54336');dd=ImageDraw.Draw(im)
 for i in range(im.width):
  t=i/(im.width-1);t=t if bright=='left'else 1-t
  col=tuple(int(a+(b-a)*t)for a,b in zip((247,157,118),(155,39,40)))
  dd.line((i,0,i,im.height),fill=col,width=1)
 # caller draw polygon ellipse using simple two tone if no direct paste image access: draw broad smooth highlight shape
 d.ellipse((cx-r,cy-r,cx+r,cy+r),fill='#c64d40',outline=ink,width=5)
 hx=cx-r*.37 if bright=='left'else cx+r*.37
 d.ellipse((hx-r*.42,cy-r*.65,hx+r*.42,cy+r*.49),fill='#ea9c6d')
 d.line((cx,cy-r+13,cx+8,cy-r-42),fill='#795541',width=9)
 polygon(d,[(cx+4,cy-r-13),(cx+72,cy-r-56),(cx+58,cy-r+8)],'#7dae64',ink)
im,d=base('Batas bentuk botol',610,1050)
bottle(d,480,540,393,240);arrow(d,(850,325),(605,325),ink,5);save(5,im,'Arrow ends on right outer contour, no interior detail or shadow.')
im,d=base('Cangkir pada acuan',570,1050);cup(d,485,315,340,240);save(6,im,'Original cup from front, handle on the right.')
im,d=base('Buah dan bayangan',610,1100)
d.ellipse((540,352,923,470),fill='#b9bbbd');apple(d,440,320,153,'left');d.line((130,494,970,494),fill='#9babb4',width=4)
save(18,im,'Original stylized fruit with oval cast shadow visible to right.')
im,d=base('Dua benda pada acuan',600,1100)
d.rectangle((290,145,820,470),fill=warm,outline=ink,width=5);apple(d,480,391,150,'left');save(21,im,'Fruit overlaps box lower-left contour and remains in front.')
im,d=base('Batas benda tak beraturan',540,1050)
def qcurve(a,b,c):
 return [((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0],(1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1])for t in [i/24 for i in range(25)]]
pts=[(219,306),*qcurve((219,306),(250,147),(475,154)),(540,206),(698,174),*qcurve((698,174),(850,181),(811,280)),*qcurve((811,280),(785,424),(554,444)),(403,397),(290,421)]
polygon(d,pts,'#9da8b0')
d.arc((355,220,660,340),180,350,fill='#dbe0e2',width=8);save(25,im,'Irregular stone shape with nonuniform contours.')
im,d,x=card_grid('Acuan dan sketsa',['Acuan','Sketsa'],1250,620)
for i,cx in enumerate(x):
 b=515
 bottle(d,cx-100,b,330 if i==0 else 175,130)
 glass(d,cx+83,b,172 if i==0 else 330,146)
 d.line((cx-220,b,cx+220,b),fill=ink,width=4)
save(31,im,'Source bottle taller, sketch glass taller; equal shared baselines.')
im,d,x=card_grid('Arah kancing',['Acuan','Sketsa'],1250,600)
for i,cx in enumerate(x):
 d.rectangle((cx-185,142,cx+185,480),fill='#e5d7bb',outline=ink,width=3)
 for j in range(3):
  xx=cx if i==0 else cx+(j-1)*100; yy=312+(j-1)*100 if i==0 else 312
  d.ellipse((xx-28,yy-28,xx+28,yy+28),fill='#537993',outline=ink,width=3);d.ellipse((xx-4,yy-4,xx+4,yy+4),fill='white')
save(35,im,'Three identical buttons vertical in source, horizontal in sketch.')
im,d,x=card_grid('Daerah terang pada apel',['Acuan','Sketsa'],1250,600)
for i,cx in enumerate(x):apple(d,cx,312,152,'left'if i==0 else 'right')
save(40,im,'Left highlight on source, right highlight on sketch.')
im,d,x=card_grid('Pensil dan buku',['Acuan','Sketsa'],1280,610)
for i,cx in enumerate(x):
 d.rectangle((cx-186,170,cx+186,456),fill='#c6deed',outline=ink,width=4)
 # ordinary pencil drawn using rounded bar and triangular graphite tip
 cx0=cx-115;cy0=385 if i==0 else 310;cx1=cx+115;cy1=215 if i==0 else 310
 ang=math.atan2(cy1-cy0,cx1-cx0);u=(math.cos(ang),math.sin(ang));v=(-u[1],u[0])
 d.line((cx0,cy0,cx1,cy1),fill='#b78342',width=28)
 p1=(cx1+14*v[0],cy1+14*v[1]);p2=(cx1-14*v[0],cy1-14*v[1]);p3=(cx1+38*u[0],cy1+38*u[1]);polygon(d,[p1,p2,p3],'#e4c7a1')
save(44,im,'Source pencil oblique to book edge, sketch pencil horizontal parallel to edge.')
im,d,x=card_grid('Kotak dari dua pandangan',['P','Q'],1240,580)
cx=x[0];d.rectangle((cx-138,245,cx+95,440),fill=blue,outline=ink,width=5)
polygon(d,[(cx-138,245),(cx-47,152),(cx+186,152),(cx+95,245)],'#b8d8e9')
polygon(d,[(cx+95,245),(cx+186,152),(cx+186,347),(cx+95,440)],'#80a8c2')
cx=x[1];d.rectangle((cx-138,220,cx+138,435),fill=blue,outline=ink,width=5)
save(54,im,'P shows three visible box faces, Q directly front single face.')
table(61,'Tinggi × lebar (petak)',[('Sketsa','Botol','Gelas'),('P','8 × 4','4 × 4'),('Q','8 × 4','4 × 2'),('R','6 × 4','4 × 4'),('S','8 × 2','4 × 4')],'P only satisfies double height and equal width.',1250,29)
im,d=base('Ilustrasi acuan cangkir',620,1150);cup(d,530,345,370,268,True);save(65,im,'Handle right, distinct bright patch on left; reflection changes both.')
im,d=base('Motif empat kancing',680,1050);cols=[('#d8655e','Merah'),('#4b8dcc','Biru'),('#6da66f','Hijau'),('#edc34e','Kuning')]
for i,(col,t) in enumerate(cols):
 cx=350+(i%2)*350;cy=195+(i//2)*295
 d.ellipse((cx-86,cy-86,cx+86,cy+86),fill=col,outline=ink,width=4)
 for dx,dy in [(-17,-17),(17,-17),(-17,17),(17,17)]:d.ellipse((cx+dx-5,cy+dy-5,cx+dx+5,cy+dy+5),fill=ink)
 label(d,cx,cy+120,t,29)
save(67,im,'Accessible labels: red blue top row, green yellow bottom.')
im,d=base('Catatan dua susunan benda',640,1550);x0=168;cw=82
for j,(title,slots) in enumerate([('Acuan',[('A',0,2),('B',5,7),('C',10,12)]),('Sketsa',[('A',0,2),('B',7,9),('C',11,13)])]):
 y=118+j*240;label(d,80,y+80,title,24)
 for k in range(15):d.rectangle((x0+k*cw,y,x0+(k+1)*cw,y+150),fill='white',outline='#9babb4',width=2)
 for name,a,b in slots:
  rr(d,(x0+a*cw+3,y+3,x0+b*cw-3,y+147),{'A':blue,'B':warm,'C':green}[name],8);label(d,x0+(a+b)*cw/2,y+75,name,32)
save(70,im,'Equal two-cell objects, reference gaps 3 and3, sketch gaps 5 and2.')
table(74,'Catatan tiga daun',[('Daun','Ujung','Pangkal','Sobekan'),('A','Runcing','Membulat','Kanan'),('B','Runcing','Membulat','Kiri'),('C','Membulat','Runcing','Kanan')],'A requires pointed tip, rounded base, right tear.',1450,29)
im,d=base('Model bagian (bukan skala)',730,1100)
# schematic body with labeled sections; deliberately not exact proportions, stated not scale
for txt,y,h,col in [('Kepala',125,135,blue),('Badan',260,215,warm),('Kaki',475,130,green)]:
 d.rectangle((350,y,750,y+h),fill=col,outline=ink,width=4);label(d,550,y+h/2,txt,35)
save(79,im,'Diagram of three named sections, not a measurement drawing; numerical relations supplied by question.')
table(81,'Ukuran sketsa (petak)',[('Sketsa','Tutup','Dasar','Badan','Tinggi'),('P','3','3','5','7'),('Q','3','4','5','7'),('R','4','4','3','7')],'P alone meets all three relationships.',1450,29)
im,d=base('Dua ujung pita',630,1020)
# bow with asymmetric downward tails
polygon(d,[(505,200),(260,105),(250,302),(505,243)],'#79a9c9')
polygon(d,[(515,200),(770,105),(780,302),(515,243)],'#79a9c9')
polygon(d,[(450,235),(510,267),(432,557),(355,520)],'#4f83ad')
polygon(d,[(520,250),(580,235),(680,422),(605,455)],'#4f83ad')
rr(d,(460,170,560,279),'#f0c17b',14)
save(85,im,'Bow ribbon left tail much longer, both downward.')
table(87,'Lebar × tinggi (petak)',[('Sketsa','Ukuran'),('A','8 × 4'),('B','6 × 3'),('C','6 × 4')],'A and B ratio2, C ratio1.5.',1000,30)
table(92,'Catatan tiga foto',[('Foto','Arah pandang','Cahaya dari'),('1','Depan','Kiri'),('2','Depan','Kanan'),('3','Samping kanan','Kanan')],'1/2 change light, 2/3 change view.',1380,30)
table(94,'Tiga botol acuan',[('Botol','Tinggi','Lebar','Garis tutup'),('A','6','3','2'),('B','6','3','4'),('C','8','3','2')],'A/B both 6×3, cap lines differentiate, C too tall.',1380,29)
table(96,'Tinggi tampak (petak)',[('Foto','Pembanding 10 cm','Botol'),('P','4','8'),('Q','3','6')],'Both ratios 2; physical reference height 10 cm.',1350,30)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'rupa3-02.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='266',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='266',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,math.ceil(len(cards)/3)*270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=(i%3)*400;y=(i//3)*270;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
