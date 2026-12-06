"""Original observation, incomplete-information and evidence comparison diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-72';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/logika-dan-berpikir-kritis/08-mendengar-dan-merevisi-pendapat';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
 name=f'revisi-logika-revisi-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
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
def shapes(n,title,seqs,ans,desc):
 maxc=max(len(s)for _,s in seqs);w=max(900,180+maxc*118);h=82+len(seqs)*175;im,d=base(w,h,title)
 for i,(l,seq) in enumerate(seqs):
  y=77+i*175;card(d,25,y,w-50,158,'')
  if l:txt(d,(95,y+79),l,22)
  for j,(k,c) in enumerate(seq):
   cx=(230 if l else 170)+j*118;shape(d,cx,y+78,k,cl[c],1.15)
 save(n,im,ans,desc)
shapes(2,'Bentuk pada papan',[('',list(zip('*C*T*SC*','YRYGYBBY')))],'“Ada empat bintang.”','Four stars and other forms.')
shapes(6,'Bulatan pada papan',[('',[('C','B')]*5)],'Rara','Five visible circles.')
im,d=base(900,320,'Catatan empat kartu')
for i,(l,checked) in enumerate(zip('PQRS',[True,True,True,False])):
 x=30+i*216;tile(d,x,100,192,190,l);d.rectangle((x+61,140,x+132,211),fill=pale,outline=ink,width=3)
 if checked:ln(d,[(x+72,177),(x+88,193),(x+122,154)],green,7)
save(11,im,'“Tiga kartu sudah dicentang, satu belum.”','Three checked, last blank.')
im,d=base(1000,470,'Sebelum dan sesudah penutup dibuka')
for j,l in enumerate(['Sebelum','Sesudah']):
 y=75+j*186;card(d,25,y,950,167,'');txt(d,(115,y+83),l,22)
 for i,k in enumerate('CCCSSS'):
  x=280+i*115
  if j==0 and i==2:d.rectangle((x-46,y+33,x+46,y+134),fill=grey,outline=ink,width=2);txt(d,(x,y+83),'?',25)
  else:shape(d,x,y+83,k,blue if k=='C' else red,1.22)
save(15,im,'jumlah lingkaran menjadi tiga; persegi tetap tiga','Cover third circle before; after3 circles3 squares.')
choices(18,'Empat kartu warna',[dict(l=l,c=cl[c])for l,c in zip('PQRS','RBRR')],'ada, kartu Q berwarna biru','Only Q blue.')
choices(21,'Empat gambar',[dict(l=l,sh=k,col=c,size=1.42)for l,k,c in zip('PQRS','CST*','BRGY')],'Rani','P blue circle, Q red square.')
choices(24,'Ukuran bentuk',[dict(l=l,sh=k,col=c,size=z)for l,k,c,z in [('P','C','B',1.55),('Q','T','G',.69),('R','C','R',.69),('S','T','Y',1.55)]],'“Ada bentuk besar dan kecil.”','Two visibly large and two small shapes.')
im,d=base(900,320,'Keadaan terbaru')
for i,k in enumerate(['*','C','S',None]):
 x=30+i*216;tile(d,x,100,192,190,str(i+1),sh=k,col='Y'if k=='*'else'B'if k=='C'else'R',size=1.2)
save(28,im,'satu tempat kosong','Four slots three occupied, last empty except number.')
shapes(33,'Papan sebelum dan sesudah',[('Sebelum',[('*','Y')]*2+[('C','B')]*2),('Sesudah',[('*','Y')]*3+[('C','B')]*2)],'catatan Bayu; jumlah lingkaran sebenarnya tetap','Stars2→3, circles2→2.')
im,d=base(900,375,'Panjang dua pita merah')
for i,(l,n) in enumerate([('P',2),('Q',4)]):
 y=90+i*124;txt(d,(90,y+38),l,26)
 for j in range(5):d.rectangle((190+j*112,y,190+(j+1)*112,y+78),fill=pale,outline='#94aebd',width=2)
 ln(d,[(190,y+39),(190+n*112,y+39)],red,12)
save(36,im,'ubah menjadi Q karena panjang Q empat petak, sedangkan P dua','P2 Q4 red ribbons, same grid.')
def table(n,title,headers,rs,ans,desc,w=1000):
 h=75+80*(len(rs)+1);im,d=base(w,h,title);card(d,25,75,w-50,h-85,'');cw=(w-80)/len(headers)
 for j,l in enumerate(headers):txt(d,(40+cw*(j+.5),115),l,24 if len(l)<15 else 19)
 for i,row in enumerate(rs):
  y=75+80*(i+1);ln(d,[(40,y),(w-40,y)],'#9ab4c4',2)
  for j,l in enumerate(row):txt(d,(40+cw*(j+.5),y+40),str(l),24 if len(str(l))<15 else 19)
 save(n,im,ans,desc)
table(40,'Buku yang dikembalikan',['Hari','Jumlah buku'],[['Senin',2],['Selasa',4],['Rabu',3],['Kamis',5]],'Rabu','Wed drops4→3.')
choices(43,'Empat kartu yang sudah terlihat',[dict(l=l,sh=k,col=c,size=1.42)for l,k,c in zip('PQRS','CTTS','BRBG')],'pilih R, karena R segitiga biru sedangkan P lingkaran biru','R sole blue triangle, P blue circle.')
im,d=base(900,430,'Dua kartu tertutup sebagian')
for i,l in enumerate('PQ'):
 x=25+i*435;tile(d,x,85,410,310,l)
 for j in range(2):circ(d,x+117+j*176,160,18,blue)
 d.rectangle((x+18,205,x+392,344),fill=grey,outline=ink,width=3);txt(d,(x+205,276),'Tertutup',24)
save(49,im,'dua titik terlihat pada masing-masing, tetapi jumlah keseluruhan belum tentu sama','Each visible2, hidden lower portions unknown.')
shapes(52,'Catatan dua waktu',[('08.00',[('S','B')]*2),('10.00',[('S','B')]*4)],'“Pada pukul sepuluh ada empat kartu di rak.”','08 two cards, 10 four.')
im,d=base(950,490,'Daftar pemeriksaan tugas')
for i,(l,total,done) in enumerate([('Nama',1,1),('Judul',1,1),('Gambar',2,1)]):
 y=85+i*123;card(d,25,y,900,105,'');txt(d,(150,y+52),l,27)
 for j in range(total):
  x=395+j*177;d.rectangle((x,y+19,x+66,y+85),fill=pale,outline=ink,width=3)
  if j<done:ln(d,[(x+11,y+52),(x+24,y+67),(x+56,y+33)],green,7)
save(55,im,'judul dan nama sudah ada, tetapi masih kurang satu gambar','Name+title checked, image1 checked image2 empty.')
table(58,'Jawaban teman yang ditanya',['Nama','Pilihan'],[['Nia','Menggambar'],['Sari','Membaca'],['Dito','Menggambar'],['Tono','Menggambar']],'tiga memilih menggambar, satu memilih membaca','3 drawing1 reading.')
shapes(60,'Keadaan meja',[('Awal',[('S','B')]*2),('Akhir',[('S','B')]*3)],'“Sekarang ada tiga balok, berbeda dari catatan awal.”','Before2 after3.')
im,d=base(1000,460,'Dugaan dan bagian yang tampak')
for i,(l,k) in enumerate([('P','C'),('Q','S')]):
 x=25+i*300;tile(d,x,95,275,325,l);shape(d,x+137,242,k,blue,2)
x=625;tile(d,x,95,350,325,'Tertutup')
# Only small corner at upper-left exposed; right-angle blue polygon against white background.
d.rectangle((x+65,165,x+250,350),fill=blue,outline=ink,width=3)
# cover right/lower area, not corner
d.rectangle((x+123,143,x+329,361),fill=grey,outline=ink,width=3)
d.rectangle((x+24,221,x+125,361),fill=grey,outline=ink,width=3)
txt(d,(x+233,264),'Penutup',23)
save(64,im,'Q, karena Q bersudut sedangkan P tidak','P circle Q square; covered sample visible upper-left blue right-angle corner.')
table(69,'Kartu ditemukan tiap putaran',['Putaran','Cara P','Cara Q'],[[1,3,5],[2,6,4],[3,4,5]],'Q lebih banyak pada putaran 1 dan 3, tetapi P lebih banyak pada putaran 2','Q wins1,3; P wins2.')
im,d=base(1000,450,'Dua tahap membuka penutup')
for i,(l,visible) in enumerate([('Awal',2),('Berikutnya',3)]):
 x=25+i*490;tile(d,x,85,465,330,l)
 for j in range(visible):
  xx=x+100+(j%2)*220;yy=160+(j//2)*120;shape(d,xx,yy,'S',blue,1.36)
 if visible==2:
  d.rectangle((x+23,219,x+442,359),fill=grey,outline=ink,width=3)
  txt(d,(x+232,289),'Tertutup',24)
 else:
  d.rectangle((x+206,219,x+442,359),fill=grey,outline=ink,width=3);txt(d,(x+324,289),'Tertutup',21)
save(74,im,'“Sekarang terlihat tiga persegi; jumlah semua persegi sekurang-kurangnya tiga.”','Initial2, then3 visible; some still covered.')
im,d=base(900,420,'Dua catatan papan')
for j,(l,seq) in enumerate([('08.00','ABC'),('09.00','ABCD')]):
 y=75+j*165;card(d,25,y,850,150,'');txt(d,(110,y+76),l,27)
 for i,k in enumerate(seq):tile(d,200+i*153,y+20,135,111,k,c='#d9e9f1')
save(80,im,'catatan dapat sama-sama benar: jumlah kartu bertambah satu antara kedua waktu','08 ABC;09 ABCD.')
im,d=base(1000,445,'Catatan sebelum dan sesudah diperbarui')
for i,(l,seq) in enumerate([('Awal',[5,4,3]),('Terbaru',[5,6,3])]):
 x=25+i*490;card(d,x,75,470,340,'');txt(d,(x+235,108),l,25)
 for j,k in enumerate('PQR'):
  y=155+j*85;txt(d,(x+75,y+28),k,27);txt(d,(x+313,y+28),str(seq[j]),31)
  if j<2:ln(d,[(x+25,y+71),(x+445,y+71)],'#9ab4c4',2)
save(82,im,'Q kini paling banyak dengan enam kartu, sedangkan P tetap lima','P5 Q4 R3→P5 Q6 R3.')
im,d=base(1000,515,'Daftar status dan hasil pemeriksaan')
card(d,25,75,480,405,'');txt(d,(265,111),'Daftar sebelumnya',24)
for i,(n,status) in enumerate([(1,'Belum kembali'),(2,'Sudah kembali'),(3,'Belum kembali')]):
 y=170+i*92;txt(d,(87,y),str(n),26);txt(d,(325,y),status,23)
card(d,530,75,445,405,'');txt(d,(752,111),'Baru diperiksa',24)
d.rounded_rectangle((650,165,855,349),radius=7,fill=blue,outline=ink,width=4)
ln(d,[(676,170),(676,343)],ink,4);txt(d,(760,229),'BUKU',27,pale);txt(d,(760,285),'3',49,pale)
txt(d,(751,413),'Sudah kembali',25)
save(86,im,'nomor 3 kini sudah kembali; nomor 2 tetap sudah kembali','Old2 returned3 borrowed; verified book3 returned.')
im,d=base(900,320,'Empat kartu warna')
for i,c in enumerate([blue,red,green,grey]):
 x=30+i*216;tile(d,x,100,192,190,str(i+1),c=c)
 if i==3:d.rectangle((x-3,97,x+195,248),fill=grey,outline=ink,width=3);txt(d,(x+96,175),'Tertutup',22)
save(90,im,'kartu tertutup harus biru, sehingga dugaan Rani perlu diubah','One visible blue, red and green, fourth opaque.')
im,d=base(1000,375,'Dua garis pada petak yang sama')
for j,(l,offset) in enumerate([('P',2),('Q',0)]):
 y=80+j*125;txt(d,(85,y+43),l,27)
 for i in range(7):d.rectangle((155+i*110,y,155+(i+1)*110,y+82),fill=pale,outline='#94aebd',width=2)
 ln(d,[(155+110*offset,y+41),(155+110*(offset+4),y+41)],blue if j==0 else red,12)
save(95,im,'panjangnya sama, masing-masing empat petak; titik awal kedua garis berbeda','P offset2 Q0, equal4 units.')
assert len(rec)==25
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='72',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original evidence, changed observations and comparison diagrams',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1500,1440),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((740,690));x=i%2*750;y=i//2*720;sheet.paste(a,(x+(750-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
