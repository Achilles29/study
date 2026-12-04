from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True);f='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n):return ImageFont.truetype(f,n)
im=Image.new('RGB',(1000,840),'#f6f8fc');d=ImageDraw.Draw(im);d.text((45,25),'PAPAN UNTUK MENGUJI RUTE',font=font(36),fill='#16364d')
for r in range(3):
 for c in range(3):
  x=215+180*c;y=140+180*r;d.rectangle((x,y,x+180,y+180),fill='#fff',outline='#31647a',width=4);d.text((x+66,y+49),str(r*3+c+1),font=font(65),fill='#16364d')
for xy,t in [((410,88),'ATAS'),((410,700),'BAWAH'),((75,380),'KIRI'),((780,380),'KANAN')]:d.text(xy,t,font=font(28),fill='#16364d')
d.text((75,777),'Satu gerak satu petak; arah terhadap halaman.',font=font(29),fill='#31647a');im.save(p/'04-kisi-rute.png')
