"""Code-native diagrams with labels tied to explicit question data."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,math
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1];OUT=HERE/'images'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
F=lambda n:ImageFont.truetype(FONT,n)
def canvas(title,w=1000,h=540):
 im=Image.new('RGB',(w,h),'#fbfcff');d=ImageDraw.Draw(im)
 d.text((35,25),title,font=F(31),fill='#16364e');return im,d
def save(im,name):OUT.mkdir(exist_ok=True);im.save(OUT/name)
def box(d,xy,text,fill='#e4effb'):
 d.rounded_rectangle(xy,radius=12,fill=fill,outline='#446680',width=2)
 x,y,x2,y2=xy
 lines=text.split('\n')
 for i,line in enumerate(lines):d.text(((x+x2)/2,(y+y2)/2+(i-(len(lines)-1)/2)*32),line,anchor='mm',font=F(23),fill='#16364e')
def arrow(d,a,b,color='#3e6d8b'):
 d.line((*a,*b),fill=color,width=4);ang=math.atan2(b[1]-a[1],b[0]-a[0]);s=13
 d.polygon([b,(b[0]-s*math.cos(ang-.45),b[1]-s*math.sin(ang-.45)),(b[0]-s*math.cos(ang+.45),b[1]-s*math.sin(ang+.45))],fill=color)
def make():
 im,d=canvas('Bilangan 34.625 — nilai tempat')
 for i,(label,value)in enumerate(zip(['Puluh ribu','Ribu','Ratus','Puluh','Satuan'],['3','4','6','2','5'])):
  box(d,(35+i*190,155,215+i*190,350),label+'\n'+value,fill='#fff1c9'if i==1 else'#e4effb')
 save(im,'nilai-tempat.png')
 im,d=canvas('Dua lampu mulai bersama pada detik 0')
 for y,step,label in [(185,6,'Merah: tiap 6 detik'),(340,8,'Biru: tiap 8 detik')]:
  d.text((45,y-65),label,font=F(24),fill='#16364e');d.line((90,y,920,y),fill='#63869b',width=3)
  for n in range(0,25,step):
   x=90+n/24*830;d.ellipse((x-8,y-8,x+8,y+8),fill='#224f78');d.text((x,y+30),str(n),anchor='mm',font=F(22),fill='#16364e')
 save(im,'dua-lampu.png')
 im,d=canvas('Bahan untuk paket identik')
 box(d,(80,160,470,370),'24 pensil',fill='#fff1c9');box(d,(530,160,920,370),'36 penghapus')
 d.text((500,445),'Semua barang digunakan, tanpa sisa.',anchor='mm',font=F(25),fill='#16364e');save(im,'bahan-paket.png')
 im,d=canvas('Dua potong pita, setiap batang mewakili 1 meter')
 for y,num,label in [(180,1,'Pita pertama: 1/8 m'),(340,2,'Pita kedua: 2/8 m')]:
  d.text((60,y-50),label,font=F(24),fill='#16364e')
  for i in range(8):d.rectangle((60+i*105,y,165+i*105,y+70),fill='#75b3c9'if i<num else'white',outline='#34566c',width=2)
 save(im,'dua-pita.png')
 im,d=canvas('Harga dan potongan')
 box(d,(230,135,770,400),'Tas\nHarga awal Rp40.000\nDiskon 15%',fill='#fff1c9');save(im,'diskon-tas.png')
 im,d=canvas('Persegi panjang ABCD dan segitiga DPQ')
 pts={'A':(190,410),'B':(790,410),'C':(790,110),'D':(190,110),'P':(490,410),'Q':(790,310)}
 d.polygon([pts[k]for k in 'ABCD'],fill='white',outline='#365a75',width=4)
 d.polygon([pts[k]for k in 'DPQ'],fill='#badbeb',outline='#365a75',width=3)
 for name,(x,y)in pts.items():d.ellipse((x-5,y-5,x+5,y+5),fill='#16364e');d.text((x+(-25 if name in'AD'else 20),y+(22 if name in'ABP'else-22)),name,anchor='mm',font=F(24),fill='#16364e')
 d.text((490,465),'AB = 18 cm; P titik tengah AB',anchor='mm',font=F(22),fill='#16364e')
 d.text((490,505),'BC = 12 cm; BQ = 1/3 BC',anchor='mm',font=F(22),fill='#16364e');save(im,'segitiga-dpq.png')
 im,d=canvas('Piktogram peminjaman hari Rabu')
 for i in range(5):
  x=85+i*175;d.rounded_rectangle((x,160,x+115,305),radius=8,fill='#b9dbe9',outline='#345a72',width=3);d.line((x+18,160,x+18,305),fill='#345a72',width=3)
 d.text((500,410),'1 lambang buku = 2 buku',anchor='mm',font=F(27),fill='#16364e');save(im,'piktogram.png')
 im,d=canvas('Dua kelompok kecambah — tiga ulangan per perlakuan')
 for i in range(6):
  x=70+i*150;d.polygon([(x,250),(x+100,250),(x+82,355),(x+18,355)],fill='#dcb996',outline='#695448');d.line((x+50,250,x+50,180),fill='#467c50',width=5);d.ellipse((x+49,175,x+90,200),fill='#6da76e')
 d.text((290,415),'20 mL air per hari',anchor='mm',font=F(25),fill='#16364e');d.text((740,415),'40 mL air per hari',anchor='mm',font=F(25),fill='#16364e');save(im,'uji-kecambah.png')
 im,d=canvas('Urutan pada bagan pencernaan')
 for i,(label,desc)in enumerate([('P','mulut'),('Q','saluran'),('R','pengadukan'),('S','penyerapan'),('T','sisa')]):
  x=30+i*195;box(d,(x,190,x+160,340),label+'\n'+desc)
  if i<4:arrow(d,(x+162,265),(x+191,265))
 d.text((500,435),'Panah menunjukkan perjalanan bahan dalam saluran.',anchor='mm',font=F(23),fill='#16364e');save(im,'saluran-pencernaan.png')
 im,d=canvas('Hubungan makan di kebun',h=620)
 nodes={'Rumput':(130,300),'Belalang':(365,160),'Tikus':(365,435),'Katak':(620,150),'Burung':(620,320),'Ular':(850,435)}
 edges=[('Rumput','Belalang'),('Rumput','Tikus'),('Belalang','Katak'),('Belalang','Burung'),('Katak','Ular'),('Tikus','Ular')]
 for a,b in edges:
  ax,ay=nodes[a];bx,by=nodes[b];dx,dy=bx-ax,by-ay
  t=min(80/abs(dx)if dx else float('inf'),42/abs(dy)if dy else float('inf'))
  arrow(d,(ax+t*dx,ay+t*dy),(bx-t*dx,by-t*dy))
 for text,(x,y)in nodes.items():box(d,(x-76,y-38,x+76,y+38),text)
 d.text((500,555),'Panah: sumber makanan menuju pemakan',anchor='mm',font=F(24),fill='#16364e');save(im,'jejaring-kebun.png')
 im,d=canvas('Sumber kecil, benda, dan layar')
 source=(120,340);top=(320,290);screen_top=(720,190)
 d.ellipse((108,328,132,352),fill='#eab955');d.text((120,390),'Sumber',anchor='mm',font=F(23),fill='#16364e')
 d.line((320,290,320,340),fill='#275a78',width=12);d.text((340,270),'4 cm',font=F(23),fill='#16364e')
 d.line((720,115,720,350),fill='#879bad',width=7);d.line((720,190,720,340),fill='#243b50',width=12);d.text((750,265),'?',font=F(28),fill='#16364e')
 d.line((*source,*screen_top),fill='#cf9f35',width=3);d.line((120,340,720,340),fill='#cf9f35',width=3)
 d.text((215,435),'20 cm',anchor='mm',font=F(23),fill='#16364e');d.text((430,480),'Sumber ke layar: 60 cm',anchor='mm',font=F(25),fill='#16364e');save(im,'bayangan.png')
 im,d=canvas('Neraca air kolam pada latihan')
 box(d,(360,220,640,370),'Awal: 100\nsatuan volume')
 box(d,(60,110,310,210),'Hujan masuk: 30');arrow(d,(310,180),(360,250))
 for y,label in [(90,'Menguap: 20'),(260,'Mengalir: 15'),(430,'Meresap: 5')]:box(d,(710,y,965,y+85),label);arrow(d,(640,290),(705,y+42))
 save(im,'neraca-air.png')
 im,d=canvas('Pulau utama Indonesia — ikhtisar letak',w=1400,h=620)
 d.rectangle((20,95,1380,500),fill='#e5f1f8')
 data=json.loads((ROOT/'scripts/sd4_bank/indonesia-map-source.geojson').read_text())
 def xy(lon,lat):return(35+(lon-94)/49*1320,105+(7-lat)/20*390)
 for feature in data['features']:
  g=feature['geometry'];polys=g['coordinates']if g['type']=='MultiPolygon'else[g['coordinates']]
  for rings in polys:
   d.polygon([xy(*pt)for pt in rings[0]],fill='#69a4b6'if feature['properties']['ADMIN']=='Indonesia'else'#cbd0d7',outline='#52768a')
 d.rectangle((0,0,1400,95),fill='#fbfcff');d.text((35,25),'Pulau utama Indonesia — ikhtisar letak',font=F(31),fill='#16364e')
 for name,lon,lat in [('Sumatra',101,-.1),('Jawa',110,-7.8),('Kalimantan',114,.2),('Sulawesi',122.5,-2.3),('Papua',137,-4)]:d.text(xy(lon,lat),name,anchor='mm',font=F(25),fill='#16364e',stroke_width=3,stroke_fill='white')
 arrow(d,(1310,180),(1310,120));d.text((1310,100),'U',anchor='mm',font=F(24),fill='#16364e')
 d.rectangle((0,500,1400,620),fill='#fbfcff')
 d.text((35,525),'Biru: daratan Indonesia; abu-abu: daratan negara lain.',font=F(22),fill='#16364e')
 d.text((35,570),'Sumber geometri: Natural Earth 1:110m, domain publik. Bukan peta batas rinci.',font=F(20),fill='#496376');save(im,'pulau-indonesia.png')
 im,d=canvas('Beberapa tonggak perjalanan kebangsaan')
 for i,(year,text)in enumerate([('1908','Budi Utomo'),('1928','Sumpah Pemuda'),('1945','Proklamasi')]):
  x=45+i*325;box(d,(x,180,x+270,365),year+'\n'+text)
  if i<2:arrow(d,(x+275,275),(x+315,275))
 d.text((500,445),'Garis waktu memilih tonggak, bukan seluruh peristiwa.',anchor='mm',font=F(24),fill='#16364e');save(im,'garis-waktu.png')
 im,d=canvas('Masukan untuk satu kue lengkap')
 for i,(stock,need)in enumerate([('48 porsi tepung','2 porsi per kue'),('18 telur','1 telur per kue'),('20 kemasan','1 kemasan per kue')]):
  x=40+i*320;box(d,(x,175,x+285,360),stock+'\n'+need)
 d.text((500,445),'Resep dan kemasan harus dipenuhi untuk setiap kue.',anchor='mm',font=F(24),fill='#16364e');save(im,'masukan-kue.png')
 im,d=canvas('Pemeriksaan sepuluh label',h=570)
 d.text((380,95),'Banyak label',font=F(20),fill='#16364e')
 for y,label,value in [(160,'Terbaca: 2 pengamat',7),(285,'Terbaca: 1 pengamat',2),(410,'Terbaca: 0 pengamat',1)]:
  d.text((40,y-30),label,font=F(22),fill='#16364e');d.rectangle((380,y-35,380+value*70,y+20),fill='#73a9c5');d.text((400+value*70,y-8),str(value),font=F(24),fill='#16364e')
 save(im,'hasil-label.png')
 im,d=canvas('Pulang',w=1100,h=570)
 lines=['Di ambang pintu, bau nasi menyapa','Tas kulepas, debu jalan ikut rebah','Dari dapur terdengar namaku','Sore yang panjang akhirnya punya rumah']
 for i,line in enumerate(lines):d.text((60,155+i*78),line,font=F(31),fill='#25415a')
 save(im,'puisi-pulang.png')
 im,d=canvas('Draf pengumuman — untuk disunting')
 lines=['Teman teman, kegiatan bertukar buku','di laksanakan besok di perpustakaan.','Bawa buku yang masih layak baca.','Kegiatan mulai jam sembilan.','Hubungi Rani jika ada pertanyaan.']
 for i,line in enumerate(lines):d.text((65,140+i*65),line,font=F(30),fill='#25415a')
 save(im,'draf-pengumuman.png')
LINKS={
 ('matematika',1):('Pada bilangan 34.625','nilai-tempat.png'),
 ('matematika',2):('Lampu merah menyala setiap 6 detik','dua-lampu.png'),
 ('matematika',3):('24 pensil dan 36 penghapus','bahan-paket.png'),
 ('matematika',4):('Dua potong pita panjangnya 1/8 m dan 2/8 m','dua-pita.png'),
 ('matematika',5):('Harga sebuah tas Rp40.000 mendapat diskon 15%','diskon-tas.png'),
 ('matematika',6):('AB = 18 cm dan BC = 12 cm','segitiga-dpq.png'),
 ('matematika',8):('satu lambang buku mewakili 2 buku','piktogram.png'),
 ('ipas',1):('enam pot sejenis','uji-kecambah.png'),
 ('ipas',2):('urutan kotak adalah P','saluran-pencernaan.png'),
 ('ipas',3):('Dalam jejaring kebun yang diamati','jejaring-kebun.png'),
 ('ipas',4):('Benda setinggi 4 cm berada 20 cm','bayangan.png'),
 ('ipas',5):('kolam mempunyai 100 satuan volume','neraca-air.png'),
 ('ipas',6):('Sebuah peta sederhana Indonesia ditampilkan','pulau-indonesia.png'),
 ('ipas',7):('Kelas menyusun tiga kartu tonggak','garis-waktu.png'),
 ('ipas',8):('Tersedia 48 porsi tepung','masukan-kue.png'),
 ('bahasa-indonesia',4):('Kelompok memeriksa sepuluh label buku','hasil-label.png'),
 ('bahasa-indonesia',7):('Puisi “Pulang”','puisi-pulang.png'),
 ('bahasa-indonesia',8):('Draf pengumuman kelas:','draf-pengumuman.png'),
}
def decorate(m):
 entry=LINKS.get((m.subject,m.n))
 if entry:
  needle,name=entry;matches=[q for q in m.items if needle in q['prompt']];assert matches,(m.subject,m.n,needle)
  q=matches[0];q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}
 return m
if __name__=='__main__':make()
