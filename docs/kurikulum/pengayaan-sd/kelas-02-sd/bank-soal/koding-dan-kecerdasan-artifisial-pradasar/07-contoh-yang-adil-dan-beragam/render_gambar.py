from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
def font(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
im=Image.new('RGB',(1150,850),'#f3f7fb');d=ImageDraw.Draw(im);d.text((40,25),'CONTOH GAMBAR RUMAH',font=font(37),fill='#193c52')
for x,y,k,col,w,h in [(40,100,'P','#b73a3a',220,135),(605,100,'Q','#b73a3a',280,120),(40,465,'R','#b73a3a',180,170),(605,465,'S','#2d6da3',220,135)]:
 d.rounded_rectangle((x,y,x+505,y+330),20,fill='white',outline='#406078',width=3);d.text((x+20,y+15),k,font=font(42),fill='#193c52');cx=x+255;bottom=y+260;left=cx-w//2;right=cx+w//2;top=bottom-h
 d.rectangle((left,top,right,bottom),fill=col,outline='#233b4c',width=3);d.polygon([(left-20,top),(cx,top-65),(right+20,top)],fill='#6d4f3a',outline='#233b4c',width=3);d.rectangle((cx-23,bottom-70,cx+23,bottom),fill='#f5d6a4',outline='#233b4c',width=3);d.rectangle((left+24,top+27,left+61,top+61),fill='#c2e6f2',outline='#233b4c',width=2)
 d.text((x+170,y+282),'merah'if k!='S'else'biru',font=font(31),fill='#193c52')
im.save(p/'07-rumah-beragam.png')
