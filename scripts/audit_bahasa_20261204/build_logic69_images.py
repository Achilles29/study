"""Original observation, incomplete-information and evidence comparison diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-69';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/logika-dan-berpikir-kritis/05-urutan-sebab-dan-akibat';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
 name=f'revisi-logika-sebab-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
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
def two(title,w=900,h=420,labels=('Sebelum','Sesudah')):
 im,d=base(w,h,title)
 for j,l in enumerate(labels):
  x=25+j*w//2;card(d,x,75,w//2-40,h-105,'');txt(d,(x+(w//2-40)/2,108),l,25)
 return im,d
im,d=two('Menara balok',900,460)
for j,n in enumerate([2,3]):
 x=235+j*450
 for i in range(n):d.rectangle((x-75,396-70*(i+1),x+75,396-70*i),fill=cl['RBG'[i]],outline=ink,width=3)
 ln(d,[(x-140,398),(x+140,398)],ink,5)
save(1,im,'menara bertambah tinggi','Same footprint, P2 vs Q3 stacked cubes.')
im,d=base(1000,430,'Tiga keadaan teka-teki')
for j,l in enumerate('PQR'):
 x=25+j*325;card(d,x,75,310,330,'');txt(d,(x+155,370),l,28)
 cx=x+155;cy=224;gap={'P':0,'Q':50,'R':12}[l];a=cx-gap/2;b=cx+gap/2
 # complementary jigsaw-like notch
 pa=[(a-95,cy-62),(a,cy-62),(a,cy-20),(a+19,cy-20),(a+19,cy+20),(a,cy+20),(a,cy+62),(a-95,cy+62)]
 pb=[(b,cy-62),(b+95,cy-62),(b+95,cy+62),(b,cy+62),(b,cy+20),(b+19,cy+20),(b+19,cy-20),(b,cy-20)]
 d.polygon(pa,fill=blue,outline=ink);d.polygon(pb,fill=yellow,outline=ink)
save(4,im,'Q, R, P','Q pieces separated gap50, R gap12, P matched edge.')
im,d=two('Keadaan pita',900,400)
d.rounded_rectangle((70,192,389,241),radius=5,fill=red,outline=ink,width=3)
# folded ribbon shown bend (one clear L-fold)
d.polygon([(520,192),(779,192),(779,317),(728,317),(728,241),(520,241)],fill=red,outline=ink)
d.polygon([(728,192),(779,192),(779,241)],fill='#e89099',outline=ink)
ln(d,[(728,192),(779,241)],ink,3)
save(7,im,'melipat pita','Left straight ribbon, right same-color ribbon bent/folded.')
def board(d,cx,cy,items,cell=100):
 for r in range(2):
  for c in range(2):
   x=cx+(c-1)*cell;y=cy+(r-1)*cell;d.rectangle((x,y,x+cell,y+cell),fill=pale,outline='#9ab4c4',width=3)
   v=items[r*2+c]
   if v:shape(d,x+cell/2,y+cell/2,v,cl[{'*':'Y','C':'B','T':'G','S':'R'}[v]],.88)
im,d=two('Dua keadaan papan',900,430,('P','Q'))
board(d,235,260,['C','*',None,'S'],117);board(d,685,260,[None,'*','C','S'],117)
save(10,im,'lingkaran dipindahkan ke petak kosong','C from top-left to bottom-left, other pieces fixed.')
im,d=two('Amplop sebelum dan sesudah dihias',900,420)
for j in range(2):
 x=65+j*450;y=157;d.rectangle((x,y,x+335,y+194),fill='#eadfc7',outline=ink,width=3);ln(d,[(x,y),(x+167,y+106),(x+335,y)],'#8e7659',3)
 shape(d,x+65,y+145,'*',yellow,.7)
 if j:shape(d,x+167,y+145,'C',blue,.7);shape(d,x+270,y+145,'S',green,.7)
save(13,im,'dua','Envelope first star remains; second adds circle square.')
im,d=base(1000,340,'Urutan menghias kartu')
for i,(l,seq) in enumerate([('R',''),('Q','*'),('P','*CS'),('S','*CS')]):
 x=25+i*245;tile(d,x,110,185,190,l)
 for k,v in enumerate(seq):shape(d,x+48+k*44,186,v,cl['YBG'[k]],.52)
 if l=='S':d.rectangle((x+9,119,x+176,268),outline=green,width=7)
 if i<3:
  xx=x+215;ln(d,[(xx-17,200),(xx+17,200)],ink,4);d.polygon([(xx+17,200),(xx+4,193),(xx+4,207)],fill=ink)
save(15,im,'R','R blank→Q1→P3→S framed.')
im,d=two('Mainan di nampan',900,405)
for j,n in enumerate([5,3]):
 x=65+j*450;d.rounded_rectangle((x,155,x+333,358),radius=24,fill='#e8e0cf',outline=ink,width=3)
 for i,k in enumerate('CRYBG'[:n]):
  xx=x+65+(i%3)*102;yy=205+(i//3)*92;circ(d,xx,yy,26,red if i%2==0 else yellow);ln(d,[(xx,yy-26),(xx+5,yy-37)],green,4)
save(18,im,'tiga','Five apple toys before, three after.')
im,d=base(900,415,'Token pada petak bernomor')
for j,(l,p) in enumerate([('Sebelum',3),('Sesudah',4)]):
 y=80+j*154;txt(d,(90,y+64),l,23)
 for i in range(5):
  x=180+i*130;d.rectangle((x,y,x+122,y+122),fill=pale,outline='#94aebd',width=3);txt(d,(x+61,y+102),str(i+1),20)
  if i+1==p:circ(d,x+61,y+48,30,blue)
save(21,im,'petak 3','Token moves from3 to4.')
im,d=two('Balok sebelum dan sesudah',900,400)
for j in range(2):
 x=85+j*450;d.rectangle((x,193,x+158,330),fill=blue,outline=ink,width=3);ln(d,[(x-15,332),(x+305,332)],ink,4)
 if j==0:d.rectangle((x+205,262,x+280,330),fill=green,outline=ink,width=3)
save(25,im,'balok kecil diambil','Blue block unchanged, small green removed.')
def book(d,x,y,mode):
 if mode=='closed':
  d.rounded_rectangle((x-70,y-93,x+70,y+93),radius=5,fill=blue,outline=ink,width=4);ln(d,[(x-51,y-90),(x-51,y+90)],ink,4);txt(d,(x+4,y-16),'BUKU',20,pale)
 else:
  d.polygon([(x,y-50),(x-103,y-75),(x-103,y+65),(x,y+93),(x+103,y+65),(x+103,y-75)],fill=pale,outline=ink,width=3)
  ln(d,[(x,y-50),(x,y+93)],ink,3)
  for z in [-1,1]:
   for i in range(3):ln(d,[(x+z*20,y-20+i*21),(x+z*83,y-36+i*21)],'#91a8b7',3)
im,d=base(1000,460,'Tiga kartu kegiatan')
for i,(l,mode) in enumerate([('A','open'),('B','read'),('C','closed')]):
 x=25+i*325;card(d,x,80,310,350,'');cx=x+155;txt(d,(cx,400),l,27)
 if mode=='read':
  circ(d,cx,143,35,'#e9be9e');circ(d,cx-11,151,3,ink);circ(d,cx+11,151,3,ink);ln(d,[(cx-9,162),(cx+9,162)],ink,2)
  d.rounded_rectangle((cx-62,185,cx+62,278),radius=20,fill=green,outline=ink,width=3)
  book(d,cx,268,'open')
 else:book(d,cx,244,mode)
save(29,im,'C, A, B','C closed, A open alone, B child reading open book.')
im,d=base(1000,365,'Tiga keadaan mainan')
for i,l in enumerate('PQR'):
 x=25+i*325;card(d,x,75,305,260,'');txt(d,(x+152,301),l,27)
 floor=270;ln(d,[(x+20,floor),(x+283,floor)],ink,4)
 for j in range(2):
  bx=x+170 if j==0 or l!='R' else x+232;by=floor-58 if j==0 or l=='R' else floor-116
  d.rectangle((bx,by,bx+55,by+55),fill=cl['GY'[j]],outline=ink,width=3)
 ballx=x+(62 if l=='P' else 142);circ(d,ballx,floor-28,28,blue)
save(33,im,'kelereng menyentuh balok','P separated, Q touches block at x170 (ball radius28, x142 reaches x170), R second block displaced.')
def table(n,title,headers,rs,ans,desc,w=1000):
 h=75+80*(len(rs)+1);im,d=base(w,h,title);card(d,25,75,w-50,h-85,'');cw=(w-80)/len(headers)
 for j,l in enumerate(headers):txt(d,(40+cw*(j+.5),115),l,24 if len(l)<15 else 19)
 for i,row in enumerate(rs):
  y=75+80*(i+1);ln(d,[(40,y),(w-40,y)],'#9ab4c4',2)
  for j,l in enumerate(row):txt(d,(40+cw*(j+.5),y+40),str(l),24 if len(str(l))<14 else 19)
 save(n,im,ans,desc)
table(36,'Catatan permainan',['Putaran','Pita merah','Perubahan skor'],[['1','Ya','+2'],['2','Tidak','+1'],['3','Ya','0']],'putaran 2','2 no red and score +1.')
im,d=base(1000,430,'Catatan jumlah benda')
for j,n in enumerate([3,5,4]):
 x=25+j*325;card(d,x,80,310,320,'');txt(d,(x+155,119),f'Tahap {j+1}',25)
 for i in range(n):shape(d,x+90+(i%2)*126,180+(i//2)*78,'S',blue,.78)
save(40,im,'dari tahap 2 ke 3','3→5→4.')
im,d=base(1000,290,'Jalur token permainan')
for i,k in enumerate(['Mulai','C','*','Akhir']):
 x=35+i*250;rect(d,(x,95,x+180,242),pale)
 if k in 'C*' and len(k)==1:shape(d,x+90,170,k,blue if k=='C'else yellow,1.35)
 else:txt(d,(x+90,170),k,24)
 if i<3:
  xx=x+214;ln(d,[(xx-24,170),(xx+24,170)],ink,4);d.polygon([(xx+24,170),(xx+10,161),(xx+10,179)],fill=ink)
save(43,im,'tiga','Pass circle then star, 1+2.')
im,d=base(900,320,'Empat keadaan papan')
for i,l in enumerate('PQRS'):
 x=30+i*216;tile(d,x,100,192,190,l)
 if l in 'QS':circ(d,x+96,175,51,blue)
 if l in 'RS':shape(d,x+96,175,'*',yellow,.92)
save(46,im,'Q','P blank Q circle R star S star inside circle.')
table(49,'Huruf yang dibaca benar',['Label','Huruf benar'],[['P',3],['Q',5]],'label Q','P3, Q5.')
table(52,'Kartu ditemukan',['Nama','Sebelum label','Sesudah label'],[['Rani',3,5],['Beni',4,4]],'Rani saja','Rani increases3→5, Beni4→4.')
im,d=base(1000,720,'Empat kemungkinan perubahan isi')
for j,(l,nums) in enumerate([('P',[2,1,2]),('Q',[2,3,4]),('R',[2,2,1]),('S',[2,3,2])]):
 y=80+j*155;txt(d,(75,y+68),l,28)
 for i,n in enumerate(nums):
  x=150+i*275;rect(d,(x,y,x+237,y+130),pale)
  for z in range(n):circ(d,x+48+z%2*105,y+37+z//2*56,17,blue)
  if i<2:
   xx=x+255;ln(d,[(xx-14,y+65),(xx+15,y+65)],ink,4);d.polygon([(xx+15,y+65),(xx+5,y+57),(xx+5,y+73)],fill=ink)
save(55,im,'S','Only S 2→3→2.')
table(58,'Catatan tanda dan poin',['Putaran','Bintang sebelum','Perubahan poin'],[['1','Ya','+1'],['2','Tidak','0'],['3','Ya','0'],['4','Ya','+2']],'putaran 3','Round3 has star but no increase.')
im,d=two('Sekat sebelum dan sesudah',1000,410)
for j in range(2):
 x0=61+j*500
 for i,l in enumerate('PQ'):
  xx=x0+i*217;tile(d,xx,155,188,210,l)
  if l=='P' or j==0:d.rectangle((xx+8,162,xx+180,315),fill=grey,outline=ink,width=3);txt(d,(xx+94,232),'Tertutup',19)
  else:shape(d,xx+94,236,'*',yellow,1.45)
save(60,im,'gambar pada Q terlihat, sementara bagian P tetap tertutup','Both covered before, Q star revealed after, P covered.')
im,d=base(1100,460,'Tiga catatan posisi kartu')
for i,l in enumerate('ABC'):
 x=25+i*360;card(d,x,75,340,355,'');txt(d,(x+170,400),l,27)
 ln(d,[(x+25,161),(x+315,161)],ink,7);ln(d,[(x+25,330),(x+315,330)],ink,7)
 if l=='A':tile(d,x+90,93,140,66,'',sh='*',col='Y',size=.75)
 elif l=='C':tile(d,x+90,257,140,71,'',sh='*',col='Y',size=.75)
 else:
  # hand silhouette visibly pinches card at middle height
  tile(d,x+90,204,140,72,'',sh='*',col='Y',size=.72)
  d.rounded_rectangle((x+213,218,x+291,260),radius=18,fill='#e9b99a',outline=ink,width=2)
  d.rounded_rectangle((x+188,213,x+248,231),radius=8,fill='#e9b99a',outline=ink,width=2)
  d.rounded_rectangle((x+194,252,x+246,270),radius=8,fill='#e9b99a',outline=ink,width=2)
save(64,im,'B','A on shelf, B hand holds card mid-position, C on lower tabletop.')
def node(d,cx,cy,label,col):
 circ(d,cx,cy,51,col);txt(d,(cx,cy),label,29)
def conn(d,a,b):
 dx=b[0]-a[0];dy=b[1]-a[1];dist=math.hypot(dx,dy);u=(dx/dist,dy/dist);p=(a[0]+56*u[0],a[1]+56*u[1]);q=(b[0]-56*u[0],b[1]-56*u[1]);ln(d,[p,q],ink,5);t=math.atan2(dy,dx);d.polygon([q,(q[0]-17*math.cos(t-.5),q[1]-17*math.sin(t-.5)),(q[0]-17*math.cos(t+.5),q[1]-17*math.sin(t+.5))],fill=ink)
im,d=base(1000,440,'Arah hubungan pada permainan')
coords={'P':(170,250),'Q':(470,250),'R':(790,145),'S':(790,350)}
for a,b in [('P','Q'),('Q','R'),('Q','S')]:conn(d,coords[a],coords[b])
for i,(l,p) in enumerate(coords.items()):node(d,*p,l,cl['RBGY'[i]])
save(69,im,'Q','P→Q→R/S.')
im,d=base(1000,775,'Catatan lama dan pilihan uji baru')
def buttons(d,x,y,sel):
 for i,k in enumerate('CS'):
  xx=x+i*105;tile(d,xx,y,89,85,c='#d6efd6' if k in sel else pale,sh=k,col='B',size=.8)
  if k in sel:d.rectangle((xx+4,y+4,xx+15,y+15),fill=green,outline=ink)
for j,(l,sel) in enumerate([('Catatan 1','CS'),('Catatan 2','C')]):
 y=80+j*132;txt(d,(115,y+43),l,22);buttons(d,263,y,sel);txt(d,(575,y+42),'Hasil',22);shape(d,760,y+43,'*',yellow,1.3)
txt(d,(500,350),'Hijau = tombol dipilih',23)
for i,(l,sel) in enumerate([('P','C'),('Q','CS'),('R','S'),('S','')]):
 x=25+i*245;tile(d,x,430,230,265,l);buttons(d,x+16,480,sel)
save(71,im,'R','Prior both or circle only yield star. R square only, selection light-green with indicator.')
im,d=base(900,450,'Dua perubahan jumlah')
for j,(l,a,op,b) in enumerate([('P',2,'+2',4),('Q',5,'−1',4)]):
 y=82+j*175;txt(d,(70,y+82),l,27)
 for n,x in [(a,130),(b,585)]:
  rect(d,(x,y,x+280,y+160),pale)
  for i in range(n):circ(d,x+50+(i%3)*82,y+47+(i//3)*73,17,blue)
 txt(d,(497,y+49),op,25);ln(d,[(432,y+85),(565,y+85)],ink,4);d.polygon([(565,y+85),(552,y+76),(552,y+94)],fill=ink)
save(74,im,'P dan Q berakhir sama, tetapi perubahan yang dilakukan berbeda','P2+2=4 Q5-1=4.')
table(77,'Catatan latihan yang sebanding',['Catatan','Judul','Waktu','Bentuk ditemukan'],[['P','Tidak','2 menit',3],['Q','Ada','3 menit',6],['R','Ada','2 menit',5]],'P dan R','P/R same time, title differs.')
table(80,'Urutan kejadian tiap putaran',['Catatan','Kejadian pertama','Kejadian kedua'],[['P','Hati muncul','Skor naik'],['Q','Skor naik','Hati muncul'],['R','Hati muncul','Skor naik']],'Q','Q effect precedes presumed cause.')
table(82,'Pilihan tiga tindakan',['Pilihan','Pertama','Kedua','Ketiga'],[['P','+','+','+'],['Q','+','−','−'],['R','−','−','+'],['S','+','+','−']],'S','Initial2; totals P5 Q1 R1 S3.')
im,d=base(1000,710,'Papan awal dan pilihan hasil')
def seq(d,x,y,ks):
 for i,k in enumerate(ks):
  xx=x+i*105;tile(d,xx,y,94,91,'',sh=k if k!=' 'else None,col='B' if k=='C'else'Y'if k=='*'else'R',size=.82)
  txt(d,(xx+47,y+108),str(i+1),17)
txt(d,(110,130),'Awal',24);seq(d,305,76,'C  ')
for i,(l,ks) in enumerate([('P','C  '),('Q','CS*'),('R','C*S'),('S',' *S')]):
 y=207+i*122;txt(d,(110,y+45),l,26);seq(d,305,y,ks)
save(86,im,'R','Initial C only; R C star square.')
im,d=base(900,420,'Dua kemungkinan pemicu')
for p,l,c in [((170,146),'P',blue),((170,320),'Q',red),((685,235),'R',green)]:node(d,*p,l,c)
conn(d,(170,146),(685,235));conn(d,(170,320),(685,235))
save(90,im,'P mungkin dipilih, Q juga mungkin; R saja tidak menentukan tindakan awal','P→R and Q→R alternatives.')
im,d=base(1100,785,'Empat kemungkinan alur')
def state(d,x,y,seq):
 rect(d,(x,y,x+272,y+139),pale)
 for i,k in enumerate(seq):shape(d,x+54+i*80,y+70,k,cl[{'C':'B','S':'R','*':'Y'}[k]],.92)
for j,(l,ls) in enumerate([('P',['C*','CS*','CS*']),('Q',['C*','CC*','CS*']),('R',['C*','CC*','CCS']),('S',['S*','CC*','CS*'])]):
 y=95+j*163;txt(d,(55,y+69),l,26)
 for i,k in enumerate(ls):
  x=125+i*318;state(d,x,y,k)
  if i<2:
   xx=x+294;ln(d,[(xx-13,y+69),(xx+13,y+69)],ink,4);d.polygon([(xx+13,y+69),(xx+3,y+62),(xx+3,y+76)],fill=ink)
save(95,im,'Q','Start C*, middle CC*, final CS*, only Q fits.')
assert len(rec)==30
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='69',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original causal sequence, classroom observations and fictional rule diagrams',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1500,1440),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((740,690));x=i%2*750;y=i//2*720;sheet.paste(a,(x+(750-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
