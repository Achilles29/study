"""Original visual-art diagrams for class 3 original decorative pattern exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-268';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-rupa/04-motif-hias-daerah'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'rupa3-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-rupa3-motif-{n:03}-v{2 if n in (10,42,64,78,85,94) else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
def leaf(d,cx,cy,angle=-math.pi/2,r=80,col='#77aa7a',notch=None,rounded=False,stem=False):
 # unit points expressed in local axes; tip points angle. side notches in local lateral direction
 u=(math.cos(angle),math.sin(angle));v=(-u[1],u[0])
 # y local along axis, x transverse
 shape=[(0,1),(0.50,.40),(0.54,-.05),(0.32,-.55),(0,-.90),(-.32,-.55),(-.54,-.05),(-.5,.40)]
 if rounded:shape=[(.50*math.cos(a),.40+.52*math.sin(a))for a in [i*math.pi/24 for i in range(24,-1,-1)]]+[(.54,-.05),(.32,-.55),(0,-.90),(-.32,-.55),(-.54,-.05)]
 if notch=='right':
  k=shape.index((.54,-.05));shape[k:k+1]=[(.54,.10),(.17,-.08),(.46,-.26)]
 if notch=='left':
  k=shape.index((-.54,-.05));shape[k:k+1]=[(-.46,-.26),(-.17,-.08),(-.54,.10)]
 pts=[(cx+r*(a*v[0]+b*u[0]),cy+r*(a*v[1]+b*u[1]))for a,b in shape]
 polygon(d,pts,col)
 if stem:d.line((cx-r*.86*u[0],cy-r*.86*u[1],cx-r*1.15*u[0],cy-r*1.15*u[1]),fill=ink,width=7)
 d.line((cx-r*.60*u[0],cy-r*.60*u[1],cx+r*.65*u[0],cy+r*.65*u[1]),fill='#385e54',width=3)
def flower(d,cx,cy,r=62,n=5,col='#dfab59',center='#5f7280'):
 for i in range(n):
  a=2*math.pi*i/n;xx=cx+r*.64*math.cos(a);yy=cy+r*.64*math.sin(a)
  d.ellipse((xx-r*.40,yy-r*.40,xx+r*.40,yy+r*.40),fill=col,outline=ink,width=3)
 d.ellipse((cx-r*.23,cy-r*.23,cx+r*.23,cy+r*.23),fill=center,outline=ink,width=3)
def dot(d,cx,cy,r=20,col=ink):d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col)
im,d=base('Ikan dalam bentuk sederhana',580,1100)
d.ellipse((255,137,755,457),fill='#a6cedf',outline=ink,width=5)
polygon(d,[(740,297),(915,167),(915,427)],'#f0bf75');dot(d,338,265,15)
save(6,im,'Original stylized fish, oval body, one triangular tail, round eye.')
im,d=base('Susunan kelopak rekaan',620,1000)
for a in [0,math.pi/2,math.pi,3*math.pi/2]:
 cx=500+145*math.cos(a);cy=350+145*math.sin(a);leaf(d,cx,cy,a,95,'#edbd72')
dot(d,500,350,31,'#467f97');save(10,im,'Four pointed petals around one marked central dot; original schematic not authentic traditional motif.')
im,d=base('Dua baris bentuk',610,1300)
for j,tag in enumerate(['P','Q']):
 y=205+j*220;label(d,130,y,tag,34)
 for i in range(5):
  cx=300+i*200
  pts=[(cx,y-70),(cx-72,y+64),(cx+72,y+64)] if j==0 or i%2==0 else [(cx,y+70),(cx-72,y-64),(cx+72,y-64)]
  polygon(d,pts,'#b3c9dd')
save(14,im,'P all upward triangles, Q alternates up and down, same size and hue.')
im,d=base('Hiasan pada kartu',660,1080)
d.rectangle((95,100,985,600),fill='white',outline=ink,width=5)
for x in [153,282,411,540,669,798,927]:
 for y in [157,543]:flower(d,x,y,36,5,'#ecc178')
for y in [285,414]:
 for x in [153,927]:flower(d,x,y,36,5,'#ecc178')
save(22,im,'Border-only original flower decorations; central field remains empty.')
def stemmotif(d,cx,cy,col='#7aab7b',dotcol='#ca8b42'):
 d.line((cx,cy-135,cx,cy+160),fill=ink,width=7)
 leaf(d,cx-110,cy+30,math.pi,92,col)
 d.line((cx-25,cy+30,cx,cy+30),fill=ink,width=5)
 dot(d,cx,cy-151,20,dotcol)
im,d=base('Satu unit hias',620,1050)
for y in range(115,550,24):d.line((525,y,525,y+11),fill='#a6b6c1',width=3)
stemmotif(d,525,330);save(39,im,'One left-pointing leaf at left of vertical stem and dot at upper center.')
im,d=base('Unit daun awal',560,1050);leaf(d,525,320,-math.pi/2,175,'#80b9a4',stem=True);save(42,im,'Pointed leaf facing up, asymmetric stem tail; original motif.')
im,d=base('Dua pita pada sambungan',610,1450)
# left and right fragments, blank insertion slot
for b in [(65,145,655,455),(795,145,1385,455)]:rr(d,b,'white',12)
for i,(kind,x)in enumerate([('L',210),('F',500),('L',910),('F',1100),('D',1280)]):
 if kind=='L':leaf(d,x,300,-math.pi/2,87)
 elif kind=='F':flower(d,x,300,82)
 else:dot(d,x,300,24)
label(d,725,300,'?',60)
label(d,360,506,'Pita kiri',32);label(d,1090,506,'Pita kanan',32)
save(62,im,'Left fragment leaf flower; blank insertion; right leaf flower dot.')
im,d=base('Unit hias empat kelopak rekaan',660,1050)
cx,cy=525,350
# symmetric pointed petals, diagonal-free and identical at each quarter-turn
for i in range(4):
 a=i*math.pi/2
 u=(math.cos(a),math.sin(a));v=(-u[1],u[0])
 pts=[(cx+80*u[0],cy+80*u[1]),(cx+175*u[0]-62*v[0],cy+175*u[1]-62*v[1]),(cx+245*u[0],cy+245*u[1]),(cx+175*u[0]+62*v[0],cy+175*u[1]+62*v[1])]
 polygon(d,pts,'#b3cbe0',ink)
dot(d,cx,cy,54,'#e2b463');save(63,im,'Four identical diamond petals pointing outward, centered dot, 90 degree rotational symmetry; not a named cultural motif.')
im,d=base('Enam salinan pada pita',550,1500)
d.rectangle((55,125,1445,440),fill='white',outline=ink,width=4)
for i,up in enumerate([True,False,True,True,True,False]):
 x=168+i*232;leaf(d,x,290,-math.pi/2 if up else math.pi/2,110,'#78a4bf',stem=True)
 label(d,x,475,str(i+1),27)
save(64,im,'Sequence up down up up up down; fourth orientation is wrong.')
im,d=base('Sketsa muka cap rekaan',620,1050)
stemmotif(d,525,335,'#d5b762','#b7768a');save(65,im,'Original abstract cap face: leaf left, point above. Mirror rule supplied in question.')
im,d=base('Delapan kelopak bernomor',850,1100)
cx,cy=550,450
for i in range(8):
 a=-math.pi/2+i*math.pi/4;u=(math.cos(a),math.sin(a));v=(-u[1],u[0])
 pt=[(cx+65*u[0],cy+65*u[1]),(cx+188*u[0]-54*v[0],cy+188*u[1]-54*v[1]),(cx+275*u[0],cy+275*u[1]),(cx+188*u[0]+54*v[0],cy+188*u[1]+54*v[1])]
 polygon(d,pt,'#d9e7ee')
 label(d,cx+335*u[0],cy+335*u[1],str(i+1),30)
dot(d,cx,cy,44,'#efc87a');save(76,im,'Eight identical numbered guide petals clockwise from top. No marked choices; numbers not part of motif.')
im,d,x=card_grid('Tiga unit daun rekaan',['P','Q','R'],1450,680)
for cx,t in zip(x,'PQR'):
 leaf(d,cx,335,-math.pi/2,198,'#91b99c','left' if t=='P'else 'right',t=='R')
save(78,im,'P pointed notch left, Q pointed notch right, R nonpointed rounded tip right notch.')
table(80,'Catatan tiga cuplikan',[('Cuplikan','Sela','Kategori tinta'),('P','1 mm','Sedikit'),('Q','4 mm','Banyak'),('R','4 mm','Sedikit')],'P/R differ only in gap; Q/R differ ink category, fictional sample data.',1300,29)
im,d=base('Arah unit pada sudut',720,1200)
x0,y0,x1,y1=235,125,965,638;d.rectangle((x0,y0,x1,y1),fill='white',outline=ink,width=5)
leaf(d,355,245,math.pi/4,105,'#8fb99d',stem=True)
# corners annotated, no target rotation displayed
dot(d,850,245,18,'#a7b6ba');dot(d,850,520,18,'#a7b6ba')
label(d,355,150,'Awal',25);label(d,850,150,'Kanan atas',25);label(d,850,594,'Kanan bawah',25)
dot(d,600,380,14,'#d3a76d');label(d,600,420,'Pusat',24)
save(85,im,'Original upper-left leaf points southeast; two target corners labeled, no rotations solved.')
im,d,x=card_grid('Unit awal dan hasil',['Awal','Hasil'],1420,640)
for cx,t in zip(x,['Awal','Hasil']):
 cy=312
 # same cross, colored flower, leaf, dot anchored to endpoints
 d.line((cx-175,cy,cx+175,cy),fill=ink,width=5)
 d.line((cx,cy-120,cx,cy+120),fill=ink,width=5)
 if t=='Awal':
  flower(d,cx,cy-135,56,4);leaf(d,cx-185,cy,math.pi,75);dot(d,cx+185,cy,20,'#689bb3')
 else:
  flower(d,cx,cy+135,56,4);leaf(d,cx+185,cy,0,75);dot(d,cx-185,cy,20,'#689bb3')
save(94,im,'Flower top→bottom, leaf left→right (also rotated), dot right→left; original schematic.')
table(95,'Catatan label dan ciri',[('Contoh','Ciri yang tidak ditemukan'),('P','Deretan garis miring'),('Q','Awan'),('R','Awan dan lonjong')],'Negative clues table only; each example one distinct category, no traditional artwork reproduced.',1380,30)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'rupa3-04.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='268',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='268',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,math.ceil(len(cards)/3)*270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=(i%3)*400;y=(i//3)*270;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
