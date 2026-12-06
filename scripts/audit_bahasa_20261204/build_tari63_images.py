"""Original diagrams for composing short dance sequences; schematic poses only."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-63';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-tari/07-rangkaian-gerak-pendek';out=ROOT/folder/'gambar'
ink='#243a53';blue='#418ab6';green='#64a77e';gold='#ecc15e';bg='#edf4f8';pale='#fffdf7';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(d,p,t,z=24,c=ink):d.text(p,t,font=ImageFont.truetype(font,z),fill=c,anchor='mm')
def ln(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def circ(d,x,y,r,c=blue):d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
def arrow(d,p,q,c=blue,w=6):
 ln(d,[p,q],c,w);x,y=q;a=math.atan2(y-p[1],x-p[0]);d.polygon([q,(x-16*math.cos(a-.48),y-16*math.sin(a-.48)),(x-16*math.cos(a+.48),y-16*math.sin(a+.48))],fill=c)
def base(w,h,title):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);txt(d,(w/2,36),title,29);return im,d
def card(d,x,y,w,h,k):
 d.rounded_rectangle((x,y,x+w,y+h),radius=13,fill=pale,outline='#a4bacb',width=3)
 if k:txt(d,(x+(60 if len(k)>1 else 24),y+24),k,23)
def pose(d,x,y,a,s=1):
 def p(dx,dy):return(x+dx*s,y+dy*s)
 circ(d,x,y-47*s,16*s,gold)
 ln(d,[p(0,-31),p(0,22)],blue,max(5,int(12*s)))
 for g in [-1,1]:
  ln(d,[p(0,22),p(g*22,65)],ink,max(4,int(7*s)))
  arms={'O':[(0,-21),(g*35,-21),(g*65,-21)],'N':[(0,-21),(g*20,3),(g*10,21)],'U':[(0,-21),(g*27,-42),(g*44,-68)]}[a]
  ln(d,[p(*a)for a in arms],blue,max(4,int(7*s)))
 ln(d,[p(-76,70),p(76,70)],ink,3)
def hand(d,x,y,s=1):
 d.rounded_rectangle((x-19*s,y-5*s,x+19*s,y+27*s),radius=7,fill=gold,outline=ink,width=2)
 for dx,top in [(-15,-20),(-7,-34),(1,-38),(9,-30),(17,-18)]:ln(d,[(x+dx*s,y+3*s),(x+dx*s,y+top*s)],ink,max(3,int(5*s)))
 ln(d,[(x-14*s,y+29*s),(x+14*s,y+29*s)],blue,max(3,int(5*s)))
def icon(d,x,y,a,s=1):
 if a in 'LRUD':
  dx,dy={'R':(43,0),'L':(-43,0),'U':(0,-37),'D':(0,37)}[a]
  arrow(d,(x-dx*s,y-dy*s),(x+dx*s,y+dy*s))
 elif a=='W':hand(d,x,y,s)
 elif a=='J':ln(d,[(x-32*s,y),(x+32*s,y)],ink,6)
 elif a=='P':
  ln(d,[(x-11*s,y-33*s),(x-11*s,y+33*s)],blue,9);ln(d,[(x+11*s,y-33*s),(x+11*s,y+33*s)],blue,9)
 elif a=='C':circ(d,x,y,26*s,green)
 else:raise ValueError(a)
files={};rec={}
def save(n,im,ans,desc):
 name=f'revisi-tari-rangkaian-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();rec[str(n)]=dict(file=name,answer=ans,description=desc)
def pose_rows(n,title,rows,ans,desc):
 maxcols=max(len(xs)for _,xs in rows);width=max(900,110+maxcols*136);h=75+len(rows)*201
 im,d=base(width,h,title)
 for j,(k,ss) in enumerate(rows):
  y=75+j*201;card(d,25,y,width-50,189,k)
  for i,(a,m) in enumerate(ss):
   x=75+(width-150)*(i+.5)/len(ss);pose(d,x,y+86,a,.79 if maxcols<=4 else .76)
   if m:txt(d,(x,y+161),m,20)
 save(n,im,ans,desc)
def ps(s,marks=None):return[(a,marks[i] if marks else str(i+1))for i,a in enumerate(s)]
def icon_rows(n,title,rows,ans,desc,numbers=True):
 im,d=base(900,75+len(rows)*145,title)
 for j,(k,ss) in enumerate(rows):
  y=75+j*145;card(d,25,y,850,132,k)
  for i,a in enumerate(ss):
   x=85+730*(i+.5)/len(ss);icon(d,x,y+64,a,.90)
   if numbers:txt(d,(x,y+113),str(i+1),17)
 save(n,im,ans,desc)
pose_rows(4,'Tiga bentuk pose',[('',ps('NOU'))],'2','1 near, 2 open side, 3 raised arms.')
icon_rows(8,'Tiga arah tangan',[('','RLU')],'ke atas','right,left,up.')
pose_rows(12,'Empat rangkaian pose',[('P',ps('OON')),('Q',ps('NON')),('R',ps('ONO')),('S',ps('NOO'))],'P','P starts open-open, others not.')
pose_rows(15,'Kartu bernomor',[('',[('U','2'),('N','3'),('O','1')])],'kartu dengan lengan dekat badan','Order on page 2 U, 3 N, 1 O; numeric 3 near.')
def paths(n,title,points,edges,ans,desc):
 im,d=base(900,400,title);card(d,25,75,850,300,'')
 for k,(x,y) in points.items():circ(d,x,y,26,green);txt(d,(x,y),k,23)
 for i,(a,b) in enumerate(edges,1):
  p,q=points[a],points[b];a2=math.atan2(q[1]-p[1],q[0]-p[0]);u=(p[0]+32*math.cos(a2),p[1]+32*math.sin(a2));v=(q[0]-32*math.cos(a2),q[1]-32*math.sin(a2));arrow(d,u,v)
  txt(d,((p[0]+q[0])/2,(p[1]+q[1])/2-24),str(i),22)
 save(n,im,ans,desc)
paths(18,'Dua perpindahan',{'A':(135,205),'B':(450,205),'C':(765,205),'D':(450,322)},[('A','B'),('B','C')],'B','Through B, D spare.')
icon_rows(21,'Tiga tanda',[('','WRP')],'panah kanan','hand, right, pause bars.')
pose_rows(25,'Empat pola tiga pose',[('P',ps('NOO')),('Q',ps('OON')),('R',ps('ONO')),('S',ps('ONN'))],'R','R open near open.')
pose_rows(29,'Dua pose dan tanda',[('P',ps('NN','AA')),('Q',ps('NO','AA')),('R',ps('NO','AB')),('S',ps('OO','BA'))],'Q','Q N then O at A both.')
pose_rows(36,'Empat rangkaian empat pose',[('P',ps('NONO')),('Q',ps('NOON')),('R',ps('OUNN')),('S',ps('NOUN'))],'S','S same N beginning/end, O/U middle different.')
im,d=base(900,310,'Empat hitungan');card(d,25,75,850,210,'')
for i,a in enumerate('ONOP'):
 x=87+730*(i+.5)/4
 if a=='P':icon(d,x,160,'P')
 else:pose(d,x,158,a,.78)
 txt(d,(x,266),str(i+1),22)
save(40,im,'3','Open at1, near2, open3, pause4.')
icon_rows(43,'Kartu acuan dan hasil perubahan',[('Acuan','LUR'),('P','LRU'),('Q','RUL'),('R','RUR'),('S','ULR')],'Q','Q right-up-left, other differences.')
pose_rows(46,'Tiga pose dan tanda lantai',[('P',ps('ONN','ABB')),('Q',ps('OOO','ABB')),('R',ps('OON','ABB')),('S',ps('OON','ABA'))],'R','R O at A, O at B, N at B.')
icon_rows(51,'Empat hitungan',[('','WRLW')],'simbol pada hitungan 4','hand 1, right 2, left 3, hand 4.')
paths(55,'Tiga perpindahan',{'P':(140,220),'Q':(345,220),'R':(555,220),'S':(760,220)},[('P','Q'),('Q','R'),('R','S')],'S','P→Q→R→S.')
icon_rows(60,'Empat pola tiga tahap',[('P','WJW'),('Q','WWJ'),('R','WJR'),('S','JWJ')],'P','P hand, horizontal pause, hand.')
icon_rows(64,'Lima tanda rangkaian',[('P','RWRWJ'),('Q','WRWLJ'),('R','WRJWR'),('S','WRWRJ')],'S','S hand-right-hand-right-pause.')
pose_rows(71,'Empat pose dan tanda lantai',[('P',ps('ONNO','AABB')),('Q',ps('ONNO','ABBB')),('R',ps('OONO','AABB')),('S',ps('ONNN','AABB'))],'P','P O N N O, A A B B.')
pose_rows(74,'Empat kartu awal',[('',ps('NOUN'))],'kartu 3','N O U N, only3 change to O.')
icon_rows(78,'Dua letak jeda',[('P','LRLRJ'),('Q','LRJLR')],'Q','Q splits two left-right pairs with middle pause.')
icon_rows(82,'Empat tanda',[('P','CCUJ'),('Q','URCJ'),('R','UCCJ'),('S','DCCJ')],'R','R up-circle-circle-pause.')
pose_rows(90,'Kartu acuan dan pola baru',[('Acuan',ps('NON')),('P',ps('NONONOU')),('Q',ps('NONNONU')),('R',ps('NONNONN')),('S',ps('NONNOOU'))],'Q','Q repeats N O N twice then U.')
im,d=base(900,75+4*150,'Arah tangan dan tanda lantai')
for j,(k,ss,marks) in enumerate([('P','RUL','ABB'),('Q','RRL','AAB'),('R','LUL','AAB'),('S','RUL','AAB')]):
 y=75+j*150;card(d,25,y,850,138,k)
 for i,(a,m) in enumerate(zip(ss,marks)):
  x=85+730*(i+.5)/3;icon(d,x,y+65,a,.80);txt(d,(x,y+115),'Tanda '+m,20)
save(95,im,'S','S right A, up A, left B.')
assert len(rec)==22
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='63',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original schematic sequence, movement and timing cards, not instructions for unsupervised physical performance',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1500,1440),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((740,690));x=i%2*750;y=i//2*720;sheet.paste(a,(x+(750-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
