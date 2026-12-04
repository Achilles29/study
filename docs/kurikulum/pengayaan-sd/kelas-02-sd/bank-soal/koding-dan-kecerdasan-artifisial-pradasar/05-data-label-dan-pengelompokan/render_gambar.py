from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True);f='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n):return ImageFont.truetype(f,n)
im=Image.new('RGB',(1160,880),'#f4f8fc');d=ImageDraw.Draw(im);d.text((40,25),'KARTU BENTUK DAN WARNA',font=font(36),fill='#19374f')
for x,y,label,col,shape,words in [(40,110,'P','#b83535','circle','merah — lingkaran'),(610,110,'Q','#b83535','tri','merah — segitiga'),(40,490,'R','#2869a0','circle','biru — lingkaran'),(610,490,'S','#2869a0','tri','biru — segitiga')]:
 d.rounded_rectangle((x,y,x+500,y+340),22,fill='white',outline='#3e647b',width=3);d.text((x+30,y+20),label,font=font(43),fill='#19374f')
 if shape=='circle':d.ellipse((x+160,y+65,x+340,y+245),fill=col,outline='#19374f',width=3)
 else:d.polygon([(x+250,y+65),(x+145,y+245),(x+355,y+245)],fill=col,outline='#19374f',width=3)
 d.text((x+70,y+280),words,font=font(30),fill='#19374f')
im.save(p/'05-contoh-bentuk.png')
im=Image.new('RGB',(1100,610),'#f4f8fc');d=ImageDraw.Draw(im);d.text((40,25),'DUA CONTOH DENGAN LABEL BERBEDA',font=font(33),fill='#19374f')
for x,label in [(60,'L'),(590,'S')]:
 d.rounded_rectangle((x,110,x+450,520),22,fill='white',outline='#3e647b',width=3);d.ellipse((x+120,155,x+330,365),fill='#b83535',outline='#19374f',width=3);d.text((x+122,420),'Label '+label,font=font(36),fill='#19374f')
d.text((50,555),'Kedua gambar berbentuk lingkaran.',font=font(31),fill='#19374f');im.save(p/'05-konflik-label.png')
