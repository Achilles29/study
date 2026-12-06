"""Original visual-art diagrams for class 3 collage and print exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-269';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-rupa/05-kolase-serta-cetak'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'rupa3-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-rupa3-kolase-{n:03}-v{2 if n in (45,62,100) else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
def leaf_big(d,cx,cy,r=130,col='#79a972',outline=ink):
 # pointed organic shape with curved perimeter
 pts=[]
 for side in [1,-1]:
  for i in range(31):
   t=i/30
   if side==-1:t=1-t
   pts.append((cx+side*r*.59*math.sin(math.pi*t),cy+r*(1-2*t)))
 polygon(d,pts,col,outline)
 d.line((cx,cy-r*.85,cx,cy+r*.90),fill='#356658',width=5)
 for i in range(1,5):
  t=i/5
  y=cy+r*(.77-1.5*t);dx=r*.44*math.sin(math.pi*t)
  d.line((cx,y,cx+dx,y-r*.22),fill='#356658',width=3)
  d.line((cx,y,cx-dx,y-r*.22),fill='#356658',width=3)
im,d,x=card_grid('Sumber dan jejak cetak',['Daun pembawa warna','Jejak pada kertas'],1390,640)
leaf_big(d,x[0],322,153,'#81b884')
leaf_big(d,x[1],322,153,'#9fb7a1')
save(8,im,'Stylized leaf source and ink impression; source is lifted as stated in prompt.')
im,d=base('Gosokan tekstur (skema)',680,1450)
# left visible layer order, right observed pattern
rr(d,(80,115,670,575),'white',15);rr(d,(780,115,1370,575),'white',15)
leaf_big(d,365,346,140,'#9dc39a')
d.polygon([(155,165),(588,165),(588,380),(410,380),(330,525),(155,525)],fill='#e4eaf0',outline=ink)
label(d,350,200,'Kertas di atas',27);label(d,350,600,'Daun sebagai acuan tekstur',26)
# right gray rub silhouette with veins
leaf_big(d,1070,346,157,'#d5d9d9','#637b79');label(d,1075,600,'Pola urat yang tampak',26)
save(15,im,'Source leaf partially under paper, separate schematic result with vein pattern.')
im,d=base('Kolase pohon',650,1100)
d.rectangle((450,303,650,590),fill='#9d6c41',outline=ink,width=4)
for x in range(457,650,26):d.line((x,309,x,586),fill='#bc8760',width=3)
for cx,cy in [(390,225),(550,185),(710,225),(445,320),(650,320)]:
 d.ellipse((cx-125,cy-90,cx+125,cy+90),fill='#77a871',outline=ink,width=4)
 # simple textile-like hatch strokes inside each shape
 for yy in range(cy-60,cy+60,17):
  for xx in range(cx-85,cx+85,25):
   if ((xx-cx)/105)**2+((yy-cy)/72)**2<1:d.line((xx,yy,xx+13,yy+5),fill='#aac7a2',width=3)
label(d,220,525,'Batang:\nkertas',27);arrow(d,(330,515),(445,470),ink,4)
label(d,880,153,'Tajuk:\nkain',27);arrow(d,(825,200),(765,246),ink,4)
save(17,im,'Original collage-style tree, trunk paper and green textured canopy labeled.')
im,d=base('Model stensil berlubang',630,1050)
d.rectangle((240,125,810,550),fill='#b4cedf',outline=ink,width=5)
polygon(d,[(525,220),(390,465),(660,465)],'white')
label(d,525,374,'Bukaan',26)
save(20,im,'Blue stencil field has one triangular white opening.')
im,d,x=card_grid('Dua cara memakai bentuk daun',['P','Q'],1450,650)
# P visible leaf on card; callout source retained, Q printed silhouette alone
leaf_big(d,x[0],332,166,'#8fb681')
leaf_big(d,x[1],332,166,'#b4a26d')
label(d,x[0],510,'Daun tetap melekat',28);label(d,x[1],510,'Hanya jejak warna',28)
save(32,im,'P retains leaf material; Q shows print only, annotated; schematic original.')
im,d=base('Dua belahan dari persegi',640,1300)
# separate identical right isosceles pieces with their long sides highlighted
polygon(d,[(150,180),(520,180),(150,550)],blue)
polygon(d,[(780,180),(1150,550),(1150,180)],warm)
d.line((520,180,150,550),fill='#bc6b45',width=5);d.line((780,180,1150,550),fill='#bc6b45',width=5)
save(40,im,'Two congruent right-isosceles triangles with hypotenuse highlights. They can form a square by matching hypotenuses.')
im,d=base('Dua pola sayap',650,1300)
cx,cy=650,325
# mirror pairs via exact reflection
pts=[(570,320),(390,125),(155,155),(105,325),(272,470),(430,555),(570,420)]
polygon(d,pts,'#b5d1e3');polygon(d,[(2*cx-x,y)for x,y in pts],'#b5d1e3')
for y in range(100,570,25):d.line((cx,y,cx,y+12),fill='#8ea2ac',width=3)
save(44,im,'Two mirrored generic wing silhouettes, equal size, reflection axis.')
im,d=base('Model cetak penutup',650,1100)
d.rectangle((160,100,940,590),fill='#739dc1',outline=ink,width=4)
# leaf-like white cover sits over the designated region; label clearly cover, not yet result
leaf_big(d,550,345,175,'#e1e2d7','#6a6556')
label(d,550,566,'Daerah biru: di luar penutup',27,'white')
label(d,790,231,'Penutup',25,'white');arrow(d,(760,255),(641,325),'white',4)
save(45,im,'Blue exterior and pale removable leaf-shaped mask; result white shape according to given model.')
im,d=base('Tiga lapisan pada pita',690,1480);x0=200;cw=80
for j,(name,a,b,c)in enumerate([('Lapisan 1',0,8,'#d86a63'),('Lapisan 2',3,11,'#82af79'),('Lapisan 3',6,14,'#659dc3')]):
 y=158+j*160;label(d,95,y+42,name,24)
 d.rectangle((x0+a*cw,y,x0+b*cw,y+85),fill=c,outline=ink,width=4)
 for k in range(15):d.line((x0+k*cw,y+87,x0+k*cw,y+92),fill=ink,width=2)
for i in range(15):label(d,x0+i*cw,106,str(i),24)
save(61,im,'Layer extents 0–8 red,3–11 green,6–14 blue; stacks shown separate to compute visible segments.')
im,d,x=card_grid('Empat model penutup digital',['P','Q','R','S'],1540,670)
# equal square upper masks, white open ring/bowl, permanent orange region
for cx,t in zip(x,'PQRS'):
 y=315;d.rectangle((cx-150,165,cx+150,465),fill='#b4d5e7',outline=ink,width=4)
 d.ellipse((cx-116,y-116,cx+116,y+116),fill='white',outline=ink,width=3)
 if t in ('P','R'):d.ellipse((cx-60,y-60,cx+60,y+60),fill='#b4d5e7',outline=ink,width=3)
 if t=='R':d.rectangle((cx-8,y-117,cx+8,y-48),fill='#b4d5e7')
 if t=='S':d.ellipse((cx-60,y-60,cx+60,y+60),fill='#eda75b',outline=ink,width=3)
# extra legend strip below the original card labels
wide=Image.new('RGB',(1540,760),bg);wide.paste(im,(0,0));im=wide;d=ImageDraw.Draw(im)
label(d,770,713,'Biru muda: penutup sementara  •  Putih: bukaan  •  Jingga: bahan tertinggal',25)
save(62,im,'P center separate; Q full circular opening; R blue bridge connects center to outer mask; S permanent orange center. Original topology model.')
im,d=base('Bidang dan pilihan potongan',760,1500)
# empty 6x4 left, two pieces right
def grid_draw(d,x0,y0,w,h,cw,fill='white'):
 for y in range(h):
  for x in range(w):d.rectangle((x0+x*cw,y0+y*cw,x0+(x+1)*cw,y0+(y+1)*cw),fill=fill,outline=ink,width=2)
grid_draw(d,80,175,6,4,110)
grid_draw(d,945,175,2,2,110,blue);grid_draw(d,835,465,4,2,110,warm)
label(d,410,654,'Bidang 6 × 4',29);label(d,1055,427,'2 × 2',27);label(d,1055,703,'4 × 2',27)
save(64,im,'Empty 6×4 grid and sizes of two candidate piece types; no completed tiling.')
im,d=base('Dua tahap model penutup',655,1250)
for j,(desc,protected,col)in enumerate([('Tahap 1',{0,1},'#5c91bf'),('Tahap 2',{1,2},'#d46c65')]):
 y=140+j*225;label(d,140,y+73,desc,27)
 for i,t in enumerate('ABC'):
  x=300+i*270;rr(d,(x,y,x+255,y+145),blue if i in protected else col,12)
  label(d,x+127,y+45,t,30)
  label(d,x+127,y+103,'Ditutup'if i in protected else 'Terbuka',27)
save(65,im,'Stage1 A/B protected, C open blue; stage2 B/C protected, A open red; separate stages, no final composite.')
im,d,x=card_grid('Tiga catatan jejak',['P','Q','R'],1490,690)
for i,cx in enumerate(x):
 b=(cx-145,155,cx+145,445);d.rectangle(b,fill='#9cbfdb',outline=ink,width=4)
 # blank marked corner appears TL, BR, TL
 if i in (0,2):pts=[(cx-145,155),(cx-65,155),(cx-145,235)];sx,sy=cx-122,177
 else:pts=[(cx+145,445),(cx+65,445),(cx+145,365)];sx,sy=cx+122,422
 polygon(d,pts,'white',ink);dot(d,sx,sy,11,'#c26c50')
 label(d,cx,503,['Arah awal','Setengah putaran','Media baru, arah awal'][i],24)
save(69,im,'Defect and corner marker follow TL→BR→TL while media changed last.')
im,d,x=card_grid('Tampilan depan dua model',['P','Q'],1390,660)
for cx,t in zip(x,['P','Q']):
 d.rectangle((cx-205,145,cx+205,473),fill='#252c35',outline=ink,width=3)
 # white silhouette no veins, identical template
 pts=[]
 for side in [1,-1]:
  for i in range(31):
   a=i/30 if side==1 else 1-i/30;pts.append((cx+side*72*math.sin(math.pi*a),309+134*(1-2*a)))
 polygon(d,pts,'white',None)
 label(d,cx,529,'Daerah dasar terlindung'if t=='P'else 'Bahan putih ditambahkan',24)
save(77,im,'Both show identical white leaf on dark field; labels distinguish protected substrate versus permanent added material.')
table(79,'Catatan tiga bahan',[('Bahan','Permukaan','Kelenturan'),('P','Licin','Lentur'),('Q','Kasar','Lentur'),('R','Licin','Kaku')],'P/R/Q constraints one each.',1250,29)
im,d=base('Bingkai petak',675,1050);x0=250;y0=112;cw=130
for r in range(4):
 for k in range(4):
  d.rectangle((x0+k*cw,y0+r*cw,x0+(k+1)*cw,y0+(r+1)*cw),fill='#c7a8db'if r in (1,2)and k in (1,2)else 'white',outline=ink,width=3)
save(82,im,'4×4 grid, central 2×2 occupied, surrounding 12 cells unfilled.')
im,d=base('Dua tahap model 3 × 3',670,1480)
for j,mode in enumerate(['Baris atas','Kolom kiri']):
 x0=130+j*760;y0=125;cw=145
 for r in range(3):
  for k in range(3):
   fill='#dc7169'if j==0 and r==0 else '#6a9bc2'if j==1 and k==0 else 'white'
   d.rectangle((x0+k*cw,y0+r*cw,x0+(k+1)*cw,y0+(r+1)*cw),fill=fill,outline=ink,width=3)
 label(d,x0+217,601,mode,32)
save(83,im,'Separate masks: red top row stage1, blue left column stage2; no final composite.')
im,d=base('Susunan awal akuarium',730,1000)
for i,(t,col)in enumerate([('Batu','#d6cabc'),('Gelembung','#c9e4ef'),('Ikan','#efd1a4')]):
 y=126+i*180;rr(d,(260,y,740,y+158),col,14);label(d,500,y+79,t,38)
save(87,im,'Initial order top-to-bottom rock, bubbles, fish.')
im,d=base('Dua dokumentasi kartu (skema)',900,1450)
# first orientation mark above; second marker below inverted
for i,(t,rows)in enumerate([('Awal',['Pohon','Awan','Kolam','Rumah']),('Akhir (terbalik)',['Rumah','Kolam','Pohon','Awan'])]):
 x0=80+i*730;y0=190;cw=260
 for q,name in enumerate(rows):
  x=x0+(q%2)*cw;y=y0+(q//2)*cw
  d.rectangle((x,y,x+cw,y+cw),fill={'Pohon':green,'Awan':'#e8eef3','Kolam':blue,'Rumah':warm}[name],outline=ink,width=4)
  label(d,x+cw/2,y+cw/2,name,30)
 label(d,x0+260,90,t,30)
 if i==0:arrow(d,(x0+260,180),(x0+260,120),ink,5)
 else:arrow(d,(x0+260,720),(x0+260,805),ink,5)
 label(d,x0+260,850,'Tanda atas kartu' if i==1 else 'Tanda atas menghadap ke atas',25)
save(88,im,'Initial tree/cloud/pond/house; rotated final house/pond/tree/cloud, orientation marker.')
im,d,x=card_grid('Dua pola kelopak',['A','B'],1400,650)
# angles clockwise from top, left below corresponds index3 when n5
for idx,cx in enumerate(x):
 cy=325
 for i in range(5):
  if (idx==0 and i==0)or(idx==1 and i==3):continue
  a=-math.pi/2+i*2*math.pi/5;xx=cx+158*math.cos(a);yy=cy+158*math.sin(a)
  d.ellipse((xx-59,yy-59,xx+59,yy+59),fill='#e3b875',outline=ink,width=4)
 # omit center to avoid adding overlap beyond petals
save(90,im,'A lacks top petal, B lacks lower-left petal, other three overlap exactly.')
table(98,'Catatan empat rancangan',[('Versi','Ukuran motif','Latar'),('P','Kecil','Putih'),('Q','Kecil','Biru'),('R','Besar','Biru'),('S','Besar','Putih')],'P/S and Q/R isolate size in each background.',1250,29)
im,d=base('Bidang bahan dan satu kartu sayap',700,1500)
x0,y0,cw=100,130,115
grid_draw(d,x0,y0,6,4,cw,'#e9eef2')
# direction arrow outside the grid distinguishes orientation from unit divisions
arrow(d,(845,210),(845,460),ink,5);label(d,895,335,'Arah\ngaris',23)
grid_draw(d,1015,130,2,3,cw,warm)

label(d,445,625,'6 cm × 4 cm',29);label(d,1130,522,'2 cm × 3 cm',29)
save(100,im,'Six by four material grid, vertical direction; 2 by3 card, no completed packing.')
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'rupa3-05.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='269',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='269',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,math.ceil(len(cards)/3)*270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=(i%3)*400;y=(i//3)*270;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
