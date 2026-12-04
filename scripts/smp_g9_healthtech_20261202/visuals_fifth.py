from core import *
from PIL import Image,ImageDraw,ImageFont
import math
for subject in SUBJECTS:assert not(destination(subject,5)/'import-receipt.json').exists(),'Published material is frozen'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n):return ImageFont.truetype(FONT,n)
def canvas(title,size=(1200,800)):
 im=Image.new('RGB',size,'#f8fafc');d=ImageDraw.Draw(im);d.text((35,24),title,font=font(28),fill='#0f172a');return im,d
def arrow(d,pts,color='#64748b'):
 d.line(pts,fill=color,width=5);(x,y),(u,v)=pts[-2:];dx=u-x;dy=v-y;L=math.hypot(dx,dy);dx/=L;dy/=L;d.polygon([(u,v),(u-17*dx+9*dy,v-17*dy-9*dx),(u-17*dx-9*dy,v-17*dy+9*dx)],fill=color)
def box(d,xy,lines,color='#e0e7ff'):
 x,y,w,h=xy;d.rounded_rectangle((x,y,x+w,y+h),radius=18,fill=color,outline='#475569',width=3)
 for i,line in enumerate(lines):
  b=d.textbbox((0,0),line,font=font(23));d.text((x+(w-(b[2]-b[0]))/2,y+20+i*34),line,font=font(23),fill='#0f172a')
im,d=canvas('Keadaan akhir dan awal unsur rangkaian')
box(d,(65,220,280,170),['A selesai','menghadap utara']);box(d,(465,220,280,170),['Penghubung','putar hadap']);box(d,(865,220,280,170),['B dimulai','menghadap timur'])
arrow(d,[(345,300),(465,300)]);arrow(d,[(745,300),(865,300)])
arrow(d,[(205,560),(205,450)],'#1d4ed8');d.text((140,595),'Utara ↑',font=font(26),fill='#1d4ed8');arrow(d,[(945,515),(1060,515)],'#1d4ed8');d.text((925,595),'Timur →',font=font(26),fill='#1d4ed8')
d.text((40,710),'C baru dimulai setelah B selesai dalam posisi seimbang.',font=font(24),fill='#334155');im.save(HERE/'images'/'transisi-hadap-senam.png')
im,d=canvas('Jaringan lokal tetap terhubung; jalur luar terputus')
box(d,(80,170,230,100),['Komputer K1']);box(d,(80,480,230,100),['Komputer K2']);box(d,(460,320,220,105),['Switch W']);box(d,(790,150,260,110),['Server lokal S']);box(d,(790,470,260,110),['Router R']);box(d,(760,650,320,95),['Jaringan luar'])
d.line((310,220,460,365),fill='#475569',width=5);d.line((310,530,460,380),fill='#475569',width=5);d.line((680,350,790,210),fill='#475569',width=5);d.line((680,400,790,520),fill='#475569',width=5)
d.line((920,580,920,650),fill='#94a3b8',width=4);d.line((899,600,941,636),fill='#dc2626',width=6);d.line((941,600,899,636),fill='#dc2626',width=6);d.text((960,595),'putus',font=font(22),fill='#b91c1c')
d.text((40,90),'S menyediakan layanan berkas tanpa memerlukan jaringan luar.',font=font(24),fill='#334155');im.save(HERE/'images'/'jaringan-lokal-berkas.png')
im,d=canvas('Hasil 100 contoh — positif berarti perlu diperiksa')
for v in range(0,81,10):
 y=590-v*5.5;d.line((120,y,1120,y),fill='#cbd5e1',width=2);d.text((60,y-14),str(v),font=font(21),fill='#475569')
for x,label,v,color in [(250,'TP',18,'#15803d'),(490,'FN',2,'#be123c'),(730,'FP',6,'#c2410c'),(970,'TN',74,'#0369a1')]:
 y=590-v*5.5;d.rectangle((x-58,y,x+58,590),fill=color);d.text((x-15,y-35),str(v),font=font(24),fill='#0f172a');d.text((x-17,615),label,font=font(25),fill='#334155')
d.text((40,95),'Sumbu tegak: banyak contoh pada setiap jenis hasil.',font=font(24),fill='#334155');d.text((40,700),'Acuan: 20 positif dan 80 negatif. Tidak ada contoh yang dihitung dua kali.',font=font(22),fill='#334155');im.save(HERE/'images'/'hasil-klasifikasi-100.png')
for s,marker,name in [('pjok','@ sambung|','transisi-hadap-senam.png'),('informatika','@ lokal|','jaringan-lokal-berkas.png'),('koding-dan-kecerdasan-artifisial','@ matriks|','hasil-klasifikasi-100.png')]:
 p=draft_path(s,5);lines=p.read_text().splitlines();found=False
 for i,l in enumerate(lines):
  if l.startswith(marker):
   if '[GAMBAR:'not in l:lines[i]=l+'\\n[GAMBAR: '+name+']'
   found=True
 assert found;p.write_text('\n'.join(lines)+'\n')
print('Created 3 original diagrams; 24 question references')
