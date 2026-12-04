from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).resolve().parent/'gambar';p.mkdir(exist_ok=True)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def f(n):return ImageFont.truetype(font,n)
bg='#f3f7fc';ink='#183650'
im=Image.new('RGB',(1000,510),bg);d=ImageDraw.Draw(im);d.text((30,25),'Bagian meja yang masuk gambar',font=f(30),fill=ink);d.rectangle((20,380,980,420),fill='#d9c5aa')
for x,color in [(230,'#cf5365'),(600,'#427fae')]:
 d.ellipse((x+130,190,x+220,305),fill=color);d.ellipse((x+155,212,x+200,283),fill=bg);d.rounded_rectangle((x,130,x+170,380),20,fill=color);d.ellipse((x+8,115,x+162,155),fill='#f8f8f6',outline=color,width=5)
d.text((30,455),'Ilustrasi kasus rekaan; benda di luar bagian gambar tidak ditentukan.',font=f(21),fill=ink);im.save(p/'05-dua-gelas.png')
im=Image.new('RGB',(850,620),bg);d=ImageDraw.Draw(im);d.text((30,25),'Seluruh gambar kotak ditampilkan',font=f(29),fill=ink)
for (x,y),c in zip([(180,120),(470,120),(180,350),(470,350)],['#cf5365','#427fae','#cf5365','#427fae']):d.rounded_rectangle((x,y,x+180,y+180),12,fill=c,outline=ink,width=2)
d.text((30,575),'Tidak ada kotak tersembunyi dalam ilustrasi ini.',font=f(23),fill=ink);im.save(p/'05-empat-kotak.png')
im=Image.new('RGB',(1160,580),bg);d=ImageDraw.Draw(im);d.text((30,25),'Model gambar dengan pembesaran berbeda',font=f(29),fill=ink)
for x,label,ruler,toy in[(35,'P',2,4),(620,'Q',1,3)]:
 d.rounded_rectangle((x,100,x+510,435),18,fill='white',outline='#8fb0c7',width=2);d.text((x+20,118),label,font=f(29),fill='#185c77')
 d.text((x+20,175),'Pembanding',font=f(23),fill=ink);d.rectangle((x+20,215,x+20+ruler*75,245),fill='#cda54b',outline=ink)
 for j in range(ruler+1):d.line((x+20+j*75,215,x+20+j*75,245),fill=ink,width=2)
 d.text((x+210,215),str(ruler)+' petak',font=f(23),fill=ink);d.text((x+20,285),'Mainan',font=f(23),fill=ink);d.rectangle((x+20,325,x+20+toy*75,355),fill='#648ead',outline=ink)
 for j in range(toy+1):d.line((x+20+j*75,325,x+20+j*75,355),fill=ink,width=2)
 d.text((x+20,380),str(toy)+' petak pada gambar',font=f(23),fill=ink)
d.text((30,470),'Pembanding asli P dan Q sama panjang.',font=f(24),fill=ink);d.text((30,515),'Dalam tiap gambar, semua benda memakai pembesaran yang sama.',font=f(23),fill=ink);im.save(p/'05-acuan-ukuran.png')
print('Three original diagrams rendered.')
