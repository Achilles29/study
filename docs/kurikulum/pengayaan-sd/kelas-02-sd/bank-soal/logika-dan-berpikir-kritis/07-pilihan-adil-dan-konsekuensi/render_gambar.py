from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
im=Image.new('RGB',(1200,920),'#f3f7fb');d=ImageDraw.Draw(im);d.text((35,25),'TIGA RENCANA UNTUK ENAM KARTU',font=f(36),fill='#193c52')
for y,label,counts in[(115,'P',[3,3,0]),(375,'Q',[2,2,2]),(635,'R',[3,2,1])]:
 d.rounded_rectangle((35,y,1165,y+220),radius=15,fill='white',outline='#9db6c5',width=3);d.text((55,y+20),'Rencana '+label,font=f(32),fill='#193c52')
 for j,(who,n)in enumerate(zip('ABC',counts)):
  x=300+j*275;d.text((x,y+20),who+': '+str(n)+' kartu',font=f(29),fill='#193c52')
  if n:
   for z in range(n):d.rounded_rectangle((x+z*55,y+92,x+z*55+40,y+155),radius=5,fill='#8fb3cc',outline='#365d78',width=3)
  else:d.text((x+15,y+105),'belum ada',font=f(25),fill='#6b7580')
im.save(p/'07-rencana-pembagian.png')
