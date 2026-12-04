from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from math import pi,cos,sin
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
def font(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
im=Image.new('RGB',(1200,1010),'#f3f7fb');d=ImageDraw.Draw(im);d.text((40,25),'GAMBAR DAN JENIS BINGKAI',font=font(40),fill='#193c52')
for x,y,k,icon,dashed in [(40,150,'P','bintang',False),(640,150,'Q','bintang',True),(40,610,'R','daun',False),(640,610,'S','daun',True)]:
 d.text((x+5,y-55),k,font=font(41),fill='#193c52');box=(x,y,x+520,y+300);d.rectangle(box,fill='white')
 if not dashed:d.rectangle(box,outline='#365d78',width=5)
 else:
  for xx in range(x,x+520,40):
   d.line((xx,y,min(xx+23,x+520),y),fill='#365d78',width=5);d.line((xx,y+300,min(xx+23,x+520),y+300),fill='#365d78',width=5)
  for yy in range(y,y+300,40):
   d.line((x,yy,x,min(yy+23,y+300)),fill='#365d78',width=5);d.line((x+520,yy,x+520,min(yy+23,y+300)),fill='#365d78',width=5)
 cx=x+260;cy=y+123
 if icon=='bintang':
  pts=[(cx+(72 if i%2==0 else 32)*cos(-pi/2+i*pi/5),cy+(72 if i%2==0 else 32)*sin(-pi/2+i*pi/5))for i in range(10)];d.polygon(pts,fill='#d6a125',outline='#685019',width=3)
 else:
  d.ellipse((cx-72,cy-55,cx+72,cy+55),fill='#68a26d',outline='#285735',width=3);d.line((cx-65,cy+36,cx+58,cy-36),fill='#285735',width=4);d.line((cx-95,cy+55,cx-55,cy+31),fill='#285735',width=5)
 d.text((x+190,y+205),icon,font=font(32),fill='#193c52');d.text((x+90,y+252),'bingkai '+('putus-putus'if dashed else'utuh'),font=font(29),fill='#193c52')
im.save(p/'02-kartu-ciri.png')
