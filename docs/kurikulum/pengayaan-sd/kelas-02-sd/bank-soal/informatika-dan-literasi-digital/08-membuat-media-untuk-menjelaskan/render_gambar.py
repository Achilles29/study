from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True);f='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n):return ImageFont.truetype(f,n)
im=Image.new('RGB',(1200,650),'#f5f8fc');d=ImageDraw.Draw(im);d.text((45,25),'TIGA TAHAP MENYIAPKAN POT',font=font(36),fill='#173750')
for x,label,stage,caption in [(50,'P',0,'Pot kosong'),(440,'Q',1,'Pot berisi tanah'),(830,'R',2,'Biji ditanam')]:
 d.rounded_rectangle((x,110,x+320,560),20,fill='white',outline='#40748f',width=3);d.text((x+142,130),label,font=font(40),fill='#173750')
 d.polygon([(x+60,280),(x+260,280),(x+225,435),(x+95,435)],fill='#d99b73',outline='#8b5438');d.ellipse((x+60,255,x+260,305),fill='#f2d6b8' if stage==0 else '#78573e',outline='#8b5438',width=4)
 if stage==2:
  d.ellipse((x+152,270,x+168,288),fill='#efda91',outline='#392c1d',width=2);d.line((x+170,277,x+235,225),fill='#183f55',width=3);d.text((x+219,190),'biji',font=font(25),fill='#183f55')
 d.text((x+20,490),caption,font=font(29),fill='#173750')
d.text((45,590),'Gambar menunjukkan tahap, bukan ukuran pot sebenarnya.',font=font(27),fill='#405462');im.save(p/'08-urutan-tanaman.png')
im=Image.new('RGB',(1100,600),'#f5f8fc');d=ImageDraw.Draw(im);d.text((45,25),'BUKU YANG DIBACA',font=font(36),fill='#173750')
for y,day,n in [(160,'Senin',3),(335,'Selasa',2)]:
 d.text((50,y+43),day,font=font(34),fill='#173750')
 for i in range(n):
  x=300+i*205;d.rounded_rectangle((x,y,x+140,y+125),8,fill='#dcecf7',outline='#24577a',width=4);d.line((x+70,y+8,x+70,y+117),fill='#24577a',width=3)
  for dy in [30,50,70,90]:
   d.line((x+12,y+dy,x+58,y+dy),fill='#5c7c93',width=2);d.line((x+82,y+dy,x+128,y+dy),fill='#5c7c93',width=2)
d.text((50,520),'Arti simbol: 1 gambar buku = 1 buku.',font=font(31),fill='#173750');im.save(p/'08-data-buku.png')
