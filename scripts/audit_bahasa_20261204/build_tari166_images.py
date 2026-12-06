"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-166';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-tari/06-pola-lantai-sederhana';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'tari2-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-tari2-pola-{n:03}'+('-v2' if n in {12,16,44,63,83,89} else '')+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
  y=166+i*91;card(d,(25,y,1135,y+81),blue)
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

def dot(d,x,y,r=24,fill=bcolor,lab=None):
 d.ellipse((x-r,y-r,x+r,y+r),fill=fill,outline=ink,width=3)
 if lab:text(d,x,y,lab,max(18,int(r*.9)),'white' if fill in [bcolor,red] else ink)
def arrow(d,x,y,dr,r=55,col=bcolor):
 dx,dy={'U':(0,-1),'D':(0,1),'R':(1,0),'L':(-1,0)}[dr]
 xx=x+dx*r;yy=y+dy*r
 d.line((x-dx*r*.5,y-dy*r*.5,xx,yy),fill=col,width=8);d.polygon([(xx,yy),(xx-dx*25-dy*16,yy-dy*25+dx*16),(xx-dx*25+dy*16,yy-dy*25-dx*16)],fill=col)
def panelrow(title,labels,h=430):
 im,d=base(h,title);w=1100/len(labels);cs=[]
 for i,l in enumerate(labels):
  x=30+i*w;card(d,(x,98,x+w-15,h-25),'white');text(d,x+(w-15)/2,131,l,27);cs.append((x+(w-15)/2,h/2+40))
 return im,d,cs
def points(d,pts,col=bcolor,labels=None,r=22,connect=True):
 if connect:d.line(pts,fill='#9bb7c5',width=5)
 for i,(x,y)in enumerate(pts):dot(d,x,y,r,col,labels[i]if labels else None)
def shapepts(x,y,kind,k=1):
 a=110*k;b=65*k
 if kind=='H':return [(x-a,y),(x-a/3,y),(x+a/3,y),(x+a,y)]
 if kind=='V':return [(x,y-a),(x,y-a/3),(x,y+a/3),(x,y+a)]
 if kind=='D':return [(x-a,y+b),(x-a/3,y+b/3),(x+a/3,y-b/3),(x+a,y-b)]
 if kind=='C':return [(x+a*t,y+b*(1-2*t*t))for t in [-1,-.42,.42,1]]
 if kind=='O':return [(x,y-a),(x+a,y),(x,y+a),(x-a,y)]
im,d,c=panelrow('Dua catatan arah pada tempat yang sama',['Awal','Berikutnya'],430)
for (x,y),dr in zip(c,['U','D']):
 dot(d,x,y+54,28,orange);arrow(d,x,y-60,dr,43)
save(3,im,'Both dots same centered location, arrow up vs down.')
im,d=base(540,'Empat tanda dalam satu garis')
points(d,[(580,130),(580,242),(580,354),(580,466)])
save(5,im,'Four equally spaced vertical dots.')
im,d=base(355,'Tiga tanda dan garis bantu')
points(d,[(265,205),(580,205),(895,205)],r=32)
save(9,im,'Three horizontal dots and straight supporting line.')
im,d=base(425,'Acuan sisi pada kartu gambar')
card(d,(180,94,980,385),'white');text(d,580,127,'Depan',29)
d.line((205,160,955,160),fill=blue,width=6);points(d,[(395,255),(580,255),(765,255)],r=26)
save(11,im,'Front label at top of drawing only.')
im,d,c=panelrow('Empat bentuk susunan',list('PQRS'),440)
for (x,y),k in zip(c,'HDVC'):
 pts=shapepts(x,y,k,.83)
 if k=='C':
  d.line([(x+110*.83*t,y+65*.83*(1-2*t*t))for t in [i/40 for i in range(-40,41)]],fill='#9bb7c5',width=5);points(d,pts,r=15,connect=False)
 else:points(d,pts,r=15)
save(12,im,'P horizontal, Q diagonal ascending, R vertical, S curved.')
im,d=base(360,'Tiga nama pada satu garis')
for x,lab in [(245,'Ari'),(580,'Bela'),(915,'Cici')]:
 dot(d,x,195,43,orange);text(d,x,272,lab,28)
save(13,im,'Left to right Ari, Bela, Cici.')
im,d=base(520,'Empat tanda mengelilingi pusat')
d.ellipse((580-165,294-165,580+165,294+165),outline='#9bb7c5',width=5)
for x,y in [(580,129),(745,294),(580,459),(415,294)]:dot(d,x,y,29)
save(15,im,'Four points around circular guide.')
im,d,c=panelrow('Urutan tiga sketsa pola',['Awal','Tengah','Akhir'],435)
for (x,y),k in zip(c,'HVC'):
 if k=='C':
  d.line([(x+110*.87*t,y+65*.87*(1-2*t*t))for t in [i/40 for i in range(-40,41)]],fill='#9bb7c5',width=5);points(d,shapepts(x,y,k,.87),r=18,connect=False)
 else:points(d,shapepts(x,y+16 if k=='V'else y,k,.72 if k=='V'else .87),r=18)
save(16,im,'Initial horizontal, middle vertical, final curved.')
im,d,c=panelrow('Tanda terpisah dan draf bertumpuk',['Dua tanda','Draf'],425)
x,y=c[0]
dot(d,x-85,y,45,bcolor,'A');dot(d,x+85,y,45,orange,'B')
x,y=c[1]
dot(d,x+22,y+8,49,orange,'B');dot(d,x-5,y-4,49,bcolor,'A')
save(22,im,'A and B tokens separately, then A overlays B label in draft.')
im,d=base(350,'Tiga tanda dalam satu baris')
for x,l in [(240,'P'),(580,'Q'),(920,'R')]:dot(d,x,205,47,bcolor,l)
save(28,im,'P Q R row.')
im,d=base(370,'Empat kotak untuk lima simbol')
for i in range(4):
 x=70+i*254;card(d,(x,105,x+232,210),'white');text(d,x+116,157,str(i+1),29)
for i,l in enumerate('ABCDE'):dot(d,225+i*178,292,29,orange,l)
save(36,im,'Four empty cells and five labels A–E.')
im,d=base(355,'P, Q, R pada garis kertas')
x0=200;dx=230;d.line((x0,195,x0+3*dx,195),fill='#92aab7',width=5)
for i in range(4):
 x=x0+i*dx;d.line((x,180,x,210),fill=ink,width=3);text(d,x,245,str(i),23)
for i,l in [(0,'P'),(1,'Q'),(3,'R')]:dot(d,x0+i*dx,195,35,bcolor,l)
save(38,im,'P0 Q1 R3 with equal unit intervals.')
im,d,c=panelrow('Empat pola garis yang dibandingkan',list('PQRS'),435)
for i,(x,y)in enumerate(c):
 k=.75 if i==0 else .85 if i==1 else .9
 points(d,shapepts(x,y,'H'if i==2 else 'D',k),r=17)
save(40,im,'R horizontal, P/Q/S diagonal ascending.')
im,d=base(435,'Dua panah dengan fungsi berbeda')
card(d,(50,97,1110,408),'white');text(d,350,139,'Depan',27);arrow(d,350,248,'U',61,bcolor);text(d,350,350,'Acuan gambar',27)
dot(d,815,167,26,orange);arrow(d,815,252,'D',60,red);text(d,815,350,'Hadap tokoh',27)
save(44,im,'Front reference up; character facing arrow down.')
im,d,c=panelrow('Dua gambar melingkar',['P','Q'],520)
for i,(x,y)in enumerate(c):
 rr=145 if i==0 else 85;cy=316
 d.ellipse((x-rr,cy-rr,x+rr,cy+rr),outline='#9bb7c5',width=4)
 for dx,dy in [(0,-rr),(rr,0),(0,rr),(-rr,0)]:dot(d,x+dx,cy+dy,20)
save(45,im,'P large circle4 points Q smaller circle4 points.')
im,d=base(405,'Dua baris dari enam simbol')
for row in range(2):
 for i in range(3):dot(d,320+i*260,165+row*137,39,bcolor)
save(46,im,'Two rows of three symbols.')
im,d=base(415,'Empat tanda dengan catatan label')
for i,(num,label)in enumerate([(1,'A'),(2,'B / C'),(3,'D'),(4,'...')]):
 x=45+i*280;card(d,(x,103,x+260,380),'white');text(d,x+130,139,str(num),30);dot(d,x+130,228,40,bcolor);text(d,x+130,322,label,30)
save(50,im,'Four numbered markers; #2 has two labels, #4 blank.')
im,d=base(410,'Dua pola dengan sela seragam')
for row,(lab,gap)in enumerate([('P',145),('Q',245)]):
 y=156+row*148;text(d,80,y,lab,28);points(d,[(650+(i-1.5)*gap,y)for i in range(4)],r=25)
save(56,im,'4 dots each, P narrower gaps than Q, both horizontal.')
im,d=base(480,'Enam bulatan pada dua baris')
for j in range(2):
 for i in range(3):dot(d,330+i*250,190+j*180,55,red if (j,i)==(0,0)else 'white')
save(62,im,'2×3 circle grid with top-left red, five uncolored circles.')
def grid(d,x,y,cell,sel=None,nums=True):
 sel=set(sel or [])
 for j in range(3):
  for i in range(3):
   n=3*j+i+1;xx=x+i*cell;yy=y+j*cell
   d.rectangle((xx,yy,xx+cell,yy+cell),fill='white',outline='#adc0cb',width=2)
   dot(d,xx+cell/2,yy+cell/2,cell*.28,bcolor if n in sel else 'white',str(n)if nums else None)
im,d=base(560,'Kisi tiga baris dan tiga kolom')
grid(d,370,105,140,[],True)
save(63,im,'Numbered static 3×3 paper grid, no route.')
im,d=base(360,'Garis bernomor dari 0 sampai 5')
x0=115;dx=185;d.line((x0,194,x0+5*dx,194),fill='#94acba',width=5)
for i in range(6):
 x=x0+i*dx;d.line((x,177,x,211),fill=ink,width=3);text(d,x,253,str(i),26)
dot(d,x0,194,30,orange,'A');dot(d,x0+5*dx,194,30,orange,'C')
save(69,im,'0 and5 endpoints, equal marks, midpoint not marked.')
im,d=base(600,'Enam penanda pada lingkaran gambar')
cx=580;cy=343;rr=175
for i,(a,b)in enumerate(zip('PQRSTU','ABCDEF')):
 t=-math.pi/2+i*math.pi/3;x=cx+rr*math.cos(t);y=cy+rr*math.sin(t)
 dot(d,x,y,40,bcolor,b);text(d,cx+(rr+66)*math.cos(t),cy+(rr+66)*math.sin(t),a,27)
d.ellipse((cx-30,cy-30,cx+30,cy+30),outline='#adbfc9',width=2)
save(71,im,'Clockwise reference P,Q,R,S,T,U and initial tokens A–F.')
im,d=base(370,'Lima tanda warna pada satu garis')
for i,col in enumerate([red,bcolor,red,red,red]):
 x=160+i*210; dot(d,x,190,53,col);text(d,x,286,str(i+1),29)
save(77,im,'Five colors red blue red red red, positions1–5.')
im,d=base(455,'Dua baris label pada draf')
for j,seq in enumerate(['ABC','DFE']):
 y=170+j*163
 for i,l in enumerate(seq):dot(d,330+i*250,y,55,bcolor if j==0 else orange,l)
save(80,im,'Top ABC, bottom DFE aligned columns.')
im,d=base(560,'Empat titik pojok pada bingkai gambar')
x0=410;y0=136;w=340
for x1,y1,x2,y2 in [(x0,y0,x0+w,y0),(x0,y0,x0,y0+w),(x0+w,y0,x0+w,y0+w),(x0,y0+w,x0+w,y0+w)]:
 for i in range(0,20,2):
  d.line((x1+(x2-x1)*i/20,y1+(y2-y1)*i/20,x1+(x2-x1)*(i+1)/20,y1+(y2-y1)*(i+1)/20),fill='#9bb7c5',width=3)
for x,y in [(x0,y0),(x0+w,y0),(x0+w,y0+w),(x0,y0+w)]:dot(d,x,y,30)
save(83,im,'Four square corners, dashed frame only, no decorative pair segments yet.')
im,d=base(370,'Pita tujuh nomor pada gambar awal')
for i in range(7):
 x=90+i*163;dot(d,x,185,35,bcolor if i in(0,2,4)else 'white');text(d,x,273,str(i+1),25)
save(84,im,'Markers at1,3,5 on seven numbered paper positions.')
im,d=base(470,'Dua garis pada skala yang sama')
for row,(lab,gap,col)in enumerate([('P',140,orange),('Q',210,bcolor)]):
 y=162+row*168;x0=246;text(d,100,y,lab,33)
 pts=[(x0+i*gap,y)for i in range(4)];points(d,pts,col=col,r=26)
 for i in range(3):text(d,x0+(i+.5)*gap,y+69,'2 satuan'if row==0 else '3 satuan',21)
save(85,im,'P gaps2, Q gaps3, same scale.')
im,d=base(600,'Empat rancangan letak dan warna')
for i,lab in enumerate('PQRS'):
 x=30+i%2*565;y=100+i//2*245;card(d,(x,y,x+540,y+220),'white');text(d,x+43,y+34,lab,28)
 pts=shapepts(x+270,y+120,'C'if i==2 else 'H',.9 if i==2 else 1.55)
 for k,(xx,yy)in enumerate(pts):
  dot(d,xx,yy,31,bcolor if i==0 or k>=2 else red,None if (i==3 and k==2)else chr(65+k))
save(89,im,'P one color, Q straight labels A-D 2 red+2 blue, R curved, S missing C label.')
im,d=base(355,'Pilihan ujung pada garis kertas')
x0=100;dx=120;d.line((x0,178,x0+8*dx,178),fill='#94acba',width=4)
for i in range(9):
 x=x0+i*dx
 dot(d,x,178,29,orange if i in(0,1,2)else bcolor if i in(7,8)else 'white')
 text(d,x,243,str(i),24)
text(d,580,315,'Jingga = pilihan ujung kiri; biru = pilihan ujung kanan',26)
save(93,im,'Left endpoints0/1/2 orange, right7/8 blue, other numbers available midpoint.')
im,d=base(715,'Empat pola pada kisi kertas')
for i,(lab,sel)in enumerate(zip('PQRS',[[1,3,7,9],[2,4,6,8],[1,2,6,8],[1,2,8,9]])):
 x=30+i%2*565;y=92+i//2*300;card(d,(x,y,x+540,y+280),'white');text(d,x+60,y+48,lab,30);grid(d,x+150,y+17,81,sel,True)
save(99,im,'P corners mirror both; Q edge middle mirror both; R1,2,6,8 not half-turn; S1,2,8,9 half-turn but neither reflection.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='166',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original static paper geometry and symbolic dance-position diagrams. No facility layouts, physical paths, or collision avoidance plans.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
