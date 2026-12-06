"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-240';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/pendidikan-pancasila/08-proyek-aturan-kelas-yang-adil'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'panc3-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-panc3-aturan-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
def note(n,title,t,desc,color='white',h=510):
 im,d=base(title,h);rr(d,(135,105,965,h-65),color,22);label(d,550,(h+40)//2,t,35);save(n,im,desc)
def table(n,title,rows,desc,w=1250,z=29):
 h=155+len(rows)*85
 im,d=base(title,h,w)
 cell=(w-100)/len(rows[0])
 for r,row in enumerate(rows):
  for c,t in enumerate(row):
   x=50+c*cell;y=100+r*85
   d.rectangle((x,y,x+cell,y+85),fill=blue if r==0 else 'white',outline=ink,width=3)
   label(d,x+cell/2,y+42,t,z)
 save(n,im,desc)
im,d=base('Dua versi kesepakatan',550,1280)
for i,(title,t,c)in enumerate([('VERSI 1','Tanggal: Senin\nStatus: arsip\nKartu kembali ke kotak merah.',warm),('VERSI 2','Tanggal: Rabu\nStatus: berlaku\nKartu kembali ke kotak biru.',blue)]):
 x=50+i*640;rr(d,(x,110,x+580,479),c,20);label(d,x+290,167,title,37);label(d,x+290,319,t,28)
save(10,im,'Version1 Monday archived red box, version2 Wednesday current blue box.')
im,d=base('Dua batas pengembalian',475,1240)
x0=235;step=250
for i,t in enumerate(['09.00','10.00','11.00','12.00']):
 x=x0+i*step;d.line((x,158,x,335),fill='#bdccd2',width=4);label(d,x,128,t,26)
d.line((x0,247,x0+3*step,247),fill=ink,width=6)
for x,t,c in [(x0+step,'Giliran berikut\nBatas P',blue),(x0+3*step,'Pulang\nBatas Q',warm)]:
 rr(d,(x-114,282,x+114,399),c,12);label(d,x,340,t,23)
save(31,im,'P next turn10.00, Q dismissal12.00.')
im,d=base('Dua kotak biru',500,1100)
for x,t in [(125,'PENSIL'),(625,'KARTU')]:
 rr(d,(x,165,x+350,370),'#83b5d5',24);rr(d,(x+62,190,x+288,252),'white',8);label(d,x+175,221,t,28)
 for b in ([0,1,2] if t=='PENSIL' else [0,1,2]):
  if t=='PENSIL':
   xx=x+95+b*71;rr(d,(xx,281,xx+16,343),'#e8b86a',4)
  else:
   xx=x+78+b*65;rr(d,(xx,282,xx+57,339),warm,5)
save(34,im,'Two same-color blue boxes labelled PENSIL and KARTU; distinct item icons.')
table(61,'Tiga hasil uji pengembalian',[('Kasus','Jumlah kartu','Masuk kotak'),('A','Cocok','08.55'),('B','Kurang satu','08.50'),('C','Cocok','09.05')],'A complete timely; B missing one timely; C complete late.')
table(63,'Dua hasil uji',[('Uji','Total pengembalian','Salah tempat'),('A','10','3'),('B','20','4')],'A3/10 B4/20.')
table(65,'Keadaan peserta putaran',[('Kode','Sudah mencoba?','Ingin ikut?'),('A','Ya','Ya'),('B','Ya','Ya'),('C','Belum','Ya'),('D','Belum','Tidak'),('E','Belum','Ya, baru daftar')],'A/B tried, C/E interested not tried, D declined.')
table(66,'Perubahan durasi peminjaman',[('Versi','Mulai berlaku','Durasi'),('1','Sebelum 10.00','20 menit'),('2','Mulai 10.00','10 menit'),('P','Mulai 09.55','Ikuti versi 1'),('Q','Mulai 10.05','Ikuti versi 2')],'Version1 before10 20min, version2 at10 10min. P9:55 Q10:05.',1320,26)
table(67,'Isi setiap kartu laporan',[('Kartu','Alat','Waktu','Keadaan'),('P','Ada','Ada','—'),('Q','—','Ada','Ada'),('R','Ada','—','Ada')],'P alat/waktu Q waktu/keadaan R alat/keadaan.')
table(68,'Kesalahan per 10 pengembalian',[('Tanda kotak','Tanpa pengingat','Dengan pengingat'),('Lama','4','2'),('Baru','1','1')],'Matched comparison 4,2 vs1,1.')
im,d=base('Tahap persiapan uji',620,1390)
for x,y,w,t,c in [(55,115,330,'P: buat contoh\n3 menit (mulai 0)',blue),(525,115,330,'R: periksa contoh\n1 menit',green),(525,357,330,'Q: siapkan lembar\n2 menit (mulai ≥ 4)',warm),(1005,230,330,'S: penjelasan\n2 menit',blue)]:
 rr(d,(x,y,x+w,y+154),c,18);label(d,x+w/2,y+77,t,29)
def arrow(a,b):
 d.line((*a,*b),fill=ink,width=5);ang=math.atan2(b[1]-a[1],b[0]-a[0]);d.polygon([b,(b[0]-18*math.cos(ang-.45),b[1]-18*math.sin(ang-.45)),(b[0]-18*math.cos(ang+.45),b[1]-18*math.sin(ang+.45))],fill=ink)
for a,b in [((385,192),(525,192)),((855,192),(1005,307)),((855,434),(1005,307))]:arrow(a,b)
label(d,695,567,'S menunggu R dan Q. Uji dimulai setelah S.',27)
save(69,im,'P3→R1. Q2 starting no earlier4. Both R and Q → S2.')
im,d=base('Dua daftar tanggapan murid',550,1150)
d.ellipse((205,110,660,430),fill=blue,outline=ink,width=4);d.ellipse((490,110,945,430),fill=warm,outline=ink,width=4)
from PIL import ImageChops
m1=Image.new('L',im.size,0);m2=m1.copy();ImageDraw.Draw(m1).ellipse((205,110,660,430),fill=255);ImageDraw.Draw(m2).ellipse((490,110,945,430),fill=255)
im.paste(green,(0,0,im.width,im.height),ImageChops.multiply(m1,m2));d=ImageDraw.Draw(im)
label(d,365,207,'Menyatakan\npaham',28);label(d,790,207,'Minta latihan\ntambahan',28);label(d,365,316,'10 total',28);label(d,790,316,'7 total',28);label(d,575,275,'3',37)
label(d,575,485,'Jumlah anak: 18; yang mencontohkan tindakan: 8.',24)
save(73,im,'Paham10 total, latihan7 total, overlap3, overall18; separately8 demonstration.')
table(74,'Cakupan empat paket uji',[('Paket','Tindakan','Tempat','Tenggat'),('P','Ya','Ya','Tidak'),('Q','Tidak','Ya','Ya'),('R','Ya','Tidak','Tidak'),('S','Tidak','Tidak','Ya')],'P action/place, Q place/time, R action only, S time only.')
table(75,'Catatan pengamat',[('Pengamat','Tempat tercatat','Waktu tercatat'),('P','K, L','K, M'),('Q','M, N','L, N')],'Combined both attributes each K,L,M,N.')
table(76,'Dua daftar pengembalian',[('Sumber','Kartu dan waktu'),('P','K 09.10 • L 09.15 • M 09.20'),('Q','L 09.15 • M 09.20 • N 09.20')],'P K/L/M and Q L/M/N; L and M duplicate.')
im,d=base('Delapan giliran pada dua uji',560,1320)
for i,(t,arr,c)in enumerate([('Lama','ABCDEFAB',blue),('Baru','AABBCCDD',warm)]):
 y=153+i*165;label(d,90,y+47,t,30)
 for j,a in enumerate(arr):
  x=190+j*136;rr(d,(x,y,x+110,y+95),c,11);label(d,x+55,y+48,a,32)
label(d,660,495,'Pemotongan ucapan: lama 2, baru 0.',29)
save(78,im,'Old8 ABCDEFAB; new8 AABBCCDD; interruptions2→0.')
table(79,'Daftar tanggapan draf',[('Kelompok penelaah','Draf yang ditelaah'),('A','B dan C'),('B','A dan D'),('C','A dan B'),('D','C dan D (sendiri)')],'A→B,C; B→A,D; C→A,B; D→C and self.')
table(80,'Empat paket kebutuhan uji',[('Paket','Isi','Biaya'),('P','Contoh + lisan','3'),('Q','Tulisan + lembar hasil','2'),('R','Contoh + lembar hasil','2'),('S','Lisan + tulisan','4')],'P example/audio3 Q written/results2 R example/results2 S audio/written4.',1450,27)
im,d=base('Tiga kartu buku',550,1240)
for i,(a,pic,circle,c)in enumerate([('X',True,False,blue),('Y',False,True,warm),('Z',True,True,green)]):
 x=45+i*412;rr(d,(x,111,x+365,465),c,18);label(d,x+182,152,a,37)
 rr(d,(x+91,198,x+274,397),'white',13)
 if pic:
  d.rectangle((x+112,217,x+253,300),fill='#d5e9e0',outline=ink,width=2);d.polygon([(x+112,300),(x+166,250),(x+204,300)],fill='#8bb5a7');d.ellipse((x+215,227,x+237,249),fill='#e4be68')
 else:
  for j in range(4):d.line((x+121,225+j*18,x+245,225+j*18),fill=ink,width=3)
 if circle:d.ellipse((x+225,348,x+260,383),outline='#b46542',width=5)
 label(d,x+182,434,('Bergambar' if pic else 'Tanpa gambar')+' • '+('Lingkaran' if circle else 'Tanpa tanda'),20)
save(81,im,'X pictured no circle, Y no picture circle, Z picture circle.')
table(83,'Dua hari percobaan',[('Hari','Kasus dicoba','Hasil tertulis'),('1','A, B, C','A, B'),('2','C, D, E','C, D')],'3 each, C retry; written A/B/C/D.')
table(86,'Arsip waktu dua kartu',[('Kartu','Masuk kotak','Diperiksa'),('K','10.00','10.05'),('L','10.03','10.04')],'At10.02 K entered unchecked; L not yet.')
table(87,'Cakupan empat contoh',[('Contoh','Tempat','Tenggat','Pengganti'),('A','Ya','Ya','Tidak'),('B','Tidak','Ya','Ya'),('C','Ya','Tidak','Tidak'),('D','Tidak','Tidak','Ya')],'A place/time B time/substitute C place D substitute.')
table(88,'Kebutuhan meja pada uji',[('Kelompok','Meja','Durasi'),('P','1','4 menit'),('Q','2','3 menit'),('R','1 dan 2 sekaligus','2 menit')],'R requires both tables after others; P4 Q3 parallel.')
table(91,'Catatan empat rancangan',[('Kode','Peminat pada catatan','Tunggu terlama'),('P','6','8 menit'),('Q','5','4 menit'),('R','6 (ada yang terulang)','6 menit'),('S','6','7 menit')],'P6/8 Q5/4 R6 including duplicate/6 S6/7.',1360,26)
table(93,'Catatan sebelum koreksi',[('Uji','Jumlah pengembalian','Salah tempat'),('Lama','12','4'),('Baru','12','3')],'One old wrong-return duplicated included in both totals.')
table(95,'Empat rumusan pengembalian',[('Rumusan','Syarat'),('P','Tepat waktu'),('Q','Jumlah lengkap'),('R','Tepat waktu DAN lengkap'),('S','Sedikitnya salah satu terpenuhi')],'P only timely, Q complete, R both, S at least one.',1400,26)
table(99,'Pemeriksaan 20 catatan',[('Status','Jumlah'),('Semula tertulis tepat waktu','18'),('Tidak terbaca','2'),('Koreksi dari 18','1 ternyata terlambat'),('Catatan ditemukan dari 2','1 terbukti tepat waktu')],'18 initial on time,2 unreadable,1 of18 late,1 of2 recovered timely.',1420,25)
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='240',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='240',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1600,2700),'white')
for i,name in enumerate(files):
 im=Image.open(out/name);im.thumbnail((520,290));sheet.paste(im,((i%3)*533,(i//3)*300))
sheet.save('/tmp/panc240-contact.png')
print(len(files))
