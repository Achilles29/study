"""Original illustrations and fictional records of ordinary materials, no real-world safety certification."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-96';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sosial-olimpiade-ips/08-cerita-lingkungan-bukti';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#283d51';blue='#4690b8';yellow='#efc85b';green='#6da781';red='#c9625d';grey='#a0aab0';brown='#b18459';pale='#fffdf6';bg='#eff5f8';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def tx(d,x,y,t,z=24,c=ink):d.multiline_text((x,y),str(t),font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=4)
def rect(d,b,c=pale):d.rounded_rectangle(b,radius=9,fill=c,outline='#a0b7c7',width=3)
def line(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def ellipse(d,b,c):d.ellipse(b,fill=c,outline=ink,width=2)
def base(w,h,t):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);tx(d,w/2,36,t,29);return im,d
def drop(d,x,y,s=1):
 d.polygon([(x,y-31*s),(x-18*s,y-2*s),(x-18*s,y+12*s),(x,y+25*s),(x+18*s,y+12*s),(x+18*s,y-2*s)],fill=blue,outline=ink);d.ellipse((x-18*s,y-8*s,x+18*s,y+28*s),fill=blue,outline=ink,width=2)
def state(d,x,y,k,s=1):
 if k=='round':ellipse(d,(x-43*s,y-43*s,x+43*s,y+43*s),green)
 elif k=='flat':d.rounded_rectangle((x-60*s,y-20*s,x+60*s,y+20*s),radius=int(15*s),fill=green,outline=ink,width=3)
 elif k=='square':rect(d,(x-40*s,y-40*s,x+40*s,y+40*s),green)
 elif k=='oval':ellipse(d,(x-52*s,y-31*s,x+52*s,y+31*s),green)
 elif k=='unknown':tx(d,x,y,'?',38)
 else:raise ValueError(k)
def star(d,x,y,r=50,c=yellow):
 pts=[(x+(r if j%2==0 else r*.45)*math.cos(j*math.pi/5-math.pi/2),y+(r if j%2==0 else r*.45)*math.sin(j*math.pi/5-math.pi/2))for j in range(10)]
 d.polygon(pts,fill=c,outline=ink)
def item(d,x,y,k,s=1):
 def pt(a,b):return(x+a*s,y+b*s)
 def p(v,c):d.polygon([pt(*a)for a in v],fill=c,outline=ink)
 def r(a,b,c,e,fill):d.rectangle((*pt(a,b),*pt(c,e)),fill=fill,outline=ink,width=2)
 def l(v,col=ink,w=3):line(d,[pt(*a)for a in v],col,w)
 if k=='wood':
  p([(-55,-35),(45,-35),(65,-56),(-35,-56)],'#c69d73');r(-55,-35,45,40,brown);p([(45,-35),(65,-56),(65,16),(45,40)],'#966744')
  l([(-42,-13),(26,-13)],'#8c613b',2);l([(-42,3),(26,3)],'#8c613b',2)
 elif k=='sponge':
  rect(d,(*pt(-65,-35),*pt(65,35)),yellow)
  for a,b,radius in [(-40,-17,5),(-14,-20,7),(28,-16,6),(43,10,6),(-45,15,8),(-9,15,5),(17,6,7)]:ellipse(d,(*pt(a-radius,b-radius),*pt(a+radius,b+radius)),'#d69e31')
 elif k=='stone':ellipse(d,(*pt(-56,-32),*pt(56,35)),grey);l([(-30,-15),(-10,-20),(10,-16)],'#d5dadf',4)
 elif k=='ruler':
  r(-85,-17,85,17,blue)
  for i in range(11):l([(-75+15*i,-15),(-75+15*i,4 if i%5==0 else -5)],pale,2)
 elif k=='spoon':
  ellipse(d,(*pt(-35,-54),*pt(35,9)),grey);rect(d,(*pt(-10,0),*pt(10,67)),grey)
 elif k in ('boxplastic','boxcard'):
  c=blue if k=='boxplastic'else brown
  p([(-64,-15),(-30,-42),(64,-42),(30,-15)],'#b6cdd9' if k=='boxplastic' else '#d7b28e')
  p([(-64,-15),(30,-15),(30,45),(-64,45)],c);p([(30,-15),(64,-42),(64,17),(30,45)],'#669eb6' if k=='boxplastic'else '#946b49')
 elif k=='sheet':
  p([(-62,-42),(60,-42),(78,29),(-46,44)],'#d9bc91')
 elif k=='fold':
  p([(-67,-36),(1,-36),(1,44),(-67,44)],'#e8c68b');p([(1,-36),(60,-56),(60,23),(1,44)],'#b38351');l([(1,-36),(1,44)],ink,4)
 elif k=='ball':ellipse(d,(*pt(-46,-46),*pt(46,46)),green)
 elif k=='flat':rect(d,(*pt(-65,-16),*pt(65,16)),yellow)
 else:raise ValueError(k)
names={'wood':'Balok kayu','sponge':'Spons','stone':'Batu','ruler':'Penggaris plastik','spoon':'Sendok logam','boxplastic':'Kotak plastik','boxcard':'Kotak karton','sheet':'Lembar karton','fold':'Kertas terlipat','ball':'Bola','flat':'Busa pipih'}
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'so1-08.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-sosial-bukti-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():assert p.read_bytes()==data,fn
 else:p.write_bytes(data)
 files[fn]=hashlib.sha256(data).hexdigest();cards[str(n)]={'file':fn,'answer':ans,'description':desc}
def table(n,title,heads,rows,ans,desc,w=1170,widths=None):
 h=74+82*(len(rows)+1)+12;im,d=base(w,h,title);rect(d,(20,76,w-20,h-10));weights=widths or [1]*len(heads);edges=[30]
 for z in weights:edges.append(edges[-1]+(w-60)*z/sum(weights))
 def cell(a,b,y,t,z=23):
  t=str(t);f=ImageFont.truetype(font,z)
  while max(f.getlength(x)for x in t.splitlines())>b-a-16 and z>13:z-=1;f=ImageFont.truetype(font,z)
  tx(d,(a+b)/2,y,t,z)
 for j,t in enumerate(heads):cell(edges[j],edges[j+1],116,t,21)
 for i,row in enumerate(rows):
  y=76+82*(i+1);line(d,[(30,y),(w-30,y)],'#a7bcc9',2)
  for j,t in enumerate(row):cell(edges[j],edges[j+1],y+41,t)
 save(n,im,ans,desc)


def two(title,a,b,h=470,w=1160):
 im,d=base(w,h,title)
 rect(d,(20,80,w/2-10,h-20));rect(d,(w/2+10,80,w-20,h-20))
 tx(d,w/4,110,a,23);tx(d,w*3/4,110,b,23)
 return im,d,[w/4,w*3/4]
def shelf(d,x,y,w=400,h=220):
 rect(d,(x-w/2,y-h/2,x+w/2,y+h/2),'#e7cbaa');line(d,[(x-w/2+8,y+h/2-18),(x+w/2-8,y+h/2-18)],brown,7)
def book(d,x,y,c=blue):
 rect(d,(x-15,y-58,x+15,y+58),c);line(d,[(x-10,y-23),(x+10,y-23)],pale,3)
def books(d,x,y,n,spacing=50):
 for j in range(n):book(d,x+(j-(n-1)/2)*spacing,y,[blue,green,red,yellow][j%4])
def box(d,x,y):
 rect(d,(x-45,y-28,x+45,y+45),blue);line(d,[(x-44,y-10),(x+44,y-10)],pale,3)
def star(d,x,y,c=yellow):
 pts=[(x+(30 if j%2==0 else 12)*math.cos(j*math.pi/5-math.pi/2),y+(30 if j%2==0 else 12)*math.sin(j*math.pi/5-math.pi/2))for j in range(10)]
 d.polygon(pts,fill=c,outline=ink)
def label(d,x,y,t,z=20):rect(d,(x-80,y-22,x+80,y+22));tx(d,x,y,t,z)
im,d,xs=two('Ilustrasi dua catatan rak P','Catatan 1','Catatan 2')
for i,x in enumerate(xs):
 rect(d,(x-180,145,x-95,215),'#b4d7ea');line(d,[(x-137,145),(x-137,215)],ink,3)
 label(d,x+90,180,'RAK P')
 shelf(d,x,330,390,130)
 for j in range(1+2*i):box(d,x+(j-(1+2*i-1)/2)*110,325)
save(3,im,'jumlah kotak buku','same fixtures; boxes1→3')
table(7,'Empat catatan album',['Kode','Waktu tertulis'],[['P','Dulu'],['Q','Minggu lalu'],['R','4 Mei 2025'],['S','Tidak tertulis']],'R','only full date')
table(12,'Catatan jumlah karya',['Kode','Tempat','Hari','Jumlah'],[['P','Ruang baca','Senin','4'],['Q','Ruang baca','Selasa','6'],['R','Ruang seni','Selasa','8'],['S','Ruang seni','Senin','5']],'Q','same location and Tuesday')
table(15,'Catatan pojok karya',['Kode','Tanggal (2025)'],[['P','2 April'],['Q','8 April'],['R','5 April']],'P','earliest2')
im,d,xs=two('Dua bingkai ruang baca','Gambar 1: sisi meja','Gambar 2: meja dan rak')
for i,x in enumerate(xs):
 cx=x if i==0 else x-115
 rect(d,(cx-100,260,cx+100,295),brown)
 line(d,[(cx-80,295),(cx-80,400)],brown,10);line(d,[(cx+80,295),(cx+80,400)],brown,10)
 rect(d,(cx-85,226,cx-20,258),yellow);rect(d,(cx+3,230,cx+82,257),blue)
 if i==1:
  shelf(d,x+122,292,200,220);books(d,x+122,292,3,48)
save(18,im,'rak','table visible in both, rack only second')
table(21,'Jumlah buku pada rak P',['Catatan','Jumlah buku'],[['Sebelum penambahan','3'],['Setelah penambahan','5']],'bertambah dua buku','5-3=2')
table(26,'Kartu wawancara (rekaan)',['Bagian','Isi'],[['Topik','Perpustakaan lama'],['Kode sumber','A'],['Tanggal wawancara','7 Mei 2025'],['Ringkasan cerita','Dulu ada satu rak buku']],'Tanggal wawancara','capture date')
im,d,xs=two('Ilustrasi papan kelas yang sama','Catatan A','Catatan B')
for i,x in enumerate(xs):
 rect(d,(x-205,145,x+205,410),'#dbe5ce')
 for j in range(2+i):star(d,x+(j-(1+i)/2)*95,216)
 for j in range(2):ellipse(d,(x+(j-.5)*95-31,305,x+(j-.5)*95+31,367),blue)
save(32,im,'jumlah gambar bintang bertambah satu','2 stars→3, circles stay2')
table(35,'Empat kartu kegiatan',['Kode','Kegiatan','Tanggal','Status'],[['P','Membuka pameran','5 Mei','Rencana'],['Q','Menata karya','4 Mei','Rencana'],['R','Menata karya','5 Mei','Selesai'],['S','Membuka pameran','6 Mei','Selesai']],'S','actual opening')
table(38,'Catatan empat pengamatan',['Kartu','Rak','Hari','Jumlah'],[['A','P','Senin','4'],['B','Q','Senin','5'],['C','P','Jumat','7'],['D','Q','Jumat','6']],'A dan C','same P Mon Fri')
table(41,'Tanggal penerimaan dan pemajangan',['Kode','Buku diterima','Buku dipajang'],[['P','6 Mei','3 Mei'],['Q','3 Mei','5 Mei'],['R','8 Mei','7 Mei'],['S','5 Mei','5 Mei']],'Q','only later date')
table(44,'Kartu pameran',['Kode','Jumlah karya','Tempat','Tanggal'],[['P','6','Ruang baca','Belum dicatat'],['Q','7','Ruang seni','7 Mei'],['R','8','Ruang baca','8 Mei']],'tanggal pameran','date missing P')
table(47,'Empat kalimat laporan',['Kode','Kalimat'],[['P','Catatan bertanggal 5 Mei.'],['Q','Terdapat tiga karya pada daftar.'],['R','Menurutku, karya ini paling menarik.'],['S','Kartu bertuliskan Pameran Kelas.']],'R','subjective evaluation',widths=[.5,3])
table(50,'Catatan kegiatan',['Kode','Informasi'],[['P','Rencana pembukaan: Rabu'],['Q','Penataan karya selesai Rabu'],['R','Pembukaan selesai Rabu'],['S','Pameran karya (hari tidak tercatat)']],'R','actual opening on Wed',widths=[.5,3])
table(53,'Empat dokumen rekaan',['Kode','Jenis dokumen','Isi'],[['P','Daftar peserta','12 orang'],['Q','Undangan 2025','Pameran Buku Cerita'],['R','Ilustrasi kursi','8 kursi'],['S','Catatan karya','9 karya']],'Q','invitation includes title')
table(56,'Buku dibaca menurut catatan',['Hari','Jumlah'],[['Senin','3'],['Selasa','2'],['Rabu','5']],'Rabu tercatat paling banyak','max5')
table(59,'Catatan wawancara',['Kode','Waktu wawancara','Waktu peristiwa'],[['P','4 Juni 2025','Belum diingat'],['Q','6 Juni 2025','2 Mei 2024'],['R','7 Juni 2025','15 Juli 2023'],['S','8 Juni 2025','3 Mei 2025']],'P','event time unknown')
im,d,xs=two('Ilustrasi meja P pada dua hari','Senin','Jumat')
for i,x in enumerate(xs):
 rect(d,(x-200,190,x+200,400),'#dfc19d')
 N=3+2*i
 for j in range(N):
  a=x+(j-(N-1)/2)*70;rect(d,(a-30,245,a+30,345),'#fffdf6');star(d,a,295)
save(62,im,'jumlah kartu tergambar bertambah dua antara kedua catatan','3→5 cards')
im,d,xs=two('Ilustrasi catatan permukaan jalan rekaan','2018','2025')
for i,x in enumerate(xs):
 rect(d,(x-179,155,x+179,335),'#b38b62' if i==0 else '#657983')
 if i==1:
  for j in range(4):line(d,[(x-145+84*j,245),(x-95+84*j,245)],'#f6e4a4',8)
 tx(d,x,383,['Permukaan tanah','Permukaan aspal'][i],27)
save(63,im,'permukaan tercatat tanah pada 2018 dan beraspal pada 2025; tahun tepat perubahan tidak diketahui','fictional records, no actual photo claimed')
im,d=base(1160,345,'Garis waktu kegiatan dan wawancara (2025)')
line(d,[(155,186),(1025,186)],ink,4)
for x,t,s in [(155,'2 Mei','Acara dimulai'),(438,'4 Mei','Acara berakhir'),(1005,'8 Mei','Wawancara dicatat')]:
 ellipse(d,(x-12,174,x+12,198),blue);tx(d,x,138,t,27);tx(d,x,255,s,21)
save(65,im,'setelah acara berakhir','2 May<4 May<8 May')
table(68,'Pasangan catatan pengunjung',['Kode','Hari pertama: Senin','Hari kedua: Selasa'],[['P','Ruang baca · 10.00 · orang','Ruang baca · 11.00 · orang'],['Q','Ruang baca · 10.00 · orang','Ruang baca · 10.00 · orang'],['R','Ruang baca · 10.00 · orang','Ruang seni · 10.00 · orang'],['S','Ruang baca · 10.00 · orang','Ruang baca · 10.00 · kelompok']],'Q','same location time count unit',widths=[.45,2,2])
table(70,'Jumlah gambar di papan (pagi)',['Hari','Jumlah'],[['Senin','4'],['Selasa','5'],['Rabu','7'],['Kamis','5']],'tiga hari','sum>=5 3')
im,d,xs=two('Dua kartu catatan benda','Kartu P · 2020','Kartu Q · 2025')
for i,x in enumerate(xs):
 rect(d,(x-76,160,x+76,303),blue);line(d,[(x-52,205),(x+50,205)],pale,5);line(d,[(x-52,228),(x+50,228)],pale,5)
 tx(d,x,350,['Kode: belum dicatat','Kode: B17'][i],24)
save(72,im,'kode atau keterangan identitas benda pada P','P identity not known')
table(74,'Empat sumber kegiatan poster',['Kode','Keterangan','Tanggal'],[['P','Undangan ditulis','3 Mei'],['Q','Rencana membuat poster','7 Mei'],['R','Wawancara tentang poster','12 Mei'],['S','Membuat poster selesai','9 Mei']],'S','completion date')
table(76,'Rak buku P',['Hari','Jumlah buku'],[['Senin','4'],['Rabu','7'],['Jumat','6']],'bertambah dua dari Senin; berkurang satu dari Rabu','6-4=2 6-7=-1')
table(79,'Catatan empat wawancara',['Kode','Hadir saat pembukaan?','Hari pembukaan diingat'],[['P','Tidak; mendengar cerita','Jumat'],['Q','Ya','Jumat'],['R','Ya','Tidak ingat'],['S','Tidak','Tidak ingat']],'Q','firsthand and remembers',widths=[.5,1.5,1.5])
table(81,'Izin penggunaan sumber',['Kode','Disalin?','Dipajang?'],[['P','Ya','Tidak'],['Q','Tidak','Tidak'],['R','Ya','Ya'],['S','Ya','Belum dicatat']],'R','both yes')
im,d,xs=two('Dua bingkai rak P','Gambar A: seluruh rak','Gambar B: bagian kiri')
shelf(d,xs[0],280,430,235);line(d,[(xs[0],163),(xs[0],397)],brown,4)
books(d,xs[0]-104,270,3,55);books(d,xs[0]+104,270,3,55)
shelf(d,xs[1]-60,280,270,235);books(d,xs[1]-60,270,3,65)
d.rectangle((xs[1]+76,159,xs[1]+212,400),fill='#e9eef1',outline='#a0b7c7',width=3);tx(d,xs[1]+144,280,'Di luar\nbingkai',20)
save(84,im,'belum diketahui; gambar B hanya mencakup bagian kiri','A6; B left3, right not viewed')
table(87,'Catatan jumlah pengunjung',['Hari','Jumlah'],[['Senin','3'],['Selasa','4'],['Rabu','5'],['Kamis','7'],['Jumat','6']],'tidak, jumlah Jumat lebih sedikit daripada Kamis','5→7→6')
table(89,'Waktu kejadian dan wawancara',['Kode','Tanggal kejadian','Tanggal wawancara'],[['P','1 Mei','10 Mei'],['Q','7 Mei','8 Mei'],['R','3 Mei','9 Mei']],'P, R, Q','order dates events 1<3<7')
table(92,'Tiga catatan sudut baca',['Hari','Catatan'],[['Senin','4 buku tercatat'],['Rabu','Papan judul dipasang'],['Jumat','7 buku tercatat']],'papan judul pasti merupakan satu-satunya penyebab jumlah buku bertambah','sequence not cause')
table(95,'Empat kartu pengamatan',['Kode','Rak','Hari','Jumlah buku'],[['P','P','Senin','4'],['Q','Q','Jumat','5'],['R','P','Jumat','Belum dicatat'],['S','Q','Senin','3']],'P dan R','same P Mon/Fri missing Friday amount')
table(97,'Dua sumber acara',['Sumber','Isi'],[['Undangan','Rencana acara: Senin'],['Catatan kegiatan','Acara terlaksana: Rabu']],'acara direncanakan pada Senin dan terlaksana pada Rabu','planned Mon; held Wed')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'so1-08.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'96','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original fictional annotated records, object views, counts, source comparisons; #63 misleading photo title replaced with clearly labeled illustration.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
