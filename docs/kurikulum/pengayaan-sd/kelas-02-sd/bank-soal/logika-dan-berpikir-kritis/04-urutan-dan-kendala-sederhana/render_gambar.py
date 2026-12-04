from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
im=Image.new('RGB',(1200,410),'#f3f7fb');d=ImageDraw.Draw(im)
d.text((30,25),'JALUR DARI KIRI KE KANAN',font=f(36),fill='#193c52')
d.line((100,230,1100,230),fill='#657d90',width=10)
for i,name in enumerate(['gerbang','pohon','taman','kolam','pondok']):
 x=100+i*250;d.ellipse((x-20,210,x+20,250),fill='#477f9a');d.rounded_rectangle((x-90,110,x+90,185),radius=12,fill='white',outline='#9db6c5',width=3)
 box=d.textbbox((0,0),name,font=f(29));d.text((x-(box[2]-box[0])/2,128),name,font=f(29),fill='#193c52')
 if i<4:d.text((x+61,270),'1 langkah',font=f(24),fill='#193c52')
d.text((30,340),'Semua sela antartempat sama panjang.',font=f(29),fill='#193c52');im.save(p/'04-jalur-tempat.png')
