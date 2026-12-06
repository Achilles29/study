"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-160';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-rupa/08-pameran-kecil';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'rupa2-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-rupa2-pameran-{n:03}'+('-v2' if n in {42,95} else '')+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
  y=160+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d














import math,itertools as it
red='#c85151';yellow='#eac763';orange='#ed9e57';bcolor='#367ca6';leaf='#77ac71';greenline='#477348';pink='#d99ab3'
def leaficon(d,x,y,r=36):
 pts=[(x,y-r),(x+r*.65,y-r*.25),(x+r*.6,y+r*.25),(x,y+r*.85),(x-r*.6,y+r*.25),(x-r*.65,y-r*.25)]
 d.polygon(pts,fill=leaf,outline=greenline,width=3)
 d.line((x,y-r*.8,x,y+r*1.1),fill=greenline,width=3)
 for k in [-.25,.15]:d.line((x-r*.48,y+r*k,x,y+r*(k+.23),x+r*.48,y+r*k),fill=greenline,width=2)
def flower(d,x,y,r=35,c=orange):
 for dx,dy in [(0,-1),(1,0),(0,1),(-1,0)]:
  cx=x+dx*r*.55;cy=y+dy*r*.55
  d.ellipse((cx-r*.45,cy-r*.45,cx+r*.45,cy+r*.45),fill=c,outline=ink,width=2)
 d.ellipse((x-r*.25,y-r*.25,x+r*.25,y+r*.25),fill=yellow,outline=ink,width=2)
def symbol(d,x,y,s,r=36):
 if s=='D':leaficon(d,x,y,r)
 elif s=='F':flower(d,x,y,r)
 elif s=='T':d.ellipse((x-r*.33,y-r*.33,x+r*.33,y+r*.33),fill=bcolor,outline=ink,width=2)
 elif s=='C':
  d.ellipse((x-r,y-r,x+r,y+r),fill='#efd7a8',outline=ink,width=2)
  pts=[]
  for k in range(100):
   a=.15*k;t=r*.80*k/100;pts.append((x+t*math.cos(a),y+t*math.sin(a)))
  d.line(pts,fill='#826448',width=3)
 elif s=='W':
  pts=[(x-r+2*r*i/80,y+r*.38*math.sin(4*math.pi*i/80))for i in range(81)]
  d.line(pts,fill=bcolor,width=5)
 elif s=='?':text(d,x,y,'?',35)
def bands(title,rows,cols,rs=None):
 im,d=base(125+len(rows)*110,title)
 w=890/cols
 for i,(lab,seq)in enumerate(rows):
  y=90+i*110;card(d,(25,y,1135,y+100),blue);text(d,95,y+50,lab,28)
  for k,s in enumerate(seq):
   x=210+w*(k+.5)
   symbol(d,x,y+52,s,min(35,w*.34) if rs is None else rs)
 return im,d
def single(title,seq):
 im,d=base(350,title);w=1085/len(seq)
 for i,s in enumerate(seq):
  x=35+i*w;cx=x+w/2;card(d,(x,110,x+w-12,310),blue);text(d,cx,147,str(i+1),27);symbol(d,cx,237,s,min(44,w*.34))
 return im,d

def panels(title,labels,h=430):
 im,d=base(h,title);w=1100/len(labels);coords=[]
 for i,lab in enumerate(labels):
  x=30+i*w;card(d,(x,95,x+w-15,h-25),'white');text(d,x+(w-15)/2,126,lab,27);coords.append((x+(w-15)/2,h/2+36))
 return im,d,coords
def fish(d,x,y,r=50):
 d.polygon([(x-r*.6,y),(x-r*1.3,y-r*.6),(x-r*1.3,y+r*.6)],fill=bcolor,outline=ink,width=2)
 d.ellipse((x-r*.7,y-r*.65,x+r,y+r*.65),fill='#93c5d4',outline=ink,width=2)
 d.ellipse((x+r*.45,y-r*.12,x+r*.58,y+r*.01),fill=ink)
def cloud(d,x,y,r=50):
 for dx,dy,sz in [(-.6,0,.45),(-.1,-.35,.65),(.5,0,.52)]:
  d.ellipse((x+(dx-sz)*r,y+(dy-sz)*r,x+(dx+sz)*r,y+(dy+sz)*r),fill='#c9dce9',outline=ink,width=2)
def icon(d,x,y,k,r=44):
 if k=='I':fish(d,x,y,r)
 elif k=='A':cloud(d,x,y,r)
 elif k=='D':leaficon(d,x,y,r)
 elif k=='F':flower(d,x,y,r)
 elif k=='M':flower(d,x,y,r,'#f7f7ef')
 elif k=='P':d.polygon([(x-r,y+r*.3),(x+r,y+r*.3),(x+r*.6,y+r),(x-r*.6,y+r)],fill='#93c5d4',outline=ink,width=2);d.polygon([(x,y-r),(x,y+r*.3),(x+r*.8,y+r*.3)],fill=yellow,outline=ink,width=2)
def small_label(d,x,y,t,w=190,h=48,fill='#e5f1df',z=23):
 d.rounded_rectangle((x-w/2,y-h/2,x+w/2,y+h/2),radius=8,fill=fill,outline=ink,width=2);text(d,x,y,t,z)
im,d,c=panels('Tiga gambar pada lembar pameran',['','',''],420)
for (x,y),k,t in zip(c,'IAM',['Ikan','Awan Pagi','']):
 icon(d,x,y-14,k,65)
 if t:small_label(d,x,354,t)
 else:d.rounded_rectangle((x-100,330,x+100,378),radius=8,outline='#9caab2',width=3)
save(5,im,'Fish and cloud correctly labeled; white flower not yet labeled.')
im,d,c=panels('Empat tata letak judul gambar kupu-kupu',list('PQRS'),450)
for i,(x,y)in enumerate(c):
 cy=257
 d.ellipse((x-72,cy-43,x-4,cy+43),fill='#efb27b',outline=ink,width=3)
 d.ellipse((x+4,cy-43,x+72,cy+43),fill='#efb27b',outline=ink,width=3)
 d.ellipse((x-8,cy-46,x+8,cy+48),fill='#7a6e5d')
 pos=[(x,178),(x,356),(x+56,cy),(x,cy)][i]
 small_label(d,*pos,'Kupu-kupu',160 if i!=2 else 120,42,z=20 if i!=2 else 17)
save(6,im,'Q below in free area; P above; R to right overlaps wing; S centered over butterfly.')
im,d,c=panels('Empat contoh warna tulisan',list('PQRS'),330)
for (x,y),col in zip(c,['#dddcdc','#f3eabe','#111111','#ffffff']):
 d.rectangle((x-108,177,x+108,278),fill='white',outline='#acb9c1',width=2)
 text(d,x,226,'Karya',35,col)
save(8,im,'R black, P very light gray, Q very light yellow, S white.')
im,d,c=panels('Empat gambar pilihan',['Bunga','Ikan','Perahu','Awan'],400)
for (x,y),k in zip(c,'FIPA'):icon(d,x,y,k,72)
save(13,im,'Flower, fish, boat and cloud model drawings.')
im,d,c=panels('Tiga gambar dan label yang tertukar',['','',''],420)
for (x,y),k,t in zip(c,'IAD',['Awan Pagi','Ikan','Daun']):
 icon(d,x,y-20,k,65);small_label(d,x,352,t)
save(15,im,'Awan Pagi under fish; Ikan under cloud; Daun correct.')
im,d,c=panels('Dua kartu keterangan',['A','B'],415)
for i,(x,y)in enumerate(c):
 text(d,x,205,'Judul: Taman'if i==0 else 'Judul: Awan',29)
 text(d,x,269,'Pembuat: Nia'if i==0 else 'Pembuat: Raka',26)
 text(d,x,332,'Bahan: Kertas'if i==0 else 'Bahan: ...',26)
save(18,im,'A complete title maker material, B missing material.')
im,d=base(590,'Empat rancangan dua baris miniatur')
for i,(lab,rows)in enumerate(zip('PQRS',[['FFD','DFF'],['FDFD','DF'],['DDF','FFD'],['FDF','DFD']])):
 x=35+i%2*560;y=85+i//2*240;card(d,(x,y,x+530,y+218),blue);text(d,x+45,y+38,lab,30)
 for j,row in enumerate(rows):
  for k,t in enumerate(row):
   icon(d,x+140+k*96,y+60+j*100,t,35)
save(23,im,'S FDF / DFD; others fail count or alternation.')
im,d=base(585,'Empat urutan gambar daun')
for i,(lab,seq)in enumerate(zip('PQRS',['LCS','LSC','SLC','CSL'])):
 y=90+i*115;card(d,(30,y,1130,y+102),blue);text(d,85,y+51,lab,30)
 for k,t in enumerate(seq):
  x=230+k*330
  d.rectangle((x-110,y+10,x+110,y+92),fill='white',outline='#9baeba',width=2)
  if t=='L':
   leaficon(d,x-53,y+51,30);text(d,x+37,y+51,'Contoh',20)
  elif t=='S':
   pts=[(x-54,y+19),(x-26,y+49),(x-54,y+79),(x-82,y+49),(x-54,y+19)]
   d.line(pts,fill=ink,width=3);d.line((x-54,y+20,x-54,y+79),fill=ink,width=2);text(d,x+40,y+51,'Sketsa',20)
  else:
   leaficon(d,x-54,y+51,29);d.ellipse((x-50,y+44,x-36,y+58),fill=bcolor);text(d,x+40,y+51,'Hasil',20)
save(32,im,'Q example, sketch, colored final; other rows differ.')
im,d=base(635,'Empat rancangan lembar pameran')
for i,(lab,rs)in enumerate(zip('PQRS',[[50,88,50],[88,50,50],[50,88,50],[50,50,88]])):
 x=25+i%2*570;y=92+i//2*260;card(d,(x,y,x+550,y+235),blue);text(d,x+43,y+33,lab,30)
 for k,r in enumerate(rs):
  xx=x+115+k*160;yy=y+106
  d.rectangle((xx-r*.85,yy-r*.7,xx+r*.85,yy+r*.7),fill='white',outline=ink,width=3)
  flower(d,xx,yy,r*.5)
  ly=y+200 if not(i==2 and k==1)else yy+12
  small_label(d,xx,ly,['Kiri','Tengah','Kanan'][k],115,35,z=19)
save(36,im,'P center large with labels below; Q/S large on side; R center label covers artwork.')
def bird(d,x,y,r=75):
 d.ellipse((x-r*.7,y-r*.45,x+r*.5,y+r*.45),fill='#e7b675',outline=ink,width=2)
 d.ellipse((x+r*.3,y-r*.7,x+r*.88,y-r*.12),fill='#e7b675',outline=ink,width=2)
 d.polygon([(x+r*.84,y-r*.46),(x+r*1.13,y-r*.3),(x+r*.84,y-r*.19)],fill=yellow,outline=ink,width=2)
 d.polygon([(x-r*.65,y),(x-r*1.1,y-r*.37),(x-r*.96,y+r*.23)],fill='#bf8e6d',outline=ink,width=2)
 d.ellipse((x+r*.66,y-r*.53,x+r*.76,y-r*.43),fill=ink)
im,d,c=panels('Empat perbaikan letak judul',list('PQRS'),430)
for i,(x,y)in enumerate(c):
 bird(d,x,y-8,75)
 small_label(d,x,340 if i==2 else (y+15 if i==0 else (y-32 if i==1 else y+29)),'Burung',170,48)
save(42,im,'R title below, P/Q/S title overlap artwork.')
im,d=base(430,'Empat miniatur karya dan sepuluh titik hias')
for j in range(4):
 x=95+j*265;card(d,(x,90,x+180,245),'white');flower(d,x+90,166,44)
for i in range(10):
 x=95+i*108;d.ellipse((x-17,330-17,x+17,330+17),fill=bcolor,outline=ink,width=2)
save(44,im,'Four artwork miniatures; ten separate blue dots.')
im,d,c=panels('Empat latar tulisan',list('PQRS'),350)
for i,(x,y)in enumerate(c):
 d.rectangle((x-110,165,x+110,291),fill='white',outline=ink,width=2)
 text(d,x,228,'Kebun',33)
 if i!=3:
  if i==0:d.line((x-100,228,x+100,228),fill=orange,width=8)
  elif i==1:
   for a in [-65,0,65]:d.line((x+a-20,174,x+a+25,284),fill=bcolor,width=5)
  else:d.line((x-105,252,x+102,194),fill=red,width=9)
save(51,im,'S plain complete lettering; P/Q/R lines cross letters.')
im,d=base(475,'Enam bidang pada lembar katalog')
for i in range(6):
 x=40+i%3*373;y=95+i//3*176;card(d,(x,y,x+345,y+155),'white')
 if i<5:icon(d,x+172,y+76,'FDAIF'[i],52)
save(55,im,'Five filled miniatures and one empty field.')
im,d=base(340,'Enam petak hias pada tepi katalog')
for i in range(6):
 x=30+i*185;card(d,(x,120,x+165,270),'white');text(d,x+82,148,str(i+1),24)
text(d,580,92,'Bagian tepi yang akan diisi',25)
save(61,im,'Six empty numbered paper cells (not a route).')
im,d,c=panels('Tiga kartu bergambar',list('ABC'),410)
for i,(x,y)in enumerate(c):
 if i in(0,2):
  col=orange if i==2 else bcolor
  pts=[(x-100+200*k/70,y-25+30*math.sin(k*math.pi/35))for k in range(71)]
  d.line(pts,fill=col,width=7)
  d.ellipse((x-16,y+51,x+16,y+83),fill=col)
 else:d.rectangle((x-55,y-55,x+55,y+55),fill=orange,outline=ink,width=2)
save(62,im,'A blue curve and dot, B orange square, C orange curve and dot.')
im,d,c=panels('Empat gambar dan satu gambar dikeluarkan',['Sebelum','Sesudah'],430)
for i,(x,y)in enumerate(c):
 x0=x-150;y0=174
 for col,row in it.product(range(2),repeat=2):
  if i==1 and (col,row)==(1,0):continue
  d.rectangle((x0+150*col,y0+100*row,x0+150*(col+1),y0+100*(row+1)),fill='#dceef5',outline=ink,width=3)
save(66,im,'2x2 rectangles before; upper right removed afterward; no dots yet drawn.')
im,d=base(445,'Tiga versi warna kartu')
for i,lab in enumerate(['Versi 1','Versi 2','Versi 3']):
 y=122+i*102;text(d,130,y+42,lab,25)
 for j,ch in enumerate('ABC'):
  x=330+j*315
  card(d,(x-115,y,x+115,y+83),[red,yellow,bcolor][j]if i==0 else 'white')
  text(d,x,y+42,ch,28,'white'if i==0 and j!=1 else ink)
save(67,im,'First version A red B yellow C blue; blank versions2/3 with labels.')
im,d,c=panels('Warna awal tiga miniatur kartu',list('ABC'),350)
for (x,y),col in zip(c,[red,yellow,bcolor]):d.rectangle((x-100,174,x+100,288),fill=col,outline=ink,width=3)
save(78,im,'A red, B yellow, C blue initial state.')
im,d=base(430,'Empat petak melingkar pada sampul')
for i,(x,y)in enumerate([(580,131),(732,250),(580,369),(428,250)]):
 d.ellipse((x-52,y-52,x+52,y+52),fill='white',outline='#90a9b9',width=3)
text(d,580,248,'Pusat',23)
save(84,im,'Four empty circular positions around center, no route.')
im,d=base(620,'Enam miniatur karya')
def geom(d,x,y,t,col):
 if t=='S':d.rectangle((x-36,y-36,x+36,y+36),fill=col)
 elif t=='C':d.ellipse((x-36,y-36,x+36,y+36),fill=col)
 elif t=='T':d.polygon([(x,y-43),(x-43,y+33),(x+43,y+33)],fill=col)
for i,(lab,sh,col)in enumerate(zip('ABCDEF',['S','C','T','CT','ST','CS'],[orange]*3+[bcolor]*3)):
 x=35+i%3*375;y=95+i//3*247;card(d,(x,y,x+345,y+220),'white');text(d,x+172,y+38,lab,31)
 for j,t in enumerate(sh):geom(d,x+172+(j-(len(sh)-1)/2)*120,y+130,t,col)
save(88,im,'A orange square; B orange circle; C orange triangle; D blue circle+triangle; E blue square+triangle; F blue circle+square.')
im,d=base(575,'Bidang katalog dan tiga miniatur kertas')
def grid(d,x,y,w,h,sz,fill):
 for i,j in it.product(range(w),range(h)):
  d.rectangle((x+i*sz,y+j*sz,x+(i+1)*sz,y+(j+1)*sz),fill=fill,outline=ink,width=2)
grid(d,85,160,3,5,68,'white');text(d,187,117,'Bidang 3 × 5',25)
for x,w,h,lab in [(350,3,4,'A'),(645,2,3,'B'),(915,1,4,'C')]:
 text(d,x+w*68/2,117,lab,29);grid(d,x,160,w,h,68,[orange,bcolor,leaf][['A','B','C'].index(lab)])
save(95,im,'Empty 3x5 paper area, A3x4, B2x3, C1x4.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='160',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original printed art/label/catalog illustrations and paper arrangement models, no room or route diagrams.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
