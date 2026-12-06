"""Original poem illustration cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-213';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-indonesia/05-membaca-puisi-dan-memahami-pilihan-kata';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'indo3-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-indo3-puisi-{n:03}-v2'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)













im,d=base(550,'Ilustrasi puisi')
# Flower, butterfly wings
d.line((579,340,580,507),fill='#53835b',width=12)
d.ellipse((486,400,579,458),fill='#82b878',outline='#436b4a',width=4)
d.ellipse((580,422,674,473),fill='#82b878',outline='#436b4a',width=4)
for x,y in [(530,315),(630,315),(580,270),(580,360)]:
 d.ellipse((x-55,y-48,x+55,y+48),fill='#b88ad7',outline=ink,width=3)
d.ellipse((538,289,622,369),fill='#f6d280',outline=ink,width=3)
d.ellipse((446,132,573,284),fill='#f3d24e',outline=ink,width=4)
d.ellipse((587,132,714,284),fill='#f3d24e',outline=ink,width=4)
d.ellipse((489,235,573,310),fill='#f3d24e',outline=ink,width=4)
d.ellipse((587,235,671,310),fill='#f3d24e',outline=ink,width=4)
d.ellipse((566,154,594,309),fill=ink)
d.line((580,164,549,122),fill=ink,width=4);d.line((580,164,611,122),fill=ink,width=4)
save(4,im,'Yellow butterfly over a purple flower.')
im,d=base(560,'Bingkai puisi')
d.rounded_rectangle((285,114,875,520),radius=28,fill='white',outline=ink,width=3)
# curved border along edges only, not over text
for b in [(308,137,476,305),(684,137,852,305),(308,325,476,493),(684,325,852,493)]:
 d.arc(b,0,360,fill='#608e9c',width=9)
# use pale cream opaque text panel in center, clearly no contact with curves
d.rounded_rectangle((454,219,706,415),radius=12,fill='#fff2d7',outline='#b0a584',width=2)
text(d,580,260,'PUISI',26)
text(d,580,333,'Kata-kata\nterbaca',25)
save(69,im,'Curved motifs around edges with words clearly visible in center.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='213',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='213',cards=cards),ensure_ascii=False,indent=2)+'\n')
