"""Original learning pictograms; not reproductions of the official state emblem."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math, hashlib, json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-27';S.mkdir(exist_ok=True)
assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-01-sd/bank-soal/pendidikan-pancasila/03-garuda-dan-simbol-pancasila'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#23354b';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def icon(name):
 im=Image.new('RGB',(360,360),'white');d=ImageDraw.Draw(im)
 if name=='star':
  pts=[]
  for i in range(10):
   a=-math.pi/2+i*math.pi/5;r=137 if i%2==0 else 56
   pts.append((180+r*math.cos(a),184+r*math.sin(a)))
  d.polygon(pts,fill='#e9b520',outline='#946800',width=5)
 elif name=='chain':
  # Alternating round and rounded-square links, with overlaps for a connected chain.
  d.ellipse((43,51,174,182),outline='#a66c14',width=34)
  d.rounded_rectangle((121,129,244,252),radius=20,outline='#e2a832',width=33)
  d.ellipse((197,203,328,334),outline='#a66c14',width=34)
  d.arc((43,51,174,182),0,90,fill='#a66c14',width=34)
  d.arc((197,203,328,334),180,270,fill='#a66c14',width=34)
 elif name=='tree':
  d.polygon([(154,294),(162,155),(138,113),(154,110),(180,150),(207,105),(223,117),(194,160),(206,294),(245,315),(116,315)],fill='#895434',outline='#633e26',width=4)
  for x,y,r in [(89,133,66),(147,91,71),(224,92,68),(272,141,62),(164,145,81),(229,152,61)]:
   d.ellipse((x-r,y-r,x+r,y+r),fill='#2d8651',outline='#1b6039',width=4)
  for x,y,z in [(90,176,258),(115,183,282),(234,190,264),(263,180,244),(285,173,259)]:
   d.line([(x,y),(x-4,z-18),(x+2,z)],fill='#775335',width=4)
  d.line((59,315,301,315),fill='#7c8d62',width=4)
 elif name=='bull':
  d.polygon([(124,105),(81,99),(49,72),(34,32),(24,67),(39,107),(68,141),(119,153)],fill='#f7ead1',outline=ink,width=5)
  d.polygon([(236,105),(279,99),(311,72),(326,32),(336,67),(321,107),(292,141),(241,153)],fill='#f7ead1',outline=ink,width=5)
  d.ellipse((41,135,140,183),fill='#34302e',outline=ink,width=4);d.ellipse((220,135,319,183),fill='#34302e',outline=ink,width=4)
  d.polygon([(112,113),(148,101),(212,101),(248,113),(264,179),(238,261),(207,293),(153,293),(122,261),(96,179)],fill='#423c36',outline=ink,width=5)
  d.ellipse((121,205,239,291),fill='#d4b3a0',outline=ink,width=4)
  for x in (137,205):
   d.ellipse((x,151,x+22,171),fill='white');d.ellipse((x+7,155,x+14,164),fill=ink)
  for x in (147,197):d.ellipse((x,232,x+16,247),fill='#3b302d')
 elif name in ('rice','cotton','ricecotton'):
  def rice(cx):
   for j in range(3):
    dx=(j-1)*39
    d.line([(cx,312),(cx+dx//2,181),(cx+dx,66)],fill='#5b773b',width=5)
    for k in range(5):
     x=cx+dx-(dx*k//6);y=78+k*23
     for sign in (-1,1):
      box=(x+sign*14-8,y-10,x+sign*14+8,y+12)
      d.ellipse(box,fill='#d5ab44',outline='#96762b',width=2)
   d.polygon([(cx,298),(cx-67,236),(cx-50,274)],fill='#4d874a')
   d.polygon([(cx,298),(cx+65,231),(cx+44,273)],fill='#4d874a')
  def cotton(cx):
   d.line([(cx,312),(cx,182),(cx+3,75)],fill='#396d44',width=7)
   for x,y in [(cx-43,170),(cx+44,213),(cx+1,90)]:
    d.line([(cx, min(y+63,280)),(x,y+22)],fill='#396d44',width=5)
    for ox,oy in [(-15,0),(15,0),(0,-15)]:
     d.ellipse((x+ox-23,y+oy-23,x+ox+23,y+oy+23),fill='#fffdf6',outline='#8191a0',width=3)
    d.polygon([(x-24,y+14),(x,y+34),(x+24,y+14),(x,y+22)],fill='#478554',outline='#396d44')
  if name=='rice':rice(180)
  elif name=='cotton':cotton(180)
  else:rice(100);cotton(256)
 else:raise ValueError(name)
 return im
cards={
2:['star'],4:['chain'],6:['tree'],8:['bull'],10:['ricecotton'],
31:['tree','star','chain','ricecotton'],
35:['ricecotton','bull','chain','tree'],
40:['star','chain','tree'],
48:['tree','chain','star','bull'],
54:['rice'],
65:['chain','ricecotton','star','bull','tree'],
74:['chain','tree','bull'],
90:['star','tree','star','bull','ricecotton'],
97:['rice','cotton','tree','ricecotton'],
}
files={};records={}
for n,names in cards.items():
 w=1000;h=440;im=Image.new('RGB',(w,h),'#f7f9fc');d=ImageDraw.Draw(im)
 d.text((35,22),'Kartu belajar simbol Pancasila',font=ImageFont.truetype(font,31),fill=ink)
 count=len(names);gap=18;base=(w-60-gap*(count-1))//count;tile=min(base,340)
 start=(w-count*tile-(count-1)*gap)//2;top=94
 for i,name in enumerate(names):
  x=start+i*(tile+gap)
  d.rounded_rectangle((x,top,x+tile,top+300),radius=15,fill='white',outline='#b4c4d3',width=3)
  size=min(tile-14,260);a=icon(name).resize((size,size),Image.LANCZOS)
  im.paste(a,(x+(tile-size)//2,top+32+(245-size)//2))
  if count>1:
   mark=('234'[i] if n==74 else chr(65+i))
   d.text((x+12,top+9),mark,font=ImageFont.truetype(font,30),fill=ink)
 filename=f'revisi-garuda-{n:03}.png';p=out/filename
 # Never overwrite a different asset, even before publication.
 import io
 b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue()
 if p.exists():assert p.read_bytes()==data,filename
 else:p.write_bytes(data)
 files[filename]=hashlib.sha256(data).hexdigest();records[str(n)]={'file':filename,'symbols':names,'labels':list('234') if n==74 else [chr(65+i) for i in range(count)] if count>1 else []}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='27',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Pillow drawn icons; not copy of national emblem; diagram only; no external artwork',cards=records),ensure_ascii=False,indent=2)+'\n')
# Contact sheet for visual review at actual icon scale.
sheet=Image.new('RGB',(1000,1610),'white')
for idx,(n,_) in enumerate(cards.items()):
 im=Image.open(out/records[str(n)]['file']).resize((500,220))
 sheet.paste(im,((idx%2)*500,(idx//2)*230))
 ImageDraw.Draw(sheet).text(((idx%2)*500+8,(idx//2)*230+222),str(n),fill='black')
sheet.save('/tmp/audit-p1-03.png')
print('built',len(files),'original learning cards')
