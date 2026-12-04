from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
im=Image.new('RGB',(1200,410),'#f3f7fb');d=ImageDraw.Draw(im)
f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
d.text((40,25),'ENAM STEMPEL AWAL',font=f(38),fill='#193c52')
for i in range(6):
 x=30+195*i;d.rounded_rectangle((x,105,x+165,365),radius=14,fill='white',outline='#a3b6c7',width=3)
 if i%3==0:
  d.ellipse((x+20,165,x+145,250),fill='#64a66a',outline='#285735',width=3);d.line((x+20,250,x+140,170),fill='#285735',width=4);label='daun'
 else:
  d.rounded_rectangle((x+25,170,x+140,250),radius=32,fill='#9cabb7',outline='#435869',width=3);label='batu'
 d.text((x+57,120),str(i+1),font=f(28),fill='#193c52');d.text((x+39,292),label,font=f(29),fill='#193c52')
im.save(p/'03-stempel-berulang.png')
