"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-201';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/01-algoritma-untuk-tugas-sehari-hari';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'coding2-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-koding2-algoritma-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)





im,d=base(540,'Empat keping pilihan')
for i,(name,kind,col) in enumerate([('Lingkaran merah','C','#bb4145'),('Lingkaran biru','C','#2b68aa'),('Segitiga merah','T','#bb4145'),('Segitiga biru','T','#2b68aa')]):
 x=150+285*i;card(d,(x-130,115,x+130,494),'white')
 if kind=='C':d.ellipse((x-76,180,x+76,332),fill=col,outline=ink,width=4)
 else:d.polygon([(x,171),(x-85,335),(x+85,335)],fill=col,outline=ink,width=4)
 text(d,x,423,name.replace(' ','\n'),26)
save(73,im,'Four shape-color combinations, only blue circle/red triangle fulfills three constraints.')
im,d=base(420,'Keping yang tersedia')
for i,(lab,col) in enumerate([('Merah','#bb4145'),('Merah','#bb4145'),('Biru','#2b68aa'),('Biru','#2b68aa')]):
 x=150+285*i
 d.rounded_rectangle((x-90,123,x+90,292),radius=12,fill=col,outline=ink,width=4)
 text(d,x,344,lab,27)
text(d,580,390,'Susun ulang keempat keping sesuai petunjuk.',23)
save(98,im,'Inventory two red two blue with readable text labels; picture not the expected final arrangement.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='201',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='201',cards=cards),ensure_ascii=False,indent=2)+'\n')
