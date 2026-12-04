from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
ink='#193c52';blue='#3c7b98'
im=Image.new('RGB',(1100,760),'#f3f7fb');d=ImageDraw.Draw(im)
d.text((35,20),'KARTU RANGKAIAN',font=f(36),fill=ink)
for x,y,k,label,n in[(35,95,'P','Membuka tangan',4),(570,95,'Q','Melangkah pelan',4),(35,405,'R','Mengayun',2),(570,405,'S','Pose akhir',2)]:
 d.rounded_rectangle((x,y,x+495,y+285),radius=18,fill='white',outline='#9db6c5',width=3)
 d.text((x+20,y+14),k,font=f(40),fill=ink);d.text((x+95,y+35),label,font=f(27),fill=ink)
 d.text((x+95,y+85),f'{n} hitungan',font=f(27),fill=ink)
 cx=x+250;cy=y+175
 d.ellipse((cx-12,cy-32,cx+12,cy-8),fill=blue);d.line((cx,cy-8,cx,cy+40),fill=blue,width=7)
 if k=='P': arms=[(cx-80,cy+4),(cx,cy+5),(cx+80,cy+4)];legs=[(cx-30,cy+85),(cx,cy+40),(cx+30,cy+85)]
 elif k=='Q': arms=[(cx-40,cy+25),(cx,cy+5),(cx+35,cy-10)];legs=[(cx-45,cy+80),(cx,cy+40),(cx+50,cy+65)]
 elif k=='R': arms=[(cx-60,cy-10),(cx,cy+5),(cx+60,cy+30)];legs=[(cx-25,cy+85),(cx,cy+40),(cx+25,cy+85)]
 else: arms=[(cx-45,cy-35),(cx,cy+5),(cx+45,cy-35)];legs=[(cx-15,cy+85),(cx,cy+40),(cx+15,cy+85)]
 d.line(arms,fill=blue,width=7);d.line(legs,fill=blue,width=7)
im.save(p/'07-kartu-rangkaian.png')
im=Image.new('RGB',(1300,620),'#f3f7fb');d=ImageDraw.Draw(im)
d.text((35,25),'JADWAL BAGIAN KELOMPOK',font=f(36),fill=ink)
d.text((35,85),'Kotak berwarna = bagian itu sedang dilakukan.',font=f(27),fill=ink)
x0=160;y0=195;w=100;h=90
for n in range(1,11):d.text((x0+(n-1)*w+30,150),str(n),font=f(29),fill=ink)
for row,(label,beats) in enumerate([('A',range(1,5)),('B',range(3,7)),('C',range(7,11))]):
 y=y0+row*h;d.text((70,y+23),label,font=f(33),fill=ink)
 for n in range(1,11):
  x=x0+(n-1)*w;d.rectangle((x,y,x+w-6,y+h-8),fill='#88c4d9' if n in beats else 'white',outline='#738f9f',width=2)
d.text((35,500),'Angka = hitungan dari awal sampai akhir penampilan.',font=f(27),fill=ink)
d.text((35,550),'Kotak kosong hanya berarti bagian itu tidak sedang dilakukan.',font=f(25),fill=ink)
im.save(p/'07-jadwal-kelompok.png')
