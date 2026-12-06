"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-205';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/05-data-label-dan-pengelompokan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'coding2-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-koding2-data-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)








im,d=base(550,'Periksa pasangan gambar dan label')
for k,(label,seq) in enumerate([('Label benar','ABCD'),('Label tercatat','CDAB')]):
 y=285+k*164;text(d,145,y,label,26)
 for i,a in enumerate(seq):
  x=365+211*i
  if k==0:
   text(d,x,99,f'Gambar {i+1}',23)
   d.rounded_rectangle((x-47,143,x+47,205),radius=8,fill=[blue,green,warm,'#e9ddf1'][i],outline=ink,width=3)
  card(d,(x-78,y-52,x+78,y+52),[blue,green,warm,'#e9ddf1']['ABCD'.index(a)])
  text(d,x,y,a,38)
save(73,im,'Expected ABCD but recorded CDAB; need swap labels 1/3 and2/4.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='205',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='205',cards=cards),ensure_ascii=False,indent=2)+'\n')
