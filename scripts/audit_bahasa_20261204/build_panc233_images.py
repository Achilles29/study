"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-233';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/pendidikan-pancasila/01-pancasila-dalam-tindakan-sehari-hari'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'panc3-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-panc3-tindakan-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
note(10,'Kesepakatan penggunaan pensil warna','Pemakai: 5 anak\n\nUrutan pemakai: __________\nLama satu giliran: __________','Kartu lima anak, dua kolom kosong urutan dan lama.',warm)
table(30,'Daftar pembagian bahan',[('Nama','Tanda selesai'),('Rina','✓'),('Nala','✓'),('Beni','✓'),('Tia','✓'),('Dito','✓')],'Kelima nama ditandai selesai, Dito termasuk.')
im,d=base('Waktu yang tersedia',480,1200)
x0=260;dx=170
for i in range(6):
 x=x0+dx*i;label(d,x,100,f'08.{i*5:02}',24);d.line((x,132,x,425),fill='#c1d0d8',width=3)
for i,(name,a,b,c) in enumerate([('Rina',0,3,blue),('Nala',2,5,warm),('Beni',0,5,green)]):
 y=188+i*100;label(d,125,y,name,31);rr(d,(x0+dx*a,y-27,x0+dx*b,y+27),c)
save(61,im,'Rina08.00–08.15 Nala08.10–08.25 Beni08.00–08.25.')
im,d=base('Alur membuat papan karya',510,1320)
for x,y,w,t,c in [(35,187,270,'Persiapan\n2 menit',blue),(495,90,310,'Menulis\n3 menit',warm),(495,310,310,'Menggambar\n4 menit',green),(1010,187,270,'Pemasangan\n2 menit',blue)]:
 rr(d,(x,y,x+w,y+128),c);label(d,x+w/2,y+64,t,33)
def arrow(a,b):
 d.line((*a,*b),fill=ink,width=5)
 ang=math.atan2(b[1]-a[1],b[0]-a[0]);d.polygon([b,(b[0]-18*math.cos(ang-.45),b[1]-18*math.sin(ang-.45)),(b[0]-18*math.cos(ang+.45),b[1]-18*math.sin(ang+.45))],fill=ink)
for a,b in [((305,251),(495,154)),((305,251),(495,374)),((805,154),(1010,251)),((805,374),(1010,251))]:arrow(a,b)
save(68,im,'Persiapan2 lalu menulis3/menggambar4 paralel kemudian pemasangan2.')
table(70,'Papan lima paket — catatan awal',[('Penerima','Status'),('Rina','Diterima'),('Nala','Diterima'),('Beni','Diterima'),('Tia','Belum diserahkan'),('Dito','Belum diserahkan')],'Tiga diterima, dua belum.')
table(71,'Kebutuhan dan alat yang diterima',[('Nama','Butuh','Diterima'),('Rina','Kuas','Pensil'),('Nala','Kuas','Pensil'),('Beni','Pensil','Kuas'),('Tia','Pensil','Kuas')],'Empat salah jenis.')
table(77,'Jumlah lembar yang sudah diterima',[('Nama','Lembar'),('Rina','2'),('Nala','1'),('Beni','1'),('Tia','1'),('Dito','0')],'Distribusi 2,1,1,1,0.')
table(87,'Isi kotak pensil',[('Kotak','Berfungsi','Rusak'),('A','6','0'),('B','2','4')],'A6 berfungsi, B2 berfungsi dan4 rusak.')
table(92,'Catatan kartu pemilihan permainan',[('Kelompok','Hadir','Terpakai','Kosong'),('A','3','0','2'),('B','5','2','1')],'A3 hadir0 terpakai2 kosong; B5 hadir2 terpakai1 kosong.')
table(93,'Daftar paket perlengkapan',[('Paket','Buku','Pensil','Kupon'),('P','2','1','15'),('Q','1','2','15'),('R','4','4','70')],'P 2,1,15; Q 1,2,15; R 4,4,70.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='233',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='233',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,1900),'white')
for i,name in enumerate(files):
 im=Image.open(out/name);im.thumbnail((590,370));sheet.paste(im,((i%2)*600,(i//2)*380))
sheet.save('/tmp/panc233-contact.png')
print(len(files))
