"""Original observation, incomplete-information and evidence comparison diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-68';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/logika-dan-berpikir-kritis/04-urutan-dan-pola';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
 name=f'revisi-logika-pola-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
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
def strip(d,x,y,seq,cell=90,number=False,colors=None,scale=None):
 for i,k in enumerate(seq):
  xx=x+i*cell
  rect(d,(xx+3,y+3,xx+cell-3,y+cell-3),pale,6)
  if not k or k==' ':txt(d,(xx+cell/2,y+cell/2),'?',28)
  elif k=='#':
   d.rounded_rectangle((xx+3,y+3,xx+cell-3,y+cell-3),radius=6,fill=grey,outline=ink,width=2);txt(d,(xx+cell/2,y+cell/2),'?',27)
  elif k=='M':
   cx=xx+cell/2;cy=y+cell/2;r=cell*.3
   d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=yellow,outline=ink,width=2);d.ellipse((cx-r*.5,cy-r*1.1,cx+r*1.12,cy+r*.48),fill=pale)
  elif k in 'URDL':arrow(d,xx+cell/2,y+cell/2,k)
  else:
   col=colors[i] if colors else {'C':'B','S':'R','T':'G','*':'Y'}[k]
   shape(d,xx+cell/2,y+cell/2,k,cl[col],(scale[i]if scale else 1)*cell/100)
  if number:txt(d,(xx+cell/2,y+cell+19),str(i+1),19)
def single(n,title,seq,ans,desc,**kwargs):
 cell=95;w=max(900,len(seq)*cell+90);im,d=base(w,260,title);strip(d,(w-len(seq)*cell)/2,100,seq,cell,**kwargs);save(n,im,ans,desc)
def rows(n,title,ls,ans,desc,cell=85):
 maxc=max(len(seq)for _,seq in ls);w=max(900,155+maxc*cell+25);h=82+len(ls)*(cell+55);im,d=base(w,h,title)
 for i,(l,seq) in enumerate(ls):
  y=85+i*(cell+55);txt(d,(80,y+cell/2),l,23);strip(d,145,y,seq,cell)
 save(n,im,ans,desc)
single(1,'Pola stiker','CTCT ', 'lingkaran','C T C T blank.')
# use None or empty rather than space as blank
rows(4,'Contoh dan pilihan',[('Acuan','S*'),('P','SS**'),('Q','*S*S'),('R','S*S*'),('S','S**S')],'R','Acuan S*, repeated twice only R.')
rows(7,'Dua kelompok',[('Pertama','C*S'),('Kedua','C S')],'bintang','Group1 C star S; group2 C blank S.')
im,d=base(1000,740,'Ukuran pada setiap pasangan')
for i,(l,ks,ss) in enumerate([('Acuan','CC',[1.24,.65]),('P','SS',[.65,1.24]),('Q','TT',[1.24,.65]),('R','CS',[1.24,1.24]),('S','TC',[.65,.65])]):
 y=80+i*124;txt(d,(87,y+47),l,23);strip(d,360,y,ks,112,colors='BG',scale=ss)
save(10,im,'Q','Only Q large then small, P reverse R both large S both small.')
im,d=base(900,455,'Bandingkan dua baris')
for i,(l,seq) in enumerate([('P','TCTCTC'),('Q','TCTSTC')]):
 y=80+i*177;txt(d,(60,y+50),l,27);strip(d,120,y,seq,113,number=True)
save(13,im,'4','Only slot4 different: P circle Q square.')
im,d=base(1080,270,'Tiga kelompok gambar')
for i in range(3):
 x=25+i*352;card(d,x,82,330,153,'');strip(d,x+23,108,'TCC',94)
save(15,im,'satu segitiga disusul dua lingkaran','TCC repeated 3 separated groups.')
im,d=base(900,480,'Pola atas dan bawah')
for i,seq in enumerate(['SSS','S S']):
 y=85+i*190;txt(d,(120,y+68),['Atas','Bawah'][i],25);strip(d,260,y,seq,137,colors='RBG',scale=[.58,1.35,.58])
save(18,im,'persegi besar biru','Top red small, blue big, green small. Bottom second blank.')
rows(21,'Empat hiasan',[('P','CCSS'),('Q','CSSC'),('R','CSTC'),('S','CSCS')],'S','Only S alternates two distinct forms throughout.')
rows(25,'Dua kelompok bentuk',[('Pertama','*CM'),('Kedua','*C ')],'bulan sabit','Star circle crescent; second last blank.')
# Arrow glyphs need more cell space; render arrows with scale via helper using 110 cell.
im,d=base(900,300,'Panah berulang');strip(d,105,85,'RULR L',115,number=True);save(29,im,'atas','R U L R blank L.')
rows(33,'Unit pola dan awal baru',[('Unit','CTS'),('Papan','TSC ')],'segitiga','Original CTS, shifted TSC then T.')
im,d=base(1000,400,'Banyak titik pada tiap hiasan')
for i,(l,n) in enumerate(zip('PQRS',[2,4,6,None])):
 x=25+i*245;tile(d,x,90,225,270,l)
 if n is None:txt(d,(x+112,210),'?',56)
 else:
  for j in range(n):circ(d,x+62+(j%2)*102,140+(j//2)*61,16,blue)
save(36,im,'delapan','P2 Q4 R6 S unknown, +2.')
im,d=base(900,730,'Contoh dan sambungan')
# first four T C S T and two blank
rect(d,(25,75,875,210),bg);strip(d,120,91,'TCST  ',108);ln(d,[(444,80),(444,211)],ink,4)
for i,(l,seq) in enumerate([('P','SC'),('Q','CS'),('R','TC'),('S','CC')]):
 y=239+i*116;txt(d,(80,y+48),l,25);strip(d,345,y,seq,96)
save(40,im,'Q','TCS example, next T, then need C,S only Q.')
single(43,'Bentuk dan warna','CSCSC','bentuk berganti lingkaran dan persegi; warna tetap biru','All blue; C/S alternate.',colors='BBBBB')
rows(46,'Strip dan pilihan arah baca',[('Strip','CT*S'),('P','CT*S'),('Q','S*T*'),('R','S*TC'),('S','*STC')],'R','Reverse CT*S is S*TC.')
im,d=base(900,410,'Acuan dan papan buatan')
for i,(l,seq) in enumerate([('Acuan','**C'),('Buatan','**C*CC')]):
 y=90+i*155;txt(d,(80,y+52),l,22);strip(d,155,y,seq,110,number=(i==1))
save(49,im,'kartu 5 menjadi bintang','Expected **C**C, actual **C*CC, slot5.')
single(52,'Enam tempat bernomor','C *CT ','segitiga dan bintang','C blank star C T blank; blanks2,6.',number=True)
im,d=base(1000,720,'Sambungan dua potongan')
for i,(l,a,b) in enumerate([('P','SCCS','CSC'),('Q','SCCS','SCC'),('R','SCSS','CCS'),('S','SCCS','CCS')]):
 y=80+i*148;txt(d,(70,y+62),l,25);card(d,135,y,396,115,'');card(d,555,y,300,115,'')
 strip(d,147,y+12,a,93);strip(d,565,y+12,b,93)
save(55,im,'S','Only S SCCS+CCS yields SCCSCCS.')
im,d=base(1200,355,'Satu unit dan deretan panjang')
txt(d,(78,121),'Unit',24);strip(d,150,80,'CTTS',84)
strip(d,50,205,'CTTSCTTSCTTS',92,number=True)
save(58,im,'setelah 4 dan 8','Four-unit C T T S, 12 numbered slots.')
im,d=base(950,460,'Bagian papan yang terlihat')
for i,(l,seq) in enumerate([('P','CSTCST'),('Q','##TCST')]):
 y=75+i*180;txt(d,(70,y+55),l,26);strip(d,135,y,seq,120,number=True)
save(60,im,'bagian terlihat sesuai; bagian tertutup belum bisa diperiksa','P CSTCST, Q first2 covered, 3-6 match.')
single(64,'Pola dua ciri','CSTC T','persegi merah','Shape C S T repeats; color R B alternating; slot5 blank.',number=True,colors='RBRBRB')
im,d=base(1000,490,'Jumlah bintang pada tiap panel')
for i,(l,n) in enumerate(zip('PQRS',[2,5,6,8])):
 x=25+i*245;tile(d,x,85,225,375,l)
 for j in range(n):shape(d,x+67+(j%2)*94,133+(j//2)*79,'*',yellow,.88)
save(69,im,'Q, hilangkan satu bintang','P2 Q5 R6 S8, expected Q4.')
im,d=base(1100,780,'Barisan tertutup dan empat unit pilihan')
seq='CTS#CT#*CTS*'
strip(d,55,72,seq,82,number=True)
for i,(l,seq) in enumerate([('P','CTSC'),('Q','CSS*'),('R','CTS*'),('S','TTS*')]):
 y=210+i*133;txt(d,(90,y+51),l,27);strip(d,330,y,seq,110)
save(71,im,'R','R CTS* repeated; covered4,7, visible2 T,1 C,8 star eliminate alternatives.')
single(74,'Kartu warna dan bentuk','*C*#*#','lingkaran biru dan lingkaran kuning','Shapes *C alternating, colors B R Y recurring,4&6 covered.',number=True,colors='BRYBRY')
single(77,'Papan buatan','TSSTCC','2 dan 6','Expected TCSTCS; actual TSSTCC; swap2 and6.',number=True)
single(80,'Bintang yang tertutup','*##*#C*#C','tiga','Covered2 star,3 circle,5 star,8 star.',number=True)
single(82,'Empat tempat tertutup','C*####ST','persegi, segitiga, lingkaran, bintang','C * S T C * S T; slots3-6 covered.',number=True)
im,d=base(1000,900,'Dua papan dan empat pilihan isian')
for i,(l,seq) in enumerate([('Atas','CCS  S'),('Bawah','CSC  S')]):
 y=75+i*138;txt(d,(80,y+43),l,23);strip(d,180,y,seq,93,number=True)
for j,(l,a,b) in enumerate([('P','CS','SC'),('Q','CC','SC'),('R','CC','CS'),('S','SC','CS')]):
 x=25+(j%2)*490;y=385+(j//2)*240;card(d,x,y,470,218,'');txt(d,(x+47,y+95),l,27)
 txt(d,(x+128,y+55),'Atas',18);txt(d,(x+128,y+153),'Bawah',18)
 strip(d,x+205,y+15,a,90);strip(d,x+205,y+113,b,90)
save(86,im,'Q','Top slots4,5 C,C; bottom S,C. Q only.')
rows(90,'Bentuk hubungan yang sama',[('Acuan','CCTC'),('P','STTS'),('Q','SSTT'),('R','STST'),('S','SSTS')],'S','AABA reference and S.')
im,d=base(900,510,'Tiga potongan terpisah')
for i,(l,seq) in enumerate([('P','*TC'),('Q','TC'),('R','*')]):
 y=85+i*132;txt(d,(100,y+49),l,27);card(d,185,y,345,110,'');strip(d,200,y+5,seq,100)
save(95,im,'Q, P, R','Q TC + P *TC + R * = TC*TC*.')
assert len(rec)==30
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='68',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original sequence and pattern illustrations',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1500,1440),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((740,690));x=i%2*750;y=i//2*720;sheet.paste(a,(x+(750-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
