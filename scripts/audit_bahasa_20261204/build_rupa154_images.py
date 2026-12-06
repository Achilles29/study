"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-154';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-rupa/02-mengamati-objek-dekat';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'rupa2-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-rupa2-objek-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
  y=154+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d










red='#c85151';yellow='#ebc35c';bcolor='#367ca6';leaf='#a8ca85';greenline='#477348'
def shape(d,x,y,k,c=blue,r=32):
 if k=='circle':d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
 elif k=='triangle':d.polygon([(x,y-r),(x-r,y+r),(x+r,y+r)],fill=c,outline=ink,width=3)
 elif k=='square':d.rectangle((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
 elif k=='star':
  import math
  ps=[(x+(r if i%2==0 else .43*r)*math.cos(i*math.pi/5-math.pi/2),y+(r if i%2==0 else .43*r)*math.sin(i*math.pi/5-math.pi/2))for i in range(10)]
  d.polygon(ps,fill=c,outline=ink)
im,d=base(500,'Detail pada daun contoh')
d.polygon([(550,92),(440,150),(366,270),(405,370),(550,443),(695,370),(734,270),(660,150)],fill=leaf,outline=greenline,width=4)
d.line((550,117,550,475),fill=greenline,width=7)
for yy,dx in [(200,95),(270,130),(345,95)]:
 d.line((550-dx,yy-35,550,yy+25,550+dx,yy-35),fill=greenline,width=4)
d.line((970,267,580,267),fill=red,width=7);d.polygon([(560,267),(590,251),(590,283)],fill=red)
save(10,im,'arrow points to main central leaf vein')
im,d=base(420,'Empat bentuk garis luar')
for i,(lab,k) in enumerate([('P','circle'),('Q','oval'),('R','square'),('S','triangle')]):
 x=25+284*i;cx=x+132;card(d,(x,100,x+265,385),blue);text(d,cx,140,lab,31)
 if k=='oval':d.ellipse((cx-95,205,cx+95,295),fill=bg,outline=ink,width=5)
 else:shape(d,cx,250,k,bg,81)
save(15,im,'P circular Q oval R square S triangular')
im,d=base(485,'Kotak dengan bagian atas tertutup')
# front and right side
d.polygon([(265,190),(775,190),(775,420),(265,420)],fill='#e1b586',outline=ink,width=4)
d.polygon([(775,190),(930,122),(930,350),(775,420)],fill='#cfa16f',outline=ink,width=4)
# cloth covers top and drapes along front edge
d.polygon([(235,183),(397,112),(950,112),(785,190),(785,256),(700,240),(615,255),(515,235),(405,252),(325,235),(235,252)],fill='#aebfdc',outline=ink,width=4)
text(d,595,154,'Kain',29);text(d,515,350,'Sisi depan kotak',28)
save(20,im,'cloth conceals top, front visible')
def spotpanel(d,x,y,label,occluded=False):
 card(d,(x,y,x+515,y+300),blue);text(d,x+257,y+42,label,31)
 d.rounded_rectangle((x+72,y+90,x+443,y+260),radius=40,fill='#e5bd88',outline=ink,width=3)
 for cx in [x+146,x+258,x+370]:d.ellipse((cx-20,y+155,cx+20,y+195),fill=red,outline=ink,width=2)
 if occluded:d.rectangle((x+207,y+72,x+462,y+282),fill='#91a7bd',outline=ink,width=3);text(d,x+335,y+225,'Penutup',25)
im,d=base(440,'Dua sketsa benda yang sama')
spotpanel(d,45,105,'P');spotpanel(d,600,105,'Q',True)
save(37,im,'P three red dots, Q covers two, one remains')
im,d=base(510,'Empat sketsa susunan kancing')
for i,(lab,arr)in enumerate([('P',[(-60,-55,19),(60,-55,19),(0,52,37)]),('Q',[(0,-55,37),(-60,52,19),(60,52,19)]),('R',[(-70,0,19),(0,0,37),(70,0,19)]),('S',[(-60,-55,37),(60,-55,37),(0,52,19)])]):
 x=25+i*284;cx=x+132;card(d,(x,100,x+265,470),blue);text(d,cx,140,lab,31)
 for dx,dy,r in arr:
  d.ellipse((cx+dx-r,280+dy-r,cx+dx+r,280+dy+r),fill='#c7a278',outline=ink,width=3)
  for ex in [-6,6]:d.ellipse((cx+dx+ex-3,280+dy-3,cx+dx+ex+3,280+dy+3),fill=ink)
save(42,im,'P two small upper and one large center bottom')
im,d=base(450,'Batu contoh dengan empat bintik')
d.polygon([(130,310),(205,175),(340,105),(770,107),(970,165),(1040,325),(890,392),(355,405)],fill='#c8b9a5',outline=ink,width=4)
for x,y,r in [(300,236,18),(360,275,18),(425,218,18),(825,260,48)]:
 d.ellipse((x-r,y-r,x+r,y+r),fill='#795d4c',outline=ink,width=2)
save(55,im,'three small grouped left, one large right')
def cup(d,cx,cy,side,band,spot=False):
 # face centered width190 high190 
 x1,x2=cx-95,cx+95;top=cy-90;bottom=cy+90
 hx=cx+side*120
 d.rounded_rectangle((hx-54,cy-40,hx+54,cy+57),radius=28,fill=bg,outline=ink,width=6)
 d.polygon([(x1,top),(x2,top),(x2-19,bottom),(x1+19,bottom)],fill='#fcfcfc',outline=ink,width=4)
 d.ellipse((x1,top-19,x2,top+19),fill='#d7e0e4',outline=ink,width=4)
 if band=='two':
  for yy in [cy-30,cy+25]:d.rectangle((x1+12,yy,x2-12,yy+13),fill='#44976a')
 elif band=='one':d.rectangle((cx-8,cy-48,cx+8,cy+60),fill='#44976a')
 if spot:d.ellipse((cx-50-15,cy-15,cx-50+15,cy+15),fill=red,outline=ink,width=2)
im,d=base(480,'Contoh dan dua sketsa')
for i,(lab,side,band)in enumerate([('Contoh',1,'two'),('P',-1,'one'),('Q',-1,'two')]):
 x=20+i*383;cx=x+180;card(d,(x,100,x+365,442),blue);text(d,cx,145,lab,31);cup(d,cx,289,side,band)
save(58,im,'example right handle 2 horizontal bands; P left 1 vertical; Q left 2 horizontal')
def gridbars(title,rows,maxn=8):
 im,d=base(180+len(rows)*110,title)
 for i,(lab,a,b)in enumerate(rows):
  y=140+i*110;card(d,(25,y,1135,y+99),blue);text(d,130,y+50,lab,28)
  for off,num,color in [(260,a,'#a8c6d7'),(750,b,'#e2b982')]:
   for j in range(num):
    x=off+j*44;d.rectangle((x,y+25,x+44,y+75),fill=color,outline=ink,width=2)
 return im,d
im,d=gridbars('Lebar sketsa dalam petak',[('Awal',4,2),('R',8,5)])
text(d,425,105,'Badan',28);text(d,865,105,'Pegangan',28)
save(64,im,'original 4 body 2 handle; R 8 body 5 handle')
im,d=base(410,'Dua catatan tanda pada pot')
card(d,(35,105,710,375),blue);text(d,372,150,'Depan: empat tanda',29)
for i,ch in enumerate('ABCD'):
 x=125+i*160;shape(d,x,240,'circle','#b6d2de',33);text(d,x,240,ch,26)
card(d,(740,105,1130,375),green);text(d,935,150,'Samping: dua tanda',24)
for i,(ch,cap)in enumerate([('E','Pasti baru'),('?','Belum pasti')]):
 x=835+i*195;shape(d,x,235,'circle','#a8ca85',33);text(d,x,235,ch,27);text(d,x,315,cap,20)
save(69,im,'front A B C D; side one E new, one unknown overlap')
def stacks(title,known=None):
 im,d=base(560,title)
 text(d,300,103,'Letak pada alas',28);text(d,875,103,'Tampak dari depan',28)
 # top map clear front bottom
 for i,y in enumerate([160,315]):
  for j,x in enumerate([110,310]):
   card(d,(x,y,x+185,y+135),blue)
   txt='1' if known and i==1 and j==0 else '?'
   text(d,x+92,y+65,txt,42)
 text(d,205,505,'Kiri',26);text(d,405,505,'Kanan',26)
 text(d,65,215,'B',27);text(d,65,380,'D',27);text(d,300,540,'B = belakang, D = depan',22)
 for j,x in enumerate([710,900]):
  for k in range(2):
   y=405-k*104;d.rectangle((x,y,x+105,y+104),fill='#b3d0dc',outline=ink,width=3)
  text(d,x+52,540,'Kiri' if j==0 else 'Kanan',24)
 return im,d
im,d=stacks('Empat posisi tumpukan; tinggi depan dua')
save(73,im,'all four nonempty, each front column max2')
im,d=base(560,'Tiga rancangan sambungan motif')
for i,lab in enumerate('ABC'):
 y=100+i*148;card(d,(25,y,1135,y+139),blue);text(d,92,y+68,lab,32)
 x0=170;xm=610;x1=1085
 d.line((xm,y+12,xm,y+128),fill='#8b9ba8',width=4)
 text(d,360,y+20,'Depan',22);text(d,850,y+20,'Samping',22)
 for j in range(3):
  yy=y+49+j*30
  if lab=='C':
   d.line((x0,yy,xm-23,yy),fill=greenline,width=5);d.line((xm+23,yy,x1,yy),fill=greenline,width=5)
  elif lab=='A':d.line((x0,yy,x1,yy),fill=greenline,width=5)
  else:d.line((x0,yy,xm,yy,x1,yy-15),fill=greenline,width=5)
save(78,im,'A horizontal connected B connected ascends C gap at seam')
im,d=base(460,'Cangkir sebelum dicerminkan')
cup(d,560,270,1,'two',spot=True);text(d,285,414,'Bintik di kiri',24);text(d,865,414,'Pegangan di kanan',24)
save(83,im,'handle right and red dot left')
im,d=gridbars('Lebar bagian atas dan bawah',[('Asli',2,4),('P',3,6),('Q',3,5)])
text(d,380,105,'Bagian atas',25);text(d,940,105,'Bagian bawah',25)
save(85,im,'2/4, 3/6, 3/5')
im,d=base(525,'Kotak dan pasangan sisi berlawanan')
# cube in 3d view top red front green side gray
d.polygon([(105,205),(240,130),(455,130),(320,205)],fill=red,outline=ink,width=4)
d.polygon([(105,205),(320,205),(320,420),(105,420)],fill='#59a074',outline=ink,width=4)
d.polygon([(320,205),(455,130),(455,345),(320,420)],fill='#d9dce0',outline=ink,width=4)
text(d,280,168,'Atas',25);text(d,212,313,'Depan',26)
for i,(a,b)in enumerate([('Merah','Biru'),('Hijau','Kuning'),('Putih','Hitam')]):
 y=125+i*118;card(d,(550,y,1125,y+100),blue);text(d,715,y+50,a,27);text(d,835,y+50,'↔',33);text(d,974,y+50,b,27)
save(90,im,'opposite pairs red-blue, green-yellow, white-black; top red front green')
im,d=gridbars('Lebar pada foto berskala berbeda',[('P',4,6),('Q',2,3)])
text(d,420,105,'Kartu 2 cm',28);text(d,880,105,'Benda',28)
save(95,im,'P card4/object6; Q card2/object3; scale in stem')
im,d=base(570,'Dua sketsa sisi depan')
for i,(lab,left,right)in enumerate([('P','circle','triangle'),('Q','triangle','circle')]):
 x=40+i*565;card(d,(x,95,x+520,520),blue);text(d,x+260,137,lab,31)
 d.rectangle((x+100,170,x+420,490),fill=bg,outline=ink,width=3)
 for yy in [220,440]:
  cx=x+260;d.polygon([(cx,yy-35),(cx+10,yy-10),(cx+35,yy),(cx+10,yy+10),(cx,yy+35),(cx-10,yy+10),(cx-35,yy),(cx-10,yy-10)],fill=yellow,outline=ink,width=2)
 if lab=='P':
  shape(d,x+155,330,left,'#9dc1d8',31);shape(d,x+365,330,right,'#9dc1d8',31)
 else:
  cx=x+155;d.polygon([(cx,361),(cx-31,299),(cx+31,299)],fill='#9dc1d8',outline=ink);shape(d,x+365,330,right,'#9dc1d8',31)
save(96,im,'P star top bottom, circle left, triangle right; Q swapped sides')
# when rotated half triangle orientation flips! Q triangle must point down; adjust polygon.
# overwrite only before first stage via source current in-memory, not previous files

im,d=stacks('Empat tumpukan; depan kiri diketahui satu',known=True)
save(99,im,'front left1, other three unknown, each front column max2')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='154',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original object observation diagrams, leaf/cup examples, overlap, grids, proportional scale and views. No biological specimen identification.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
