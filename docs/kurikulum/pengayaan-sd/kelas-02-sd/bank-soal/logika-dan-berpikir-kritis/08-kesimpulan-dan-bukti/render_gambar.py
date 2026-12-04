from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
im=Image.new('RGB',(1200,860),'#f3f7fb');d=ImageDraw.Draw(im);d.text((35,25),'ENAM KARTU YANG DIPERIKSA',font=f(38),fill='#193c52')
for n,shape,color in[(1,'segitiga','merah'),(2,'lingkaran','merah'),(3,'segitiga','biru'),(4,'lingkaran','biru'),(5,'segitiga','merah'),(6,'lingkaran','merah')]:
 x=35+390*((n-1)%3);y=120+365*((n-1)//3)
 d.rounded_rectangle((x,y,x+350,y+325),radius=15,fill='white',outline='#9db6c5',width=3);d.text((x+20,y+15),str(n),font=f(35),fill='#193c52');c='#c35050' if color=='merah' else '#4d80bc';cx=x+175;cy=y+140
 if shape=='segitiga':d.polygon([(cx,cy-70),(cx-75,cy+55),(cx+75,cy+55)],fill=c,outline='#193c52',width=3)
 else:d.ellipse((cx-68,cy-68,cx+68,cy+68),fill=c,outline='#193c52',width=3)
 for yy,label in[(y+225,shape),(y+270,color)]:
  b=d.textbbox((0,0),label,font=f(29));d.text((cx-(b[2]-b[0])/2,yy),label,font=f(29),fill='#193c52')
im.save(p/'08-enam-kartu.png')
