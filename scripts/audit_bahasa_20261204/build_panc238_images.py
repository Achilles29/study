"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-238';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/pendidikan-pancasila/06-kerja-sama-lintas-perbedaan'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'panc3-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-panc3-kerjasama-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
table(22,'Kartu pembagian tugas',[('Nama','Tugas','Hasil pemeriksaan'),('Ayu','Menulis judul','Belum dicatat')],'Ayu assigned title writing, no check outcome.')
table(39,'Daftar empat anggota',[('Nama','Peran'),('Rina','Menulis'),('Nala','Menggambar'),('Beni','Memeriksa'),('Dito','Belum ditetapkan')],'Dito listed but no task assigned.')
im,d=base('Rencana penggunaan satu alat cap',500,1200)
x0=280;step=53
for i in range(0,16,5):
 x=x0+i*step;label(d,x,106,f'09.{i:02}',27);d.line((x,145,x,415),fill='#b5c7d0',width=3)
for i,(t,a,b,c) in enumerate([('A',0,10,blue),('B',5,15,warm)]):
 y=209+i*115;label(d,125,y,'Kelompok '+t,25);rr(d,(x0+a*step,y-37,x0+b*step,y+37),c,10)
label(d,600,461,'Alat hanya satu.',27);save(40,im,'Group A0–10, B5–15, overlap5–10.')
im,d=base('Label yang dikerjakan bersama',605,1250)
for i,(t,c)in enumerate([('Ana',blue),('Cici',warm)]):
 y=140+i*140;label(d,140,y+50,t,34)
 for j in range(4):
  x=330+j*205;rr(d,(x,y,x+170,y+100),c,13);label(d,x+85,y+50,str(j+1+i*4),31)
rr(d,(270,450,1160,552),green,18);label(d,715,502,'Beni memeriksa seluruh 8 label.',33)
save(56,im,'Ana4 cards 1–4, Cici4 cards5–8, Beni checks all8.')
table(62,'Kesediaan empat anggota',[('Nama','Menggambar','Menulis','Membaca','Memeriksa'),('Ana','Ya','Ya','Tidak','Tidak'),('Beni','Tidak','Ya','Ya','Tidak'),('Cici','Tidak','Tidak','Ya','Ya'),('Danu','Ya','Tidak','Tidak','Tidak')],'Ana draw/write Beni write/read Cici read/check Danu draw only.',1450,25)
table(63,'Riwayat label',[('Tahap','Jumlah / perubahan'),('Pembuatan','Ana 4, Cici 4'),('Sebelum diperiksa','Cici memperbaiki 1'),('Pemeriksaan Beni','Seluruh 8 label'),('Sesudah diperiksa','Ana mengubah 2')],'Creation8, Cici1 before check, Ana2 after check.',1320,26)
table(64,'Peran dan cara komunikasi',[('Nama','Peran yang diketahui','Cara komunikasi'),('Adi','Menulis','I dan J'),('Budi','Menggambar','I'),('Cici','Menggambar','J')],'Adi writer I/J; Budi draw I; Cici draw J.',1300,27)
table(69,'Dua putaran peran',[('Nama','Putaran 1','Putaran 2'),('Ana','Menulis','Memeriksa'),('Beni','Memeriksa','Menata'),('Cici','Menata','Menulis')],'Rotation first two as specified.')
im,d=base('Empat kartu tugas mandiri',500,1260)
for i,n in enumerate([2,3,4,5]):
 x=50+i*302;rr(d,(x,137,x+270,373),[blue,warm,green,blue][i],20);label(d,x+135,203,'Tugas '+chr(65+i),28);label(d,x+135,294,str(n)+' menit',37)
save(70,im,'Cards duration2,3,4,5, no assigned workers.')
im,d=base('Kertas untuk kegiatan',590,1300)
# four full sheets in top row and four half sheets same width each
label(d,120,200,'Ana',31);label(d,120,410,'Beni',31)
for i in range(4):
 x=270+i*235
 rr(d,(x,115,x+185,290),blue,8)
 rr(d,(x,380,x+185,467),warm,8)
label(d,650,332,'4 lembar penuh',28);label(d,650,530,'4 potong, masing-masing setengah luas lembar',27)
save(74,im,'Four full sheets and four half-area pieces, identical width half height.')
table(77,'Dua urutan penggunaan alat',[('Kelompok','Tahap pertama','Tahap kedua'),('A','Meja 4 menit','Cap 2 menit'),('B','Cap 3 menit','Meja 1 menit')],'A desk4 then stamp2; B stamp3 then desk1.')
table(83,'Kemampuan penjelasan — sebelum latihan',[('Cara','Jumlah'),('Lisan saja','4'),('Tulisan saja','3'),('Lisan dan tulisan','2')],'Initial groups4 oral only,3 written only,2 both; changes in stem.')
table(84,'Karya yang dapat diperiksa',[('Pemeriksa','A','B','C','D'),('Ana','Tidak','Ya','Tidak','Ya'),('Beni','Ya','Tidak','Ya','Tidak'),('Cici','Tidak','Ya','Tidak','Ya'),('Danu','Ya','Tidak','Ya','Tidak')],'Ana B,D; Beni A,C; Cici B,D; Danu A,C.')
table(93,'Ketersediaan dan waktu membuat bahan',[('Nama','Tersedia','Gambar','Suara','Tulisan'),('Ana','09.00–09.20','10 menit','10 menit','—'),('Beni','09.00–09.30','—','10 menit','15 menit'),('Cici','09.20–09.30','10 menit','—','15 menit')],'Ana image/audio10, Beni audio10/writing15, Cici image10/writing15 but only ten minutes.',1450,24)
table(95,'Kesediaan dan rencana awal',[('Nama','Peran yang disetujui','Rencana awal'),('Ana','Menulis / memeriksa','Memeriksa'),('Beni','Membaca / menata','Membaca'),('Cici','Menata','Menata'),('Danu','Memeriksa','Menulis')],'Initial Ana and Danu need swap, Beni/Cici correct.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='238',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='238',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1500,1800),'white')
for i,name in enumerate(files):
 im=Image.open(out/name);im.thumbnail((490,350));sheet.paste(im,((i%3)*500,(i//3)*360))
sheet.save('/tmp/panc238-contact.png')
print(len(files))
