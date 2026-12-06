"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-235';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/pendidikan-pancasila/03-hak-kewajiban-serta-tanggung-jawab'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'panc3-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-panc3-hak-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
table(62,'Kebutuhan membaca',[('Anak','Cetakan besar','Pembacaan suara'),('A','Bisa','Tidak bisa'),('B','Bisa','Bisa'),('C','Tidak bisa','Bisa')],'A print only; B either; C audio only. Price/capacity in stem.')
im,d=base('Buku dengan isi yang sama',620,1260)
for i in range(6):
 x=80+i*193;y=186;big=i<2
 w,h=(158,235) if big else(130,192)
 rr(d,(x,y,x+w,y+h),blue if big else warm,10)
 label(d,x+w/2,y+45,'CERITA',21);label(d,x+w/2,y+h-44,'Aa' if big else 'Aa',42 if big else 22)
label(d,260,474,'2 cetakan besar',29);label(d,850,474,'4 cetakan biasa',29)
label(d,630,558,'Isi bacaan sama',31)
save(63,im,'Two big print and four ordinary print books, same content.')
table(66,'Empat pilihan jadwal tugas',[('Jadwal','Senin\nBuku / Kartu','Selasa\nBuku / Kartu','Rabu\nBuku / Kartu'),('P','Rafi / Lela','Lela / Seno','Seno / Rafi'),('Q','Rafi / Lela','Seno / Rafi','Lela / Rafi'),('R','Rafi / Rafi','Lela / Lela','Seno / Seno'),('S','Rafi / Lela','Rafi / Seno','Seno / Lela')],'P each role exactly once on different days; Q Rafi twice cards; R same person each day; S Rafi twice books Lela twice cards.',1520,26)
table(68,'Catatan kupon kegiatan',[('Peristiwa','Jumlah','Harga / kupon'),('Dana awal','—','60'),('Map dibeli','4','5 per map'),('Spidol dibeli','2','8 per spidol'),('Spidol kembali','1','8 dikembalikan'),('Kupon diserahkan','—','20')],'60 initial, four maps at5, two markers at8, one return8, 20 handed over.',1400,25)
table(75,'Empat kemungkinan tugas',[('Keadaan','Ada rencana','Sudah dilakukan'),('K','Ya','Ya'),('L','Ya','Tidak'),('M','Tidak','Ya'),('N','Tidak','Tidak')],'Four combinations yes/yes yes/no no/yes no/no.')
im,d=base('Jadwal awal penggunaan papan',460,1260)
x0=200;step=50
for i in range(0,21,2):
 x=x0+i*step;label(d,x,115,f'10.{i:02}',19);d.line((x,144,x,330),fill='#c0d0d9',width=2)
for a,b,c,t in [(0,8,blue,'A'),(8,16,warm,'B')]:
 rr(d,(x0+a*step,202,x0+b*step,290),c,9);label(d,x0+(a+b)*step/2,246,t,34)
label(d,630,386,'Pemeriksaan setelah A: 2 menit (belum ditulis pada jadwal).',25)
save(76,im,'Initial A0–8 B8–16 on 20-minute time axis; required inspection2 not scheduled.')
table(79,'Kebutuhan penggunaan meja',[('Anak','Tahap','Durasi'),('Lala','Menggambar di meja','5 menit'),('Lala','Menunggu di baki','≥ 10 menit'),('Lala','Menulis di meja','5 menit'),('Miko','Meja tanpa jeda','15 menit')],'Lala5 desk ≥10 off desk 5 desk; Miko15 consecutive desk.',1320,26)
table(83,'Kebutuhan alat tulis',[('Peserta','Pensil','Alas tulis'),('A','Berfungsi','Belum ada'),('B','Tidak berfungsi','Ada'),('C','Berfungsi','Ada')],'A working pencil no base; B broken pencil base; C both.')
table(84,'Pemeriksaan empat pekerjaan',[('Kode','Keadaan nyata','Isi catatan'),('K','Selesai','Belum'),('L','Baru rencana','Selesai'),('M','Selesai','Selesai'),('N','Belum dimulai','Belum')],'K actual done recorded not; L planned recorded done; M and N correct.')
im,d=base('Waktu pojok belajar tersedia',460,1250)
x0=175;step=50
for i in [0,5,10,12,15,20]:
 x=x0+i*step;label(d,x,112,f'08.{i:02}',25);d.line((x,142,x,340),fill='#b4c9d2',width=3)
rr(d,(x0,188,x0+10*step,280),green,8);rr(d,(x0+12*step,188,x0+20*step,280),green,8)
label(d,x0+5*step,235,'Tersedia',28);label(d,x0+16*step,235,'Tersedia',28)
label(d,x0+11*step,314,'Jeda',21)
label(d,625,390,'Bima baru tersedia mulai 08.05.',27)
save(87,im,'Available0–10,12–20; Bima ready at5.')
table(93,'Kesediaan mengambil peran',[('Nama','Menata','Memeriksa','Melapor'),('Arga','Ya','Ya','Tidak'),('Bella','Tidak','Ya','Ya'),('Citra','Tidak','Tidak','Ya')],'Arga arrange or check, Bella check or report, Citra only report.')
table(99,'Kartu jadwal kegiatan',[('Kode','Kegiatan','Waktu'),('A','Bantuan tugas lama','Sebelum 08.50'),('B','Bacaan bersama','09.00–09.10'),('C','Bantuan tugas lama','09.00–09.15'),('D','Bantuan tugas lama','09.15–09.25')],'A earlier than 08.50, B09.00–09.10, C09.00–09.15, D09.15–09.25.',1250,26)
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='235',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='235',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1500,1440),'white')
for i,name in enumerate(files):
 im=Image.open(out/name);im.thumbnail((490,350));sheet.paste(im,((i%3)*500,(i//3)*360))
sheet.save('/tmp/panc235-contact.png')
print(len(files))
