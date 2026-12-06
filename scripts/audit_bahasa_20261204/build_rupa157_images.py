"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-157';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-rupa/05-bentuk-tiga-dimensi';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'rupa2-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-rupa2-bentuk3d-{n:03}'+('-v3' if n==99 else '')+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def foot(d,x,y,t,c):
 d.rounded_rectangle((x-28,y-55,x+28,y+55),radius=22,fill=c,outline=ink,width=3);text(d,x,y,t,27)
def table(title,heads,rows,xs=None,headz=26,z=29):
 if xs is None:xs=[int(1160*(i+.5)/len(heads))for i in range(len(heads))]
 im,d=base(180+len(rows)*91,title)
 for x,t in zip(xs,heads):text(d,x,105,t,headz)
 for i,row in enumerate(rows):
  y=157+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d













red='#c85151';yellow='#ebc35c';bcolor='#367ca6';clay='#d1b08f';green='#72ab85';teal='#75b5be'
def shape(d,x,y,k,c=blue,r=32):
 if k=='circle':d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
 elif k=='triangle':d.polygon([(x,y-r),(x-r,y+r),(x+r,y+r)],fill=c,outline=ink,width=3)
 elif k=='square':d.rectangle((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
 elif k=='rect':d.rectangle((x-r*1.4,y-r*.7,x+r*1.4,y+r*.7),fill=c,outline=ink,width=3)
im,d=base(510,'Sketsa bagian model hewan')
d.ellipse((330,155,785,315),fill=clay,outline=ink,width=4)
d.ellipse((190,140,370,283),fill='#e0bf9d',outline=ink,width=4)
d.ellipse((242,177,254,189),fill=ink)
# clearly separate four feet positions on schematic, one open
for i,x in enumerate([375,480,585,690]):
 if i!=2:d.rounded_rectangle((x,280,x+57,430),radius=17,fill=clay,outline=ink,width=4)
 else:d.rounded_rectangle((x,280,x+57,430),radius=17,fill=bg,outline='#899dad',width=3);text(d,x+29,355,'?',35)
d.line((785,220,920,180),fill=clay,width=24)
text(d,580,470,'Empat tempat kaki; satu belum terisi',26)
save(13,im,'schematic 3 legs and fourth position unfilled')
im,d=base(510,'Empat rancangan rangkaian bunga')
for i,(lab,positions)in enumerate([('P',[(-43,-90),(0,-132),(43,-90)]),('Q',[(-43,-70),(43,35),(0,-115)]),('R',[(-45,-80),(45,-80)]),('S',[(-43,75),(0,120),(43,75)])]):
 x=25+i*284;cx=x+132;card(d,(x,100,x+265,470),blue);text(d,cx,140,lab,32)
 d.rounded_rectangle((cx-9,245,cx+9,425),radius=9,fill=green,outline=ink,width=2)
 for dx,dy in positions:d.ellipse((cx+dx-34,310+dy-34,cx+dx+34,310+dy+34),fill='#d993ad',outline=ink,width=3)
save(24,im,'P three petals at top of one stem; Q one lower, R only two, S lower')
def stack(d,x,bottom,n,sz=54):
 for k in range(n):
  y=bottom-(k+1)*sz
  d.rectangle((x,y,x+sz,y+sz),fill='#e4be82',outline=ink,width=3)
  d.polygon([(x+sz,y),(x+sz+sz*.35,y-sz*.20),(x+sz+sz*.35,y+sz*.8),(x+sz,y+sz)],fill='#b78a52',outline=ink,width=2)
  if k==n-1:d.polygon([(x,y),(x+sz*.35,y-sz*.20),(x+sz*1.35,y-sz*.20),(x+sz,y)],fill='#f4dbac',outline=ink,width=2)
im,d=base(510,'Dua menara sebelum disamakan')
for i,(lab,n)in enumerate([('P',5),('Q',3)]):
 x=40+i*570;card(d,(x,100,x+530,470),blue);text(d,x+265,140,lab,31);stack(d,x+220,432,n,51)
save(39,im,'P height5 Q height3')
im,d=base(525,'Catatan roda tiga model kendaraan')
for i,(lab,n)in enumerate([('P',4),('Q',3),('R',0)]):
 y=110+i*135;card(d,(25,y,1135,y+123),blue);text(d,110,y+62,lab,32)
 d.rounded_rectangle((185,y+35,425,y+88),radius=8,fill='#a7c7d7',outline=ink,width=3)
 for k in range(4):
  x=540+k*150
  d.ellipse((x-33,y+30,x+33,y+96),fill='#617886' if k<n else bg,outline=ink if k<n else '#a3b3be',width=3)
  if k>=n:text(d,x,y+62,'?',29)
save(42,im,'component chart: P4 wheels Q3 R0, not actual single-side view')
im,d=base(565,'Catatan keenam bidang kubus')
u=106;ox=285;oy=105
for lab,c,r,on in [('A',0,1,True),('B',1,1,True),('C',2,1,True),('D',3,1,False),('E',1,0,True),('F',1,2,False)]:
 x=ox+c*u;y=oy+r*u;d.rectangle((x,y,x+u,y+u),fill=bg,outline=ink,width=3);text(d,x+53,y+27,lab,24)
 if on:shape(d,x+53,y+72,'circle',teal,19)
text(d,580,502,'Lingkaran = bidang sudah ditandai',27)
save(47,im,'net A B C E marked, D F unmarked')
im,d=base(410,'Dua catatan komponen model bus')
for i,(lab,n)in enumerate([('Awal',4),('Sesudah',2)]):
 x=30+i*565;card(d,(x,100,x+530,370),blue);text(d,x+265,143,lab,31)
 d.rounded_rectangle((x+90,184,x+440,260),radius=10,fill='#9ec5d6',outline=ink,width=4)
 for k in range(n):
  xx=x+125+k*95;shape(d,xx,306,'circle','#617886',30)
save(56,im,'same body, component schematic four wheels before, two after')
im,d=base(440,'Dua kubus di atas meja')
d.rectangle((165,365,995,405),fill='#d0b592',outline=ink,width=3)
stack(d,500,365,2,112)
text(d,870,387,'Meja',24)
save(61,im,'two full-face stacked cubes lower face touches tabletop')
im,d=base(560,'Empat tumpukan dan dua arah pandang')
text(d,215,113,'Letak tumpukan',28)
for lab,x,y in [('C',80,155),('D',235,155),('A',80,305),('B',235,305)]:
 card(d,(x,y,x+145,y+132),blue);text(d,x+72,y+65,lab,33)
text(d,230,492,'Depan: baris A/B',24)
for i,(title,heights,labels)in enumerate([('Tampak depan',[2,3],['A/C','B/D']),('Tampak samping kanan',[3,2],['A/B','C/D'])]):
 x=425+i*365;card(d,(x,100,x+345,515),blue);text(d,x+172,139,title,22)
 for j,(n,lab)in enumerate(zip(heights,labels)):
  xx=x+67+j*155
  for k in range(n):
   y=450-(k+1)*73;d.rectangle((xx,y,xx+73,y+73),fill=teal,outline=ink,width=2)
  text(d,xx+36,480,lab,24)
save(66,im,'A/C max2 B/D max3; A/B max3 C/D max2, top plan A/B front')
def iso_cube(d,origin,pos,sz=80,c='#82b8c4'):
 cx,cy=origin;u=sz*.79;v=sz*.39;h=sz
 def p(x,y,z):return (cx+(x-y)*u,cy+(x+y)*v-z*h)
 x,y,z=pos
 d.polygon([p(x,y,z+1),p(x+1,y,z+1),p(x+1,y+1,z+1),p(x,y+1,z+1)],fill='#b1d9de',outline=ink,width=2)
 d.polygon([p(x+1,y,z),p(x+1,y+1,z),p(x+1,y+1,z+1),p(x+1,y,z+1)],fill='#5d9cae',outline=ink,width=2)
 d.polygon([p(x,y+1,z),p(x+1,y+1,z),p(x+1,y+1,z+1),p(x,y+1,z+1)],fill=c,outline=ink,width=2)
def blockdraw(d,origin,missing=None,sz=90):
 for pos in sorted(it.product(range(2),repeat=3),key=lambda p:sum(p)):
  if pos!=missing:iso_cube(d,origin,pos,sz)
import itertools as it
im,d=base(560,'Kubus besar dari delapan kubus kecil')
blockdraw(d,(580,310),sz=96);text(d,580,531,'Susunan 2 × 2 × 2',28)
save(67,im,'2×2×2 composed cube, all outside painted described')
im,d=base(555,'Dua arah pengamatan bentuk ideal')
for i,(lab,k)in enumerate([('P','triangle'),('Q','circle'),('R','rect')]):
 x=30+i*380;card(d,(x,100,x+350,515),blue);text(d,x+175,140,lab,31)
 text(d,x+175,184,'Arah 1',24);shape(d,x+175,265,'circle',teal,55)
 text(d,x+175,355,'Arah 2',24);shape(d,x+175,436,k,teal,54)
save(68,im,'first all circles; second P triangle/Q circle/R rectangle')
im,d=base(570,'Tiga pita dengan panjang berbeda')
for i,n in enumerate([9,10,11]):
 y=115+i*140;card(d,(25,y,1135,y+123),blue);text(d,125,y+62,str(n)+' satuan',25)
 for k in range(n):
  x=255+k*72;d.rectangle((x,y+30,x+72,y+96),fill='#e0b688',outline=ink,width=2)
save(78,im,'three strips lengths9,10,11; same grid unit')
im,d=base(530,'Kubus besar sebelum dan sesudah satu pojok dilepas')
for i,lab in enumerate(['Sebelum','Sesudah']):
 x=25+i*575;card(d,(x,100,x+550,485),blue);text(d,x+275,142,lab,31)
 blockdraw(d,(x+275,321),missing=(1,1,1) if i else None,sz=79)
save(81,im,'2×2×2 and missing top visible corner (1,1,1); seven remain')
im,d=base(480,'Posisi awal dan pasangan sisi berlawanan')
# cube top red, front yellow, right white as consistent example. labels only top/front.
d.polygon([(110,200),(230,130),(445,130),(325,200)],fill=red,outline=ink,width=4)
d.polygon([(110,200),(325,200),(325,415),(110,415)],fill=yellow,outline=ink,width=4)
d.polygon([(325,200),(445,130),(445,345),(325,415)],fill='#ffffff',outline=ink,width=4)
text(d,275,165,'Atas',25);text(d,220,310,'Depan',26)
for i,(a,b)in enumerate([('Merah','Biru'),('Kuning','Hijau'),('Putih','Hitam')]):
 y=110+i*116;card(d,(530,y,1125,y+101),blue);text(d,700,y+50,a,27);text(d,825,y+50,'↔',33);text(d,980,y+50,b,27)
save(88,im,'initial top red front yellow; opposite pairs red/blue etc.')
im,d=base(570,'Dua tampilan dengan skala berbeda')
for i,(lab,n,group)in enumerate([('A (foto Q)',12,4),('B (foto P)',8,2)]):
 x=40+i*565;card(d,(x,100,x+520,530),blue);text(d,x+260,142,lab,29)
 ybottom=478;unit=23
 for k in range(n):
  yy=ybottom-(k+1)*unit;d.rectangle((x+220,yy,x+300,yy+unit),fill='#b7d4df',outline='#90a9b9',width=2)
  if k%group==0:d.line((x+220,yy+unit,x+300,yy+unit),fill=ink,width=4)
 d.line((x+220,ybottom-n*unit,x+300,ybottom-n*unit),fill=ink,width=4)
 text(d,x+260,508,f'1 kubus = {group} petak',22)
save(94,im,'A12 petak at4/cube, B8 at2/cube')
im,d=base(455,'Tampak atas susunan tiga kubus')
for i in range(2):
 for j in range(2):
  x=340+j*245;y=106+i*155;card(d,(x,y,x+225,y+145),blue)
  if (i,j)!=(0,1):d.rectangle((x+65,y+23,x+165,y+123),fill=teal,outline=ink,width=4)
text(d,580,430,'Satu kubus pada tiap petak yang berisi bentuk',23)
save(99,im,'top view 3 occupied cells out of2×2, no stacks')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='157',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original model artwork, shape, component and visual geometry drawings; not real structural engineering.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
