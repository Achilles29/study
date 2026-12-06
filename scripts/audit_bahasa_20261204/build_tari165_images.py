"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-165';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-tari/05-gerak-berpasangan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'tari2-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-tari2-pasangan-{n:03}'+('-v2' if n in {78,100} else '')+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
  y=165+i*91;card(d,(25,y,1135,y+81),blue)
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

def boxes(title,rows,columns=8,leg=None,h=None):
 h=h or (160+len(rows)*112+(55 if leg else 0));im,d=base(h,title);w=890/columns
 for i in range(columns):text(d,205+w*(i+.5),88,str(i+1),22)
 for j,(lab,seq)in enumerate(rows):
  y=117+j*112;text(d,98,y+42,lab,24)
  for i,k in enumerate(seq):
   x=205+i*w
   card(d,(x+4,y,x+w-5,y+84),'#ffffff'if k==''else('#fff0d9'if k in ('D','Jeda','Diam') else blue))
   if k=='o':d.ellipse((x+w/2-14,y+28,x+w/2+14,y+56),fill=bcolor)
   elif k=='oo':
    for dx in [-18,18]:d.ellipse((x+w/2+dx-12,y+30,x+w/2+dx+12,y+54),fill=bcolor)
   elif k=='*':d.ellipse((x+w/2-13,y+29,x+w/2+13,y+55),fill=orange)
   elif k:text(d,x+w/2,y+42,k,21 if w>105 else 18)
 if leg:text(d,580,h-30,leg,24)
 return im,d

im,d=table('Dua giliran pemberi contoh',['Giliran','Pemberi contoh','Pengikut'],[['1','Ari','Bela'],['2','Bela','Ari']],headz=26,z=31)
save(12,im,'Role swap across two turns.')
def arrow(d,x,y,dr,r=80,c=bcolor):
 dx=1 if dr=='R'else -1
 d.line((x-dx*r*.6,y,x+dx*r,y),fill=c,width=10)
 d.polygon([(x+dx*r,y),(x+dx*(r-30),y-20),(x+dx*(r-30),y+20)],fill=c)
def mini(d,x,y,marker=False):
 d.ellipse((x-22,y-100,x+22,y-56),fill='#efc69b',outline=ink,width=3)
 for dx in [-7,7]:d.ellipse((x+dx-2,y-87,x+dx+2,y-83),fill=ink)
 d.arc((x-10,y-80,x+10,y-65),0,180,fill=ink,width=2)
 d.line((x,y-56,x,y+30),fill=ink,width=6)
 d.line((x-70,y-4,x,y-32,x+70,y-4),fill=ink,width=6)
 d.line((x-40,y+98,x,y+30,x+40,y+98),fill=ink,width=6)
 if marker:d.ellipse((x-83,y-17,x-57,y+9),fill=red,outline=ink,width=2)
im,d=base(420,'Dua tokoh dan arah panah pada kertas')
for x,lab in [(330,'A'),(840,'B')]:
 card(d,(x-250,95,x+245,390),'white');text(d,x,129,lab,28);mini(d,x-65,260);arrow(d,x+98,240,'R',66)
save(21,im,'Both right paper arrow markers, separate schematic characters.')
im,d=base(430,'Dua tokoh menghadap pembaca')
for x,lab in [(330,'A'),(840,'B')]:
 card(d,(x-250,95,x+245,395),'white');text(d,x,129,lab,28);mini(d,x,268,True)
save(32,im,'Front-facing figures both right anatomical hand marked reader left.')
im,d=base(340,'Dua blok contoh dan tiruan')
for i,lab in enumerate(['Ari: contoh','Bela: tiruan']):
 x=40+i*565;card(d,(x,105,x+535,300),blue);text(d,x+267,145,lab,27)
 for j in range(4):card(d,(x+45+j*114,185,x+145+j*114,265),'white')
save(31,im,'Two ordered blocks with four cells each, no additional pause.')
im,d=boxes('Tiga hitungan contoh, lalu jeda',[('Catatan',['Ari','Ari','Ari','Jeda','Jeda','?','?'])],7,'? = bagian balasan yang akan diisi')
save(36,im,'Ari 1–3, Jeda4–5, Bela begins6.')
im,d=base(400,'Dua giliran contoh dan tiruan')
w=97;x0=132
for i in range(10):text(d,x0+w*(i+.5),115,str(i+1),23)
for j,(lab,seq)in enumerate([('Ari',['C','C','','','','','','T','T','T']),('Bela',['','','T','T','T','C','C','','',''])]):
 y=145+j*104;text(d,65,y+40,lab,24)
 for i,t in enumerate(seq):
  x=x0+w*i;card(d,(x+4,y,x+w-4,y+80),orange if t=='C'else blue if t=='T'else 'white')
  if t:text(d,x+w/2,y+40,t,30)
text(d,580,375,'C = contoh, T = tiruan, kosong = bukan bagiannya',23)
save(38,im,'Turn1 Ari C1/2 Bela T3–5; turn2 Bela C6/7 Ari T8–10.')
im,d=boxes('Dua bagian serentak',[('A',['A']*4),('B',['B']*4)],4)
save(43,im,'Both rows fill 1–4.')
im,d=boxes('Tanda awal sapaan',[('Tanda',['P','','',''])],4,'P = sapaan; balasan belum ditulis')
save(47,im,'Sapaan start1, blank others.')
im,d=boxes('Tiga tahap satu motif pasangan',[('Ari',['A','A','','','A','A']),('Bela',['','','B','B','B','B'])],6)
save(53,im,'Ari1/2, Bela3/4, together5/6.')
im,d=base(355,'Dua arah sebelum diubah')
for x in [335,825]:
 d.ellipse((x-25,168-25,x+25,168+25),fill=orange,outline=ink,width=3);arrow(d,x+120,168,'R',72)
text(d,580,275,'Lingkaran tetap; arah panah akan dibalik',28)
save(56,im,'Two static right arrows, fixed circle markers.')
im,d=boxes('Empat kartu untuk dua baris',[('Ari',['P','?']),('Bela',['?','?'])],2,'Kartu tersedia: P, Q, R, S; masing-masing dipakai sekali')
save(62,im,'Ari first P; three blanks with constraints in prompt.')
im,d=base(715,'Empat rancangan pembuka, tengah, penutup')
for i,(lab,seqs)in enumerate(zip('PQRS',[
 ['AAAAAA','BBBBBB'],
 ['AAA-AA','BB-BBB'],
 ['A-A-AA','-B-BBB'],
 ['AAA-A-','BB-B-B']
 ])):
 y=92+i*150;card(d,(25,y,1135,y+135),'white');text(d,68,y+24,lab,28)
 w=143;x0=230
 for k,part in enumerate(['Pembuka','Tengah','Penutup']):text(d,x0+w*(2*k+1),y+21,part,23)
 for j,seq in enumerate(seqs):
  yy=y+40+j*44;text(d,150,yy+18,'Ari'if j==0 else 'Bela',20)
  for k,t in enumerate(seq):
   xx=x0+k*w;d.rectangle((xx+3,yy,xx+w-4,yy+36),fill=(orange if j==0 else bcolor)if t!='-'else '#f3f5f6',outline='#8ca7b6',width=2)
   if t!='-':text(d,xx+w/2,yy+18,t,20,'white'if j==1 else ink)
save(70,im,'Q opening together 1/2, Ari3 then Bela4, both5/6; P all simultaneous; R opening split; S ending split.')
im,d=base(390,'Tanda pada garis waktu 0–11')
x0=142;dx=84
for i in range(12):text(d,x0+i*dx,95,str(i),22)
for j,(lab,points,col)in enumerate([('Ari',[2,4,6,8],orange),('Bela',[1,4,7,10],bcolor)]):
 y=174+j*105;text(d,63,y,lab,27);d.line((x0,y,x0+11*dx,y),fill='#b8c8d1',width=3)
 for k in range(12):
  x=x0+k*dx;d.line((x,y-12,x,y+12),fill='#a3b5bf',width=2)
  if k in points:d.ellipse((x-19,y-19,x+19,y+19),fill=col,outline=ink,width=2)
text(d,580,349,'Titik = tanda waktu pada lembar, bukan durasi',24)
save(91,im,'Ari 2,4,6,8; Bela 1,4,7,10 on time index, potential shift ±1.')
im,d=boxes('Dua baris motif contoh dan tiruan',[('Bela',['P','P','Q','Q','']),('Ari',['','','','',''])],5,'Baris tiruan belum diisi')
save(94,im,'Bela example P1/2, Q3/4; Ari blank to infer.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='165',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original paper pose, direction and timing cards for paired dance, no actual movement routes, physical contact or force instructions.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
