from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from math import sin,cos,pi
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
im=Image.new('RGB',(1200,930),'#f3f7fb');d=ImageDraw.Draw(im);d.text((40,24),'EMPAT KARTU PENGAMATAN',font=f(38),fill='#193c52')
for x,y,label,star,dash in[(40,150,'P',True,False),(640,150,'Q',True,True),(40,560,'R',False,False),(640,560,'S',False,True)]:
 d.text((x+10,y-48),label,font=f(38),fill='#193c52');d.rectangle((x,y,x+520,y+300),fill='white')
 if not dash:d.rectangle((x,y,x+520,y+300),outline='#365d78',width=5)
 else:
  for xx in range(x,x+520,40):
   d.line((xx,y,min(xx+23,x+520),y),fill='#365d78',width=5);d.line((xx,y+300,min(xx+23,x+520),y+300),fill='#365d78',width=5)
  for yy in range(y,y+300,40):
   d.line((x,yy,x,min(yy+23,y+300)),fill='#365d78',width=5);d.line((x+520,yy,x+520,min(yy+23,y+300)),fill='#365d78',width=5)
 cx=x+260;cy=y+115
 if star:d.polygon([(cx+(75 if i%2==0 else 32)*cos(-pi/2+i*pi/5),cy+(75 if i%2==0 else 32)*sin(-pi/2+i*pi/5))for i in range(10)],fill='#d6a125',outline='#685019',width=3)
 else:
  d.ellipse((cx-70,cy-53,cx+70,cy+53),fill='#68a26d',outline='#285735',width=3);d.line((cx-85,cy+50,cx+60,cy-40),fill='#285735',width=4)
 name='bintang'if star else'daun';d.text((x+190,y+195),name,font=f(30),fill='#193c52');d.text((x+85,y+250),'bingkai '+('putus-putus'if dash else'utuh'),font=f(29),fill='#193c52')
im.save(p/'05-kartu-pengamatan.png')
