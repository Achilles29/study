from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True);f='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n):return ImageFont.truetype(f,n)
im=Image.new('RGB',(1160,900),'#f4f8fc');d=ImageDraw.Draw(im);d.text((40,25),'EMPAT KARTU WARNA DAN BENTUK',font=font(36),fill='#173750')
for x,y,label,col,shape,words in [(40,110,'P','#bd3838','circle','merah — lingkaran'),(610,110,'Q','#bd3838','triangle','merah — segitiga'),(40,500,'R','#2869a3','circle','biru — lingkaran'),(610,500,'S','#2869a3','triangle','biru — segitiga')]:
 d.rounded_rectangle((x,y,x+500,y+350),22,fill='white',outline='#3d647d',width=3);d.text((x+30,y+20),label,font=font(43),fill='#173750')
 if shape=='circle':d.ellipse((x+160,y+65,x+340,y+245),fill=col,outline='#173750',width=3)
 else:d.polygon([(x+250,y+65),(x+145,y+245),(x+355,y+245)],fill=col,outline='#173750',width=3)
 d.text((x+70,y+287),words,font=font(30),fill='#173750')
im.save(p/'03-empat-kartu.png')
