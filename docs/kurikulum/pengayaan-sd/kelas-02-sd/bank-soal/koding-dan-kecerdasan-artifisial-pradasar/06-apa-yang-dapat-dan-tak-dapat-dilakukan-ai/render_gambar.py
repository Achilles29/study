from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from math import sin,cos,pi
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
def font(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
im=Image.new('RGB',(1100,620),'#f3f7fb');d=ImageDraw.Draw(im);d.text((45,25),'KOTAK TERTUTUP',font=font(38),fill='#183b50')
for x,label in [(80,'P'),(610,'Q')]:
 d.rectangle((x,135,x+390,470),fill='#cba36f',outline='#563e24',width=5);d.rectangle((x-15,115,x+405,170),fill='#dfbc8c',outline='#563e24',width=5);d.rectangle((x+170,115,x+220,170),fill='#a47d4b');d.text((x+175,300),label,font=font(55),fill='#382b1a')
d.text((75,535),'Isi kotak tidak terlihat dari gambar ini.',font=font(34),fill='#183b50');im.save(p/'06-kartu-tertutup.png')
im=Image.new('RGB',(1400,510),'#f3f7fb');d=ImageDraw.Draw(im);d.text((35,20),'MEMERIKSA JUMLAH DAN SALINAN',font=font(34),fill='#183b50')
for x,title in [(35,'Gambar asli'),(500,'Hasil pengenal'),(965,'Salinan')]:
 d.rounded_rectangle((x,100,x+400,400),18,fill='white',outline='#365f77',width=3);d.text((x+30,125),title,font=font(29),fill='#183b50')
 if x==35:
  for cx in (x+80,x+200,x+320):
   pts=[(cx+(49 if j%2==0 else 22)*cos(-pi/2+j*pi/5),265+(49 if j%2==0 else 22)*sin(-pi/2+j*pi/5))for j in range(10)]
   d.polygon(pts,fill='#d19522',outline='#60460b',width=2)
 else:d.text((x+65,245),'4 bintang',font=font(43),fill='#9a3030')
for x in (440,905):d.line((x+5,250,x+48,250),fill='#365f77',width=5);d.polygon([(x+48,250),(x+32,237),(x+32,263)],fill='#365f77')
d.text((40,440),'Periksa setiap tahap terhadap acuan yang sesuai.',font=font(32),fill='#183b50');im.save(p/'06-rantai-hasil.png')
