"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-248';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/ipas/08-kegiatan-ekonomi-dan-lingkungan-setempat'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'ipas3-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-ipas3-ekonomi-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
im,d=base('Belanja pada kartu latihan',530)
rr(d,(130,135,465,375),blue,20);d.line((164,147,164,358),fill=ink,width=5)
label(d,300,212,'Buku tulis',33);label(d,300,293,'Rp 4.000',35)
rr(d,(620,145,985,365),warm,25);label(d,802,197,'KARTU NILAI',27);label(d,802,278,'Rp 5.000',41)
label(d,550,450,'Kartu latihan, bukan uang sungguhan.',27)
save(8,im,'Book price Rp4000, clearly fictional value card Rp5000.')
im,d=base('Bahan dan barang jadi',500)
for i,c in enumerate(['#a7c6d9','#d9ae72','#94b88a']):
 x=140+i*97
 d.rounded_rectangle((x,180,x+83,328),radius=21,fill=c,outline=ink,width=3)
 for y in range(195,320,16):d.line((x+10,y,x+73,y),fill='#718391',width=2)
d.rectangle((676,135,962,340),fill='#f3dfb5',outline=ink,width=4)
for x in range(689,956,23):d.line((x,137,x,338),fill='#aa6f57',width=8)
for y in range(150,335,26):d.line((678,y,960,y),fill='#5c92a5',width=7)
d.line((490,236,630,236),fill=ink,width=5);d.polygon([(630,236),(608,223),(608,249)],fill=ink)
label(d,290,400,'Benang',31);label(d,818,400,'Kain tenun',31)
save(26,im,'Conceptual yarn spools then woven cloth; no real process setup.')
table(61,'Harga perlengkapan pada latihan',[('Pilihan','Buku','Pensil','Harga'),('Paket P','2','1','Rp 7.000'),('Buku satuan','1','0','Rp 3.000'),('Pensil satuan','0','1','Rp 2.000')],'Package2 books,1 pencil Rp7000; unit book3000 pencil2000.',1450,27)
table(68,'Rincian dua pilihan',[('Komponen','P','Q'),('Isi','Rp 8.000','Rp 8.000'),('Kemasan sekali pakai','Rp 2.000','—'),('Jaminan kembali','—','Rp 5.000')],'P item8000+packaging2000; Q item8000+refundable deposit5000.',1350,27)
table(70,'Dua catatan perajin rekaan',[('Kelompok','Keluarga','Catatan perajin'),('P','8','2 orang per keluarga'),('Q','12','12 orang total')],'P8 families×2 each; Q12 people from12 families.',1300,27)
table(92,'Catatan jenis pekerjaan',[('Kelompok','Jenis pekerjaan','Jumlah'),('P','Nelayan','4'),('P','Pedagang','3'),('P','Guru','2'),('Q','Petani','5'),('Q','Pedagang','3'),('Q','Guru','2')],'P4 fishers3 merchants2 teachers, Q5 farmers3 merchants2 teachers.')
table(94,'Dua penawaran paket buku',[('Paket','Isi','Harga','Stok maksimum'),('P','3 buku','Rp 8.000','2 paket'),('Q','2 buku','Rp 5.000','3 paket')],'P3 books Rp8000 max2, Q2 books Rp5000 max3.',1450,27)
table(100,'Persediaan pada latihan koperasi',[('Barang','Jumlah'),('Buku','20'),('Pensil kiriman 1','10'),('Pensil kiriman 2','7'),('Target paket','18 (1 buku + 1 pensil)')],'Books20, pencils10+7, target18 one each.',1400,27)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'ipas3-08.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='248',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='248',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,3*260),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,238));x=(i%3)*400;y=(i//3)*260;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+249,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
