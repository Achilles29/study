from core import *
from PIL import Image,ImageDraw,ImageFont
import math
for subject in SUBJECTS:assert not(destination(subject,4)/'import-receipt.json').exists(),'Published material is frozen'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n):return ImageFont.truetype(FONT,n)
def base(title,size=(1160,820)):
 im=Image.new('RGB',size,'#f8fafc');d=ImageDraw.Draw(im);d.text((35,25),title,font=font(28),fill='#0f172a');return im,d
def arrow(d,pts,color='#64748b'):
 d.line(pts,fill=color,width=5);(x,y),(u,v)=pts[-2:];dx=u-x;dy=v-y;length=math.hypot(dx,dy);dx/=length;dy/=length;d.polygon([(u,v),(u-18*dx+9*dy,v-18*dy-9*dx),(u-18*dx-9*dy,v-18*dy+9*dx)],fill=color)
im,d=base('Pola langkah — gunakan nama penanda pada peta')
pos={'A':(300,210),'B':(850,210),'C':(850,590),'D':(300,590)}
for a,b in [('A','B'),('B','C'),('C','D'),('D','A')]:
 x,y=pos[a];u,v=pos[b];dx=u-x;dy=v-y;length=math.hypot(dx,dy);dx/=length;dy/=length;arrow(d,[(x+40*dx,y+40*dy),(u-43*dx,v-43*dy)])
for label,(x,y)in pos.items():
 d.ellipse((x-34,y-34,x+34,y+34),fill='#1d4ed8');d.text((x-11,y-19),label,font=font(30),fill='white')
d.text((40,95),'Depan pada bagian atas peta; belakang pada bagian bawah.',font=font(24),fill='#334155');d.text((40,710),'Urutan: A → B → C → D → A.',font=font(26),fill='#0f172a');d.text((40,755),'Sketsa penanda latihan, tanpa skala jarak.',font=font(22),fill='#334155');im.save(HERE/'images'/'pola-langkah-empat.png')
im,d=base('Versi awal pengulangan — periksa semua cabang',(1160,940))
def box(x,y,w,h,label):
 d.rounded_rectangle((x,y,x+w,y+h),radius=15,fill='#e0e7ff',outline='#4338ca',width=3);bounds=d.textbbox((0,0),label,font=font(25));d.text((x+(w-(bounds[2]-bounds[0]))/2,y+(h-30)/2),label,font=font(25),fill='#312e81')
box(410,110,300,70,'mulai: k = 0');box(410,260,300,80,'k < 4 ?');box(410,450,300,80,'k genap ?');box(115,650,270,80,'catat k');box(790,650,270,80,'k = k + 1');box(860,260,230,80,'selesai')
arrow(d,[(560,180),(560,260)]);arrow(d,[(710,300),(860,300)]);d.text((745,267),'tidak',font=font(22),fill='#475569');arrow(d,[(560,340),(560,450)]);d.text((580,375),'ya',font=font(22),fill='#475569');arrow(d,[(460,530),(250,650)]);d.text((300,555),'ya',font=font(22),fill='#475569');arrow(d,[(660,530),(925,650)]);d.text((805,555),'tidak',font=font(22),fill='#475569')
arrow(d,[(250,730),(250,800),(65,800),(65,300),(410,300)]);arrow(d,[(925,730),(925,840),(1130,840),(1130,210),(560,210),(560,260)])
d.text((40,885),'Panah kembali selalu menuju pemeriksaan k < 4.',font=font(23),fill='#334155');im.save(HERE/'images'/'debug-cabang-k.png')
im,d=base('Contoh belajar dan tiga calon ambang')
left=130;scale=100
for x in range(0,10):
 xx=left+x*scale;d.line((xx,590,xx,600),fill='#475569',width=2);d.text((xx-7,615),str(x),font=font(22),fill='#475569')
d.line((left,590,left+9*scale,590),fill='#475569',width=3)
for t,color in [(3,'#15803d'),(5,'#7c3aed'),(7,'#be123c')]:
 xx=left+t*scale
 for y in range(240,570,25):d.line((xx,y,xx,y+12),fill=color,width=3)
 d.text((xx-28,175),'t = '+str(t),font=font(23),fill=color)
for x,lab,color in [(1,'K','#2563eb'),(2,'K','#2563eb'),(7,'P','#b45309'),(8,'P','#b45309')]:
 xx=left+x*scale;d.ellipse((xx-25,365,xx+25,415),fill=color);d.rectangle((xx-18,425,xx+18,475),fill='#f8fafc');d.text((xx-10,435),lab,font=font(28),fill=color)
d.text((40,95),'Titik = contoh berlabel; garis putus = calon nilai t.',font=font(24),fill='#334155');d.text((40,700),'Aturan calon: panjang minimal t → P; selain itu → K.',font=font(24),fill='#334155');d.text((40,750),'Sumbu mendatar: panjang dalam satuan yang sama.',font=font(22),fill='#334155');im.save(HERE/'images'/'calon-ambang-belajar.png')
for s,marker,name in [('pjok','@ pola|','pola-langkah-empat.png'),('informatika','@ berhenti|','debug-cabang-k.png'),('koding-dan-kecerdasan-artifisial','@ ambang|','calon-ambang-belajar.png')]:
 p=draft_path(s,4);assert not(destination(s,4)/'import-receipt.json').exists();lines=p.read_text().splitlines();found=False
 for i,l in enumerate(lines):
  if l.startswith(marker):
   if '[GAMBAR:'not in l:lines[i]=l+'\\n[GAMBAR: '+name+']'
   found=True
 assert found;p.write_text('\n'.join(lines)+'\n')
print('Created 3 diagrams; attached to 30 questions')
