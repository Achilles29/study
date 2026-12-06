"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-161';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-tari/01-arah-dan-level-gerak';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'tari2-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-tari2-level-{n:03}'+('-v2' if n in {29,48,72,85} else '')+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
  y=161+i*91;card(d,(25,y,1135,y+81),blue)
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
  x=30+i*w;card(d,(x,98,x+w-15,h-25),'white');text(d,x+(w-15)/2,132,lab,28);coords.append((x+(w-15)/2,h/2+45))
 return im,d,coords
def arrow(d,x,y,dir,r=57,col=bcolor,w=8):
 dx,dy={'U':(0,-1),'D':(0,1),'R':(1,0),'L':(-1,0)}[dir]
 x1=x+dx*r;y1=y+dy*r;d.line((x-dx*r*.6,y-dy*r*.6,x1,y1),fill=col,width=w)
 a=24;b=16;d.polygon([(x1,y1),(x1-dx*a-dy*b,y1-dy*a+dx*b),(x1-dx*a+dy*b,y1-dy*a-dx*b)],fill=col)
def human(d,x,y,level='T',arms='wide',face=None,scale=1):
 heights={'T':140,'S':108,'R':83};hh=heights[level]*scale
 floor=y;h=y-hh;neck=h+36*scale;hip=h+82*scale if level=='T'else h+52*scale
 d.ellipse((x-15*scale,h-15*scale,x+15*scale,h+15*scale),fill='#f0d9b8',outline=ink,width=max(2,int(3*scale)))
 if face=='front':
  for dx in [-5,5]:d.ellipse((x+(dx-1.5)*scale,h-4*scale,x+(dx+1.5)*scale,h-scale),fill=ink)
  d.arc((x-6*scale,h,x+6*scale,h+8*scale),0,180,fill=ink,width=2)
 elif face=='back':d.ellipse((x-13*scale,h-13*scale,x+13*scale,h+13*scale),fill='#687989',outline=ink,width=2)
 wd=max(3,int(5*scale))
 d.line((x,h+15*scale,x,hip),fill=ink,width=wd)
 for side in [-1,1]:
  kx=x+side*18*scale;ky=(hip+floor)/2;fx=x+side*29*scale
  d.line((x,hip,kx,ky,fx,floor),fill=ink,width=wd)
  ay=neck+15*scale
  if arms=='leftup' and side==-1 or arms=='rightup' and side==1:ey=neck-26*scale
  elif arms=='down':ey=neck+39*scale
  else:ey=neck+12*scale
  d.line((x,neck,x+side*23*scale,ay,x+side*48*scale,ey),fill=ink,width=wd)
 return neck,h,hip
im,d=base(405,'Arah hadap pada gambar tokoh')
human(d,480,342,'T',scale=1.4);arrow(d,745,227,'R',68)
text(d,745,330,'Panah hadap',25)
save(7,im,'Abstract figure separate from orientation marker right.')
im,d=base(405,'Panah penanda hadap')
human(d,580,348,'T',scale=1.35);arrow(d,580,239,'L',55,red,7)
text(d,830,230,'Panah dada',25)
save(12,im,'Arrow over torso points left; generic schematic.')
im,d,c=panels('Dua letak tokoh pada kertas',['P','Q'],420)
for i,(x,y)in enumerate(c):
 x1=x-100 if i==0 else x+100
 human(d,x1,352,'T','wide',scale=1.1);arrow(d,x1,188,'U',38)
save(22,im,'Two separate pictured positions. Both arrow markers up.')
im,d,c=panels('Tiga gambar urutan level',list('ABC'),430)
for (x,y),lev in zip(c,'TST'):
 d.line((x-130,355,x+130,355),fill='#95aebc',width=3);human(d,x,352,lev,scale=1.3)
save(26,im,'A/C high, B medium; same baseline in artworks.')
im,d,c=panels('Dua posisi pada tanda yang sama',['Pertama','Kedua'],430)
for (x,y),lev in zip(c,'TS'):
 d.ellipse((x-75,336,x+75,370),fill='#dceef5',outline='#91aab7',width=3)
 human(d,x,350,lev,scale=1.2)
save(29,im,'Two body level illustrations T,S with identical oval base.')
im,d=base(435,'Kode tinggi pada tiga kartu')
for i,(lab,lev)in enumerate([('T','T'),('S','S'),('R','R')]):
 x=230+i*290;card(d,(x-125,93,x+125,395),blue);text(d,x,128,lab,34)
 d.line((x-94,348,x+94,348),fill=ink,width=3);human(d,x,344,lev,scale=1.25)
save(31,im,'T,S,R separately shown as schematic figures on same baseline.')
def code_cards(title,data,h=400):
 im,d,c=panels(title,[a[0]for a in data],h)
 for (x,y),(lab,lev,di)in zip(c,data):
  text(d,x,y-47,lev,52);arrow(d,x,y+55,di,40)
 return im,d
im,d=code_cards('Tiga kartu arah dan level',[('A','T','U'),('B','S','R'),('C','T','U')],410)
save(37,im,'A T/up; B S/right; C T/up.')
im,d,c=panels('Dua panah hadap pada tanda tengah',['P','Q'],430)
for (x,y),dr in zip(c,'RL'):
 d.ellipse((x-75,335,x+75,365),fill='#dceef5',outline='#91aab7',width=3)
 human(d,x,350,'T',scale=1.1);arrow(d,x,186,dr,52)
save(41,im,'Same central mark; P right, Q left.')
im,d=base(410,'Dua tanda arah pada skema')
card(d,(45,108,1115,372),'white');human(d,290,337,'T','down',scale=1.2)
arrow(d,560,232,'U',65,bcolor,13);text(d,560,337,'Hadap badan',26)
arrow(d,900,232,'D',65,red,4);text(d,900,337,'Arah tangan',26)
save(48,im,'Thick blue up for body, thin red down for arm.')
im,d,c=panels('Dua gambar dengan penanda hadap',['P','Q'],435)
for i,(x,y)in enumerate(c):
 human(d,x,355,'T','wide'if i==0 else 'down',scale=1.3);arrow(d,x+104,228,'L',40,red)
save(60,im,'Both left arrows, distinct arm depictions.')
im,d=base(560,'Dua ilustrasi pada skala yang sama')
for j,(lab,floor,start,end)in enumerate([('A',0,6,4),('B',2,8,7)]):
 x=45+j*555;y0=488;dy=42;card(d,(x,95,x+520,535),'white');text(d,x+260,129,lab,30)
 for k in range(9):
  yy=y0-k*dy;d.line((x+90,yy,x+480,yy),fill='#d1dce2',width=2);text(d,x+60,yy,str(k),21)
 yy=y0-floor*dy;d.line((x+95,yy,x+480,yy),fill=ink,width=5);text(d,x+440,yy-16,'Lantai',16)
 for cx,v,la,col in [(x+220,start,'Awal',bcolor),(x+365,end,'Akhir',orange)]:
  yy=y0-v*dy;d.ellipse((cx-19,yy-19,cx+19,yy+19),fill=col,outline=ink,width=2);text(d,cx,yy+32 if v==8 else yy-30,la,19)
save(72,im,'A floor0, head initial6/end4; B floor2, initial8/end7; equal numerical scale.')
im,d=code_cards('Keadaan awal dua kartu',[('A','S','U'),('B','S','U')],400)
save(74,im,'A and B both initially S/up; later changes stated in prompt.')
im,d=base(485,'Tiga kemungkinan rangkaian kode')
for i,(lab,seq)in enumerate([('P','STSS'),('Q','SSTS'),('R','STTS')]):
 y=105+i*118;card(d,(30,y,1130,y+106),blue);text(d,94,y+52,lab,29)
 for j,k in enumerate(seq):
  x=270+j*245;card(d,(x-75,y+12,x+75,y+95),'white');text(d,x,y+50,k,38)
save(79,im,'P STSS, Q SSTS, R STTS; middle pairs distinct only together.')
im,d=base(550,'Perbandingan tinggi kepala pada dua gambar')
for i,(lab,levels)in enumerate([('Awal',[6,5]),('Akhir',[4,4])]):
 x=45+i*555;y0=487;dy=52;card(d,(x,93,x+520,532),'white');text(d,x+260,123,lab,29)
 for k in range(7):
  yy=y0-k*dy;d.line((x+95,yy,x+480,yy),fill='#d1dce2',width=2);text(d,x+60,yy,str(k),22)
 for cx,v,tag,col in [(x+225,levels[0],'P',bcolor),(x+365,levels[1],'Q',orange)]:
  yy=y0-v*dy;d.ellipse((cx-22,yy-22,cx+22,yy+22),fill=col,outline=ink,width=2);text(d,cx,yy,tag,21,'white'if tag=='P'else ink)
save(82,im,'Initial P6 Q5, final P4 Q4, same units.')
im,d,c=panels('Sisi tubuh tokoh dan sisi kertas',['A: menghadap pembaca','B: panah pada kertas'],435)
x,y=c[0];human(d,x,350,'T','leftup','front',1.2)
d.ellipse((x-48*1.2-13,350-140*1.2+36*1.2-26*1.2-13,x-48*1.2+13,350-140*1.2+36*1.2-26*1.2+13),fill=red,outline=ink,width=2)
x,y=c[1];arrow(d,x,y,'R',100)
save(85,im,'A front view with raised right anatomical hand on reader left, B paper arrow right.')
im,d,c=panels('Dua skema dengan penanda merah',['A: menghadap pembaca','B: membelakangi pembaca'],455)
for i,(x,y)in enumerate(c):
 side=-1 if i==0 else 1
 human(d,x,388,'T','leftup'if i==0 else 'rightup','front'if i==0 else 'back',1.5)
 h=388-140*1.5;ey=h+36*1.5-26*1.5
 d.ellipse((x+side*48*1.5-13,ey-13,x+side*48*1.5+13,ey+13),fill=red,outline=ink,width=2)
save(96,im,'A front view marker reader left, B back view marker reader right.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='161',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original schematic dance pose and symbol cards. Not instructions for physical routes, force, deep postures or movement execution.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
