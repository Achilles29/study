from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
def font(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
im=Image.new('RGB',(1140,650),'#f3f7fb');d=ImageDraw.Draw(im);d.text((40,25),'AMATI BENDA PADA KARTU',font=font(37),fill='#193c52')
for x,title in [(40,'PENSIL'),(605,'KANCING')]:
 d.rounded_rectangle((x,115,x+495,600),20,fill='white',outline='#406078',width=3);d.text((x+140,145),title,font=font(34),fill='#193c52')
for y in (300,440):
 d.rounded_rectangle((95,y,400,y+45),6,fill='#e7b52f',outline='#664719',width=3);d.rectangle((95,y,135,y+45),fill='#d67f84',outline='#664719',width=3);d.polygon([(400,y),(455,y+22),(400,y+45)],fill='#d5b488',outline='#664719',width=3);d.polygon([(439,y+15),(455,y+22),(439,y+30)],fill='#253848')
for cx,cy in [(750,300),(935,300),(845,470)]:
 d.ellipse((cx-55,cy-55,cx+55,cy+55),fill='#3d79a5',outline='#193c52',width=3)
 for dx,dy in [(-14,-14),(-14,14),(14,-14),(14,14)]:d.ellipse((cx+dx-5,cy+dy-5,cx+dx+5,cy+dy+5),fill='#f5f8fa')
im.save(p/'01-kartu-benda.png')
im=Image.new('RGB',(1140,760),'#f3f7fb');d=ImageDraw.Draw(im);d.text((35,25),'CATATAN SEMBILAN PILIHAN BUAH',font=font(35),fill='#193c52')
for x,label,n,col in [(80,'Apel',4,'#b44848'),(440,'Mangga',3,'#c18423'),(800,'Pisang',2,'#c8ae32')]:
 d.rounded_rectangle((x,120,x+260,635),18,fill='white',outline='#406078',width=3)
 for j in range(n):
  cy=500-j*95;d.ellipse((x+91,cy-33,x+169,cy+33),fill=col,outline='#193c52',width=3)
 d.text((x+48,565),label,font=font(35),fill='#193c52')
d.text((95,690),'Satu lingkaran = satu suara. Tiap anak memilih sekali.',font=font(30),fill='#193c52');im.save(p/'01-pilihan-buah.png')
