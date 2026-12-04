from core import *
from PIL import Image,ImageDraw,ImageFont
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n):return ImageFont.truetype(FONT,n)
def canvas(title):
 im=Image.new('RGB',(1100,700),'#f8fafc');d=ImageDraw.Draw(im);d.text((40,28),title,font=font(29),fill='#0f172a');return im,d
def node(d,xy,label,color='#1d4ed8'):
 x,y=xy;d.ellipse((x-26,y-26,x+26,y+26),fill=color);box=d.textbbox((0,0),label,font=font(23));d.text((x-(box[2]-box[0])/2,y-15),label,font=font(23),fill='white')
im,d=canvas('Model rute robot pustaka — jalur dua arah')
pos={'S':(130,350),'A':(500,180),'B':(500,510),'T':(950,350)}
for a,b,w in [('S','A',4),('S','B',2),('A','B',1),('A','T',3),('B','T',8)]:
 x,y=pos[a];u,v=pos[b];d.line((x,y,u,v),fill='#64748b',width=5);cx=(x+u)//2;cy=(y+v)//2;d.rounded_rectangle((cx-21,cy-20,cx+21,cy+20),radius=8,fill='white');d.text((cx-9,cy-17),str(w),font=font(24),fill='#0f172a')
for k,xy in pos.items():node(d,xy,k)
d.text((45,620),'Angka pada jalur = biaya; tidak ada jalur lain.',font=font(23),fill='#334155');im.save(HERE/'images'/'rute-pustaka.png')
im,d=canvas('Alur data antarmodul')
labels=[('baca','daftar teks'),('ubah','daftar bilangan'),('jumlah','bilangan'),('format','teks laporan')]
for i,(name,out) in enumerate(labels):
 x=40+i*270;d.rounded_rectangle((x,230,x+205,350),radius=18,fill='#e0e7ff',outline='#4338ca',width=3);d.text((x+25,265),name,font=font(28),fill='#312e81');d.text((x,390),out,font=font(19),fill='#334155')
 if i<3:
  d.line((x+208,290,x+260,290),fill='#475569',width=4);d.polygon([(x+262,290),(x+246,281),(x+246,299)],fill='#475569')
d.text((45,510),'Alur normal hanya diteruskan jika ubah berhasil.',font=font(24),fill='#334155');d.text((45,555),'Status gagal harus ditangani sebelum jumlah dipanggil.',font=font(23),fill='#334155');im.save(HERE/'images'/'alur-modul.png')
# Add image once to stimulus; all four associated questions remain self-contained.
for subject,marker,name in [('informatika','@ rute|','rute-pustaka.png'),('koding-dan-kecerdasan-artifisial','@ urutanmodul|','alur-modul.png')]:
 p=draft_path(subject,1);lines=p.read_text().splitlines();found=False
 for i,l in enumerate(lines):
  if l.startswith(marker):
   assert '[GAMBAR:'not in l;lines[i]=l+'\\n[GAMBAR: '+name+']';found=True
 assert found;p.write_text('\n'.join(lines)+'\n')
print('Created 2 original diagrams; added to 8 self-contained questions')
