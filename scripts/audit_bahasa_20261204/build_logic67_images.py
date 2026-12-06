"""Original observation, incomplete-information and evidence comparison diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-67';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/logika-dan-berpikir-kritis/03-mencari-yang-sama-dan-berbeda';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
 name=f'revisi-logika-banding-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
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
choices(1,'Empat potongan kertas',[dict(l=l,sh=k,col=c,size=1.55)for l,k,c in zip('PQRS','TCST','RBGY')],'P dan S','P S triangles, Q circle R square.')
im,d=base(900,420,'Buah mainan pada dua piring')
for j,(l,seq) in enumerate([('P','AAAA'),('Q','AAPP')]):
 cx=235+j*430;d.ellipse((cx-197,80,cx+197,395),fill=pale,outline='#94aebd',width=4);txt(d,(cx,112),l,27)
 for i,k in enumerate(seq):
  x=cx-61+(i%2)*122;y=190+(i//2)*115
  if k=='A':circ(d,x,y,30,red);ln(d,[(x,y-30),(x+5,y-44)],ink,4);d.ellipse((x+3,y-45,x+27,y-31),fill=green,outline=ink)
  else:d.ellipse((x-28,y-36,x+28,y+36),fill=yellow,outline=ink,width=3);ln(d,[(x,y-37),(x+5,y-48)],green,4)
save(4,im,'sama banyak','Four fruit toys on each plate, P apples, Q apples and pears.')
im,d=base(900,485,'Dua rak')
for j,l in enumerate('PQ'):
 x=25+j*430;card(d,x,80,420,375,'');txt(d,(x+211,110),l,26)
 for i in range(2):
  yy=180+i*155;ln(d,[(x+34,yy+56),(x+386,yy+56)],ink,5)
  shape(d,x+142,yy,'*' if (l=='P'and i==0)or(l=='Q'and i==1)else'S',yellow if i==0 else green,1.35)
  shape(d,x+282,yy,'C',blue,1.1)
save(7,im,'P di atas, Q di bawah','Star P top row Q lower row.')
def gridlines(n,title,rows,ans,desc):
 im,d=base(900,90+len(rows)*110,title)
 for j,(l,offset,length) in enumerate(rows):
  y=80+j*105;txt(d,(65,y+36),l,27)
  for i in range(7):d.rectangle((130+i*100,y,130+(i+1)*100,y+75),fill=pale,outline='#a0b9ca',width=2)
  ln(d,[(130+100*offset,y+36),(130+100*(offset+length),y+36)],cl['RBGY'[j%4]],12)
 save(n,im,ans,desc)
gridlines(10,'Panjang pita dalam petak',[(l,0,k)for l,k in zip('PQRS',[3,4,4,2])],'Q dan R','P3 Q4 R4 S2.')
im,d=base(1000,330,'Acuan dan empat pilihan')
for j,(l,k,m) in enumerate([('Acuan','C','*'),('P','C','*'),('Q','T','C'),('R','T','*'),('S','S','C')]):tile(d,30+j*193,100,170,190,l,sh=k,col='B',mark=m,size=1.28)
save(12,im,'R','Acuan star circle P same Q round mark triangle R star triangle S round mark square.')
def layoutrow(n,title,rows,ans,desc):
 im,d=base(900,90+len(rows)*175,title)
 for j,(l,seq) in enumerate(rows):
  y=82+j*175;card(d,25,y,850,158,'');txt(d,(84,y+79),l,26)
  for i,(k,c) in enumerate(seq):shape(d,160+640*(i+.5)/len(seq),y+80,k,cl[c],1.09)
 save(n,im,ans,desc)
layoutrow(15,'Papan P dan Q',[('P',list(zip('CTS','RBG'))),('Q',list(zip('CST','RGB')))],'segitiga','P circle triangle square; Q circle square triangle, same colors per shape.')
im,d=base(900,320,'Empat gambar garis')
for i,l in enumerate('PQRS'):
 x=30+i*216;tile(d,x,100,192,190,l)
 if l=='S':ln(d,[(x+43,174),(x+75,143),(x+108,205),(x+145,164)],ink,5)
 else:shape(d,x+96,180,{'P':'T','Q':'C','R':'S'}[l],blue,1.4)
save(18,im,'Q','Q curved circle, P triangle R square S zigzag.')
choices(21,'Empat kartu merah',[dict(l=l,sh=k,col='R',size=1.5)for l,k in zip('PQRS','TCTS')],'satu','All red, P/R triangles, Q circle S square.')
im,d=base(1000,340,'Lima kancing')
for i,(l,c,n) in enumerate(zip('PQRST','RRBGY',[2,2,4,2,4])):
 x=100+i*200;circ(d,x,170,65,cl[c]);circ(d,x,170,52,cl[c])
 for j in range(n):
  xx=x+(-13 if j%2==0 else 13);yy=170 if n==2 else 170+(-13 if j<2 else 13);circ(d,xx,yy,6,pale)
 txt(d,(x,275),l,27)
save(25,im,'S','P red2 Q red2 R blue4 S green2 T yellow4.')
im,d=base(900,320,'Arah dan panjang panah')
for i,(l,k,n) in enumerate(zip('PQRS','RURD',[24,44,63,44])):
 x=30+i*216;tile(d,x,100,192,190,l);cx=x+96;cy=178
 dx,dy={'R':(n,0),'U':(0,-n),'D':(0,n)}[k];p=(cx-dx,cy-dy);q=(cx+dx,cy+dy);ln(d,[p,q],blue,6);a=math.atan2(dy,dx)
 d.polygon([q,(q[0]-17*math.cos(a-.5),q[1]-17*math.sin(a-.5)),(q[0]-17*math.cos(a+.5),q[1]-17*math.sin(a+.5))],fill=blue)
save(29,im,'P dan R','P short right R long right, Q up S down.')
layoutrow(33,'Mainan dua kelompok',[('P',list(zip('CCCTSS','BBBGRR'))),('Q',list(zip('CCC TT SSS'.replace(' ',''),'BBB G G RRR'.replace(' ',''))))],'jumlah lingkaran','P C3 T1 S2 total6; Q C3 T2 S3 total8.')
gridlines(36,'Dua garis pada petak',[('P',0,4),('Q',2,4)],'ya, masing-masing empat petak','P from0 to4 Q from2 to6.')
im,d=base(900,510,'Dua susunan bintang')
for j,l in enumerate('PQ'):
 y=75+j*210;card(d,25,y,850,195,'');txt(d,(80,y+92),l,27)
 for i in range(5):
  x=182+i*132 if l=='P' else 250+(i%3)*170;yy=y+96 if l=='P' else y+52+(i//3)*85
  shape(d,x,yy,'*',yellow,1.18)
save(40,im,'Lani saja','Five stars each, P one row Q two rows.')
im,d=base(900,460,'Dua jendela')
for i,l in enumerate('PQ'):
 x=260+i*400;y=245;r=145;d.rectangle((x-r,y-r,x+r,y+r),fill='#d9ecf4',outline=ink,width=7)
 if l=='P':ln(d,[(x-r,y),(x+r,y)],ink,5);ln(d,[(x,y-r),(x,y+r)],ink,5)
 else:ln(d,[(x-r,y-r),(x+r,y+r)],ink,5);ln(d,[(x-r,y+r),(x+r,y-r)],ink,5)
 txt(d,(x,418),l,27)
save(43,im,'P membagi jendela menjadi empat persegi kecil; Q menjadi empat segitiga','P cross Q diagonal cross.')
def poly(n,title,shapes,ans,desc):
 im,d=base(1100,330,title);cell=42
 for j,(l,pts,c) in enumerate(shapes):
  cx=110+j*220;w=max(x for x,y in pts)+1;h=max(y for x,y in pts)+1;x0=cx-w*cell/2;y0=172-h*cell/2
  for x,y in pts:d.rectangle((x0+x*cell,y0+y*cell,x0+(x+1)*cell,y0+(y+1)*cell),fill=cl[c],outline=ink,width=3)
  txt(d,(cx,293),l,25)
 save(n,im,ans,desc)
poly(46,'Putaran bentuk tiga petak',[('Acuan',[(0,0),(0,1),(1,1)],'B'),('P',[(0,0),(0,1),(0,2)],'R'),('Q',[(0,0),(1,0),(0,1)],'G'),('R',[(0,0),(1,0),(0,1),(1,1)],'Y'),('S',[(0,0),(0,1)],'R')],'Q','L triomino reference, Q rotated, others straight3 square4 domino2.')
def many(d,x,y,w,h,l,seq):
 tile(d,x,y,w,h,l)
 for j,(k,c) in enumerate(seq):
  shape(d,x+w/2+((j%3)-1)*49,y+37+(j//3)*55,k,cl[c],.57)
im,d=base(900,330,'Bagian tiap kartu')
for j,(l,seq) in enumerate([('P','CS'),('Q','TT'),('R','SCT'),('S','CC')]):many(d,30+j*216,90,192,200,l,list(zip(seq,'RBG')))
save(49,im,'R','R3, others2.')
def table(n,title,headers,rows,ans,desc,w=900):
 h=75+84*(len(rows)+1);im,d=base(w,h,title);card(d,25,75,w-50,h-85,'');cw=(w-80)/len(headers)
 for j,l in enumerate(headers):txt(d,(40+cw*(j+.5),115),l,24)
 for i,row in enumerate(rows):
  y=75+84*(i+1);ln(d,[(40,y),(w-40,y)],'#9ab4c4',2)
  for j,l in enumerate(row):txt(d,(40+cw*(j+.5),y+40),str(l),25)
 save(n,im,ans,desc)
table(52,'Peminjaman buku',['Hari','Kelas P','Kelas Q'],[['Senin',2,3],['Selasa',4,4],['Rabu',1,3],['Kamis',5,2]],'Selasa','Tuesday4 each, others unequal.')
poly # intentional no-op; use rows via layout.
layoutrow(55,'Acuan dan pola pilihan',[('Acuan',list(zip('CTC','RBR'))),('P',list(zip('SSS','BBB'))),('Q',list(zip('TTC','GGY'))),('R',list(zip('TCC','RBB'))),('S',list(zip('STS','YRY')))],'S','Only S first=last, middle different.')
im,d=base(900,355,'Bagian yang belum terlihat')
for i,l in enumerate('PQ'):
 x=30+i*435;tile(d,x,85,405,240,l)
 for j in range(3):shape(d,x+80+j*110,155,'*',yellow,.95)
 if l=='P':
  for j in range(2):shape(d,x+80+j*110,242,'*',yellow,.95)
 else:d.rectangle((x+24,195,x+381,270),fill=grey,outline=ink,width=3);txt(d,(x+203,232),'Tertutup',22)
save(58,im,'jumlah bintang P dan Q sama','P full5, Q3 visible and cover; both complete frames same.')
table(60,'Kancing sebelum dan sesudah',['Kelompok','Sebelum','Sesudah'],[['P',2,5],['Q',4,6]],'P','P increases3, Q increases2.')
im,d=base(1100,340,'Bentuk, warna, dan titik')
for i,(l,k,c,n) in enumerate([('Acuan','C','B',2),('P','C','R',2),('Q','S','B',3),('R','C','B',3),('S','C','B',2)]):
 x=30+i*215;tile(d,x,90,180,210,l)
 shape(d,x+90,150,k,cl[c],1.2)
 for j in range(n):circ(d,x+90+(j-(n-1)/2)*28,230,9,ink)
save(64,im,'R','R same circle blue,3 dots vs2. P red2 Q square3 S same.')
poly(69,'Empat petak yang diputar',[('Acuan',[(0,0),(0,1),(0,2),(1,2)],'B'),('P',[(0,0),(1,0),(2,0),(3,0)],'R'),('Q',[(0,0),(1,0),(2,0),(0,1)],'G'),('R',[(0,0),(1,0),(0,1),(1,1)],'Y'),('S',[(0,0),(1,0),(2,0),(1,1)],'R')],'Q','L tetromino rotated clockwise; others line, square, T.')
im,d=base(1000,420,'Empat kotak bentuk')
for j,(l,seq) in enumerate([('P','CCTSS'),('Q','CTTT'),('R','CCSS'),('S','CCCT')]):
 x=25+j*245;tile(d,x,85,225,305,l)
 for i,k in enumerate(seq):shape(d,x+67+(i%2)*91,135+(i//2)*79,k,cl[{'C':'B','T':'G','S':'R'}[k]],.85)
save(71,im,'P dan R','P C2 total5, Q C1 total4, R C2 total4, S C3 total4.')
def board(d,cx,cy,items,cell=85):
 for r in range(2):
  for c in range(2):
   x=cx+(c-1)*cell;y=cy+(r-1)*cell;d.rectangle((x,y,x+cell,y+cell),fill=pale,outline='#9ab4c4',width=3)
   v=items[r*2+c]
   if v:shape(d,x+cell/2,y+cell/2,v,cl[{'*':'Y','C':'B','T':'G','S':'R'}[v]],.85)
im,d=base(900,430,'Dua papan')
for i,(l,seq) in enumerate([('P','*CTS'),('Q','*CST')]):
 cx=235+i*430;board(d,cx,235,seq,135);txt(d,(cx,395),l,27)
save(74,im,'Bimo; segitiga dan persegi bertukar tempat','Star/circle fixed; triangle/square swap.')
poly(77,'Petak acuan dan potongan',[('Acuan',[(0,0),(1,0),(1,1),(2,1)],'B'),('P',[(0,0),(1,0),(1,1),(2,1)],'R'),('Q',[(0,0),(1,0),(0,1),(0,2)],'G'),('R',[(0,0),(1,0),(0,1)],'Y'),('S',[(0,0),(1,0),(1,1),(2,1)],'G')],'P dan S','P/S same 4-cell zigzag shape, Q different4, R only3.')
im,d=base(900,390,'Kartu titik P dan Q')
for i,l in enumerate('PQ'):
 x=25+i*430;tile(d,x,80,420,280,l)
 for j in range(5):
  xx=x+65+(j%3)*140;yy=155+(j//3)*105
  d.rectangle((xx-40,yy-40,xx+40,yy+40),fill='#e1edf4',outline='#94aebd',width=2)
  if l=='P' or j<3:circ(d,xx,yy,15,ink)
 if l=='Q':d.rectangle((x+18,211,x+250,305),fill=grey,outline=ink,width=3);txt(d,(x+134,257),'2 tempat',24)
save(80,im,'Q tidak mungkin memiliki lebih banyak titik daripada P','P five, Q three visible, opaque panel covers exactly two spots.')
table(82,'Gambar yang selesai',['Hari','P','Q'],[['Senin',3,3],['Selasa',4,3],['Rabu',2,4],['Kamis',5,3]],'Rabu','Monday total6 equal, Wed total6 unequal, other totals7/8.')
im,d=base(900,580,'Acuan dan empat pilihan')
for j,(l,seq) in enumerate([('Acuan','CCCSS'),('P','CCCSS'),('Q','CCSS'),('R','CCCCS'),('S','CCSSS')]):
 y=75+j*99;card(d,25,y,850,90,'');txt(d,(93,y+45),l,23)
 for i,k in enumerate(seq):shape(d,215+i*126,y+45,k,blue if k=='C'else red,.95)
save(86,im,'S','Reference3C2S, P same, Q total4, R4C1S, S2C3S.')
im,d=base(1100,340,'Susunan acuan dan pilihan')
for i,(l,seq) in enumerate([('Acuan','CT*S'),('P','CT*S'),('Q','CS*T'),('R','TC*S'),('S','C* T'.replace(' ','')+' ') ]):
 cx=110+i*220;board(d,cx,175,[k if k!=' 'else None for k in seq],85);txt(d,(cx,289),l,24)
save(90,im,'Q','Q fixed C at top left, T moves and four shapes. P unchanged, R C moves, S3.')
im,d=base(900,340,'Warna, bentuk, dan titik')
for i,(l,c,k,n) in enumerate(zip('PQRS','RBRR','TCST',[2,2,2,3])):
 x=30+i*216;tile(d,x,85,192,220,l,c=cl[c]);shape(d,x+96,152,k,pale,1.05)
 for j in range(n):circ(d,x+96+(j-(n-1)/2)*28,230,8,ink)
save(95,im,'Q dan S','Q only blue, S only3 dots.')
assert len(rec)==30
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='67',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original comparison, geometry and data diagrams',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1500,1440),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((740,690));x=i%2*750;y=i//2*720;sheet.paste(a,(x+(750-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
