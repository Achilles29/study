"""Eleven original simple geometric illustrations for actual visual observation."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,json,hashlib,io
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-49';S.mkdir(exist_ok=True)
assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-rupa/01-garis-dan-bentuk-sekitar'
out=ROOT/folder/'gambar'
W=1000;HGT=480
ink='#203851';line='#205976';fill='#b1dce8';green='#93c99f';orange='#f6c06b';bg='#f7fafc';white='#ffffff';muted='#a1b6c8'
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def canvas(title,h=HGT):
 im=Image.new('RGB',(W,h),bg);d=ImageDraw.Draw(im)
 d.text((30,20),title,font=ImageFont.truetype(font,34),fill=ink)
 return im,d
def label(d,x,y,s,sz=30):
 d.text((x,y),s,font=ImageFont.truetype(font,sz),fill=ink,anchor='mm')
def rect(d,box,c=fill,w=4):
 d.rectangle(box,fill=c,outline=ink,width=w)
def poly(d,pts,c=green,w=4):
 d.polygon(pts,fill=c,outline=ink,width=w)
def circle(d,cx,cy,r,c=orange):
 d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=c,outline=ink,width=4)
def tile(d,box,l):
 d.rounded_rectangle(box,radius=13,fill=white,outline=muted,width=3)
 d.text((box[0]+14,box[1]+8),l,font=ImageFont.truetype(font,31),fill=ink)
def four(d):
 boxes=[(25+i*245,95,240+i*245,445)for i in range(4)]
 for box,l in zip(boxes,'PQRS'):tile(d,box,l)
 return [(a+c)//2 for a,b,c,e in boxes]
def shape(d,kind,x,y,r=60,col=None):
 if kind=='C':circle(d,x,y,r,col or orange)
 elif kind=='S':rect(d,(x-r,y-r,x+r,y+r),col or fill)
 elif kind=='T':poly(d,[(x,y-r),(x-r,y+r),(x+r,y+r)],col or green)
 elif kind=='D':poly(d,[(x,y-r),(x-r,y),(x,y+r),(x+r,y)],col or fill)
 elif kind=='R':rect(d,(x-r,y-r//2,x+r,y+r//2),col or fill)
 else:raise ValueError(kind)
cards={};files={}
def save(n,im,description,answer):
 name=f'revisi-garis-bentuk-{n:03}.png';p=out/name;b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue()
 if p.exists():assert p.read_bytes()==data,name
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]={'file':name,'description':description,'answer':answer}
# 20: line types, each separate card.
im,d=canvas('Empat goresan');xs=four(d)
x=xs[0];d.line((x-80,263,x+80,263),fill=line,width=11)
x=xs[1];d.arc((x-80,205,x+80,345),180,360,fill=line,width=11)
x=xs[2];d.line([(x-80,300),(x-40,220),(x,300),(x+40,220),(x+80,300)],fill=line,width=11,joint='curve')
x=xs[3]
for i in range(4):d.line((x-80+i*45,263,x-55+i*45,263),fill=line,width=11)
save(20,im,'P horizontal straight; Q smooth open arch; R continuous angular zigzag; S dashed','R')
im,d=canvas('Empat potongan bentuk');xs=four(d)
for k,x in zip('CRDT',xs):shape(d,k,x,275,70)
save(24,im,'P circle; Q rectangle; R diamond; S triangle','P')
im,d=canvas('Dua bingkai')
for i,l in enumerate('PQ'):
 x=50+i*475;tile(d,(x,92,x+425,440),l);left=x+85;right=x+340;top=175;bottom=370
 if l=='P':d.rectangle((left,top,right,bottom),outline=line,width=10)
 else:d.line([(left,top),(left,bottom),(right,bottom),(right,top)],fill=line,width=10,joint='curve')
save(26,im,'P closed rectangular perimeter; Q top missing','Q')
im,d=canvas('Rumah dari bentuk dasar',530)
rect(d,(330,230,650,470),'#f3dbac');poly(d,[(300,230),(490,90),(680,230)],green)
circle(d,420,308,48,fill);rect(d,(510,345,590,470),'#d7a780')
for n,x,y,ex,ey in [(1,175,145,425,160),(2,180,308,366,308),(3,825,380,595,380)]:
 d.line((x+30 if x<400 else x-30,y,ex,ey),fill=line,width=4)
 circle(d,ex,ey,5,line);label(d,x,y,str(n),38)
save(28,im,'1 roof triangle; 2 round window; 3 rectangular door','Lingkaran')
im,d=canvas('Bentuk berbeda arah');xs=four(d)
shape(d,'T',xs[0],265,66);shape(d,'S',xs[1],265,63)
x=xs[2];poly(d,[(x-65,200),(x+65,200),(x,345)],green)
shape(d,'R',xs[3],265,78)
save(30,im,'P upright triangle; Q square; R inverted triangle; S rectangle','P dan R')
im,d=canvas('Pilih layar untuk tiang perahu',620)
# Target boat and clearly separated options below
poly(d,[(260,230),(740,230),(680,295),(320,295)],fill)
d.line((495,112,495,230),fill=ink,width=10)
for y in [118,205]:circle(d,495,y,8,'#e67b45')
for i,l in enumerate('PQRS'):
 x=25+i*245;tile(d,(x,345,x+215,595),l);cx=x+108
 pts={
 'P':[(cx,410),(cx-72,550),(cx+72,550)],
 'Q':[(cx-66,415),(cx-66,550),(cx+70,482)],
 'R':[(cx-70,415),(cx+70,415),(cx,550)],
 'S':[(cx+66,415),(cx+66,550),(cx-70,482)]}[l]
 poly(d,pts,green)
save(47,im,'Boat with marked vertical mast; only Q has vertical edge at left','Q')
im,d=canvas('Lanjutkan hiasan')
for i,k in enumerate(['S','C','T','S','?','T']):
 x=25+i*159;tile(d,(x,105,x+145,445),str(i+1));cx=x+72
 if k=='?':label(d,cx,278,'?',72)
 else:shape(d,k,cx,278,48)
save(50,im,'S-C-T-S-?-T (S square, C circle, T triangle)','Lingkaran')
im,d=canvas('Dua gambar ikan')
for i,l in enumerate('PQ'):
 x=40+i*470;tile(d,(x,100,x+450,440),l);cx=x+220;cy=270
 d.ellipse((cx-128,cy-78,cx+128,cy+78),fill=fill,outline=ink,width=4)
 sg=1 if l=='P' else -1
 poly(d,[(cx+sg*125,cy),(cx+sg*185,cy-72),(cx+sg*185,cy+72)],green)
 circle(d,cx-sg*80,cy-12,8,ink)
save(54,im,'P fish oval body tail right, Q tail left','P, di kanan badan')
im,d=canvas('Empat jalur dari A ke B',590)
# P straight, Q one sharp turn, R smooth curve, S multiple sharp bends.
for i,l in enumerate('PQRS'):
 x=30+(i%2)*485;y=90+(i//2)*240
 tile(d,(x,y,x+455,y+220),l);a=(x+56,y+163);b=(x+400,y+163)
 if l=='P':d.line([a,b],fill=line,width=8)
 elif l=='Q':d.line([a,(x+228,y+67),b],fill=line,width=8)
 elif l=='R':
  pts=[(a[0]+(b[0]-a[0])*t/120,a[1]-90*math.sin(math.pi*t/120))for t in range(121)]
  d.line(pts,fill=line,width=8)
 else:d.line([a,(x+140,y+70),(x+228,y+163),(x+315,y+70),b],fill=line,width=8)
 for (xx,yy),m in [(a,'A'),(b,'B')]:
  circle(d,xx,yy,8,ink);label(d,xx,yy+30,m,24)
save(73,im,'P straight; Q one sharp bend; R smooth arch; S three sharp bends. All join A to B','Q')
im,d=canvas('Pola hias enam bentuk',760)
patterns={'P':'TCSTSC','Q':'CT SCT S'.replace(' ',''),'R':'TCSTCT','S':'TCSTCS'}
assert patterns['Q']=='CTSCTS'
for i,(l,pat) in enumerate(patterns.items()):
 y=92+i*160;d.rounded_rectangle((30,y,970,y+146),radius=14,fill=white,outline=muted,width=3);label(d,70,y+72,l,34)
 for j,k in enumerate(pat):shape(d,k,175+j*147,y+75,47)
save(86,im,'P TCSTSC; Q CTSCTS; R TCSTCT; S TCSTCS. T triangle C circle S square','S')
im,d=canvas('Dua rancangan robot',570)
for i,l in enumerate('PQ'):
 x=40+i*470;tile(d,(x,92,x+450,540),l);cx=x+225
 if l=='P':circle(d,cx,201,58,orange)
 else:shape(d,'T',cx,201,58,orange)
 rect(d,(cx-78,260,cx+78,416),fill)
 d.line((cx-44,416,cx-44,490),fill=line,width=9);d.line((cx+44,416,cx+44,490),fill=line,width=9)
save(98,im,'P circular head square body two separated vertical legs; Q same body legs but triangular head','P sesuai; Q memakai kepala segitiga.')
assert len(cards)==11
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='49',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original PIL geometry drawings, no copied illustration',cards=cards),ensure_ascii=False,indent=2)+'\n')
for part,keys in enumerate([list(cards)[:6],list(cards)[6:]],1):
 sheet=Image.new('RGB',(1000,3*355),'white');sd=ImageDraw.Draw(sheet)
 for idx,n in enumerate(keys):
  im=Image.open(out/cards[n]['file']);im.thumbnail((490,330),Image.LANCZOS)
  x=(idx%2)*500;y=(idx//2)*355
  sheet.paste(im,(x+(500-im.width)//2,y+20));sd.text((x+8,y+2),n,font=ImageFont.truetype(font,18),fill=ink)
 sheet.save(S/f'kontak-{part}.png')
print(json.dumps({'cards':len(cards),'files':list(files)},ensure_ascii=False))
