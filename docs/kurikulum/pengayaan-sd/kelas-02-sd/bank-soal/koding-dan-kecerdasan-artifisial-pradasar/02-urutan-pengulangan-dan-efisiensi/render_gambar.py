from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True);f='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n):return ImageFont.truetype(f,n)
im=Image.new('RGB',(1200,500),'#f5f8fc');d=ImageDraw.Draw(im);d.text((40,25),'DUA KELOMPOK KARTU YANG SAMA',font=font(35),fill='#173750')
for bx,label in [(40,'Kelompok 1'),(640,'Kelompok 2')]:
 d.rounded_rectangle((bx,105,bx+520,420),20,fill='white',outline='#2b6387',width=4);d.text((bx+135,125),label,font=font(29),fill='#173750')
 for i,(name,col) in enumerate([('merah','#b93636'),('biru','#28639b'),('kuning','#efd058')]):
  x=bx+25+i*165;d.rounded_rectangle((x,200,x+140,325),12,fill=col,outline='#173750',width=3);d.text((x+13,350),name,font=font(25),fill='#173750')
im.save(p/'02-dua-kelompok.png')
