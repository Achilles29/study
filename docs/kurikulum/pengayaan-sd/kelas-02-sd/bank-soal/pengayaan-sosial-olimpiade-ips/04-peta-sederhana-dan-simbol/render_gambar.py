from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n);ink='#193c52'
def symbol(d,x,y,kind):
 r=15
 if kind=='square':d.rectangle((x-r,y-r,x+r,y+r),fill='#327db3',outline=ink,width=1)
 elif kind=='triangle':d.polygon([(x,y-r),(x+r,y+r),(x-r,y+r)],fill='#e6a44c',outline=ink)
 elif kind=='circle':d.ellipse((x-r,y-r,x+r,y+r),fill='#9676ba',outline=ink,width=1)
 elif kind=='diamond':d.polygon([(x,y-r),(x+r,y),(x,y+r),(x-r,y)],fill='#c16060',outline=ink)
 else:
  points=[(x+(r if i%2==0 else r*.43)*math.sin(i*math.pi/5),y-(r if i%2==0 else r*.43)*math.cos(i*math.pi/5))for i in range(10)];d.polygon(points,fill='#418b67',outline=ink)
im=Image.new('RGB',(1400,1020),'#f3f7fb');d=ImageDraw.Draw(im);d.text((35,25),'DENAH LINGKUNGAN — MODEL',font=f(36),fill=ink)
xs=[170,420,670];ys=[240,490,740]
d.text((375,100),'Utara',font=f(27),fill=ink);d.line((420,195,420,155),fill=ink,width=5);d.polygon([(420,140),(409,158),(431,158)],fill=ink)
d.text((20,470),'Barat',font=f(27),fill=ink);d.text((755,470),'Timur',font=f(27),fill=ink);d.text((370,835),'Selatan',font=f(27),fill=ink)
for y in ys:d.line((xs[0],y,xs[-1],y),fill='#8fa7b5',width=10)
for x in xs:d.line((x,ys[0],x,ys[-1]),fill='#8fa7b5',width=10)
types={'A':'square','C':'triangle','E':'star','G':'circle','I':'diamond'}
for i,k in enumerate('ABCDEFGHI'):
 x=xs[i%3];y=ys[i//3];d.ellipse((x-47,y-47,x+47,y+47),fill='white',outline=ink,width=3);d.text((x-12,y-37),k,font=f(29),fill=ink)
 if k in types:symbol(d,x,y+17,types[k])
d.rounded_rectangle((910,130,1365,830),radius=18,fill='white',outline='#9db6c5',width=2);d.text((945,160),'LEGENDA',font=f(32),fill=ink)
for i,(kind,label)in enumerate([('square','Sekolah'),('triangle','Perpustakaan'),('star','Taman'),('circle','Rumah'),('diamond','Kantor pos')]):
 y=255+i*110;symbol(d,960,y,kind);d.text((1000,y-18),label,font=f(28),fill=ink)
d.text((35,915),'Garis menghubungkan titik bertetangga; satu garis = satu ruas sama panjang.',font=f(28),fill=ink)
d.text((35,965),'Tidak ada jalan diagonal. Titik tanpa simbol berwarna hanya titik jalan, bukan bangunan.',font=f(27),fill=ink);im.save(p/'04-denah-lingkungan.png')
im=Image.new('RGB',(1160,900),'#f3f7fb');d=ImageDraw.Draw(im);d.text((35,25),'TIGA RUTE DARI RUMAH KE BALAI',font=f(33),fill=ink);d.text((35,90),'Setiap ruas pada ketiga rute mempunyai panjang yang sama.',font=f(25),fill=ink)
for y,k,line1,line2 in [(160,'P','4 ruas — terbuka','Ada tangga'),(380,'Q','6 ruas — terbuka','Tanpa tangga'),(600,'R','5 ruas — ditutup','Informasi tangga belum dicatat')]:
 d.rounded_rectangle((35,y,1125,y+190),radius=16,fill='white',outline='#9db6c5',width=3);d.text((65,y+58),k,font=f(45),fill=ink);d.text((175,y+35),line1,font=f(33),fill=ink);d.text((175,y+105),line2,font=f(29),fill=ink)
d.text((35,835),'Ini informasi model; kondisi perjalanan nyata diperiksa pendamping.',font=f(26),fill=ink);im.save(p/'04-informasi-rute.png')
