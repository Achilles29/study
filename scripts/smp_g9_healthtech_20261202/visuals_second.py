from core import *
from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n):return ImageFont.truetype(F,n)
def base(title):
 im=Image.new('RGB',(1100,750),'#f8fafc');d=ImageDraw.Draw(im);d.text((40,25),title,font=font(28),fill='#0f172a');return im,d
im,d=base('Peminjaman buku — nol berbeda dari belum tercatat')
left,right,top,bottom=115,1020,125,570
for v in [0,5,10,15,20]:
 y=bottom-v*20;d.line((left,y,right,y),fill='#cbd5e1',width=2);d.text((55,y-14),str(v),font=font(21),fill='#475569')
for x,name,value in [(235,'Senin',12),(450,'Selasa',18),(665,'Rabu',0),(880,'Kamis',None)]:
 if value is None:
  d.rounded_rectangle((x-80,290,x+80,390),radius=12,fill='#fef3c7',outline='#a16207',width=2);d.text((x-65,305),'Belum',font=font(23),fill='#713f12');d.text((x-65,340),'tercatat',font=font(23),fill='#713f12')
 elif value:
  y=bottom-value*20;d.rectangle((x-55,y,x+55,bottom),fill='#2563eb');d.text((x-15,y-35),str(value),font=font(23),fill='#0f172a')
 else:d.ellipse((x-8,bottom-8,x+8,bottom+8),fill='#2563eb');d.text((x-8,bottom-40),'0',font=font(23),fill='#0f172a')
 d.text((x-45,590),name,font=font(22),fill='#334155')
d.text((40,665),'Satuan: transaksi per hari. Rabu nol terverifikasi; Kamis belum diketahui.',font=font(22),fill='#334155');im.save(HERE/'images'/'peminjaman-nol-hilang.png')
im,d=base('Latihan bulu tangkis — baca ruang sebelum memilih arah')
d.rectangle((250,120,850,630),fill='#dcfce7',outline='#15803d',width=4);d.line((250,390,850,390),fill='#64748b',width=6)
d.text((875,375),'net',font=font(22),fill='#475569');d.text((395,145),'Ruang belakang terbuka',font=font(22),fill='#166534')
d.ellipse((515,290,565,340),fill='#dc2626');d.text((580,300),'Lawan dekat depan',font=font(22),fill='#7f1d1d')
d.ellipse((515,485,565,535),fill='#1d4ed8');d.text((580,500),'Raka',font=font(23),fill='#1e3a8a')
d.text((40,680),'Sketsa situasi latihan; bukan ukuran resmi lapangan atau lintasan bola.',font=font(22),fill='#334155');im.save(HERE/'images'/'ruang-bulu-tangkis.png')
im,d=base('Jendela dua elemen — posisi mulai 1')
vals=[2,5,1,4,3]
for i,value in enumerate(vals):
 x=140+i*180;d.rounded_rectangle((x,210,x+115,315),radius=12,fill='#e0e7ff',outline='#4338ca',width=3);d.text((x+44,240),str(value),font=font(30),fill='#312e81');d.text((x+15,165),'posisi '+str(i+1),font=font(20),fill='#475569')
for i in range(4):
 y=380+i*58;x=140+i*180;d.line((x,y,x+295,y),fill='#0f766e',width=4);d.line((x,y-12,x,y+12),fill='#0f766e',width=4);d.line((x+295,y-12,x+295,y+12),fill='#0f766e',width=4)
 d.text((35,y-15),'i='+str(i+1),font=font(22),fill='#115e59')
d.text((40,680),'Setiap langkah menjumlahkan dua posisi bertetangga, tanpa kembali ke awal.',font=font(22),fill='#334155');im.save(HERE/'images'/'jendela-dua-data.png')
for s,marker,name in [('pjok','@ lapangan|','ruang-bulu-tangkis.png'),('informatika','@ pinjam|','peminjaman-nol-hilang.png'),('koding-dan-kecerdasan-artifisial','@ jendela|','jendela-dua-data.png')]:
 p=draft_path(s,2);lines=p.read_text().splitlines();found=False
 for i,l in enumerate(lines):
  if l.startswith(marker):assert '[GAMBAR:'not in l;lines[i]=l+'\\n[GAMBAR: '+name+']';found=True
 assert found;p.write_text('\n'.join(lines)+'\n')
print('Created three original teaching diagrams')
