from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True);f='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n):return ImageFont.truetype(f,n)
im=Image.new('RGB',(1000,840),'#f5f8fc');d=ImageDraw.Draw(im);d.text((40,20),'KISI SEMBILAN PETAK',font=font(38),fill='#1b354b')
for row in range(3):
 for col in range(3):
  x=220+col*180;y=140+row*180;d.rectangle((x,y,x+180,y+180),fill='white',outline='#285975',width=4);d.text((x+66,y+49),str(row*3+col+1),font=font(65),fill='#1b354b')
d.text((420,89),'ATAS',font=font(28),fill='#1b354b');d.text((780,380),'KANAN',font=font(28),fill='#1b354b');d.text((79,380),'KIRI',font=font(28),fill='#1b354b');d.text((415,700),'BAWAH',font=font(28),fill='#1b354b');d.text((75,777),'Arah terhadap halaman; satu gerak = satu petak.',font=font(28),fill='#285975');im.save(p/'01-kisi-sembilan.png')
im=Image.new('RGB',(1150,510),'#f5f8fc');d=ImageDraw.Draw(im);d.text((45,25),'URUTAN AWAL KARTU — DARI KIRI KE KANAN',font=font(32),fill='#1b354b')
for x,label,color in [(55,'MERAH','#b63838'),(420,'BIRU','#23639a'),(785,'KUNING','#f1c84a')]:
 d.rounded_rectangle((x,120,x+310,350),20,fill=color,outline='#243e50',width=4);d.text((x+40,395),label,font=font(34),fill='#1b354b')
im.save(p/'01-kartu-warna.png')
