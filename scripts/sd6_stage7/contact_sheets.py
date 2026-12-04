from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,sys,hashlib
from build import *
imgs={}
for s in SUBJECTS:
 for n in range(1,9):
  p=destination(s,n)
  for name,sha in json.loads((p/'review.json').read_text())['sha256_images'].items():
   imgs.setdefault(sha,{'file':str(p/'gambar'/name),'subject':s,'material':n,'name':name,'sha256':sha})
items=list(imgs.values());out=HERE/'visual-review';out.mkdir(exist_ok=True)
for i in range(0,len(items),6):
 sheet=Image.new('RGB',(1400,1370),'white');d=ImageDraw.Draw(sheet)
 for j,record in enumerate(items[i:i+6]):
  im=Image.open(record['file']).convert('RGB');im.thumbnail((690,410));x=(j%2)*700;y=(j//2)*455
  sheet.paste(im,(x,y+35));d.text((x+10,y+10),f'{i+j+1}: {record["subject"]} {record["material"]} / {record["name"]}',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17),fill='black')
 sheet.save(out/f'sheet-{i//6+1:02}.jpg')
(HERE/'VISUAL-MANIFEST.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
print('Distinct images',len(items),'sheets',(len(items)+5)//6)
