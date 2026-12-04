from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
f='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n):return ImageFont.truetype(f,n)
def base(title):
 im=Image.new('RGB',(1100,620),'#f4f8fc');d=ImageDraw.Draw(im);d.text((50,26),title,font=font(34),fill='#122b43');return im,d
im,d=base('KARTU IZIN KARYA')
d.rounded_rectangle((55,100,1045,550),25,fill='white',outline='#1c5279',width=4)
for y,t in [(140,'Karya: gambar pohon'),(225,'Tujuan: poster kelas'),(310,'Bentuk: utuh, tanpa mengubah')]:d.text((90,y),t,font=font(35),fill='#17344a')
d.text((90,430),'Izin ini hanya mencakup yang tertulis.',font=font(27),fill='#48596c')
im.save(p/'06-kartu-izin.png')
im,d=base('SALINAN PADA TIGA PERANGKAT')
for x,label,status,color in [(65,'A','sudah dihapus','#944136'),(430,'B','masih ada','#16614e'),(795,'C','masih ada','#16614e')]:
 d.rounded_rectangle((x,150,x+240,400),20,fill='white',outline=color,width=4);d.text((x+96,180),label,font=font(44),fill='#182f40');d.text((x+20,290),status,font=font(26),fill=color)
for l,r in [(310,420),(675,785)]:
 d.line((l,245,r,245),fill='#264762',width=5);d.polygon([(r,245),(r-16,233),(r-16,257)],fill='#264762');d.text((l-4,202),'salin',font=font(24),fill='#264762')
d.text((65,460),'Urutan: A disalin ke B; B disalin ke C.',font=font(29),fill='#17344a')
d.text((65,515),'Sesudah itu, hanya berkas di A yang dihapus.',font=font(29),fill='#17344a')
im.save(p/'06-salinan.png')
