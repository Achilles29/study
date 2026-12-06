"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-234';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/pendidikan-pancasila/02-norma-di-rumah-dan-sekolah'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'panc3-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-panc3-norma-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
im,d=base('Kartu giliran cerita',480)
rr(d,(370,105,730,410),warm,24)
# simple raised hand pictogram
rr(d,(500,235,600,330),'#e5bb92',20)
for i,h in enumerate([70,105,116,101,73]):
 x=489+i*24;rr(d,(x,235-h,x+21,251),'#e5bb92',9)
label(d,550,369,'Ingin bicara',30)
save(4,im,'Raised-hand card labelled Ingin bicara, not a start indication.')
im,d=base('Dua baki gelas',465)
for x,t,c in [(120,'Bersih',blue),(620,'Bekas dipakai',warm)]:
 rr(d,(x,160,x+360,340),c,30)
 label(d,x+180,135,t,31)
 d.rounded_rectangle((x+55,191,x+305,309),radius=24,outline=ink,width=4)
save(6,im,'Two trays marked Bersih and Bekas dipakai.')
im,d=base('Empat meja setelah kolase',720,1360)
for i,a in enumerate('ABCD'):
 x=50+(i%2)*680;y=105+(i//2)*302
 rr(d,(x,y,x+580,y+266),'#e7e0ce',18)
 label(d,x+45,y+30,a,33)
 d.rectangle((x+65,y+65,x+535,y+200),fill='#b8d0de',outline=ink,width=4)
 if a=='A':
  d.rectangle((x+110,y+85,x+235,y+171),fill='white',outline=ink,width=2)
  for j in range(5): d.polygon([(x+300+j*33,y+115),(x+324+j*33,y+122),(x+309+j*33,y+149)],fill='#e18851',outline=ink)
 if a=='B':
  rr(d,(x+480,y+210,x+545,y+255),green,8)
  for j in range(3):d.polygon([(x+489+j*15,y+215),(x+501+j*15,y+218),(x+493+j*15,y+235)],fill='#e18851',outline=ink)
 if a=='C':
  for j in range(5):d.polygon([(x+110+j*75,y+219),(x+126+j*75,y+234),(x+103+j*75,y+247)],fill='#e18851',outline=ink)
 if a=='D':
  for j in range(5):d.polygon([(x+130+j*42,y+125),(x+155+j*42,y+140),(x+140+j*42,y+187)],fill='#e18851',outline=ink)
  d.rectangle((x+140,y+85,x+440,y+177),fill='white',outline=ink,width=2)
save(14,im,'A paper offcuts on desk, B empty desk and offcuts in container, C offcuts on floor, D sheets covering scraps.')
table(18,'Penanda permainan antrean',[('Penanda','Tulisan'),('A','Mulai'),('B','Giliran sekarang'),('C','Selesai'),('D','Kotak kartu')],'A Mulai; B current turn; C finish; D card box.')
table(31,'Dua kartu kegiatan',[('Kartu','Kegiatan','Arahan'),('K','Kerja kelompok','Diskusi pelan'),('L','Baca mandiri','Baca dalam hati')],'K group discussion quiet; L independent silent reading.')
note(41,'Kartu peminjaman','Nama: Udin\nAlat: penggaris\nWaktu kembali: __________','Name Udin, ruler, blank return time.',blue)
im,d=base('Model ruang setelah kegiatan',510)
rr(d,(130,120,970,450),green,12)
d.rectangle((200,165,580,330),fill=blue,outline=ink,width=4);label(d,390,248,'Meja rapi',32)
d.rectangle((660,165,907,450),fill='white',outline=ink,width=4);label(d,782,190,'Jalur',28)
for x in [680,762,844]:
 rr(d,(x,275,x+61,352),warm,5)
label(d,782,396,'Kotak',27);save(53,im,'Tidy model desk; three boxes across model path.')
table(63,'Catatan penutupan pojok baca',[('Kode','Buku kembali','Lampu','Petugas datang','Guru setuju'),('K','Ya','Menyala','Ya','Ya'),('L','Belum','Padam','—','—'),('M','Ya','Menyala','Ya','Belum'),('N','Ya','Padam','—','—')],'K return yes,on,arrived,consent; L not returned,off; M return yes,on,arrived,no consent; N return yes,off.',1450,25)
table(64,'Posisi dan catatan alat',[('Alat','Letak nyata','Catatan'),('Kuas','Hijau','Merah'),('Palet','Merah','Merah')],'Brush actual green recorded red; palette actual red recorded red.')
table(68,'Draf aturan kartu',[('Tempat','Draf P','Draf Q'),('Papan','Perlu izin','Tidak perlu izin'),('Jendela miniatur','Semua dilarang','Kuning dengan izin'),('Kartu lain di jendela','Dilarang','Dilarang')],'P board permission and no windows; Q board no permission, only yellow with permission miniature window.',1450,25)
table(70,'Jam tutup ruang baca model',[('Hari','Jam tutup'),('Rabu','12.00'),('Kamis','12.00'),('Jumat','11.00'),('Sabtu','Tutup')],'Wednesday/Thursday12.00, Friday11.00, Saturday closed.')
table(71,'Catatan pengembalian',[('Waktu','Total kembali','Salah tempat'),('Sebelum perubahan','10','4'),('Sesudah perubahan','10','1')],'Equal sample10; errors4 vs1.',1350,25)
table(77,'Keadaan antrean kartu',[('Nomor','Status'),('1','Selesai'),('2','Kembali setelah menepi'),('3','Selesai'),('4','Belum dipanggil')],'1,3 done; 2 returned; 4 pending.')
im,d=base('Keadaan botol lem',515,1230)
for j,(a,t,c,closed)in enumerate([('A','Dalam tas',blue,True),('B','Di baki',warm,False),('C','Di baki',green,True)]):
 x=40+j*405;rr(d,(x,100,x+378,450),c,20);label(d,x+55,140,a,35)
 rr(d,(x+130,230,x+250,360),'#fff9e9',16);label(d,x+190,285,'LEM',26)
 d.rectangle((x+166,201,x+214,235),fill='#b8c2c7',outline=ink,width=3)
 if closed:d.rectangle((x+160,184,x+220,211),fill='#4e85a4',outline=ink,width=3)
 else:d.rectangle((x+252,331,x+310,357),fill='#4e85a4',outline=ink,width=3)
 label(d,x+189,408,t+' • '+('Tertutup'if closed else 'Terbuka'),23)
save(81,im,'A closed in bag, B open in tray, C closed in tray.')
table(87,'Tiga benda di pojok baca',[('Benda','Isi','Wadah','Tempat'),('A','Air putih','Botol tertutup','Di tas'),('B','Susu','Botol tertutup','Di tas'),('C','Air putih','Gelas terbuka','Di meja')],'A water closed bottle in bag; B milk closed bottle in bag; C water open glass on table.',1440,27)
im,d=base('Empat slip pinjaman',650,1300)
for i,(t,b) in enumerate([('Oki','Izin 01 — asli'),('Oki','Izin 01 — salinan'),('Lala','Izin 02'),('Damar','Izin 03')]):
 x=60+i%2*650;y=105+i//2*265;rr(d,(x,y,x+570,y+225),warm if i<2 else blue,22);label(d,x+285,y+78,t,39);label(d,x+285,y+156,b,29)
save(92,im,'Oki original and duplicate both01, Lala02, Damar03.')
im,d=base('Dua kelompok pemeriksaan',510,1150)
d.ellipse((205,110,660,430),fill=blue,outline=ink,width=4)
d.ellipse((490,110,945,430),fill=warm,outline=ink,width=4)
# overlap lens render alpha mask
from PIL import ImageChops
m1=Image.new('L',im.size,0);m2=m1.copy()
ImageDraw.Draw(m1).ellipse((205,110,660,430),fill=255);ImageDraw.Draw(m2).ellipse((490,110,945,430),fill=255)
im.paste(green,(0,0,im.width,im.height),ImageChops.multiply(m1,m2));d=ImageDraw.Draw(im)
label(d,365,200,'Penjelasan',28);label(d,790,200,'Contoh',28);label(d,360,290,'5 total',31);label(d,790,290,'4 total',31);label(d,575,270,'3',39)
label(d,575,475,'Jumlah peserta: 8',28)
save(97,im,'Two overlapping groups total5 explained,4 demonstrated,3 same people; overall8.')
table(100,'Tiga keputusan petugas model',[('Izin','Nama tercatat','Keputusan'),('Ada','Belum','Belum boleh'),('Belum','Ada','Belum boleh'),('Ada','Ada','Boleh')],'Truth table yes/no forbidden, no/yes forbidden, yes/yes allowed.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='234',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='234',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1500,2160),'white')
for i,name in enumerate(files):
 im=Image.open(out/name);im.thumbnail((490,350));sheet.paste(im,((i%3)*500,(i//3)*360))
sheet.save('/tmp/panc234-contact.png')
print(len(files))
