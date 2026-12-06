"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-203';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/03-kondisi-dan-keputusan-bercabang';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'coding2-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-koding2-kondisi-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)






im,d=base(565,'Empat kartu uji tanpa titik')
for i,(name,kind,col) in enumerate([('Merah / lingkaran','C','#bb4145'),('Biru / lingkaran','C','#2b68aa'),('Merah / segitiga','T','#bb4145'),('Biru / segitiga','T','#2b68aa')]):
 x=150+285*i;card(d,(x-130,112,x+130,502),'white')
 if kind=='C':d.ellipse((x-74,173,x+74,321),fill=col,outline=ink,width=4)
 else:d.polygon([(x,164),(x-84,325),(x+84,325)],fill=col,outline=ink,width=4)
 text(d,x,405,name.replace(' / ','\n'),25)
 text(d,x,469,'0 titik',25)
text(d,580,540,'Setiap kartu hanya mewakili satu gabungan ciri.',22)
save(64,im,'Four combinations, no dots. Each needs one matching with dot to cover 2×2×2.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='203',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='203',cards=cards),ensure_ascii=False,indent=2)+'\n')
