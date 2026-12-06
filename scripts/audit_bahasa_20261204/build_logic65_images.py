"""Original observation, incomplete-information and evidence comparison diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-65';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/logika-dan-berpikir-kritis/01-mengamati-sebelum-menyimpulkan';out=ROOT/folder/'gambar'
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
 name=f'revisi-logika-amati-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();rec[str(n)]=dict(file=name,answer=ans,description=desc)
im,d=base(900,440,'Benda pada rak');card(d,25,75,850,340,'')
for j,row in enumerate([[('C','B'),('S','B'),('T','R'),('C','R')],[('T','G'),('C','B'),('S','Y'),('C','Y')]]):
 y=172+j*158;ln(d,[(70,y+51),(830,y+51)],ink,5)
 for i,(k,c) in enumerate(row):shape(d,150+i*200,y,k,cl[c])
save(1,im,'dua','Two blue circles, several other colored shapes.')
im,d=base(800,490,'Empat benda pada rak');card(d,25,75,750,380,'')
for yy in [257,435]:ln(d,[(70,yy),(730,yy)],ink,5)
ln(d,[(400,112),(400,435)],'#a7b9c5',4)
shape(d,215,178,'S',blue,1.3);book(d,585,178,green,1.2);shape(d,215,350,'C',red,1.25);shape(d,585,350,'S',yellow,1.3)
save(4,im,'bola merah','Blue box top left, green book right, red ball below blue, yellow box below book.')
im,d=base(900,400,'Bagian gambar yang terlihat');card(d,25,75,850,295,'')
for x,y,k,c in [(125,150,'*','Y'),(290,150,'*','Y'),(455,150,'C','R'),(125,285,'*','Y'),(290,285,'*','B'),(455,285,'S','Y')]:shape(d,x,y,k,cl[c])
d.rectangle((550,95,855,349),fill=grey,outline=ink,width=3);txt(d,(703,220),'Tertutup',25)
save(8,im,'tiga','Three visible yellow stars; other visible objects different; opaque panel.')
def tabletop(d,x,y,eraser):
 book(d,x+90,y+124,green,1.1)
 d.rounded_rectangle((x+167,y+69,x+186,y+181),radius=3,fill=yellow,outline=ink,width=2);d.polygon([(x+167,y+181),(x+186,y+181),(x+177,y+202)],fill='#c9ac80',outline=ink)
 d.rectangle((x+232,y+69,x+264,y+198),fill=blue,outline=ink,width=3)
 for j in range(8):ln(d,[(x+233,y+75+j*15),(x+248,y+75+j*15)],ink,2)
 if eraser:d.rounded_rectangle((x+300,y+150,x+352,y+187),radius=5,fill='#dd8fa0',outline=ink,width=3)
im,d=base(900,360,'Dua keadaan meja')
for i,k in enumerate('PQ'):
 x=25+i*428;card(d,x,75,415,255,k);tabletop(d,x,75,k=='P')
save(12,im,'penghapus','P includes eraser, Q no eraser; others same.')
def dots(n,title,rows,ans,desc,color=blue):
 im,d=base(850,75+len(rows)*113,title)
 for j,(k,c) in enumerate(rows):
  y=75+j*113;card(d,25,y,800,100,'');txt(d,(140,y+50),k,27)
  for i in range(c):circ(d,305+i*81,y+50,18,color)
 save(n,im,ans,desc)
dots(15,'Catatan kemunculan',[('Senin',4),('Selasa',2),('Rabu',3)],'Selasa','4,2,3 dots.')
im,d=base(900,430,'Panah acuan dan pilihan');card(d,25,75,850,139,'Acuan');arrow(d,450,145,'L')
for i,(k,a) in enumerate(zip('PQRS','RUDL')):
 x=25+i*215;card(d,x,232,205,172,k);arrow(d,x+102,317,a)
save(18,im,'S','Acuan left; P right, Q up, R down, S left.')
im,d=base(900,530,'Dua catatan buku')
for j,(k,cs) in enumerate([('Sebelum','RRBBGGY'),('Sesudah','RRRBGGY')]):
 y=75+j*220;card(d,25,y,850,200,k);ln(d,[(70,y+156),(830,y+156)],ink,4)
 for i,c in enumerate(cs):book(d,100+i*116,y+109,cl[c],1.05)
save(21,im,'merah','Red2→3, blue2→1, green2 same, yellow1 same.')
im,d=base(900,340,'Tiga kotak berlabel')
for i,(name,covered) in enumerate([('Buku',False),('',True),('Kartu',False)]):
 x=25+i*285;card(d,x,75,270,240,'')
 d.rectangle((x+56,130,x+214,252),fill='#e7d3ad',outline=ink,width=3)
 if covered:d.rectangle((x+70,165,x+200,217),fill=grey,outline=ink,width=2)
 else:
  d.rectangle((x+70,165,x+200,217),fill=pale,outline=ink,width=2);txt(d,(x+135,191),name,24)
save(25,im,'label kotak tengah','Visible labels Buku and Kartu, middle opaque.')
im,d=base(900,420,'Bentuk dan warna');card(d,25,75,850,320,'')
for i,(k,c) in enumerate([('T','R'),('C','G'),('C','R'),('S','B'),('S','Y'),('T','R'),('T','G'),('C','B')]):
 shape(d,145+i%4*200,157+i//4*150,k,cl[c])
save(29,im,'dua segitiga merah dan satu lingkaran merah','Exactly two red triangles and one red circle.')
im,d=base(900,500,'Dua sudut pandang')
for i,k in enumerate(['Dari depan','Dari atas']):
 x=25+i*428;card(d,x,75,415,390,'');txt(d,(x+207,115),k,27)
 if i==0:
  for xx,c in [(x+140,red),(x+260,blue)]:d.rectangle((xx-49,215,xx+49,313),fill=c,outline=ink,width=3)
  ln(d,[(x+65,318),(x+350,318)],ink,4)
 else:
  for xx,yy,c in [(x+140,310,red),(x+260,310,blue),(x+140,190,yellow)]:d.rectangle((xx-49,yy-49,xx+49,yy+49),fill=c,outline=ink,width=3)
  txt(d,(x+207,398),'Sisi depan',21)
save(33,im,'kuning','Front red and blue; top adds yellow behind red; all same scale.')
def shape_rows(n,title,rows,ans,desc):
 maxc=max(len(seq)for _,seq in rows);w=max(900,110+maxc*100);im,d=base(w,75+len(rows)*167,title)
 for j,(k,seq) in enumerate(rows):
  y=75+j*167;card(d,25,y,w-50,153,'');txt(d,(93,y+27),k,22)
  for i,(sh,c) in enumerate(seq):
   x=95+(w-160)*(i+.5)/len(seq);shape(d,x,y+85,sh,cl[c],.87)
 save(n,im,ans,desc)
shape_rows(36,'Catatan dua hari',[('Senin / P',[('C','B')]*3+[('T','Y')]+[('S','G')]*2),('Selasa / Q',[('C','B')]*2+[('T','Y')]*2+[('S','G')]*3)],'jumlah lingkaran berkurang dari tiga menjadi dua','P circles3 triangles1 squares2; Q circles2 triangles2 squares3.')
def table(n,title,headers,rows,ans,desc,w=950):
 h=75+100*(len(rows)+1);im,d=base(w,h,title);card(d,25,75,w-50,h-95,'');cw=(w-78)/len(headers)
 for i,l in enumerate(headers):txt(d,(39+cw*(i+.5),125),l,23)
 for j,row in enumerate(rows):
  y=75+100*(j+1);ln(d,[(38,y),(w-38,y)],'#a7bdc8',2)
  for i,l in enumerate(row):txt(d,(39+cw*(i+.5),y+47),str(l),25 if len(str(l))<8 else 20)
 save(n,im,ans,desc)
table(40,'Catatan tiga meja',['Meja','Buku','Pensil','Penghapus'],[['P','3','4','1'],['Q','2','Belum dicatat','2'],['R','1','2','3']],'jumlah pensil di meja Q','Only Q pens missing.')
im,d=base(900,340,'Tiga benda');card(d,25,75,850,240,'')
for i,(k,c) in enumerate([('S','R'),('C','B'),('S','G')]):shape(d,180+i*270,194,k,cl[c],1.25)
save(43,im,'kartu 1','Two squares and one circle.')
im,d=base(900,410,'Dua sisi rak');card(d,25,75,850,310,'');ln(d,[(450,112),(450,350)],ink,4)
for x,y,k,c in [(140,155,'S','Y'),(330,155,'C','R'),(230,280,'T','B'),(560,210,'C','G'),(760,210,'S','R')]:shape(d,x,y,k,cl[c])
save(46,im,'keduanya cocok dengan sisi yang mereka hitung','Three left, two right.')
im,d=base(900,340,'Empat kartu bentuk')
for i,(k,c,l) in enumerate([('T','R','P'),('S','R','Q'),('S','B','R'),('C','B','S')]):
 x=25+i*215;card(d,x,75,205,240,l);shape(d,x+102,194,k,cl[c],1.25)
save(49,im,'R','R square blue, P/Q red angular, S blue circle.')
dots(52,'Catatan peminjaman buku',[('Senin',3),('Selasa',4),('Rabu',5)],'lima buku','3,4,5 dots.')
im,d=base(900,510,'Dua pasangan pita')
for j,k in enumerate('PQ'):
 y=75+j*210;card(d,25,y,850,195,k);x=142;ln(d,[(x,y+42),(x,y+173)],ink,3)
 for i,(c,length) in enumerate([(red,380 if k=='P'else 610),(blue,610 if k=='P'else 380)]):
  yy=y+75+i*72;d.rectangle((x,yy-16,x+length,yy+16),fill=c,outline=ink,width=2)
save(55,im,'Q','P red shorter, Q red longer; start aligned.')
im,d=base(900,520,'Dua susunan benda')
for i,k in enumerate('PQ'):
 x=25+i*428;card(d,x,75,415,420,k);gx=x+70;gy=145;cell=94
 # put blue square bottom right, distinct from triangle target
 mapping={(0,0):('C','R'),(2,2):('S','B'),(0,2):('*','Y'),(1,1)if k=='P'else(2,0):('T','G')}
 for r in range(3):
  for c in range(3):
   d.rectangle((gx+c*cell,gy+r*cell,gx+(c+1)*cell,gy+(r+1)*cell),fill='#f5f6ef',outline='#92a9b8',width=3)
   if (c,r)in mapping:sh,col=mapping[c,r];shape(d,gx+(c+.5)*cell,gy+(r+.5)*cell,sh,cl[col],.9)
save(58,im,'segitiga hijau','Triangle center→top right; others fixed.')
im,d=base(900,510,'Enam kartu sebelum dan sesudah')
for j,(k,seq2) in enumerate([('P',[('T','R'),('C','B'),('T','G'),('S','Y'),('C','B'),('T','Y')]),('Q',[('C','B'),('T','R'),None,('S','Y'),('C','B'),None])]):
 y=75+j*210;card(d,25,y,850,195,k)
 for i,v in enumerate(seq2):
  x=100+i*139;rect(d,(x-50,y+56,x+50,y+158),'#e9f0eb')
  if v:shape(d,x,y+107,v[0],cl[v[1]],.84)
  else:d.rectangle((x-50,y+56,x+50,y+158),fill=grey,outline=ink,width=2);txt(d,(x,y+107),'?',30)
save(64,im,'dua','P triangles3, Q only1 visible, 2 covered.')
table(69,'Segitiga yang dikumpulkan',['Putaran','Kelompok P','Kelompok Q','Kelompok R'],[['1','5','3','2'],['2','2','4','3'],['3','4','1','3']],'putaran 2','P leads1/3; Q leads2.')
im,d=base(900,560,'Dua catatan tas');card(d,25,75,850,240,'Kartu 1')
for i,(l,c,m) in enumerate([('P','R','*'),('Q','B','*'),('R','B','C'),('S','G','T')]):
 x=125+i*215;d.arc((x-25,120,x+25,177),180,360,fill=ink,width=5);d.rounded_rectangle((x-52,155,x+52,245),radius=13,fill=cl[c],outline=ink,width=3);shape(d,x,200,m,pale,.55);txt(d,(x,282),l,25)
card(d,25,337,850,198,'Kartu 2');txt(d,(178,434),'Lina',29);txt(d,(440,434),'Biru',27);shape(d,690,434,'*',yellow,1.05)
save(72,im,'Q','Lina blue and star; Q only.')
shape_rows(74,'Catatan benda yang tampak',[('P',[('*','Y')]*2+[('C','B')]*3),('Q',[('*','Y')]*3+[('C','B')]*3)],'jumlah bintang bertambah satu sementara jumlah lingkaran tetap','Stars2→3, circles3→3.')
im,d=base(900,645,'Dua tumpukan balok')
for j,k in enumerate(['Tertutup','Terlihat']):
 y=75+j*280;card(d,25,y,850,265,'');txt(d,(805,y+28),k,21)
 floor=y+230
 for x,ww,c,h,l in [(260,134,green,3,'P'),(615,72,blue,4,'Q')]:
  for i in range(h):d.rectangle((x-ww/2,floor-(i+1)*43,x+ww/2,floor-i*43),fill=c,outline=ink,width=3)
  txt(d,(x,floor+18),l,20)
 ln(d,[(90,floor),(810,floor)],ink,3)
 if j==0:d.rectangle((95,y+47,810,y+155),fill=grey,outline=ink,width=2);txt(d,(450,y+91),'Bagian atas tertutup',24)
save(77,im,'Q lebih tinggi daripada P; lebar dasar tidak cukup menentukan tinggi','P three blocks, wider; Q four, narrower; first upper portion covered, second full.')
table(82,'Catatan empat putaran',['Catatan','Mainan','Papan','Tinggi awal','Cara melepas'],[['1','A','Kayu','Rendah','Lepas'],['2','B','Plastik','Rendah','Dorong'],['3','A','Kayu','Tinggi','Lepas'],['4','B','Kayu','Tinggi','Dorong']],'catatan 1 dan 3','1/3 only differ height; others other conditions.',w=1100)
im,d=base(900,495,'Kotak sebelum dan sesudah penutup dibuka')
for j,k in enumerate('PQ'):
 y=75+j*200;card(d,25,y,850,185,k)
 for i,c in enumerate([green,blue,yellow]):
  x=190+i*250;d.rectangle((x-72,y+53,x+72,y+148),fill=c,outline=ink,width=3)
  if i==1:
   for xx in [x-31,x+31]:shape(d,xx,y+100,'*',pale,.75)
   if k=='P':d.rectangle((x-74,y+51,x+74,y+150),fill=grey,outline=ink,width=2)
save(86,im,'kotak tengah memiliki dua stiker bintang','Middle hidden first, two stars revealed second.')
im,d=base(900,600,'Catatan warna setiap hari')
for j,(k,r,b) in enumerate([('Senin',4,2),('Selasa',2,3),('Rabu',3,1),('Kamis',4,3)]):
 y=75+j*126;card(d,25,y,850,113,'');txt(d,(116,y+56),k,25)
 for i in range(r):circ(d,300+i*64,y+37,15,red)
 for i in range(b):circ(d,300+i*64,y+79,15,blue)
save(90,im,'Selasa','Red vs blue 4/2,2/3,3/1,4/3; Selasa red fewer.')
im,d=base(900,420,'Dua bagian meja')
for i,(k,items) in enumerate([('P',[('S','G','A'),('C','R','X'),('*','Y','')]),('Q',[('C','R','X'),('S','B','C'),('*','Y','')])]):
 x=25+i*428;card(d,x,75,415,315,k)
 for j,(sh,col,lab) in enumerate(items):
  cx=x+98+j*115;shape(d,cx,205,sh,cl[col],1.08)
  if lab:txt(d,(cx,275),lab,25)
save(95,im,'empat atau lima','A,X,unnamed star vs X,C,unnamed star; two stars identity unknown.')
assert len(rec)==27
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='65',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original concrete observations, fictional records and incomplete-information visuals',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1500,1440),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((740,690));x=i%2*750;y=i//2*720;sheet.paste(a,(x+(750-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
