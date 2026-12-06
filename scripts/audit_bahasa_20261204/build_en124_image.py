"""Original abstract language flashcard board, no map of real premises."""
from pathlib import Path
import hashlib,io,json
from PIL import Image,ImageDraw,ImageFont
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-124';assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/bahasa-inggris/04-tempat-di-sekolah';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
im=Image.new('RGB',(1160,565),'#eff5f8');d=ImageDraw.Draw(im);ink='#263d52';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,t,z=28):d.text((x,y),t,font=ImageFont.truetype(font,z),fill=ink,anchor='mm')
txt(580,39,'Papan kartu kosakata',32)
txt(580,82,'Model kertas: kartu, bukan denah bangunan',22)
labels=[['library','classroom','office'],['garden','canteen','playground']]
colors=['#dcecf3','#f8e6c9','#e7dcf2']
for r,row in enumerate(labels):
 for c,label in enumerate(row):
  x=60+c*360;y=123+r*166
  d.rounded_rectangle((x,y,x+320,y+125),radius=13,fill=colors[c],outline=ink,width=3);txt(x+160,y+62,label,32)
txt(580,493,'next to = bersisian langsung pada baris yang sama',23)
txt(580,535,'opposite = kolom yang sama pada dua baris berbeda',23)
name='revisi-en2-tempat-papan-kartu.png';p=out/name;b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue()
if p.exists():assert p.read_bytes()==data
else:p.write_bytes(data)
h=hashlib.sha256(data).hexdigest()
nums=[31,36,61,66,78,89,92,95]
author={int(x.split('|')[0]):x.split('|')[4]for x in (H/'en2-04.txt').read_text().splitlines()}
assert set(nums)=={int(x.split('|')[0])for x in (H/'en2-04.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='124',folder=folder,files={name:h}),indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Paper flashcard grid; not a building map, no paths or access rules.',cards={str(n):dict(file=name,answer=author[n],description='two rows, top library classroom office, bottom garden canteen playground; same-column opposite, adjacent same row next to')for n in nums}),ensure_ascii=False,indent=2)+'\n')
print(name,h)
