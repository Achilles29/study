from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
ink='#193c52';bg='#f3f7fb'
im=Image.new('RGB',(1200,690),bg);d=ImageDraw.Draw(im);d.text((35,25),'CATATAN PENGAMATAN',font=f(38),fill=ink)
d.text((35,90),'Catatan gerak, bukan foto satu saat.',font=f(27),fill=ink)
for x,label in [(55,'Bagian'),(440,'Tempo'),(780,'Tempat gerak')]:d.text((x,165),label,font=f(29),fill=ink)
for row,(part,tempo,space) in enumerate([('Pembuka','Lambat','Di tempat'),('Tengah','Cepat','Berpindah'),('Penutup','Lambat','Di tempat')]):
 y=225+row*110;d.rounded_rectangle((35,y,1165,y+90),radius=12,fill='white',outline='#9db6c5',width=2)
 for x,label in [(55,part),(440,tempo),(780,space)]:d.text((x,y+25),label,font=f(30),fill=ink)
d.text((35,610),'Hanya tiga bagian ini yang diringkas dalam catatan.',font=f(28),fill=ink);im.save(p/'08-catatan-pengamatan.png')
im=Image.new('RGB',(1200,720),bg);d=ImageDraw.Draw(im);d.text((35,25),'LEMBAR TINJAU TIGA PERCOBAAN',font=f(35),fill=ink)
d.text((35,90),'Centang = terpenuhi; tanda silang = belum terpenuhi.',font=f(27),fill=ink)
for x,label in [(55,'Percobaan'),(390,'Mulai bersama'),(800,'Akhir bersama')]:d.text((x,170),label,font=f(28),fill=ink)
for row,(label,a,b) in enumerate([('A',True,False),('B',True,True),('C',False,True)]):
 y=235+row*120;d.rounded_rectangle((35,y,1165,y+100),radius=12,fill='white',outline='#9db6c5',width=2);d.text((70,y+25),label,font=f(34),fill=ink)
 for x,v in [(530,a),(940,b)]:
  if v:d.line([(x-23,y+48),(x-3,y+70),(x+35,y+25)],fill='#177e64',width=9)
  else:d.line((x-22,y+25,x+25,y+72),fill='#b04848',width=8);d.line((x+25,y+25,x-22,y+72),fill='#b04848',width=8)
d.text((35,635),'Catatan ini hanya menilai dua syarat yang disebut.',font=f(28),fill=ink);im.save(p/'08-lembar-tinjau.png')
