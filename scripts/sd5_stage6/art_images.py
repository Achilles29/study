"""Original vector-like PNG diagrams generated in code, with no borrowed artwork."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
HERE=Path(__file__).resolve().parent;OUT=HERE/'images'
LINKS={1:(1,'acuan-cangkir.png'),2:(1,'tiang-sebanding.png'),3:(1,'nilai-label.png'),4:(4,'pola-awal.png'),5:(2,'draf-arah.png'),6:(2,'susunan-kubus.png'),7:(2,'identitas-karya.png'),8:(1,'dua-ulasan.png')}
INK='#17374c';BLUE='#296987';FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
font=lambda size:ImageFont.truetype(FONT,size)
def base(title,h=500):
 im=Image.new('RGB',(1200,h),'#f3f7fa');d=ImageDraw.Draw(im);d.text((26,20),title,font=font(28),fill=INK);d.text((26,h-30),'Ilustrasi Project Pintar — gunakan bersama konteks dan legenda soal.',font=font(18),fill=INK);return im,d
def box(d,rect,fill='white'):d.rounded_rectangle(rect,radius=12,fill=fill,outline=BLUE,width=2)
def make():
 OUT.mkdir(exist_ok=True)
 im,d=base('Acuan pandangan awal — cangkir buram di depan kotak')
 d.rectangle((400,125,850,345),fill='#c6d9e5',outline=INK,width=4);d.text((680,155),'Kotak',font=font(25),fill=INK)
 d.ellipse((620,225,755,345),fill='white',outline=INK,width=9);d.ellipse((646,245,734,324),fill='#c6d9e5',outline=INK,width=4)
 d.rounded_rectangle((300,215,665,390),radius=42,fill='#eab67a',outline=INK,width=4);d.ellipse((300,195,665,255),fill='#f4d4ae',outline=INK,width=4)
 d.text((395,292),'Cangkir',font=font(26),fill=INK);d.text((798,265),'Gagang di kanan',font=font(22),fill=INK);d.line((785,295,755,295),fill=INK,width=2)
 d.text((40,428),'Garis kotak tertutup badan cangkir; gambar menunjukkan acuan, bukan sketsa yang salah.',font=font(22),fill=INK);im.save(OUT/LINKS[1][1])
 im,d=base('Pembanding ukuran tampak — tiga tiang asli sama tinggi',h=580)
 for i,(h,label)in enumerate([(240,'P: dekat'),(165,'Q: tengah'),(110,'R: jauh')]):
  x=30+i*390;box(d,(x,90,x+365,425));cx=x+182;w=int(h/3)
  d.rectangle((cx-w/2,385-h,cx+w/2,385),fill='#d79858',outline=INK,width=3);d.text((cx,113),label,font=font(24),anchor='mm',fill=INK)
 d.text((32,454),'Tiap panel membandingkan satu tiang pada jarak berbeda.',font=font(23),fill=INK)
 d.text((32,486),'Ini bukan satu denah atau lanskap; lihat urutan jarak pada konteks.',font=font(22),fill=INK);im.save(OUT/LINKS[2][1])
 im,d=base('Dua label pada dasar putih — teks dan ukuran sama')
 for x,label,color in [(30,'P','#c5c5c5'),(625,'Q','#333333')]:
  box(d,(x,110,x+540,380));d.text((x+25,135),label,font=font(28),fill=INK);d.text((x+270,250),'PAMERAN KARYA',font=font(38),anchor='mm',fill=color)
 d.text((35,422),'Draf P lebih muda; draf Q lebih gelap. Gunakan hasil uji pada keterangan soal.',font=font(23),fill=INK);im.save(OUT/LINKS[3][1])
 im,d=base('Pola latihan awal — sebelum dua tahap perubahan')
 cx,cy=410,260;d.line((170,cy,650,cy),fill='#91a9bb',width=2);d.line((cx,105,cx,410),fill='#91a9bb',width=2)
 d.ellipse((250,229,350,291),fill='#90bf91',outline=INK,width=3);d.line((264,270,338,244),fill=INK,width=2);d.text((300,320),'Daun di kiri',font=font(23),anchor='mm',fill=INK)
 d.ellipse((cx-13,132,cx+13,158),fill=INK);d.text((445,132),'Titik di atas',font=font(23),fill=INK);d.ellipse((cx-6,cy-6,cx+6,cy+6),fill=INK);d.text((425,272),'Pusat',font=font(22),fill=INK)
 d.text((700,170),'Tahap 1: cermin kiri–kanan',font=font(25),fill=INK);d.text((700,222),'Tahap 2: putar setengah',font=font(25),fill=INK);d.text((700,262),'putaran pada pusat sama',font=font(24),fill=INK)
 d.text((35,430),'Skema rekaan untuk latihan; bukan reproduksi motif pakem.',font=font(23),fill=INK);im.save(OUT/LINKS[4][1])
 im,d=base('Draf penunjuk yang belum dikoreksi — ruang nyata di kanan')
 box(d,(45,115,1155,390))
 # The draft deliberately points LEFT, matching the textual error case.
 d.polygon([(470,215),(265,215),(265,165),(150,250),(265,335),(265,285),(470,285)],fill=BLUE)
 d.text((750,213),'RUANG PAMER',font=font(40),anchor='mm',fill=INK);d.text((750,290),'ruang di kanan',font=font(25),anchor='mm',fill=INK)
 d.text((38,430),'Panah draf bertentangan dengan teks; tentukan revisinya dari konteks.',font=font(23),fill=INK);im.save(OUT/LINKS[5][1])
 im,d=base('Tampak depan model — hanya satu kubus ke belakang')
 size=78;left=210;floor=380
 for col,height in enumerate([1,2,3]):
  for row in range(height):
   x=left+col*size;y=floor-(row+1)*size;d.rectangle((x,y,x+size,y+size),fill=['#b9d6e8','#90b9ce','#68a0b9'][col],outline=INK,width=3)
  d.text((left+col*size+size/2,410),str(height),font=font(26),anchor='mm',fill=INK)
 d.text((620,175),'Tinggi kolom: 1, 2, 3 kubus',font=font(27),fill=INK);d.text((620,230),'Setiap kolom penuh dari alas.',font=font(25),fill=INK);d.text((620,280),'Tidak ada baris tambahan',font=font(25),fill=INK);d.text((620,320),'atau kubus lain tersembunyi.',font=font(25),fill=INK);im.save(OUT/LINKS[6][1])
 im,d=base('Daftar induk terkonfirmasi — cocokkan dengan label terpasang')
 for x,number,name,material in [(30,'12','Lani','Kolase kertas'),(625,'21','Bima','Arang')]:
  box(d,(x,110,x+540,390));d.text((x+30,140),'Karya '+number,font=font(30),fill=BLUE);d.text((x+30,205),'Judul: Pulang',font=font(27),fill=INK);d.text((x+30,255),'Pembuat: '+name,font=font(27),fill=INK);d.text((x+30,305),'Bahan/teknik: '+material,font=font(25),fill=INK)
 d.text((38,431),'Kedua judul sama; nomor, pembuat dan bahan membedakan identitasnya.',font=font(23),fill=INK);im.save(OUT/LINKS[7][1])
 im,d=base('Dua sketsa — perbandingan dan pemisahan batas dinilai terpisah',h=560)
 for x,label,wide,stroke in [(30,'P',130,'#c0c7ca'),(625,'Q',205,INK)]:
  box(d,(x,80,x+540,455),'#d6dcdf');cx=x+270
  d.polygon([(cx-65,145),(cx+65,145),(cx+wide,355),(cx+wide-10,385),(cx-wide+10,385),(cx-wide,355)],fill='#cbd2d6',outline=stroke,width=5)
  d.text((x+25,98),label,font=font(28),fill=INK)
 d.text((45,480),'P: perbandingan sesuai, batas lemah.',font=font(22),fill=INK);d.text((640,480),'Q: batas jelas, badan terlalu lebar.',font=font(22),fill=INK);im.save(OUT/LINKS[8][1])
def decorate(n,items):
 case,name=LINKS[n];q=next(it for it in items if'existing'not in it and it['difficulty']=='sulit'and it['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}
if __name__=='__main__':make()
