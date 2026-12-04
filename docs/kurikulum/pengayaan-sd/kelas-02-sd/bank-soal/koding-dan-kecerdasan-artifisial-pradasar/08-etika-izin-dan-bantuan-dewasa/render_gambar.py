from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
def font(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
im=Image.new('RGB',(1170,900),'#f3f7fb');d=ImageDraw.Draw(im);d.text((40,25),'CATATAN IZIN KARYA REKAAN',font=font(37),fill='#193c52')
for x,y,k,kelas,unggah in [(40,110,'P','ya','tidak'),(620,110,'Q','ya','ya'),(40,500,'R','belum dijawab','belum dijawab'),(620,500,'S','tidak','tidak')]:
 d.rounded_rectangle((x,y,x+510,y+350),18,fill='white',outline='#406078',width=3);d.text((x+25,y+20),'Karya '+k,font=font(39),fill='#193c52');d.text((x+25,y+110),'Kelas:',font=font(31),fill='#193c52');d.text((x+25,y+153),kelas,font=font(34),fill='#164b35'if kelas=='ya'else'#8c3535');d.text((x+25,y+225),'Unggah:',font=font(31),fill='#193c52');d.text((x+25,y+268),unggah,font=font(34),fill='#164b35'if unggah=='ya'else'#8c3535')
im.save(p/'08-kartu-izin.png')
im=Image.new('RGB',(1170,850),'#f3f7fb');d=ImageDraw.Draw(im);d.text((35,25),'LEMBAR REKAAN UNTUK DITINJAU',font=font(35),fill='#193c52')
for x,y,k,what in [(40,110,'A','gambar'),(620,110,'B','kolom nama'),(40,480,'C','kolom kontak'),(620,480,'D','gambar')]:
 d.rounded_rectangle((x,y,x+510,y+320),18,fill='white',outline='#406078',width=3);d.text((x+25,y+22),k+' — '+what,font=font(33),fill='#193c52')
 if k=='A':d.ellipse((x+165,y+110,x+345,y+270),fill='#3b79aa',outline='#193c52',width=3)
 elif k=='D':d.polygon([(x+255,y+100),(x+150,y+270),(x+360,y+270)],fill='#d89d2c',outline='#193c52',width=3)
 else:
  d.rounded_rectangle((x+25,y+115,x+485,y+240),10,fill='#fbe8e3',outline='#a65241',width=2);d.text((x+60,y+150),'(contoh rekaan)',font=font(34),fill='#7c3329')
im.save(p/'08-lembar-tinjau.png')
