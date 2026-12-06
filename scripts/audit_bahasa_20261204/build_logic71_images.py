"""Original observation, incomplete-information and evidence comparison diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-71';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/logika-dan-berpikir-kritis/07-pilihan-dan-alasan';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
 name=f'revisi-logika-pilihan-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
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
choices(2,'Empat kartu pilihan',[dict(l=l,sh=k,col=c,size=sz)for l,k,c,sz in [('P','*','Y',.7),('Q','*','Y',1.55),('R','C','B',1.7),('S','S','G',1.65)]],'Q','Q large star, P small star.')
im,d=base(1000,480,'Ruang krayon di tiap kotak')
for i,(l,occupied) in enumerate(zip('PQRS',[4,3,3,2])):
 x=25+(i%2)*495;y=75+(i//2)*190;tile(d,x,y,465,178,l)
 for j in range(5):
  xx=x+22+j*86;d.rectangle((xx,y+20,xx+76,y+108),fill='#e9f0f6',outline='#97afbd',width=2)
  if j<occupied:
   d.rounded_rectangle((xx+28,y+33,xx+48,y+94),radius=3,fill=cl['RBGYR'[j]],outline=ink,width=2);d.polygon([(xx+28,y+35),(xx+38,y+24),(xx+48,y+35)],fill=cl['RBGYR'[j]],outline=ink)
save(6,im,'S','Equal5 wells; free spaces P1 Q2 R2 S3.')
def cells(d,cx,cy,pts,c,cell=48):
 w=max(x for x,y in pts)+1;h=max(y for x,y in pts)+1;x0=cx-w*cell/2;y0=cy-h*cell/2
 for x,y in pts:d.rectangle((x0+x*cell,y0+y*cell,x0+(x+1)*cell,y0+(y+1)*cell),fill=c,outline=ink,width=3)
im,d=base(1100,360,'Petak kosong dan empat potongan')
for i,(l,pts,c) in enumerate([('Petak',[(0,0),(1,0),(0,1),(1,1)],pale),('P',[(0,0),(1,0),(0,1),(1,1)],red),('Q',[(x,y)for x in range(3)for y in range(2)],blue),('R',[(0,0),(1,0)],green),('S',[(0,0),(0,1),(1,1)],yellow)]):
 cx=110+i*220;cells(d,cx,182,pts,c,55);txt(d,(cx,306),l,25)
save(9,im,'P','Target2x2, P2x2, Q3x2, R2x1, S L-shape.')
def table(n,title,headers,rs,ans,desc,w=1000):
 h=75+80*(len(rs)+1);im,d=base(w,h,title);card(d,25,75,w-50,h-85,'');cw=(w-80)/len(headers)
 for j,l in enumerate(headers):txt(d,(40+cw*(j+.5),115),l,24 if len(l)<15 else 19)
 for i,row in enumerate(rs):
  y=75+80*(i+1);ln(d,[(40,y),(w-40,y)],'#9ab4c4',2)
  for j,l in enumerate(row):txt(d,(40+cw*(j+.5),y+40),str(l),24 if len(str(l))<15 else 19)
 save(n,im,ans,desc)
im,d=base(1000,560,'Empat catatan')
for i,(l,hd,rs) in enumerate([('P','Jadwal kelas',['08.00 Membaca','09.00 Menggambar']),('Q','Pinjaman hari ini',['Bola: 3','Balok: 2']),('R','Nama kelompok',['Melati','Kenanga']),('S','Daftar warna',['Biru','Hijau'])]):
 x=25+(i%2)*490;y=80+(i//2)*232;tile(d,x,y,470,212,l)
 txt(d,(x+235,y+33),hd,22)
 for j,v in enumerate(rs):txt(d,(x+235,y+82+j*48),v,25)
save(12,im,'Q','Q pinjaman hari ini bola3 balok2.')
im,d=base(1000,660,'Penyimpanan pensil dan mainan')
def pencil(d,x,y,c):
 d.rectangle((x-11,y-38,x+11,y+30),fill=c,outline=ink,width=2);d.polygon([(x-11,y-38),(x,y-51),(x+11,y-38)],fill='#dac6a0',outline=ink)
for i,l in enumerate('PQRS'):
 x=25+(i%2)*490;y=80+(i//2)*280;tile(d,x,y,465,258,l)
 for j in range(2):
  xx=x+17+j*220;rect(d,(xx,y+24,xx+213,y+210),'#e8eff0')
  label=({'P':['',''],'Q':['Pensil','Mainan'],'R':['Pensil','Mainan'],'S':['Mainan','Pensil']})[l][j]
  if label:txt(d,(xx+106,y+45),label,23)
  if l in 'PQ':
   pencil(d,xx+65,y+130,yellow);shape(d,xx+153,y+130,'C',blue,.95)
  elif j==0:
   pencil(d,xx+70,y+133,yellow);pencil(d,xx+147,y+133,green)
  else:
   shape(d,xx+70,y+133,'S',red,.96);shape(d,xx+144,y+133,'C',blue,.96)
save(15,im,'R','R separated and correctly labelled; P mixed/no label, Q mixed, S labels swapped.')
choices(18,'Petak tujuan token',[dict(l=l,sh=k,col=c,size=1.45)for l,k,c in zip('ABCD','CCTS','RGGB')],'B','Only B green circle.')
im,d=base(900,330,'Isi paket kartu')
for i,(l,n) in enumerate(zip('PQRS',[2,3,4,5])):
 x=30+i*216;tile(d,x,90,192,215,l)
 for j in range(n):
  xx=x+53+(j%2)*86;yy=128+(j//2)*48;d.rectangle((xx-21,yy-15,xx+21,yy+15),fill=blue,outline=ink,width=2)
save(21,im,'R','P2 Q3 R4 S5.')
im,d=base(1000,620,'Ruang kosong untuk tanda')
for i,(l,occupied) in enumerate([('P',{(0,0),(1,1),(2,2)}),('Q',{(0,0),(1,0),(2,0),(0,1),(0,2)}),('R',{(0,1),(1,1),(2,1)}),('S',{(0,0),(1,1),(2,0),(0,2),(2,2)})]):
 x=25+(i%2)*490;y=80+(i//2)*265;tile(d,x,y,470,245,l);cell=62;x0=x+142;y0=y+14
 for r in range(3):
  for c in range(3):
   xx=x0+c*cell;yy=y0+r*cell;d.rectangle((xx,yy,xx+cell,yy+cell),fill=pale,outline='#94aebd',width=2)
   if (c,r)in occupied:shape(d,xx+cell/2,yy+cell/2,'*',yellow,.65)
save(25,im,'Q','Only Q has blank 2x2 lower-right; P,R,S no contiguous 2x2.')
# cover titles legible
im,d=base(1100,480,'Empat buku')
for i,(l,a,b,k,c) in enumerate([('P','Mengenal','Warna','C','B'),('Q','Kawan','Hewan','*','G'),('R','Cerita','Hari Ini','C','R'),('S','Mengenal','Bentuk','T','Y')]):
 x=25+i*270;tile(d,x,80,248,360,l,c='#e7f0f6');d.rounded_rectangle((x+18,98,x+230,365),radius=5,fill=pale,outline=ink,width=3);txt(d,(x+124,137),a,26);txt(d,(x+124,176),b,26)
 if l=='S':
  for j,k in enumerate('CST'):shape(d,x+53+j*71,270,k,cl['RBG'[j]],.9)
 elif l=='P':
  for j,c in enumerate('RBG'):circ(d,x+55+j*68,271,24,cl[c])
 elif l=='Q':
  cx=x+124;circ(d,cx,274,38,'#c9ad90');d.ellipse((cx-29,206,cx-11,258),fill='#c9ad90',outline=ink);d.ellipse((cx+11,206,cx+29,258),fill='#c9ad90',outline=ink);circ(d,cx-13,270,3,ink);circ(d,cx+13,270,3,ink)
 else:shape(d,x+124,270,'*',yellow,1.45)
save(29,im,'S','S cover Mengenal Bentuk.')
im,d=base(1000,580,'Petak tujuan dan paket potongan')
txt(d,(110,105),'Tujuan',24);cells(d,365,128,[(0,0)],pale,50);cells(d,495,128,[(0,0)],pale,50)
for i,(l,sets) in enumerate([('P',[[(0,0)]]),('Q',[[(0,0),(1,0),(0,1),(1,1)]]*2),('R',[[(0,0)]]*2),('S',[[(0,0),(1,0)]])]):
 x=25+(i%2)*490;y=202+(i//2)*180;tile(d,x,y,460,162,l)
 for j,pts in enumerate(sets):cells(d,x+140+j*175,y+64,pts,cl['RBGY'[i]],50)
save(33,im,'R','Target two separate 1x1; R two fitting singles.')
table(36,'Daftar paket permainan',['Paket','Isi','Harga (koin)'],[['P','1 kartu',2],['Q','1 kartu + 1 pensil',4],['R','1 kartu + 1 pensil',6],['S','1 kartu + 1 pensil',5]],'Q','Q complete4 cheapest within5.')
im,d=base(1000,600,'Empat contoh label')
for i,l in enumerate('PQRS'):
 x=25+(i%2)*490;y=85+(i//2)*249;tile(d,x,y,465,230,l)
 d.rounded_rectangle((x+40,y+35,x+425,y+169),radius=9,fill='#fff8d8',outline='#8e9da5',width=3)
 if l=='P':txt(d,(x+233,y+101),'BUKU',20)
 elif l=='Q':
  txt(d,(x+233,y+101),'BUKU',54);shape(d,x+260,y+101,'*',yellow,1.6)
 elif l=='R':txt(d,(x+233,y+101),'BUKU',54,'#e6dcae')
 else:txt(d,(x+233,y+101),'BUKU',54)
save(40,im,'S','S large dark clear title unobstructed, P tiny Q partly covered R low contrast.')
im,d=base(900,320,'Dua stiker dalam satu paket')
for i,(l,ks,cs) in enumerate([('P','CC','RB'),('Q','CT','RG'),('R','TS','BB'),('S','CC','RR')]):
 x=30+i*216;tile(d,x,95,192,200,l)
 for j,(k,c) in enumerate(zip(ks,cs)):shape(d,x+56+j*81,180,k,cl[c],.92)
save(43,im,'P','Only P same shape and different color.')
table(46,'Kartu ditemukan dalam waktu sama',['Nama','Petunjuk P','Petunjuk Q'],[['Rani',3,5],['Beni',2,4]],'petunjuk Q','Both improve with Q in trial.')
table(49,'Jadwal penggunaan alat gambar',['Giliran','Keadaan'],[[1,'Dipesan'],[2,'Dipesan'],[3,'Kosong'],[4,'Kosong'],[5,'Dipesan']],'giliran 3 dan 4','Only consecutive3&4 both free.')
table(52,'Empat rencana pengerjaan',['Rencana','Judul','Banyak gambar','Waktu'],[['P','Ada',1,'4 menit'],['Q','Tidak',2,'4 menit'],['R','Ada',2,'5 menit'],['S','Ada',2,'6 menit']],'R','Only R title+2 imgs <=5.')
table(55,'Paket kartu',['Paket','Banyak kartu','Harga (koin)'],[['P',2,4],['Q',3,6],['R',4,7],['S',4,5]],'S','Only S >=3 cards <=5 coins.')
table(60,'Jumlah anak yang membaca judul',['Rancangan','Pembaca berhasil','Peserta uji'],[['P',4,8],['Q',6,8],['R',5,8]],'Q','Q6 max, all8 participants.')
im,d=base(1050,580,'Ukuran papan dalam petak')
for i,(l,w,h) in enumerate([('P',3,2),('Q',4,1),('R',4,2),('S',5,3)]):
 x=25+(i%2)*510;y=80+(i//2)*245;tile(d,x,y,490,222,l);cells(d,x+245,y+90,[(a,b)for a in range(w)for b in range(h)],'#d4e9f1',49)
save(64,im,'R','P3x2 Q4x1 R4x2 S5x3.')
table(69,'Ciri kotak dari pengukuran',['Kotak','Kapasitas kartu','Jumlah bagian','Ukuran (satuan)'],[['P',3,2,2],['Q',4,2,3],['R',4,1,2],['S',6,2,4]],'Q','Q/S fit, Q smaller.')
table(71,'Daftar pilihan paket',['Paket','Jenis','Isi','Harga (koin)'],[['P','Gambar','2 gambar',3],['Q','Gambar','4 gambar',4],['R','Label','1 label',2],['S','Label','1 label',3]],'gambar Q dan label R','Q4+R2=6, leaves1, maximal4 images.')
table(74,'Empat rencana kegiatan',['Rencana','Judul','Gambar','Nama','Waktu'],[['P','Ada',2,'Ada','5 menit'],['Q','Ada',1,'Ada','4 menit'],['R','Ada',2,'Tidak','4 menit'],['S','Ada',2,'Ada','6 menit']],'P','P complete and fastest5, S6.')
im,d=base(1000,510,'Isi empat paket')
for i,(l,nc,nt) in enumerate([('P',3,2),('Q',2,3),('R',2,2),('S',3,3)]):
 x=25+(i%2)*490;y=80+(i//2)*205;tile(d,x,y,470,185,l)
 for j in range(nc):shape(d,x+110+j*110,y+48,'C',blue,.77)
 for j in range(nt):shape(d,x+110+j*110,y+112,'T',green,.77)
save(77,im,'S','P3C2T Q2C3T R2C2T S3C3T.')
table(80,'Waktu dan jumlah kartu ditemukan',['Cara','Waktu','Kartu ditemukan'],[['P','3 menit',4],['Q','4 menit',6],['R','5 menit',7]],'Q','Q best count within4 min.')
table(82,'Daftar paket kartu',['Paket','Banyak kartu','Harga (koin)'],[['P',4,4],['Q',5,5],['R',3,3],['S',2,2]],'P','P4cards within4 coins; Q5 too expensive.')
im,d=base(1000,580,'Empat rancangan label buku')
def bookicon(d,x,y):
 d.polygon([(x,y-40),(x-58,y-54),(x-58,y+31),(x,y+45),(x+58,y+31),(x+58,y-54)],fill='#cbe4eb',outline=ink,width=3);ln(d,[(x,y-40),(x,y+45)],ink,3)
 for z in [-1,1]:
  for i in range(3):ln(d,[(x+z*13,y-19+i*15),(x+z*44,y-27+i*15)],ink,2)
for i,l in enumerate('PQRS'):
 x=25+(i%2)*490;y=80+(i//2)*240;tile(d,x,y,470,220,l)
 if l in 'QR':bookicon(d,x+235,y+83)
 elif l=='S':circ(d,x+235,y+83,43,red);ln(d,[(x+209,y+51),(x+264,y+110)],pale,4)
 if l in 'PRS':txt(d,(x+235,y+145 if l!='P'else y+95),'Buku',39)
save(86,im,'R','R book icon and word Buku, P word only, Q icon only, S mismatched ball.')
table(90,'Hasil uji enam pembaca',['Rancangan','Berhasil mengenali','Lembar kertas'],[['P',5,1],['Q',6,3],['R',4,1],['S',6,2]],'S','S/Q all6, S fewer sheets2.')
im,d=base(1000,550,'Isi bahan tiap paket')
for i,(l,ns,nc) in enumerate([('P',2,3),('Q',2,4),('R',1,4),('S',3,5)]):
 x=25+(i%2)*490;y=80+(i//2)*225;tile(d,x,y,470,205,l)
 for j in range(ns):shape(d,x+90+j*130,y+53,'S',red,.87)
 for j in range(nc):shape(d,x+56+j*88,y+126,'C',blue,.72)
save(95,im,'Q','Need 2S4C; Q exact, S surplus, P/R lack.')
assert len(rec)==28
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='71',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original choices, resource counts, labels and trial tables',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1500,1440),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((740,690));x=i%2*750;y=i//2*720;sheet.paste(a,(x+(750-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
