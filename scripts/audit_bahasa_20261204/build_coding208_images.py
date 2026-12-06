"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-208';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/08-etika-izin-dan-bantuan-dewasa';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'coding2-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-koding2-etika-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)











im,d=base(560,'Catatan persiapan kegiatan rekaan')
for i,(label,val,good) in enumerate([('Izin pembuat untuk bahan','Sudah',True),('Izin guru untuk alat','Sudah',True),('Izin guru untuk bahan','Belum',False),('Tinjauan versi','Belum',False)]):
 y=132+i*112
 card(d,(37,y-42,740,y+42),blue)
 text(d,390,y,label,30)
 card(d,(764,y-42,1123,y+42),green if good else warm)
 text(d,943,y,val,31)
save(88,im,'Maker material consent yes; teacher tool consent yes; teacher material consent pending; final review pending.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='208',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='208',cards=cards),ensure_ascii=False,indent=2)+'\n')
