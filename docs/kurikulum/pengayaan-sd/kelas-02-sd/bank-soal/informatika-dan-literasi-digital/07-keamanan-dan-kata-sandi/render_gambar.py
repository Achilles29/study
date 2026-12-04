from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True);f='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n):return ImageFont.truetype(f,n)
im=Image.new('RGB',(1200,560),'#f3f7fb');d=ImageDraw.Draw(im);d.text((40,25),'TIGA KEADAAN DALAM LATIHAN',font=font(34),fill='#16344e')
for x,label,rows,col in [(40,'A',['akun masih','masuk'],'#a74429'),(435,'B',['layar','terkunci'],'#80611b'),(830,'C',['sudah keluar','akun'],'#17644b')]:
 d.rounded_rectangle((x,110,x+330,440),22,fill='white',outline=col,width=4);d.text((x+141,145),label,font=font(44),fill=col)
 for y,row in enumerate(rows):d.text((x+30,250+y*56),row,font=font(33),fill='#18344a')
d.text((40,485),'Kunci layar dan keluar akun mempunyai fungsi berbeda.',font=font(27),fill='#243e50');im.save(p/'07-tiga-layar.png')
im=Image.new('RGB',(1100,670),'#f4f8fc');d=ImageDraw.Draw(im);d.text((45,25),'KARTU MAINAN — BUKAN SANDI NYATA',font=font(32),fill='#1b354b')
for y,label,rows in [(130,'P',['BINTANG','BULAN']),(350,'Q',['BULAN','BINTANG'])]:
 d.text((50,y+45),label,font=font(45),fill='#18344a')
 for x,t in [(175,rows[0]),(625,rows[1])]:
  d.rounded_rectangle((x,y,x+390,y+150),20,fill='white',outline='#285d81',width=4);d.text((x+42,y+57),t,font=font(38),fill='#1b354b')
 d.line((575,y+75,615,y+75),fill='#285d81',width=4);d.polygon([(615,y+75),(603,y+65),(603,y+85)],fill='#285d81')
d.text((50,575),'Baca urutan dari kiri ke kanan.',font=font(31),fill='#243e50');im.save(p/'07-kartu-main.png')
