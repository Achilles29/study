"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-202';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/02-urutan-pengulangan-dan-efisiensi';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'coding2-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-koding2-pengulangan-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)






im,d=base(480,'Jumlah keping pada hasil akhir')
for k,(lab,n,col) in enumerate([('Merah',4,'#bb4145'),('Biru',6,'#2b68aa')]):
 y=162+k*176
 text(d,130,y,lab,31)
 for i in range(n):
  x=288+i*132
  d.rounded_rectangle((x-47,y-53,x+47,y+53),radius=9,fill=col,outline=ink,width=3)
 text(d,1080,y,str(n),32)
save(80,im,'Four red and six blue, displayed by color count not original order.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='202',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='202',cards=cards),ensure_ascii=False,indent=2)+'\n')
