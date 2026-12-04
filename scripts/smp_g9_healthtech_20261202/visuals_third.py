from core import *
from PIL import Image,ImageDraw,ImageFont
import math
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n):return ImageFont.truetype(FONT,n)
def canvas(title):
 im=Image.new('RGB',(1160,760),'#f8fafc');d=ImageDraw.Draw(im);d.text((35,25),title,font=font(28),fill='#0f172a');return im,d
im,d=canvas('Uji 200 meter — dua bagian sama jauh')
for v in range(0,31,5):
 y=600-v*14;d.line((170,y,1060,y),fill='#cbd5e1',width=2);d.text((105,y-13),str(v),font=font(22),fill='#475569')
for x,t,label in [(390,20,'100 m pertama'),(820,28,'100 m kedua')]:
 y=600-t*14;d.rectangle((x-80,y,x+80,600),fill='#2563eb');d.text((x-55,y-40),str(t)+' detik',font=font(24),fill='#0f172a');d.text((x-95,625),label,font=font(22),fill='#334155')
d.text((35,95),'Sumbu tegak: waktu tempuh, dalam detik.',font=font(23),fill='#334155');d.text((35,700),'Jarak tiap bagian 100 meter. Ini hasil satu uji, bukan diagnosis kesehatan.',font=font(22),fill='#334155');im.save(HERE/'images'/'split-lari-200m.png')
im,d=canvas('Hubungan simpul — semua panah hanya satu arah')
pos={'A':(120,360),'B':(410,180),'C':(410,540),'D':(735,220),'E':(735,540),'F':(1040,360)}
for a,b in [('A','B'),('A','C'),('B','D'),('C','D'),('C','E'),('D','F'),('E','F')]:
 x,y=pos[a];u,v=pos[b];dx=u-x;dy=v-y;length=math.hypot(dx,dy);dx/=length;dy/=length;sx=x+35*dx;sy=y+35*dy;tx=u-38*dx;ty=v-38*dy
 d.line((sx,sy,tx,ty),fill='#64748b',width=5);d.polygon([(tx,ty),(tx-19*dx+10*dy,ty-19*dy-10*dx),(tx-19*dx-10*dy,ty-19*dy+10*dx)],fill='#64748b')
for label,(x,y)in pos.items():
 d.ellipse((x-32,y-32,x+32,y+32),fill='#4338ca');d.text((x-11,y-18),label,font=font(28),fill='white')
d.text((35,690),'Gambar menunjukkan jalur yang tersedia, bukan urutan keluaran program.',font=font(22),fill='#334155');im.save(HERE/'images'/'antrean-simpul.png')
im,d=canvas('Cakupan foto daun menurut kondisi dan lingkungan')
for v in range(0,61,10):
 y=580-v*6;d.line((120,y,1080,y),fill='#cbd5e1',width=2);d.text((55,y-14),str(v),font=font(21),fill='#475569')
for x,sehat,rusak,label in [(385,60,20,'Luar ruang'),(835,0,20,'Dalam ruang')]:
 for offset,n,color in [(-65,sehat,'#15803d'),(65,rusak,'#c2410c')]:
  xx=x+offset;y=580-n*6
  if n:d.rectangle((xx-44,y,xx+44,580),fill=color)
  else:d.ellipse((xx-7,573,xx+7,587),fill=color)
  d.text((xx-12,y-33),str(n),font=font(23),fill='#0f172a')
 d.text((x-70,610),label,font=font(23),fill='#334155')
d.text((35,95),'Sumbu tegak: banyak foto dari daun berbeda.',font=font(23),fill='#334155');d.rectangle((40,695,65,720),fill='#15803d');d.text((80,690),'Sehat',font=font(23),fill='#334155');d.rectangle((270,695,295,720),fill='#c2410c');d.text((310,690),'Rusak',font=font(23),fill='#334155');im.save(HERE/'images'/'cakupan-dataset-daun.png')
for s,marker,name in [('pjok','@ belahan|','split-lari-200m.png'),('informatika','@ antrean|','antrean-simpul.png'),('koding-dan-kecerdasan-artifisial','@ lingkungan|','cakupan-dataset-daun.png')]:
 p=draft_path(s,3);assert not(destination(s,3)/'import-receipt.json').exists();lines=p.read_text().splitlines();found=False
 for i,l in enumerate(lines):
  if l.startswith(marker):assert '[GAMBAR:'not in l;lines[i]=l+'\\n[GAMBAR: '+name+']';found=True
 assert found;p.write_text('\n'.join(lines)+'\n')
print('Created three original diagrams, eighteen question references')
