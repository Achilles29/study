"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-237';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/pendidikan-pancasila/05-musyawarah-dalam-kelompok'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'panc3-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-panc3-musyawarah-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
table(20,'Dua kartu usul kegiatan',[('Bagian','A','B'),('Kegiatan','Kolase','Penanda buku'),('Tujuan','Belum ditulis','Mudah mencari halaman'),('Alat','Belum ditulis','Kertas, pensil')],'A only activity; B includes purpose and materials.',1320,26)
table(24,'Draf pembagian tugas',[('Peran','Nama'),('Menyiapkan kertas','____________'),('Menggambar kartu','Mila'),('Mencatat hasil','Rafi')],'Blank responsibility for preparing paper.')
im,d=base('Lima kartu tanggapan',550,1300)
for i,(a,t) in enumerate([('1','Setuju'),('2','Setuju'),('3','Setuju'),('4','Setuju'),('5','Bolehkah dijelaskan lagi?')]):
 x=45+(i%3)*420;y=105+(i//3)*213;rr(d,(x,y,x+395,y+182),green if i<4 else warm,17);label(d,x+197,y+45,'Kartu '+a,28);label(d,x+197,y+115,t,23 if i==4 else 34)
save(32,im,'Four green agree, fifth yellow question only.')
table(33,'Biaya tiga usul',[('Usul','Kupon'),('A','10'),('B','8'),('C','6')],'A10 B8 C6, max8 stem.')
table(39,'Dua pilihan tempat model',[('Tempat','Kapasitas','Boleh dipakai'),('A','6 peserta','Besok'),('B','6 peserta','Hari ini')],'Both capacity6; A tomorrow, B today.')
im,d=base('Kartu pilihan permainan',520,1100)
for i,(a,count,c) in enumerate([('P',3,blue),('Q',2,warm)]):
 y=125+i*184;label(d,130,y+65,a,37)
 for j in range(count):
  x=320+j*220;rr(d,(x,y,x+176,y+130),c,15);label(d,x+88,y+65,a,37)
save(44,im,'Three P cards and two Q cards.')
table(61,'Empat rencana yang dipertimbangkan',[('Kode','Bahan','Anggota bertugas','Selesai'),('P','Sisa, tanpa biaya','4','10.50'),('Q','Beli baru','4','10.30'),('R','Sisa, tanpa biaya','4','11.10'),('S','Sisa, tanpa biaya','3','10.40')],'P meets all three; Q cost, R time, S roles fail.',1450,25)
table(62,'Durasi tahapan rapat',[('Tahap','Jumlah','Durasi per bagian'),('Penjelasan','2 usul','2 menit'),('Tanggapan','3 orang','2 menit'),('Catatan akhir','1','2 menit'),('Tambahan rangkuman','1','3 menit')],'Required explanation2×2, response3×2, final2. Extra summary3.',1440,26)
table(63,'Kartu dalam kotak — urutan diterima',[('Kode','Pilihan','Catatan'),('01','A','Awal'),('02','B','Awal'),('03','A','Awal'),('02','A','Perbaikan terbaru'),('04','B','Awal')],'02 updated from B to A, 01 A 03 A 04 B.')
table(65,'Urutan kesukaan tiga permainan',[('Nama','Pertama','Kedua','Ketiga'),('Ana','P','Q','R'),('Beni','Q','R','P'),('Cici','R','P','Q')],'Ana P>Q>R, Beni Q>R>P, Cici R>P>Q.')
im,d=base('Ketersediaan tiga tokoh',520,1250)
x0=235;step=23
for i in range(0,41,5):
 x=x0+i*step;label(d,x,110,f'10.{i:02}',24);d.line((x,140,x,432),fill='#b4c5ce',width=3)
for j,(name,a,b,c) in enumerate([('Ana',0,30,blue),('Beni',10,40,warm),('Cici',5,25,green)]):
 y=190+j*105;label(d,105,y,name,31);rr(d,(x0+a*step,y-28,x0+b*step,y+28),c,9)
label(d,625,478,'Durasi rapat yang diperlukan: 15 menit utuh.',25)
save(67,im,'Ana 0–30, Beni10–40, Cici5–25.')
im,d=base('Putaran pertama pilihan permainan',520,1100)
for i,(a,cnt,c) in enumerate([('A',2,blue),('B',2,warm),('C',1,green)]):
 y=103+i*130;label(d,140,y+45,a,34)
 for j in range(cnt):
  x=360+j*220;rr(d,(x,y,x+175,y+100),c,12);label(d,x+87,y+50,a,32)
save(68,im,'Initial A2 B2 C1.')
table(70,'Kriteria tempat model',[('Kode','Cukup 6 peserta','Status izin'),('P','Ya','Belum dijawab'),('Q','Tidak, hanya 4','Sudah ada'),('R','Ya','Sudah ada')],'P capacity yes permit unknown, Q capacity no permit yes, R both yes.')
im,d=base('Urutan awal giliran',440,1200)
for i,n in enumerate(['Ana','Beni','Cici','Danu']):
 x=50+i*292;rr(d,(x,140,x+260,320),[blue,warm,green,blue][i],15);label(d,x+130,178,str(i+1),25);label(d,x+130,254,n,34)
save(74,im,'Initial Ana,Beni,Cici,Danu.')
table(75,'Kapasitas dan biaya tempat model',[('Kode','Kapasitas','Biaya'),('A','6','4 kupon'),('B','8','5 kupon'),('C','5','3 kupon')],'A6/4, B8/5, C5/3.')
table(76,'Jenis penjelasan yang dapat digunakan',[('Peserta','Teks kecil','Teks besar','Audio'),('Ana','Tidak','Ya','Ya'),('Beni','Ya','Ya','Tidak'),('Cici','Tidak','Tidak','Ya'),('Danu','Ya','Ya','Ya')],'Exact allowed media per participant.')
table(79,'Kebutuhan minimum tanggapan',[('Peserta','Semula','Terbaru'),('Ana','1 menit','1 menit'),('Beni','2 menit','5 menit'),('Cici','3 menit','3 menit')],'Initial1/2/3; updated1/5/3.')
table(80,'Catatan tiga alat model',[('Kode','Izin pemilik','Diperiksa guru','Pendamping'),('P','Ada','Belum','Ada'),('Q','Belum ada','Sudah','Ada'),('R','Ada','Belum','Tidak')],'P permit only and companion; Q no permit; R permit but neither other condition.')
table(89,'Kesediaan peran dan kehadiran',[('Nama','Pembaca','Pencatat','Hari 1','Hari 2'),('Ana','Ya','Ya','Hadir','Hadir'),('Beni','Tidak','Ya','Hadir','Hadir'),('Cici','Ya','Tidak','Tidak hadir','Hadir')],'Ana both; Beni writer; Cici reader only day2.',1440,26)
table(94,'Biaya dan kesempatan mengikuti',[('Usul','Biaya','Dapat diikuti semua?'),('P','3 kupon','Tidak'),('Q','5 kupon','Ya'),('R','4 kupon','Ya')],'P cost3 not all; Q5 all; R4 all.')
table(97,'Batas mandat dalam permainan',[('Yang menjawab','Untuk siapa','Unsur yang diizinkan'),('Beni','Beni','Kain'),('Beni','Cici','Aula'),('Ema','Cici','Kelas'),('Ema','Danu','10.00'),('Rani','Beni','Kain'),('Rani','Danu','11.00')],'Beni own fabric and aula for Cici; Ema classroom and10; Rani fabric and11.',1400,26)
table(99,'Kegiatan dan biaya',[('Kode','Kegiatan','Biaya','Bergambar?'),('P','Membaca','2 kupon','Tidak'),('Q','Menggambar','4 kupon','Ya'),('R','Bercerita','3 kupon','Tidak'),('S','Membuat kartu','5 kupon','Ya')],'P2 no, Q4 yes, R3 no, S5 yes.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='237',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='237',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1600,2520),'white')
for i,name in enumerate(files):
 im=Image.open(out/name);im.thumbnail((520,300));sheet.paste(im,((i%3)*533,(i//3)*315))
sheet.save('/tmp/panc237-contact.png')
print(len(files))
