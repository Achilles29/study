from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
im=Image.new('RGB',(1200,1000),'#f3f7fb');d=ImageDraw.Draw(im);d.text((35,22),'EMPAT SUSUNAN TITIK PENARI',font=f(38),fill='#193c52')
for x,y,k,kind in[(35,120,'A','horizontal'),(635,120,'B','vertical'),(35,550,'C','diagonal'),(635,550,'D','curve')]:
 d.rounded_rectangle((x,y,x+530,y+370),radius=15,fill='white',outline='#9db6c5',width=3);d.text((x+18,y+15),k,font=f(36),fill='#193c52');d.text((x+135,y+22),'SISI PENONTON',font=f(24),fill='#546f84')
 cx=x+265;cy=y+205
 if kind=='horizontal':pts=[(cx+t,cy) for t in[-150,-50,50,150]];d.line(pts,fill='#b4c7d6',width=4)
 elif kind=='vertical':pts=[(cx,cy+t) for t in[-105,-35,35,105]];d.line(pts,fill='#b4c7d6',width=4)
 elif kind=='diagonal':pts=[(cx-135+t*90,cy+90-t*60) for t in range(4)];d.line(pts,fill='#b4c7d6',width=4)
 else:
  pts=[(cx+t,cy+90*(1-(t/120)**2)-40) for t in[-120,-40,40,120]]
  curve=[(cx+t,cy+90*(1-(t/120)**2)-40) for t in range(-120,121,3)];d.line(curve,fill='#b4c7d6',width=4)
 for xx,yy in pts:d.ellipse((xx-17,yy-17,xx+17,yy+17),fill='#477f9a',outline='#193c52',width=2)
 d.text((x+145,y+330),'pandangan dari atas',font=f(22),fill='#546f84')
d.text((35,952),'Titik = tempat berdiri; garis bantu memperjelas bentuk.',font=f(28),fill='#193c52');im.save(p/'06-bentuk-susunan.png')
im=Image.new('RGB',(960,920),'#f3f7fb');d=ImageDraw.Draw(im);d.text((50,20),'PETAK LATIHAN: PANDANGAN ATAS',font=f(32),fill='#193c52');d.rounded_rectangle((180,80,780,135),radius=12,fill='#c8dce8');d.text((345,88),'SISI PENONTON',font=f(28),fill='#193c52')
xs=[230,480,730];ys=[240,490,740]
for x in xs:d.line((x,ys[0],x,ys[-1]),fill='#b4c7d6',width=4)
for y in ys:d.line((xs[0],y,xs[-1],y),fill='#b4c7d6',width=4)
for i in range(9):
 x=xs[i%3];y=ys[i//3];d.ellipse((x-45,y-45,x+45,y+45),fill='white',outline='#477f9a',width=5);label=str(i+1);box=d.textbbox((0,0),label,font=f(37));d.text((x-(box[2]-box[0])/2,y-24),label,font=f(37),fill='#193c52')
d.text((55,840),'Sela antartitik sama dalam model. Kiri/kanan = pembaca.',font=f(26),fill='#193c52');im.save(p/'06-petak-latihan.png')
