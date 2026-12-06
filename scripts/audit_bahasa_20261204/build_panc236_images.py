"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-236';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/pendidikan-pancasila/04-identitas-dan-keragaman-budaya'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'panc3-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-panc3-budaya-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
note(1,'Kartu perkenalan rekaan','Nama panggilan: Nara\nBahasa di rumah: Indonesia\nWarna kartu: biru\nNomor meja: 3','Four fields name Nara, home Indonesian, card color blue, desk3.',blue)
note(11,'Kartu tokoh rekaan','Alia','Only Alia name, no other identity information.',warm)
im,d=base('Empat ilustrasi alat musik',760,1320)
for i,a in enumerate('ABCD'):
 x=47+i%2*650;y=100+i//2*320
 rr(d,(x,y,x+580,y+285),[warm,blue,green,warm][i],20);label(d,x+42,y+37,a,35)
 if a=='A':
  # cylindrical drum with skin ends
  d.rounded_rectangle((x+150,y+132,x+430,y+230),radius=35,fill='#b7814e',outline=ink,width=4)
  d.ellipse((x+135,y+116,x+200,y+246),fill='#e8c79e',outline=ink,width=4);d.ellipse((x+400,y+116,x+465,y+246),fill='#dfb983',outline=ink,width=4)
  for j in range(4):d.line((x+195+j*45,y+137,x+235+j*45,y+224),fill='#eee3ca',width=4)
 elif a=='B':
  # bamboo frame and two suspended bamboo tubes, stylized but distinct
  d.line((x+125,y+252,x+125,y+66,x+420,y+66,x+420,y+252),fill='#a67336',width=13)
  d.line((x+112,y+252,x+438,y+252),fill='#a67336',width=15)
  for j,h in enumerate([143,112]):
   xx=x+212+j*87;top=y+248-h
   d.line((xx+23,y+70,xx+23,top),fill=ink,width=3)
   rr(d,(xx,top,xx+46,y+241),'#d4ab57',7)
   d.ellipse((xx+5,top+6,xx+41,top+18),fill='#8f6e2b',outline=ink)
   d.line((xx+4,y+201,xx+42,y+201),fill='#9e783b',width=4)
  d.line((x+129,y+240,x+420,y+240),fill='#bd8d49',width=8)
 elif a=='C':
  d.ellipse((x+155,y+139,x+338,y+249),fill='#c58c54',outline=ink,width=4)
  d.rectangle((x+304,y+183,x+480,y+205),fill='#a16c3b',outline=ink,width=3)
  d.ellipse((x+246,y+175,x+286,y+213),fill=ink)
  for j in range(4):d.line((x+215,y+186+j*6,x+475,y+186+j*6),fill='#fff1d1',width=2)
 else:
  d.rectangle((x+100,y+138,x+480,y+235),fill='#7d5b3c',outline=ink,width=4)
  for j in range(7):
   xx=x+119+j*50;d.rectangle((xx,y+112+j*4,xx+41,y+230-j*6),fill='#becbd0',outline=ink,width=2)
save(16,im,'A drum with skin ends; B stylized angklung two suspended bamboo tubes in frame; C string instrument; D metal bars.')
table(39,'Kartu riwayat rekaan',[('Tokoh','Tempat lahir','Tempat tinggal kini'),('Nisa','Yogyakarta','Batam'),('Ayah','Padang','Batam')],'Nisa Yogyakarta born, father Padang born, both Batam now.')
table(61,'Kartu riwayat rekaan',[('Tokoh','Lahir','Bahasa awal','Tinggal kini'),('Naya','Solo','Indonesia','Bandung'),('Ayah','Bandung','Sunda','Bandung')],'Naya Solo/Indonesian/Bandung; father Bandung/Sundanese/Bandung; new study Sunda in stem.')
table(62,'Kemampuan bahasa tokoh permainan',[('Tokoh','Jawa','Sunda','Indonesia'),('A','Ya','Tidak','Tidak'),('B','Tidak','Ya','Tidak'),('C','Ya','Ya','Tidak'),('P','Ya','Tidak','Ya'),('Q','Tidak','Ya','Ya'),('R','Tidak','Tidak','Ya')],'Visitors A only Javanese B only Sundanese C both, volunteers P Javanese/Indonesian Q Sundanese/Indonesian R Indonesian only.')
table(63,'Tiga kartu kain',[('Kode','Motif','Proses'),('P','Bunga','Belum diketahui'),('Q','Garis','Perintang malam'),('R','Bunga','Cetak biasa')],'P floral unknown process, Q stripes wax resist, R floral regular printed.')
table(65,'Minat dan kota lahir — tokoh rekaan',[('Tokoh','Tempat lahir','Minat'),('Rani','Bandung','Angklung'),('Deni','Semarang','Angklung'),('Tita','Bandung','Menggambar'),('Bima','Belum disebut','Angklung')],'Four fictional cards as described.')
table(67,'Bagian ungkapan yang sudah diperiksa',[('Ungkapan','Arti','Cara baca'),('A','Sudah','Sudah'),('B','Sudah','Belum'),('C','Belum','Belum')],'Missing C meaning, B pronunciation, C pronunciation.')
table(70,'Kartu kemampuan bahasa',[('Tokoh','Bahasa yang dipahami'),('Narasumber','Bugis'),('Ari','Jawa dan Indonesia'),('Bela','Indonesia dan Sunda'),('Cici','Sunda dan Bugis'),('Pengunjung','Jawa')],'Exact language sets; chain not drawn.')
table(72,'Data awal pada hari Senin — rekaan',[('Tokoh','Lahir','Tinggal'),('A','Solo','Solo'),('B','Solo','Bogor'),('C','Bogor','Solo'),('D','Bogor','Bogor')],'Initial birthplace/residence A Solo/Solo B Solo/Bogor C Bogor/Solo D Bogor/Bogor.')
im,d=base('Kartu nada latihan angklung model',590,1240)
for i,(who,t,c)in enumerate([('A','1 dan 3',blue),('B','2',warm),('C','4',green)]):
 x=63+i*397;rr(d,(x,105,x+360,280),c,17);label(d,x+180,145,who,36);label(d,x+180,220,t,34)
label(d,620,328,'Pola nada',28)
for i,n in enumerate([1,2,3,4,1,2,4,3]):
 x=78+i*141;rr(d,(x,370,x+109,470),'white',13);label(d,x+54,420,str(n),38)
for i,t in [(3,'Tukar A/B'),(5,'Pindah 3: B ke C')]:
 x=78+i*141+109;d.line((x+16,354,x+16,485),fill='#b06045',width=4);label(d,x+16,529,t,20)
save(75,im,'Initial A1/3 B2 C4, eight-note pattern and markers after fourth/sixth.')
table(78,'Catatan sumber cerita rekaan',[('Pengajar','Yang belajar'),('Nenek P','Keluarga A dan B'),('Keluarga A','Keluarga D'),('Keluarga B','Keluarga C')],'P teaches A,B; A teaches D; B teaches C; C changes ending in stem.')
im,d=base('Riwayat selendang rekaan',650,1360)
for i,(year,t,c)in enumerate([('2001','Dibuat oleh Q',blue),('2005','Diperoleh P',green),('2010','Museum R menerima',warm),('2015','S memperbaiki tepi',blue),('2020','Pameran di kota T',green)]):
 y=106+i*101;label(d,182,y+42,year,31);rr(d,(330,y,1260,y+84),c,12);label(d,795,y+42,t,30)
 if i<4:d.line((182,y+68,182,y+99),fill=ink,width=4)
save(82,im,'Five-step timeline consistent with stem; no birthplace.')
im,d=base('Jumlah keluarga dan anak — data rekaan',660,1300)
def family(x,y,lang,children):
 rr(d,(x,y,x+210,y+220),blue if lang=='Sunda' else warm,20);label(d,x+105,y+37,lang,25)
 for j in range(children):
  xx=x+55+j*50;d.ellipse((xx-15,y+103,xx+15,y+133),fill='#85a9bd',outline=ink,width=2);rr(d,(xx-19,y+138,xx+19,y+187),'#85a9bd',8)
for i,lang in enumerate(['Sunda','Sunda','Indonesia','Indonesia','Indonesia']):
 family(77+i*235,145,lang,3 if i<2 else 1)
label(d,650,431,'Setiap kartu = satu keluarga',27)
label(d,650,498,'Setiap tokoh kecil = satu anak',27)
label(d,650,562,'Label = bahasa yang dipelajari anak sejak awal',24)
save(83,im,'Two Sundanese family cards each three figures; three Indonesian family cards each one.')
im,d=base('Minat permainan yang tercatat',540,1150)
d.ellipse((205,110,660,430),fill=blue,outline=ink,width=4);d.ellipse((490,110,945,430),fill=warm,outline=ink,width=4)
from PIL import ImageChops
m1=Image.new('L',im.size,0);m2=m1.copy();ImageDraw.Draw(m1).ellipse((205,110,660,430),fill=255);ImageDraw.Draw(m2).ellipse((490,110,945,430),fill=255)
im.paste(green,(0,0,im.width,im.height),ImageChops.multiply(m1,m2));d=ImageDraw.Draw(im)
label(d,365,200,'P',30);label(d,790,200,'Q',30);label(d,365,290,'2 total',31);label(d,790,290,'3 total',31);label(d,575,270,'1',37);label(d,575,490,'Jumlah tokoh: 5',29)
save(91,im,'P total2, Q total3, overlap1, overall5.')
table(92,'Kecocokan komunikasi',[('Tokoh','Bahasa','Bentuk'),('A','Indonesia','Tulisan'),('B','Sunda','Lisan'),('C','Indonesia','Lisan'),('P','Sunda dan Indonesia','Lisan'),('Q','Indonesia','Tulisan')],'A written Indonesian, B spoken Sundanese, C spoken Indonesian; P spoken both, Q written Indonesian.',1250,27)
table(95,'Kegiatan yang disetujui',[('Tokoh','Musik','Tari','Permainan'),('A','Ya','Ya','Tidak'),('B','Tidak','Ya','Ya'),('C','Ya','Tidak','Ya')],'A music/dance, B dance/game, C music/game.')
im,d=base('Kartu aturan simulasi pameran',550,1250)
for i,(t,desc,c)in enumerate([('B','Boleh sampai menit 5',blue),('C','Boleh mulai menit 15',warm)]):
 x=62+i*630;rr(d,(x,111,x+545,308),c,20);label(d,x+272,157,t,40);label(d,x+272,235,desc,30)
label(d,625,367,'Periksa satu kartu: 2 menit',28);label(d,625,422,'Perpindahan model: 8 menit',28);label(d,625,477,'Batas akhir: menit 19',28)
save(97,im,'Abstract card B allowed through5, C from15; durations2, move8, deadline19.')
table(99,'Kartu contoh pengalaman rekaan',[('Kode','Bahasa','Kegiatan','Pernah pindah'),('P','Jawa','Musik','Tidak disebut'),('Q','Sunda','Musik','Ya'),('R','Jawa','Tari','Tidak disebut'),('S','Sunda','Tari','Tidak disebut')],'Q sole explicit move example, Q Sundanese music R Javanese dance.',1370,26)
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='236',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='236',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1500,2520),'white')
for i,name in enumerate(files):
 im=Image.open(out/name);im.thumbnail((490,350));sheet.paste(im,((i%3)*500,(i//3)*360))
sheet.save('/tmp/panc236-contact.png')
print(len(files))
