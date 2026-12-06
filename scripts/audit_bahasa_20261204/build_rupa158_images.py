"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-158';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-rupa/06-motif-dari-lingkungan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'rupa2-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-rupa2-motif-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
  y=158+i*91;card(d,(25,y,1135,y+81),blue)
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
im,d=single('Lima motif pada tepi sampul',['F','D','F','F','F'])
save(3,im,'F D F F F; first target F D F D F')
im,d=bands('Empat pilihan kelompok motif',[('P','DFD'),('Q','DDF'),('R','FDD'),('S','FDF')],3)
save(7,im,'P leaf flower leaf')
im,d=single('Motif pada pembatas buku',['C','W','T','C','?','?'])
save(14,im,'shell wave dot shell, positions5/6 missing')
im,d=base(435,'Empat penyederhanaan bentuk ikan')
for i,(lab,body,tailshape)in enumerate([('P','oval','triangle'),('Q','oval','square'),('R','circle','triangle'),('S','rect','circle')]):
 x=25+i*284;cx=x+132;card(d,(x,100,x+265,395),blue);text(d,cx,140,lab,31)
 if tailshape=='triangle':d.polygon([(cx-55,245),(cx-112,198),(cx-112,292)],fill='#93c5d4',outline=ink,width=3)
 elif tailshape=='square':d.rectangle((cx-111,219,cx-53,271),fill='#93c5d4',outline=ink,width=3)
 else:d.ellipse((cx-111,216,cx-53,274),fill='#93c5d4',outline=ink,width=3)
 if body=='oval':d.ellipse((cx-60,195,cx+89,295),fill='#93c5d4',outline=ink,width=3)
 elif body=='circle':d.ellipse((cx-60,179,cx+73,312),fill='#93c5d4',outline=ink,width=3)
 else:d.rectangle((cx-60,204,cx+89,286),fill='#93c5d4',outline=ink,width=3)
 d.ellipse((cx+40,228,cx+49,237),fill=ink)
save(25,im,'P oval and triangle tail, other combos differ')
im,d=single('Tiga gambar berkumpul di tengah',['?','F','F','F','?'])
save(29,im,'five positions, first and last unfilled, middle three motifs')
im,d=bands('Empat pita dengan sembilan unsur',[('P','DDFDDFDDF'),('Q','DFDDDFDDF'),('R','FDDFDDFDD'),('S','DDFDFDDDF')],9)
save(31,im,'P DDF repeated3; Q/R/S differ')
im,d=base(405,'Lima bentuk dan bintik pengisi')
for i,n in enumerate([3,3,3,2,3]):
 x=30+i*225;cx=x+102;card(d,(x,100,x+205,370),blue);text(d,cx,141,str(i+1),28)
 d.ellipse((cx-75,178,cx+75,329),fill='#cbb5a1',outline=ink,width=3)
 for dx,dy in [(-35,-20),(35,-20),(0,38)][:n]:d.ellipse((cx+dx-12,252+dy-12,cx+dx+12,252+dy+12),fill='#795d4c')
save(36,im,'bintik3,3,3,2,3, fourth missing one')
im,d=base(430,'Tepi atas dan bawah sampul')
for i,(lab,cs)in enumerate([('Atas',[orange,bcolor,orange]),('Bawah',[orange,orange,orange])]):
 y=110+i*145;card(d,(25,y,1135,y+130),blue);text(d,145,y+65,lab,30)
 for k,c in enumerate(cs):flower(d,405+k*280,y+65,52,c)
save(40,im,'above O B O, below O O O')
im,d=base(450,'Empat bunga dengan tiga titik pengisi')
for i in range(4):
 x=25+i*284;cx=x+132;card(d,(x,100,x+265,414),blue);text(d,cx,140,str(i+1),28)
 flower(d,cx,277,105,pink)
 # center of flower overlaid with broad light circle, three distinct filling dots
 d.ellipse((cx-43,234,cx+43,320),fill=yellow,outline=ink,width=2)
 for dx,dy in [(-17,-12),(17,-12),(0,20)]:d.ellipse((cx+dx-8,277+dy-8,cx+dx+8,277+dy+8),fill=ink)
save(50,im,'four flowers, each three filling dots')
im,d=bands('Dua pita dengan jumlah unsur sama',[('P','DFFDFF'),('Q','FDFFDF')],6)
save(51,im,'P DFF DFF, Q FDF FDF, 2 leaves4 flowers each')
im,d=bands('Tepi atas dan bawah pembatas buku',[('Atas','DFD??'),('Bawah','DFDF?')],5)
save(54,im,'above D F D empty empty; below D F D F empty')
im,d=base(500,'Tiga kelopak dibaca searah jarum jam')
cx,cy=580,300
for i,(c,lab)in enumerate([(red,'Merah'),(yellow,'Kuning'),(bcolor,'Biru')]):
 a=-math.pi/2+i*2*math.pi/3;x=cx+130*math.cos(a);y=cy+130*math.sin(a)
 d.ellipse((x-57,y-57,x+57,y+57),fill=c,outline=ink,width=3);text(d,x,y,lab,23,c='white'if c in(red,bcolor)else ink)
d.ellipse((cx-41,cy-41,cx+41,cy+41),fill='#e5d3af',outline=ink,width=3)
save(65,im,'clockwise top red lower-right yellow lower-left blue')
im,d=base(430,'Motif daun sebelum diubah')
# asymmetric leaf with obvious upward apex and single right dot
cx,cy=580,245
d.polygon([(cx,90),(cx+90,155),(cx+108,236),(cx+69,310),(cx,345),(cx-69,310),(cx-108,236),(cx-90,155)],fill=leaf,outline=greenline,width=4)
d.line((cx,110,cx,395),fill=greenline,width=5)
d.ellipse((cx+45,215,cx+77,247),fill=red,outline=ink,width=2)
save(70,im,'upward point, dot right of axis')
im,d=base(570,'Tujuh petak motif melingkar')
cx,cy=580,323
for n in range(1,8):
 a=-math.pi/2+(n-1)*2*math.pi/7;x=cx+181*math.cos(a);y=cy+181*math.sin(a)
 c=bcolor if n in [3,5]else red
 d.ellipse((x-55,y-55,x+55,y+55),fill=c,outline=ink,width=3);text(d,x,y,str(n),31,c='white')
save(73,im,'ring positions1,2,4,6,7 red;3,5 blue')
im,d=bands('Tiga rancangan yang mungkin',[('P','DFTD'),('Q','DTDF'),('R','FDTD')],4)
save(76,im,'P D F T D; Q D T D F; R F D T D')
im,d=bands('Dua catatan dari pita yang sama',[('Awal','DFTDF'),('Akhir','TDFTD')],5)
save(88,im,'left D F T D F; right T D F T D')
im,d=base(560,'Enam susunan empat kelopak')
for i,idx in enumerate(it.combinations(range(4),2)):
 x=40+(i%3)*375;y=95+(i//3)*225;cx=x+175;cy=y+110;card(d,(x,y,x+350,y+208),blue)
 for k,(dx,dy)in enumerate([(0,-59),(59,0),(0,59),(-59,0)]):
  x1=cx+dx;y1=cy+dy
  d.ellipse((x1-37,y1-37,x1+37,y1+37),fill=orange if k in idx else bcolor,outline=ink,width=3)
 d.ellipse((cx-22,cy-22,cx+22,cy+22),fill=yellow,outline=ink,width=2)
save(94,im,'six choices of two orange petals among four positions, rotations reduce to adjacent vs opposite')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='158',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original motifs inspired by environment, not copied traditional designs or species references.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
