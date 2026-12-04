from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math
OUT=Path('/tmp/sd4-bank-diagrams');OUT.mkdir(exist_ok=True);FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def grid(cols,rows,colored=None):
 name=f'kisi-{cols}x{rows}'+(f'-warna-{colored}'if colored is not None else'')+'.png';p=OUT/name
 cell=46 if cols>=8 else 65;width=max(520,cols*cell+100);height=rows*cell+130;im=Image.new('RGB',(width,height),'#f4f8fd');d=ImageDraw.Draw(im);d.text((30,22),f'{cols} kolom × {rows} baris',font=ImageFont.truetype(FONT,25),fill='#173250');x0=(width-cols*cell)//2;y0=75
 for y in range(rows):
  for x in range(cols):d.rectangle((x0+x*cell,y0+y*cell,x0+(x+1)*cell,y0+(y+1)*cell),fill='#4585c4'if colored is not None and y*cols+x<colored else'white',outline='#173250',width=2)
 im.save(p);return p

def clock():
 p=OUT/'muka-jam.png';im=Image.new('RGB',(520,520),'#f4f8fd');d=ImageDraw.Draw(im);d.ellipse((60,60,460,460),fill='white',outline='#173250',width=4)
 for n in range(1,13):
  a=math.radians(n*30-90);x=260+164*math.cos(a);y=260+164*math.sin(a);d.text((x,y),str(n),font=ImageFont.truetype(FONT,28),anchor='mm',fill='#173250')
 d.ellipse((254,254,266,266),fill='#173250');im.save(p);return p
