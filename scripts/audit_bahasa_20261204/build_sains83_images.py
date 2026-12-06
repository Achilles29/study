"""Original illustrative observations and fictional evidence cards, grade1 animal observations."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-83';S.mkdir(exist_ok=True);assert not (S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sains-olimpiade-ipa/03-hewan-tempat-hidup-dan-kebutuhan';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#2a3c35';green='#5b9c63';yellow='#e8b750';blue='#5390c0';red='#d16658';brown='#af7851';pale='#fffdf8';bg='#edf5ec';grey='#919da5';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def tx(d,x,y,t,z=24,c=ink):d.multiline_text((x,y),str(t),font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=5)
def rect(d,b,c=pale):d.rounded_rectangle(b,radius=9,fill=c,outline='#91a996',width=3)
def line(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def ellipse(d,b,c,outline=ink,w=2):d.ellipse(b,fill=c,outline=outline,width=w)
def base(w,h,t):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);tx(d,w/2,35,t,29);return im,d
def plant(d,cx,cy,leaves=3,stem=68,s=1,kind='plant'):
 def pt(x,y):return(cx+x*s,cy+y*s)
 def poly(points,c):d.polygon([pt(*v)for v in points],fill=c,outline=ink)
 def e(x,y,rx,ry,c):ellipse(d,(*pt(x-rx,y-ry),*pt(x+rx,y+ry)),c)
 poly([(-39,9),(39,9),(30,47),(-30,47)],brown);line(d,[pt(-39,10),pt(39,10)],ink,3)
 line(d,[pt(0,8),pt(0,8-stem)],'#41724a',max(3,round(6*s)))
 for j in range(leaves):
  y=1-stem*(j+1)/(leaves+1);sgn=-1 if j%2==0 else 1
  x=sgn*20;e(x,y,22,10,green);line(d,[pt(0,y+3),pt(x,y)],'#41724a',2)
 if kind in ('flower','pepper'):
  if kind=='flower':
   for a in range(0,360,72):
    t=math.radians(a);e(0+15*math.cos(t),8-stem+15*math.sin(t),13,13,red)
   e(0,8-stem,10,10,yellow)
  else:e(18,-stem*.42,7,21,red)
def icon(d,cx,cy,k,s=1):
 def pt(x,y):return(cx+x*s,cy+y*s)
 def e(x,y,rx,ry,c):ellipse(d,(*pt(x-rx,y-ry),*pt(x+rx,y+ry)),c)
 def p(v,c):d.polygon([pt(*x)for x in v],fill=c,outline=ink)
 def r(x1,y1,x2,y2,c):d.rectangle((*pt(x1,y1),*pt(x2,y2)),fill=c,outline=ink,width=2)
 def l(v,c=ink,w=3):line(d,[pt(*x)for x in v],c,w)
 if k in ('plant','flower','pepper'):plant(d,cx,cy+20*s,3,78,s,k)
 elif k=='tree':
  r(-10,0,10,53,brown);e(0,-31,47,40,green);e(-24,-5,28,28,green);e(26,-5,29,26,green)
 elif k=='stone':e(0,12,51,31,grey);l([(-29,-4),(-14,-14),(2,-16)],'#c7d0d5',4)
 elif k=='ball':e(0,0,45,45,blue);l([(-42,5),(0,-15),(42,5)],pale,4);l([(0,-45),(0,-15),(0,42)],pale,4)
 elif k=='butterfly':
  e(-29,-20,30,34,yellow);e(29,-20,30,34,yellow);e(-23,19,23,23,red);e(23,19,23,23,red);e(0,0,9,47,brown);l([(-4,-44),(-20,-58)],ink,3);l([(4,-44),(20,-58)],ink,3)
 elif k in ('cat','toycat','rabbit'):
  col='#ddae83' if k!='toycat' else '#bdc5cf'
  e(0,20,37,34,col);e(-24,46,15,10,col);e(24,46,15,10,col);e(0,-25,29,25,col)
  if k=='rabbit':
   e(-12,-60,10,33,col);e(12,-60,10,33,col)
  else:p([(-25,-35),(-28,-64),(-7,-40)],col);p([(25,-35),(28,-64),(7,-40)],col);l([(25,24),(47,13),(52,-10)],brown,7)
  e(-10,-29,3,3,ink);e(10,-29,3,3,ink);e(0,-20,4,3,red)
  if k=='toycat':l([(-17,11),(-10,16),(-3,11),(4,16),(11,11)],ink,2)
 elif k=='fish':
  e(0,0,45,29,blue);p([(-38,0),(-70,-32),(-70,32)],blue);e(24,-7,5,5,ink);p([(-5,5),(-22,25),(10,21)],'#8fc2d4')
 elif k in ('bird','duck','chick','chicken'):
  col=yellow if k in ('chick','duck') else '#c38c60' if k=='chicken' else '#80a6cb'
  e(-5,15,42 if k!='chick' else 29,30 if k!='chick' else 24,col)
  e(27,-21,23,22,col);e(33,-25,4,4,ink);p([(47,-25),(65,-16),(47,-9)],yellow)
  e(-6,15,24,14,'#cf9a45' if k in ('duck','chick')else '#b17b4c' if k=='chicken'else blue)
  l([(-12,40),(-12,56),(-24,58)],brown,4);l([(15,41),(15,56),(27,58)],brown,4)
  if k=='chicken':
   for x in (12,25,38):e(x,-49,8,13,red)
   p([(-30,5),(-62,-40),(-66,7)],brown)
 elif k=='egg':e(0,0,35,47,'#e8d9b7')
 elif k=='pot':p([(-46,-25),(46,-25),(34,47),(-34,47)],brown);e(0,-25,46,13,'#694936')
 elif k=='book':r(-43,-49,43,49,blue);l([(-31,-48),(-31,48)],pale,4);r(-18,-23,30,6,pale)
 elif k=='bench':
  r(-61,-35,61,-12,brown);r(-61,5,61,22,brown);l([(-51,20),(-51,51)],ink,6);l([(51,20),(51,51)],ink,6);l([(-51,-16),(-51,6)],ink,6);l([(51,-16),(51,6)],ink,6)
 elif k=='umbrella':
  d.pieslice((*pt(-61,-54),*pt(61,48)),180,360,fill=red,outline=ink,width=3);l([(0,-3),(0,45),(12,53),(20,48)],ink,4)
 elif k=='basket':
  p([(-55,-10),(55,-10),(43,45),(-43,45)],brown);d.arc((*pt(-38,-56),*pt(38,17)),180,360,fill=ink,width=4)
  for x in range(-32,33,16):l([(x,-5),(x,38)],'#e5bc8c',2)
 elif k=='car':
  r(-56,-12,56,28,red);p([(-30,-12),(-15,-44),(30,-44),(47,-12)],red);e(-32,29,14,14,ink);e(34,29,14,14,ink);r(-13,-37,23,-17,'#bcd8e4')
 elif k=='paperleaf':
  r(-47,-47,47,47,pale);e(0,0,31,17,green);l([(-27,19),(27,-19)],ink,3)
 elif k=='paperflower':
  r(-48,-48,48,48,pale);l([(0,10),(0,37)],green,5)
  for a in range(0,360,72):e(17*math.cos(math.radians(a)),-10+17*math.sin(math.radians(a)),13,13,red)
  e(0,-10,10,10,yellow)
 elif k=='seed':e(0,0,37,23,brown)
 else:raise ValueError(k)
names={'plant':'Tanaman','flower':'Bunga hidup','pepper':'Tanaman cabai','stone':'Batu','ball':'Bola','tree':'Pohon','cat':'Kucing','toycat':'Boneka kucing','rabbit':'Kelinci','fish':'Ikan','bird':'Burung','duck':'Bebek','chick':'Anak ayam','chicken':'Ayam besar','egg':'Telur','pot':'Pot kosong','book':'Buku kertas','bench':'Bangku','umbrella':'Payung','basket':'Keranjang','car':'Mobil mainan','paperleaf':'Hiasan daun','paperflower':'Hiasan kertas','seed':'Biji kering','butterfly':'Kupu-kupu'}
# Additional original symbols for animal groups and locations.
baseicon=icon
def icon(d,cx,cy,k,s=1):
 def pt(x,y):return(cx+x*s,cy+y*s)
 def e(x,y,rx,ry,c):ellipse(d,(*pt(x-rx,y-ry),*pt(x+rx,y+ry)),c)
 def p(v,c):d.polygon([pt(*x)for x in v],fill=c,outline=ink)
 def r(x1,y1,x2,y2,c):d.rectangle((*pt(x1,y1),*pt(x2,y2)),fill=c,outline=ink,width=2)
 def l(v,c=ink,w=4):line(d,[pt(*x)for x in v],c,w)
 if k=='snail':
  e(-10,24,50,18,yellow);e(-18,-8,30,30,brown);d.arc((*pt(-38,-28),*pt(2,12)),20,320,fill=pale,width=max(2,int(4*s)));e(33,14,17,15,yellow);l([(36,2),(43,-20)]);l([(26,2),(20,-20)]);e(43,-20,4,4,ink);e(20,-20,4,4,ink)
 elif k=='squirrel':
  e(25,0,26,51,brown);e(-8,23,37,25,'#d5a16d');e(-32,-14,23,22,'#d5a16d');p([(-41,-30),(-38,-53),(-25,-30)],brown);p([(-20,-30),(-14,-49),(-8,-25)],brown);e(-40,-15,4,4,ink);e(-32,43,14,8,'#d5a16d')
 elif k=='turtle':
  e(-12,8,50,36,'#78a16b');e(48,12,17,14,green);e(52,8,3,3,ink)
  for x in [-34,18]:e(x,39,16,9,green)
  l([(-47,-7),(-13,-23),(21,-6),(26,20),(-20,33),(-47,8),(-47,-7)],'#476c42',3)
 elif k=='bee':
  e(-5,-14,22,29,'#cfebef');e(18,-16,22,29,'#cfebef');e(0,9,38,22,yellow)
  for x in (-16,4,23):l([(x,-8),(x+3,27)],ink,6)
  e(38,9,14,13,yellow);e(42,5,3,3,ink);l([(43,-2),(51,-15)])
 elif k=='hoof':
  p([(-17,-55),(16,-55),(12,12),(35,35),(28,47),(-31,47),(-33,28),(-13,12)],brown)
 elif k=='paw':
  e(0,20,31,24,brown)
  for x,y in [(-30,-11),(-10,-29),(13,-29),(31,-10)]:e(x,y,12,15,brown)
 elif k=='footweb':
  l([(0,-52),(0,-6)],brown,9);p([(0,-9),(-44,34),(-25,36),(-10,46),(4,34),(24,43),(46,33)],yellow)
  for x in (-34,0,34):l([(0,-8),(x,34)],brown,3)
 elif k=='footbird':
  l([(0,-56),(0,1)],brown,9)
  for x in [-38,-12,17]:l([(0,1),(x,37),(x-8,42)],brown,6)
  l([(0,1),(31,-19)],brown,6)
 elif k=='wing':
  p([(-57,7),(-27,-41),(8,-48),(48,-29),(57,3),(32,34),(-4,48),(-37,35)],blue)
  for x1,y1,x2,y2 in [(-35,-6,24,25),(-20,-24,47,8),(-47,10,2,43)]:l([(x1,y1),(x2,y2)],pale,3)
 elif k=='fishtail':
  p([(-5,-4),(-54,-42),(-54,42)],blue);e(42,0,48,29,blue);l([(-45,0),(-5,-4)],pale,2)
 elif k=='fin':
  e(0,4,52,30,blue);p([(-16,-20),(-4,-52),(20,-21)],blue);p([(-5,8),(-22,33),(17,28)],yellow);e(34,-2,4,4,ink)
 elif k=='beak':
  e(-20,0,36,32,blue);p([(9,-16),(61,0),(8,19)],yellow);e(-10,-10,5,5,ink)
 elif k=='rabbitfoot':
  e(0,3,30,46,'#d7ad86');e(-17,36,17,14,'#d7ad86');e(12,36,18,14,'#d7ad86')
 elif k=='shell':
  e(0,0,51,36,green);l([(-44,-6),(-16,-27),(21,-20),(38,9),(4,29),(-30,18),(-44,-6)],ink,3);l([(-16,-27),(-9,24)],ink,3)
 else:baseicon(d,cx,cy,k,s)
names.update({'snail':'Siput','squirrel':'Tupai','turtle':'Kura-kura','bee':'Lebah','hoof':'Kuku kuda','paw':'Telapak kucing','footweb':'Kaki berselaput','footbird':'Jari burung','wing':'Sayap','fishtail':'Ekor ikan','fin':'Sirip ikan','beak':'Paruh','rabbitfoot':'Kaki kelinci','shell':'Tempurung'})
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'sa1-03.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-sains-hewan-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():assert p.read_bytes()==data,fn
 else:p.write_bytes(data)
 files[fn]=hashlib.sha256(data).hexdigest();cards[str(n)]={'file':fn,'answer':ans,'description':desc}
def icons(n,title,ks,ans,desc,caption=True):
 m=len(ks);w=1080;im,d=base(w,340,title);cw=(w-42)/m
 for i,k in enumerate(ks):
  x=20+i*cw;rect(d,(x,76,x+cw-10,318));icon(d,x+(cw-10)/2,182,k,.95)
  if caption:tx(d,x+(cw-10)/2,270,names[k],19)
  tx(d,x+(cw-10)/2,298,'PQRS'[i],22)
 save(n,im,ans,desc)
def table(n,title,heads,rows,ans,desc,w=1200,widths=None):
 h=74+83*(len(rows)+1)+12;im,d=base(w,h,title);rect(d,(20,76,w-20,h-10));weights=widths or [1]*len(heads);edges=[30]
 for z in weights:edges.append(edges[-1]+(w-60)*z/sum(weights))
 def cell(a,b,y,t,z=24):
  t=str(t);f=ImageFont.truetype(font,z)
  while max(f.getlength(x)for x in t.splitlines())>b-a-16 and z>13:z-=1;f=ImageFont.truetype(font,z)
  tx(d,(a+b)/2,y,t,z)
 for j,t in enumerate(heads):cell(edges[j],edges[j+1],116,t,21)
 for i,row in enumerate(rows):
  y=76+83*(i+1);line(d,[(30,y),(w-30,y)],'#a2b8a9',2)
  for j,t in enumerate(row):cell(edges[j],edges[j+1],y+41,t)
 save(n,im,ans,desc)
def panel_grid(n,title,labels,draw,ans,desc,h=700):
 w=1140;im,d=base(w,h,title);cols=2 if len(labels)==4 else len(labels)
 rows=2 if len(labels)==4 else 1;cw=(w-44)/cols;rh=(h-90)/rows
 for i,label in enumerate(labels):
  x=20+i%cols*cw;y=76+i//cols*rh;rect(d,(x,y,x+cw-10,y+rh-10));draw(d,x,y,cw-10,rh-10,label);tx(d,x+(cw-10)/2,y+rh-31,label,22)
 save(n,im,ans,desc)
def ground(d,x,y,w,h,c='#e7cf93'):
 d.rectangle((x+18,y+h*.60,x+w-18,y+h-43),fill=c,outline=ink,width=2)
def pond(d,x,y,w,h):
 d.ellipse((x+30,y+h*.44,x+w-30,y+h-45),fill='#b5dce5',outline=blue,width=3)
def branch(d,x,y,w,h):
 line(d,[(x+w*.14,y+h*.61),(x+w*.81,y+h*.61)],brown,14)
 line(d,[(x+w*.20,y+34),(x+w*.20,y+h*.72)],brown,19)
def fruitbranch(d,x,y,w,h,fruit=True):
 branch(d,x,y,w,h)
 if fruit:
  for xx in (x+w*.55,x+w*.72):
   line(d,[(xx,y+h*.61),(xx,y+h*.54)],green,4);ellipse(d,(xx-11,y+h*.54-18,xx+11,y+h*.54+4),red)
def activity(d,x,y,w,h,k,l):
 ground(d,x,y,w,h)
 if k=='duck_swim':
  pond(d,x,y,w,h);icon(d,x+w*.53,y+h*.53,'duck',.72);tx(d,x+w/2,y+27,'Berenang',19)
 elif k=='duck_walk':
  icon(d,x+w*.53,y+h*.56,'duck',.77);tx(d,x+w/2,y+27,'Berjalan',19)
 elif k=='duck_stand':
  pond(d,x+w*.50,y,w*.48,h);icon(d,x+w*.29,y+h*.56,'duck',.67);tx(d,x+w/2,y+27,'Berdiri di tepi',19)
 elif k=='duck_rest':
  icon(d,x+w*.53,y+h*.61,'duck',.67);tx(d,x+w/2,y+27,'Beristirahat',19)
 elif k=='fish_pond':
  pond(d,x,y,w,h);icon(d,x+w/2,y+h*.65,'fish',.78);tx(d,x+w/2,y+27,'Ikan mas di kolam air tawar',19)
 elif k=='bird_branch':
  branch(d,x,y,w,h);icon(d,x+w*.55,y+h*.46,'bird',.68);tx(d,x+w/2,y+27,'Hinggap di dahan',19)
 elif k=='bird_fruit':
  fruitbranch(d,x,y,w,h);icon(d,x+w*.34,y+h*.47,'bird',.68);ellipse(d,(x+w*.43-10,y+h*.43-10,x+w*.43+10,y+h*.43+10),red);tx(d,x+w/2,y+27,'Mengambil buah',19)
 elif k=='rabbit_grass':
  icon(d,x+w/2,y+h*.56,'rabbit',.77);tx(d,x+w/2,y+27,'Di rumput',19)
 elif k=='squirrel_hole':
  xx=x+w/2;d.rectangle((xx-60,y+42,xx+60,y+h-53),fill=brown,outline=ink,width=3);ellipse(d,(xx-43,y+h*.30,xx+43,y+h*.70),'#614735');icon(d,xx,y+h*.53,'squirrel',.48);tx(d,x+w/2,y+27,'Rongga pohon',19)
 else:raise ValueError(k)
icons(2,'Empat hewan',['fish','rabbit','butterfly','snail'],'R','R butterfly.')
icons(5,'Empat bentuk kaki',['footbird','footweb','paw','hoof'],'Q','Q webbing between toes.',False)
def nesting(d,x,y,w,h,l):
 ground(d,x,y,w,h)
 if l=='P':
  branch(d,x,y,w,h);cx=x+w*.55;cy=y+h*.57
  ellipse(d,(cx-55,cy-19,cx+55,cy+23),brown)
  for j in range(3):ellipse(d,(cx+(-26+26*j)-10,cy-35,cx+(-26+26*j)+10,cy-6),'#f9ebbc')
  tx(d,x+w/2,y+27,'Sarang dan telur',19)
 elif l=='Q':
  pond(d,x,y,w,h);tx(d,x+w/2,y+27,'Kolam',19)
 elif l=='R':
  icon(d,x+w/2,y+h*.55,'stone',.9);tx(d,x+w/2,y+27,'Batu',19)
 else:
  for j in range(5):line(d,[(x+60+j*(w-120)/4,y+h*.7),(x+50+j*(w-120)/4,y+h*.58)],green,5)
  tx(d,x+w/2,y+27,'Padang rumput',19)
panel_grid(8,'Empat tempat',list('PQRS'),nesting,'P','P visible nest with eggs on branch.')
icons(11,'Empat hewan',['fish','chicken','cat','snail'],'S','S shell snail.')
table(14,'Usulan pasangan hewan dan alat gerak',['Kartu','Hewan','Alat untuk gerak pada catatan'],[['P','Ikan mas','Sayap'],['Q','Ikan mas','Sirip'],['R','Ikan mas','Kaki berselaput'],['S','Ikan mas','Paruh']],'Q','Only Q fin.',widths=[1,2,4])
panel_grid(17,'Empat kegiatan bebek',list('PQRS'),lambda d,x,y,w,h,l:activity(d,x,y,w,h,{'P':'duck_walk','Q':'duck_stand','R':'duck_swim','S':'duck_rest'}[l],l),'R','R duck swims in water.')
icons(20,'Empat bagian tubuh',['fishtail','beak','rabbitfoot','shell'],'P','P fish tail.',True)
panel_grid(23,'Empat tempat beristirahat atau bergerak',list('PQRS'),lambda d,x,y,w,h,l:activity(d,x,y,w,h,{'P':'bird_branch','Q':'squirrel_hole','R':'duck_swim','S':'rabbit_grass'}[l],l),'Q','Q squirrel in tree cavity.')
panel_grid(26,'Empat hewan dan tempat',list('PQRS'),lambda d,x,y,w,h,l:activity(d,x,y,w,h,{'P':'duck_swim','Q':'rabbit_grass','R':'bird_branch','S':'fish_pond'}[l],l),'S','S fish freshwater pond.',h=650)
table(29,'Empat kebutuhan',['Kartu','Kebutuhan'],[['P','Makanan'],['Q','Air'],['R','Tempat kering untuk berteduh'],['S','Ruang bergerak']],'R','R shelter.',widths=[1,3])
# Two labeled schematic anatomical details, not a procedure.
im,d=base(1130,490,'Dua cara bergerak di air')
for i,l in enumerate(('Ikan mas','Bebek')):
 x=20+550*i;rect(d,(x,76,x+535,460));tx(d,x+268,111,l,23)
 d.rectangle((x+26,223,x+509,430),fill='#b7dae4',outline=blue,width=2)
 if i==0:
  icon(d,x+270,295,'fish',1.65);# point to lower fin
  line(d,[(x+420,375),(x+288,328)],ink,6);d.polygon([(x+288,328),(x+312,327),(x+301,347)],fill=ink)
  tx(d,x+425,397,'Sirip',21)
 else:
  # top half simplified duck body, exactly two attached webbed feet.
  ellipse(d,(x+195,235,x+330,315),yellow);ellipse(d,(x+285,177,x+347,241),yellow);ellipse(d,(x+322,192,x+333,203),ink)
  d.polygon([(x+342,201),(x+371,212),(x+342,223)],fill=yellow,outline=ink)
  ellipse(d,(x+220,250,x+295,294),'#cf9a45')
  icon(d,x+234,338,'footweb',.64);icon(d,x+299,338,'footweb',.64)
  line(d,[(x+421,375),(x+311,366)],ink,6);d.polygon([(x+311,366),(x+334,354),(x+332,374)],fill=ink)
  tx(d,x+425,397,'Kaki berselaput',18)
save(31,im,'ikan menggunakan sirip; bebek mengayuh dengan kaki berselaput','Pointed lower fish fin and duck webbed feet.')
panel_grid(34,'Dua catatan burung',['Awal','Akhir'],lambda d,x,y,w,h,l:activity(d,x,y,w,h,'bird_fruit' if l=='Awal'else'bird_branch',l),'sumber makanan dan tempat hinggap','Fruit and perch on tree.',h=400)
table(37,'Catatan tempat dan gerak',['Kartu','Hewan','Kegiatan yang dilihat'],[['P','Ikan mas','Berenang di kolam'],['Q','Merpati','Dari tanah terbang ke dahan'],['R','Kelinci','Melompat di rumput'],['S','Siput','Merayap di tanah']],'Q','Q ground to branch flight.',widths=[1,2,4])
im,d=base(1050,365,'Dua bagian taman')
for i,(l,count)in enumerate([('P',3),('Q',5)]):
 x=20+i*515;rect(d,(x,78,x+500,340));tx(d,x+250,112,f'Bagian {l}',22)
 for j in range(count):
  xx=x+75+(j%3)*174;yy=185+(j//3)*95;icon(d,xx,yy,'bird',.62)
save(40,im,'bagian Q','P 3, Q 5 bird symbols.')
panel_grid(43,'Bebek pada dua waktu',['P','Q'],lambda d,x,y,w,h,l:activity(d,x,y,w,h,'duck_swim'if l=='P'else'duck_walk',l),'bebek dalam catatan menggunakan air dan darat untuk bergerak','P swimming water, Q land walk.',h=400)
icons(46,'Tiga bagian tubuh',['wing','fin','shell'],'P dan Q','Wing P flight, fin Q swimming, shell R protection.')
table(49,'Pasangan hewan dan gerak',['Kartu','Hewan pertama','Hewan kedua'],[['P','Kucing berjalan','Kelinci melompat'],['Q','Merpati terbang','Bebek berjalan'],['R','Ikan berenang dengan sirip','Bebek mengayuh di air'],['S','Siput merayap','Ayam berjalan']],'R','Both aquatic movement different structures.',widths=[1,3,3])
table(52,'Tempat dan kegiatan',['Kartu','Tempat','Kegiatan yang terlihat'],[['P','Pohon buah','Burung mengambil buah'],['Q','Pohon','Burung hinggap'],['R','Rumput','Kelinci melompat'],['S','Kolam','Ikan berenang']],'P','P feeding on tree fruit.',widths=[1,2,4])
table(55,'Daftar kebutuhan (✓ = tercatat tersedia)',['Kartu','Makanan','Air','Tempat berlindung','Ruang bergerak'],[['P','✓','✓','✓','—'],['Q','✓','✓','—','✓']],'tempat berlindung','Q missing shelter report.')
table(58,'Empat kegiatan hewan',['Kartu','Hewan','Tempat dan gerak'],[['P','Kelinci','Melompat di rumput'],['Q','Ayam','Berjalan di tanah'],['R','Kucing','Berjalan di halaman'],['S','Siput','Merayap di tanah lembap']],'S','S crawl on land.',widths=[1,2,4])
table(61,'Bagian tubuh dan gerak',['Kartu','Hewan','Bagian tubuh','Gerak tercatat'],[['P','Ikan mas','Sirip','Berenang'],['Q','Ayam','Dua kaki tanpa selaput','Berjalan'],['R','Bebek','Dua kaki berselaput','Berjalan dan berenang'],['S','Merpati','Dua kaki tanpa selaput','Berjalan dan terbang']],'R','Only 2 webbed legs & both walk swim.',widths=[1,1.5,3,3])
table(63,'Daftar kebutuhan (✓ = tercatat tersedia)',['Kartu','Makanan','Air','Tempat berlindung','Ruang bergerak'],[['P','✓','✓','—','✓'],['Q','✓','—','✓','✓']],'tempat berlindung, lalu air','Q shelter yes P not recorded; P water yes Q not recorded.')
table(65,'Dua catatan kegiatan',['Kartu','Pagi','Sore'],[['P','Di pohon; makan buah','Di pagar; istirahat'],['Q','Di pohon A; makan buah','Di pohon A; istirahat'],['R','Di pagar; hinggap','Di pagar; istirahat'],['S','Di pohon B; makan buah','Di pohon B; makan buah']],'Q','Q same location feeding and resting.',widths=[1,3,3])
def area(d,x,y,w,h,l):
 ground(d,x,y,w,h)
 if l in 'PRS':pond(d,x,y,w,h);tx(d,x+w/2,y+h*.66,'Kolam tawar',18)
 if l in 'PQS':
  for xx in (x+65,x+104):
   line(d,[(xx,y+h*.63),(xx,y+h*.39)],green,7);ellipse(d,(xx-15,y+h*.41-8,xx+15,y+h*.41+9),green)
 if l in 'QRS':
  icon(d,x+w*.80,y+h*.43,'tree',.60)
 info={'P':'Tanaman tepi air • tanpa naungan','Q':'Tanaman dan naungan • tanpa kolam','R':'Naungan • tanpa tanaman tepi air','S':'Tanaman tepi air dan naungan'}[l]
 tx(d,x+w/2,y+25,info,17)
panel_grid(67,'Empat area taman rekaan',list('PQRS'),area,'S','S all3 mapped features.')
# Separate three scenes, chronological labels above.
im,d=base(1140,440,'Posisi bebek pada tiga waktu')
for i,(l,t,k)in enumerate([('R','Sore','duck_stand'),('Q','Siang','duck_swim'),('P','Pagi','duck_walk')]):
 x=20+i*373;rect(d,(x,76,x+360,415));tx(d,x+180,101,t,21);activity(d,x,115,360,268,k,l);tx(d,x+180,390,l,23)
save(69,im,'P, Q, R','Chronology P morning land, Q mid water, R evening shore.')
table(71,'Empat catatan kunjungan',['Kartu','Kegiatan pertama','Kegiatan kedua'],[['P','Burung hinggap di dahan','Burung hinggap lagi'],['Q','Burung mengambil buah','Burung terbang'],['R','Burung mengambil buah','Burung bertumpu pada dahan'],['S','Burung terbang','Burung lewat di udara']],'R','R fruit food + perch.',widths=[1,3,3])
table(73,'Jumlah burung yang tercatat',['Lokasi','Hinggap di pohon','Mencari makan di rumput'],[['P',4,2],['Q',2,4],['R',2,3],['S',3,4]],'Q','Q total6, grass>tree.')
table(75,'Empat usulan keterangan',['Kartu','Hewan dan lokasi','Alat gerak yang ditulis'],[['P','Ikan mas berenang di air','Kaki'],['Q','Bebek mengayuh di air','Kaki berselaput'],['R','Merpati terbang','Sayap'],['S','Kelinci melompat','Kaki']],'P','P incorrect tool, correct location.',widths=[1,3,3])
# two compact drawings followed by four alternative reports
im,d=base(1220,725,'Dua kunjungan seekor lebah')
for i,where in enumerate(['Bunga','Batu']):
 x=20+i*600;rect(d,(x,76,x+580,320));icon(d,x+275,207 if i==0 else 232,'flower' if i==0 else 'stone',.95);icon(d,x+(325 if i==0 else 300),158 if i==0 else 192,'bee',.6);tx(d,x+290,294,'Tempat '+str(i+1),22)
for i,(l,t)in enumerate([('P','Lebah pasti makan di kedua tempat'),('Q','Lebah hanya mendapat makanan dari batu'),('R','Lebah tidak pernah mendatangi bunga'),('S','Lebah mendatangi bunga lalu berada dekat batu')]):
 y=340+89*i;rect(d,(20,y,1200,y+77));tx(d,70,y+39,l,24);tx(d,620,y+39,t,23)
save(76,im,'S','Two visible visits, no claimed feeding both.')
table(79,'Dua kegiatan dalam catatan',['Kartu','Kegiatan pertama','Kegiatan kedua'],[['P','Ikan berenang di kolam','Ikan makan di air'],['Q','Ayam berjalan di tanah','Ayam mengambil biji di tanah'],['R','Bebek berenang di kolam','Bebek mengambil biji di tepi kolam'],['S','Bebek berjalan di tepi','Bebek mencari makan di air']],'R','R water locomotion and terrestrial feeding.',widths=[1,3,4])
table(81,'Laporan kebutuhan',['Kartu','Makanan','Air','Tempat istirahat'],[['P','Ada','Ada','Belum diketahui'],['Q','Ada','Ada','Tidak ada'],['R','Ada','Belum diketahui','Belum diketahui'],['S','Ada','Ada','Ada']],'P','P two known yes rest unknown.')
table(83,'Kunjungan kupu-kupu yang tercatat',['Petak','Pagi','Sore'],[['P',4,1],['Q',2,4]],'petak Q','Q total6 vs P5, morning lower.')
table(85,'Empat pasangan bagian tubuh',['Kartu','Bagian 1','Bagian 2'],[['P','Kaki kuda','Kaki kelinci'],['Q','Sayap merpati','Paruh ayam'],['R','Tempurung kura-kura','Cangkang siput'],['S','Sirip ikan','Kaki berselaput bebek']],'S','S aquatic movement structures.',widths=[1,3,3])
table(87,'Jumlah kaki dan kegiatan',['Kartu','Hewan pertama','Hewan kedua'],[['P','Kuda: 4, berjalan','Kucing: 4, berjalan'],['Q','Ikan: 0, berenang','Bebek: 2, berenang'],['R','Ayam: 2, berjalan','Bebek: 2, mengayuh'],['S','Ayam: 2, berjalan','Merpati: 2, berjalan']],'R','Both2, one walking one paddling.',widths=[1,3,3])
# sequence tiles: original icons for tree fruit, flying bird, fence.
def mini_scene(d,x,y,w,h,k):
 rect(d,(x,y,x+w,y+h))
 if k=='F':
  icon(d,x+w*.30,y+h*.49,'tree',.54);icon(d,x+w*.66,y+h*.49,'bird',.45);ellipse(d,(x+w*.77-8,y+h*.4-8,x+w*.77+8,y+h*.4+8),red);tx(d,x+w/2,y+h-17,'Ambil buah',17)
 elif k=='T':
  icon(d,x+w/2,y+h*.45,'wing',.52);tx(d,x+w/2,y+h-17,'Terbang',17)
 elif k=='H':
  line(d,[(x+18,y+h*.62),(x+w-18,y+h*.62)],brown,8)
  for xx in [x+w*.23,x+w*.76]:line(d,[(xx,y+h*.62),(xx,y+h*.82)],brown,5)
  icon(d,x+w/2,y+h*.39,'bird',.45);tx(d,x+w/2,y+h-17,'Hinggap pagar',17)
 elif k=='R':
  icon(d,x+w/2,y+h*.42,'bird',.52);tx(d,x+w/2,y+h-17,'Istirahat',17)
im,d=base(1140,760,'Rangkaian tiga kegiatan burung')
for i,(l,seq) in enumerate([('P','FHT'),('Q','FTH'),('R','RTH'),('S','TFH')]):
 y=78+168*i;tx(d,50,y+73,l,25)
 for j,k in enumerate(seq):mini_scene(d,90+j*340,y,316,145,k)
save(89,im,'Q','FTH unique, correct order.')
table(91,'Empat area pada peta rekaan',['Area','Semak','Pohon buah','Dekat jalur manusia?'],[['P','Tidak','Ada','Tidak'],['Q','Ada','Ada','Tidak'],['R','Ada','Tidak','Tidak'],['S','Ada','Ada','Ya']],'Q','Q has both features and not near marked path.')
table(93,'Jumlah ikan yang terlihat',['Kartu','Dekat tanaman\nAwal','Dekat tanaman\nAkhir','Bagian terbuka\nAwal','Bagian terbuka\nAkhir'],[['P',2,4,2,4],['Q',4,2,3,1],['R',2,2,3,1],['S',2,4,3,1]],'S','S near plants +2, open -2.')
im,d=base(1210,660,'Catatan burung pada dua waktu')
rect(d,(20,76,1190,225));tx(d,300,108,'Pagi',21);tx(d,910,108,'Sore',21);tx(d,300,164,'Burung hinggap di dahan',22);tx(d,910,164,'Burung mengambil buah',22)
for i,(l,t)in enumerate([('P','Burung yang sama pasti berada di kedua tempat'),('Q','Pagi burung makan; sore burung hinggap'),('R','Pagi terlihat burung hinggap; sore terlihat burung mengambil buah'),('S','Semua burung di taman makan buah pada sore hari')]):
 y=243+i*99;rect(d,(20,y,1190,y+89));tx(d,60,y+45,l,22);tx(d,635,y+45,t,21)
save(95,im,'R','Both activities plus time, no identity assumption.')
table(97,'Dua bebek pada dua waktu',['Hewan','Awal','Akhir'],[['Bebek A','Di kolam','Di rumput'],['Bebek B','Di rumput','Di rumput']],'bebek A terlihat di air lalu di darat','A water then land, B land both.')
table(100,'Empat catatan hewan',['Kartu','Jumlah kaki','Gerak tercatat','Makanan'],[['P',0,'Berenang dengan sirip','Belum tercatat'],['Q',2,'Berenang dengan kaki','Belum tercatat'],['R',2,'Berjalan di darat','Belum tercatat'],['S',2,'Berenang dengan kaki','Biji teramati']],'Q','Q2legs swimming with feet food unknown.',widths=[1,1,3,3])
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'sa1-03.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'83','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original animal pictograms, hypothetical observation records and habitat diagrams; no handling or care protocols.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
