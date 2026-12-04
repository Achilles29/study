from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n);ink='#193c52'
def arrow(d,a,b):
 d.line((*a,*b),fill='#3c7b98',width=8);dx=1 if b[0]>a[0] else -1;d.polygon([b,(b[0]-dx*20,b[1]-13),(b[0]-dx*20,b[1]+13)],fill='#3c7b98')
im=Image.new('RGB',(1200,870),'#f3f7fb');d=ImageDraw.Draw(im);d.text((35,22),'KARTU ARAH GERAK PASANGAN',font=f(35),fill=ink)
for x,y,k in [(35,110,'P'),(635,110,'Q'),(35,460,'R'),(635,460,'S')]:
 d.rounded_rectangle((x,y,x+530,y+310),radius=16,fill='white',outline='#9db6c5',width=3);d.text((x+18,y+15),k,font=f(36),fill=ink)
 for cx in [x+135,x+395]:d.ellipse((cx-17,y+140,cx+17,y+174),fill='#dd9968',outline=ink,width=2)
 if k=='P':arrow(d,(x+155,y+157),(x+240,y+157));arrow(d,(x+375,y+157),(x+290,y+157))
 if k=='Q':arrow(d,(x+115,y+157),(x+40,y+157));arrow(d,(x+415,y+157),(x+490,y+157))
 if k=='R':arrow(d,(x+155,y+157),(x+240,y+157));arrow(d,(x+415,y+157),(x+490,y+157))
 if k=='S':d.text((x+65,y+220),'Titik tetap; tangan bergerak.',font=f(25),fill=ink)
 else:d.text((x+80,y+235),'Panah = arah perpindahan.',font=f(24),fill=ink)
d.text((35,805),'Kiri/kanan mengikuti gambar bagi pembaca. Titik = tempat penari.',font=f(25),fill=ink);im.save(p/'05-kartu-pasangan.png')
im=Image.new('RGB',(1200,560),'#f3f7fb');d=ImageDraw.Draw(im);d.text((35,25),'JADWAL GERAK BERGILIRAN',font=f(36),fill=ink)
d.text((35,85),'Warna = giliran melakukan bagian; kosong = bukan gilirannya.',font=f(25),fill=ink)
for n in range(1,9):d.text((205+(n-1)*115,150),str(n),font=f(30),fill=ink)
for row,(name,beats) in enumerate([('Ari',range(1,5)),('Bela',range(5,9))]):
 y=210+row*110;d.text((50,y+25),name,font=f(31),fill=ink)
 for n in range(1,9):
  x=170+(n-1)*115;d.rectangle((x,y,x+105,y+90),fill='#88c4d9' if n in beats else 'white',outline='#738f9f',width=2)
d.text((35,475),'Angka = hitungan; jadwal tidak menentukan jenis gerak.',font=f(26),fill=ink);im.save(p/'05-jadwal-balasan.png')
