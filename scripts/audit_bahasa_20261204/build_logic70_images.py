"""Original observation, incomplete-information and evidence comparison diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-70';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/logika-dan-berpikir-kritis/06-petunjuk-dan-deduksi-awal';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#273b51';blue='#438fbd';red='#d45e68';green='#67a16d';yellow='#edc653';grey='#a6abb3';bg='#edf5fa';pale='#fffdf7';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
cl={'B':blue,'R':red,'G':green,'Y':yellow}
def txt(d,p,t,z=24,c=ink):d.text(p,t,font=ImageFont.truetype(font,z),fill=c,anchor='mm')
def ln(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def circ(d,x,y,r,c=pale):d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
def rect(d,b,c=pale,r=10):d.rounded_rectangle(b,radius=r,fill=c,outline='#94aebd',width=3)
def shape(d,x,y,k,c,s=1):
 r=31*s
 if k=='C':circ(d,x,y,r,c)
 elif k=='S':d.rectangle((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
 elif k=='T':d.polygon([(x,y-r*1.13),(x-r,y+r*.85),(x+r,y+r*.85)],fill=c,outline=ink)
 elif k=='*':
  pts=[(x+(r if i%2==0 else r*.45)*math.cos(i*math.pi/5-math.pi/2),y+(r if i%2==0 else r*.45)*math.sin(i*math.pi/5-math.pi/2))for i in range(10)]
  d.polygon(pts,fill=c,outline=ink)
 else:raise ValueError(k)
def book(d,x,y,c,s=1):
 d.rounded_rectangle((x-25*s,y-33*s,x+25*s,y+33*s),radius=4,fill=c,outline=ink,width=3)
 ln(d,[(x-16*s,y-31*s),(x-16*s,y+31*s)],ink,3)
 ln(d,[(x-6*s,y-15*s),(x+16*s,y-15*s)],'#fffdf7',3)
def arrow(d,x,y,k):
 dx,dy={'R':(47,0),'L':(-47,0),'U':(0,-47),'D':(0,47)}[k];p=(x-dx,y-dy);q=(x+dx,y+dy)
 ln(d,[p,q],blue,7);x,y=q;a=math.atan2(dy,dx);d.polygon([q,(x-18*math.cos(a-.48),y-18*math.sin(a-.48)),(x-18*math.cos(a+.48),y-18*math.sin(a+.48))],fill=blue)
def base(w,h,title):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);txt(d,(w/2,36),title,29);return im,d
def card(d,x,y,w,h,k):
 rect(d,(x,y,x+w,y+h))
 if k:txt(d,(x+(60 if len(k)>1 else 24),y+24),k,23)
files={};rec={}
def save(n,im,ans,desc):
 name=f'revisi-logika-deduksi-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();rec[str(n)]=dict(file=name,answer=ans,description=desc)
def tile(d,x,y,w,h,l='',c=pale,sh=None,col='B',size=1,dots=None,mark=None,lined=False,status=None,frame='S'):
 if status:d.rounded_rectangle((x-7,y-7,x+w+7,y+h+7),radius=12,fill=status)
 if frame=='C':d.ellipse((x,y,x+w,y+h),fill=c,outline=ink,width=3)
 else:d.rounded_rectangle((x,y,x+w,y+h),radius=8,fill=c,outline=ink,width=3)
 if lined:
  for xx in range(x+10,x+w-5,13):
   ln(d,[(xx,y+3),(xx,y+13)],ink,2);ln(d,[(xx,y+h-13),(xx,y+h-3)],ink,2)
 if l:txt(d,(x+w/2,y+h-20),l,21)
 if sh:shape(d,x+w/2,y+h/2-9,sh,cl[col],size)
 if dots is not None:
  for j in range(dots):circ(d,x+w/2+(j-(dots-1)/2)*24,y+h/2-10,7,ink)
 if mark:shape(d,x+21,y+20,mark,ink,.42)
def choices(n,title,items,ans,desc):
 im,d=base(900,320,title)
 for i,v in enumerate(items):
  tile(d,30+216*i,100,192,190,**v)
 save(n,im,ans,desc)
choices(1,'Empat kartu bentuk',[dict(l=l,sh=k,col=c,size=1.4)for l,k,c in zip('PQRS','TTCS','RBBG')],'Q','Only Q blue triangle.')
def grid(n,title,rows,ans,desc,cell=135):
 m=len(rows);w=max(800,m*cell+160);h=90+m*cell+70;im,d=base(w,h,title);x0=(w-cell*m)/2;y0=83
 for r,row in enumerate(rows):
  for c,v in enumerate(row):
   x=x0+c*cell;y=y0+r*cell;lab,sh,col=v
   d.rectangle((x,y,x+cell,y+cell),fill=pale,outline='#94aebd',width=3)
   if lab:txt(d,(x+cell*.16,y+cell*.16),lab,21)
   if sh:shape(d,x+cell*.57,y+cell*.57,sh,cl[col],1.09)
 save(n,im,ans,desc)
grid(4,'Bentuk pada empat petak',[[('', '*','Y'),('','T','G')],[('','S','R'),('','C','B')]],'persegi','Star top-left, square directly below.')
choices(7,'Tanda kecil di pojok',[dict(l=l,sh=k,col=c,mark=m,size=1.3)for l,k,c,m in zip('PQRS','CTSS','RBGY','*CC*')],'S','S star corner and square; P star circle.')
im,d=base(900,320,'Letak kartu bilangan')
for i,k in enumerate([3,5,7,9]):
 x=30+i*216;tile(d,x,100,192,190);txt(d,(x+96,195),str(k),58)
save(10,im,'5','Order3,5,7,9.')
im,d=base(900,530,'Panjang pada petak yang sama')
for j,(l,n) in enumerate(zip('PQRS',[2,3,4,5])):
 y=95+j*100;txt(d,(72,y+31),l,26)
 for i in range(6):d.rectangle((150+i*110,y,150+(i+1)*110,y+65),fill=pale,outline='#94aebd',width=2)
 ln(d,[(150,y+32),(150+110*n,y+32)],cl['RBGY'[j]],10)
save(13,im,'Q','P2 Q3 R4 S5.')
im,d=base(900,330,'Titik dan bintang di tiap kotak')
for i,(l,nd,ns) in enumerate([('P',1,1),('Q',2,0),('R',2,1),('S',2,2)]):
 x=30+i*216;tile(d,x,90,192,215,l)
 for j in range(nd):circ(d,x+96+(j-(nd-1)/2)*43,143,11,ink)
 for j in range(ns):shape(d,x+96+(j-(ns-1)/2)*70,215,'*',yellow,.87)
save(15,im,'R','P1dot1star Q2dot0star R2dot1star S2dot2star.')
im,d=base(900,320,'Arah dan corak bingkai')
for i,(l,k,bg0) in enumerate([('P','R',True),('Q','R',False),('R','U',True),('S','L',False)]):
 x=30+i*216;tile(d,x,100,192,190,lined=bg0);arrow(d,x+96,180,k);txt(d,(x+96,258),l,21)
save(18,im,'P','P right striped border; Q right plain; R up striped; S left plain.')
grid(21,'Petak A–D',[[('A','*','Y'),('B',None,'B')],[('C',None,'B'),('D','T','G')]],'B','A star, D triangle; B same row A & column D.')
choices(25,'Banyak benda pada tiap kotak',[dict(l=l,dots=n)for l,n in zip('PQRS',[2,3,5,4])],'S','P2 Q3 R5 S4.')
choices(29,'Empat tanda berjajar',[dict(l=l,sh=k,col=c,size=1.35)for l,k,c in zip('PQRS','S*CT','RYBG')],'Q','Square,star,circle,triangle.')
im,d=base(900,320,'Dua gambar tiap kotak')
for i,(l,ks,cols) in enumerate([('P','C*','RB'),('Q','C*','BY'),('R','C*','RY'),('S','T*','RG')]):
 x=30+i*216;tile(d,x,100,192,190,l)
 for j,(k,c) in enumerate(zip(ks,cols)):shape(d,x+56+j*80,180,k,cl[c],.85)
save(33,im,'R','Only R red circle and yellow star.')
# Grid #36 start Q center, destination D top-right; mark token at Q via dot.
grid(36,'Petak token',[[('A',None,'B'),('',None,'B'),('D',None,'B')],[('',None,'B'),('Q','C','B'),('B',None,'B')],[('',None,'B'),('C',None,'B'),('',None,'B')]],'D','Q center, D top-right, up1 right1.')
def options_rows(n,title,rows,ans,desc,cols=None):
 w=900;h=75+len(rows)*127;im,d=base(w,h,title)
 for j,(l,seq) in enumerate(rows):
  y=75+j*127;txt(d,(90,y+55),l,27)
  for i,k in enumerate(seq):
   x=230+i*140;tile(d,x,y+5,125,106,sh=k,col=(cols or {'T':'B','C':'G','S':'R','*':'Y'})[k],size=1.05)
 save(n,im,ans,desc)
options_rows(40,'Empat susunan kartu',[('P','CTS'),('Q','TCS'),('R','TSC'),('S','SCT')],'Q','Q triangle blue circle green square red; arrangement constraints.')
choices(43,'Empat gambar bentuk',[dict(l=l,sh=k,col=c,size=1.42)for l,k,c in zip('PQRS','SSCT','RBGY')],'P','P red square; Q blue square; R green circle S yellow triangle.')
def node(d,x,y,l,c):circ(d,x,y,50,c);txt(d,(x,y),l,28)
def conn(d,a,b):
 dx=b[0]-a[0];dy=b[1]-a[1];dd=math.hypot(dx,dy);u=(dx/dd,dy/dd);p=(a[0]+55*u[0],a[1]+55*u[1]);q=(b[0]-55*u[0],b[1]-55*u[1]);ln(d,[p,q],ink,5);aa=math.atan2(dy,dx);d.polygon([q,(q[0]-18*math.cos(aa-.48),q[1]-18*math.sin(aa-.48)),(q[0]-18*math.cos(aa+.48),q[1]-18*math.sin(aa+.48))],fill=ink)
def graph(n,title,coords,edges,ans,desc):
 im,d=base(900,400,title)
 for a,b in edges:conn(d,coords[a],coords[b])
 for i,(l,(x,y)) in enumerate(coords.items()):node(d,x,y,l,cl['RBGY'[i]])
 save(n,im,ans,desc)
graph(46,'Urutan giliran',{'S':(120,215),'Q':(395,215),'P':(395,330),'R':(725,215)},[('S','Q'),('Q','R'),('P','R')],'R','S before Q; P,Q before R.')
choices(49,'Jumlah bulatan',[dict(l=l,dots=n)for l,n in zip('PQRS',[2,5,4,3])],'S','P2 Q5 R4 S3.')
choices(52,'Empat kartu bentuk',[dict(l=l,sh=k,col=c,size=1.4)for l,k,c in zip('PQRS','TTTS','RYBG')],'P dan R','Red/blue triangles P,R; Q yellow triangle, S green square.')
options_rows(55,'Empat susunan bentuk',[('P','C*S'),('Q','SC*'),('R','*SC'),('S','*CS')],'S','Only S star circle square.')
grid(58,'Sembilan petak',[[('A',None,'B'),('B','C','B'),('C',None,'B')],[('D','*','Y'),('E',None,'B'),('F',None,'B')],[('G',None,'B'),('H',None,'B'),('I',None,'B')]],'B dan H','Circle col2 row1; star row2 col1. B/H only col2 outside row2.')
def six(n,title,items,ans,desc):
 im,d=base(960,500,title)
 for i,v in enumerate(items):tile(d,35+(i%3)*309,85+(i//3)*205,270,180,**v)
 save(n,im,ans,desc)
im,d=base(960,540,'Enam kartu dengan tiga ciri')
for i,(l,k,c,n) in enumerate(zip('ABCDEF','CTSCCT','RBBYBG',[2,1,2,2,2,3])):
 x=35+(i%3)*309;y=85+(i//3)*220;tile(d,x,y,270,201,l)
 shape(d,x+135,y+56,k,cl[c],1.15)
 for j in range(n):circ(d,x+135+(j-(n-1)/2)*30,y+129,9,ink)
save(64,im,'E','Only E non-square blue,2 dots; A red, B1, C square, D yellow, F3.')
grid(69,'Empat petak warna',[[('A',None,'B'),('B',None,'B')],[('C',None,'B'),('D',None,'B')]],'B','2×2 positions A TL,B TR,C BL,D BR.')
options_rows(71,'Empat susunan empat bentuk',[('P','C*ST'),('Q','*SCT'),('R','*CST'),('S','*CTS')],'R','Only R star circle square triangle.')
graph(74,'Urutan kelompok tampil',{'P':(145,155),'Q':(145,300),'R':(455,226),'S':(765,226)},[('P','R'),('Q','R'),('R','S')],'Q, P, R, S','P/Q before R, R before S.')
grid(77,'Petak token dan tanda',[[('A','*','Y'),('B','S','R'),('C',None,'B')],[('D',None,'B'),('E',None,'B'),('F',None,'B')],[('G','C','B'),('H',None,'B'),('I',None,'B')]],'H','Star A, square B column2, circle G row3, H intersection.')
im,d=base(900,320,'Titik dan warna kartu')
for i,(l,c,n) in enumerate(zip('ABCD','RBYG',[5,3,4,1])):
 x=30+i*216;tile(d,x,100,192,190,l,c=cl[c],dots=n)
save(80,im,'B','A5 red B3 blue C4 yellow D1 green.')
def table(n,title,headers,rs,ans,desc,w=1000):
 h=75+80*(len(rs)+1);im,d=base(w,h,title);card(d,25,75,w-50,h-85,'');cw=(w-80)/len(headers)
 for j,l in enumerate(headers):txt(d,(40+cw*(j+.5),115),l,24)
 for i,row in enumerate(rs):
  y=75+80*(i+1);ln(d,[(40,y),(w-40,y)],'#9ab4c4',2)
  for j,l in enumerate(row):txt(d,(40+cw*(j+.5),y+40),str(l),24)
 save(n,im,ans,desc)
table(82,'Catatan ciri lima kartu',['Kartu','Warna','Bentuk','Jumlah tanda'],[['P','Biru','Segitiga',1],['Q','Biru','Persegi',2],['R','Biru','Lingkaran',2],['S','Merah','Lingkaran',2],['T','Biru','Segitiga',3]],'R','R only blue2 not square.')
im,d=base(900,590,'Lengkapi baris dan kolom');cell=145;x0=232;y0=90
for r,row in enumerate([['R','B','G'],['G','X','B'],['Y','G','R']]):
 for c,v in enumerate(row):
  x=x0+c*cell;y=y0+r*cell;d.rectangle((x,y,x+cell,y+cell),fill=pale,outline='#94aebd',width=3)
  if v in 'XY':txt(d,(x+cell/2,y+cell/2),v,35)
  else:shape(d,x+cell/2,y+cell/2,'C',cl[v],1.48)
save(86,im,'merah dan biru','Latin square X row2col2 red; Y row3col1 blue.')
six(90,'Enam gambar pilihan',[dict(l=l,sh=k,col=c,size=1.4)for l,k,c in zip('ABCDEF','TSCTSC','BRBGBY')],'A dan E','A/E blue angular, C blue circle; others other colors.')
im,d=base(900,320,'Empat kartu, satu tertutup')
for i,(k,c) in enumerate([('C','R'),('T','B'),('S','G'),(None,'B')]):
 x=30+i*216;tile(d,x,100,192,190,str(i+1),sh=k,col=c,size=1.4)
 if not k:d.rectangle((x+7,107,x+185,248),fill=grey,outline=ink,width=3);txt(d,(x+96,177),'Tertutup',21)
save(95,im,'biru dan persegi','Visible red circle, blue triangle, green square; hidden fourth blue square by total.')
assert len(rec)==29
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='70',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original deduction, clue and candidate diagrams',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1500,1440),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((740,690));x=i%2*750;y=i//2*720;sheet.paste(a,(x+(750-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
