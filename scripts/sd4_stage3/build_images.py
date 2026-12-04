"""Original, deterministic diagrams for explicit question data; no fetched artwork."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT=Path(__file__).resolve().parent/'images';OUT.mkdir(exist_ok=True)
font_path='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n=24):return ImageFont.truetype(font_path,n)
def canvas(title,w=960,h=520):
 im=Image.new('RGB',(w,h),'#f7f9fc');d=ImageDraw.Draw(im)
 d.rounded_rectangle((16,16,w-16,h-16),18,fill='white',outline='#d1dae8',width=2)
 d.text((40,36),title,font=font(28),fill='#172b4d')
 return im,d
def save(im,name):im.save(OUT/name,optimize=True)

im,d=canvas('Kuat bunyi pada lima tahap')
for i,v in enumerate([1,2,3,4,5]):
 x=100+i*155;y=380-v*44
 d.rounded_rectangle((x,y,x+85,380),8,fill='#365ed8')
 d.text((x+15,398),str(i+1),font=font(),fill='#172b4d')
d.text((70,460),'Tinggi batang = kuat bunyi; bukan tinggi nada.',font=font(24),fill='#354665')
save(im,'dinamika-tahap.png')

im,d=canvas('Motif dalam satu oktaf')
for i,(note,level)in enumerate([('do',1),('mi',3),('mi',3),('re',2)]):
 x=170+i*200;y=360-level*62
 if i: d.line((last[0],last[1],x,y),fill='#b5c3e2',width=4)
 d.ellipse((x-13,y-13,x+13,y+13),fill='#b54686')
 d.text((x-20,y+30),note,font=font(26),fill='#172b4d');last=(x,y)
d.text((70,455),'Baca dari kiri ke kanan; satu titik = satu awal nada.',font=font(23),fill='#354665')
save(im,'motif-arah.png')

im,d=canvas('Model tinggi kendi: badan dan leher')
d.rounded_rectangle((260,185,620,425),55,fill='#f4c779',outline='#85531c',width=3)
d.rectangle((375,105,505,185),fill='#f4c779',outline='#85531c',width=3)
d.line((690,105,690,185),fill='#172b4d',width=3);d.text((710,130),'2 petak',font=font(),fill='#172b4d')
d.line((690,185,690,425),fill='#172b4d',width=3);d.text((710,285),'6 petak',font=font(),fill='#172b4d')
d.text((70,460),'Model tinggi; badan dan leher tidak bertumpang tindih.',font=font(22),fill='#354665')
save(im,'proporsi-kendi.png')

im,d=canvas('Rancangan poster: 12 petak tinggi',h=650)
y=100
for title,n,color in [('Judul',3,'#dbe5ff'),('Sela',1,'#f4f6fb'),('Gambar',5,'#d6efe5'),('Sela',1,'#f4f6fb'),('Informasi',2,'#f7dfc8')]:
 height=n*37
 d.rectangle((160,y,660,y+height),fill=color,outline='#8b9ab3',width=2)
 d.text((180,y+max(3,(height-28)//2)),title,font=font(24),fill='#172b4d')
 d.text((700,y+max(3,(height-28)//2)),str(n)+' petak',font=font(24),fill='#172b4d');y+=height
d.text((70,590),'Tanpa tepi wajib; setiap sela ikut dihitung.',font=font(23),fill='#354665')
save(im,'poster-12.png')

im,d=canvas('Satu panel, lebar 12 petak')
x=90
for title,n,color in [('Tepi',1,'#f4f6fb'),('Karya A',4,'#dbe5ff'),('Sela',2,'#f7dfc8'),('Karya B',4,'#d6efe5'),('Tepi',1,'#f4f6fb')]:
 width=n*65
 d.rectangle((x,155,x+width,350),fill=color,outline='#8b9ab3',width=2)
 if n>1:d.text((x+10,220),title,font=font(22),fill='#172b4d')
 d.text((x+width//2-10,375),str(n),font=font(25),fill='#172b4d');x+=width
d.text((70,455),'Angka di bawah menunjukkan lebar dalam petak.',font=font(23),fill='#354665')
save(im,'panel-12.png')

im,d=canvas('Waktu gerak dua kelompok')
for c in range(1,7):d.text((155+(c-1)*115,110),str(c),font=font(),fill='#172b4d')
for name,y,active,col in [('A',180,{1,2,3,4},'#365ed8'),('B',290,{3,4,5,6},'#b54686')]:
 d.text((65,y+18),name,font=font(28),fill='#172b4d')
 for c in range(1,7):
  x=130+(c-1)*115;d.rounded_rectangle((x,y,x+90,y+65),8,fill=col if c in active else '#edf1f8')
d.text((70,450),'Kotak berwarna = bergerak pada hitungan di atas.',font=font(23),fill='#354665')
save(im,'gerak-bersama.png')

im,d=canvas('Model jalur panggung: panah satu arah')
pts={'P':(170,290),'Q':(380,150),'R':(590,150),'S':(800,290)}
for a,b in [('P','Q'),('Q','R'),('R','S'),('P','S')]:
 x1,y1=pts[a];x2,y2=pts[b];dx=x2-x1;dy=y2-y1;L=(dx*dx+dy*dy)**.5;ux=dx/L;uy=dy/L
 end=(x2-36*ux,y2-36*uy);start=(x1+36*ux,y1+36*uy)
 d.line((*start,*end),fill='#607aa5',width=4)
 ex,ey=end;d.polygon([(ex,ey),(ex-15*ux+8*uy,ey-15*uy-8*ux),(ex-15*ux-8*uy,ey-15*uy+8*ux)],fill='#607aa5')
for name,(x,y)in pts.items():
 d.ellipse((x-31,y-31,x+31,y+31),fill='#dbe5ff',outline='#365ed8',width=3)
 d.text((x-10,y-17),name,font=font(26),fill='#172b4d')
d.text((70,445),'Ruas yang tersedia hanya yang digambar; tidak boleh dibalik.',font=font(22),fill='#354665')
save(im,'jalur-pentas.png')
print('Seven original diagrams saved.')
