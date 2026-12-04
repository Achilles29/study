from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
im=Image.new('RGB',(1200,900),'#f3f7fb');d=ImageDraw.Draw(im);d.text((35,25),'EMPAT RANCANGAN LINTASAN',font=f(38),fill='#193c52')
for x,y,k,h,s in[(40,120,'A',10,'halus'),(640,120,'B',10,'kasar'),(40,500,'C',20,'halus'),(640,500,'D',20,'kasar')]:
 d.rounded_rectangle((x,y,x+520,y+325),radius=15,fill='white',outline='#9db6c5',width=3);d.text((x+20,y+15),k,font=f(38),fill='#193c52');d.text((x+95,y+24),'tinggi '+str(h)+' cm',font=f(31),fill='#193c52')
 rise=65 if h==10 else 125;d.polygon([(x+90,y+245-rise),(x+450,y+245),(x+90,y+245)],fill='#b6cddd',outline='#365d78',width=3)
 if s=='kasar':
  for t in range(20,330,24):
   xx=x+90+t;yy=y+245-rise+rise*t/360;d.line((xx,yy-4,xx+8,yy-1),fill='#365d78',width=3)
 d.text((x+140,y+267),'permukaan '+s,font=f(28),fill='#193c52')
d.text((35,850),'Arah tinggi dan bahan permukaan ditulis pada tiap kartu.',font=f(27),fill='#193c52');im.save(p/'06-kartu-lintasan.png')
