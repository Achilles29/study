from core import *
from PIL import Image,ImageDraw,ImageFont
files={};f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
for e in json.loads((HERE/'BUILD.json').read_text()):
 p=destination(e['subject'],e['material']);review=json.loads((p/'review.json').read_text())
 for name,h in review['sha256_images'].items():files.setdefault(h,(p/'gambar'/name,e['subject']+' '+str(e['material'])+' '+name[:8]))
items=list(files.values());paths=[];out=HERE/'visual-review';out.mkdir(exist_ok=True)
for offset in range(0,len(items),12):
 group=items[offset:offset+12];sheet=Image.new('RGB',(1200,280*((len(group)+2)//3)),'white');d=ImageDraw.Draw(sheet)
 for i,(path,label)in enumerate(group):
  im=Image.open(path).convert('RGB');im.thumbnail((390,240));x=(i%3)*400;y=(i//3)*280;sheet.paste(im,(x,y));d.text((x+2,y+245),label[:43],font=f,fill='black')
 p=out/f'sheet-{offset//12+1:02}.jpg';sheet.save(p);paths.append(str(p.relative_to(ROOT)))
save(HERE/'VISUAL-MANIFEST.json',{'distinct_images':len(files),'sheets':paths});print('Images',len(files),'sheets',len(paths))
