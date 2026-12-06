"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-204';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/04-mencari-dan-memperbaiki-bug';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'coding2-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-koding2-bug-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)







im,d=base(480,'Bandingkan setiap posisi')
for k,(label,seq) in enumerate([('Target','ABCD'),('Percobaan','ADCB')]):
 y=180+166*k;text(d,145,y,label,26)
 for i,a in enumerate(seq):
  x=365+211*i
  card(d,(x-82,y-61,x+82,y+61),[blue,green,warm,'#e9ddf1']['ABCD'.index(a)])
  text(d,x,y,a,40)
  if k==0:text(d,x,94,str(i+1),25)
save(69,im,'Target ABCD, actual ADCB, swap positions 2 and4.')
im,d=base(550,'Empat masukan permainan kartu')
for i,(name,kind,col) in enumerate([('Merah / lingkaran','C','#bb4145'),('Merah / segitiga','T','#bb4145'),('Biru / lingkaran','C','#2b68aa'),('Biru / segitiga','T','#2b68aa')]):
 x=150+285*i;card(d,(x-130,112,x+130,505),'white');text(d,x,147,str(i+1),30)
 if kind=='C':d.ellipse((x-72,193,x+72,337),fill=col,outline=ink,width=4)
 else:d.polygon([(x,185),(x-82,341),(x+82,341)],fill=col,outline=ink,width=4)
 text(d,x,430,name.replace(' / ','\n'),25)
save(94,im,'Four paper cards, Second red triangle and third blue circle distinguish two conditions; fourth blue triangle satisfies neither.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='204',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='204',cards=cards),ensure_ascii=False,indent=2)+'\n')
