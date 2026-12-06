"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-200';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sosial-olimpiade-ips/08-wawancara-dan-kesimpulan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'social2-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sosial2-wawancara-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)





im,d=base(390,'Jumlah ilustrasi pilihan')
for i,(code,values) in enumerate([('A','1 atau 2'),('B','2 atau 3'),('C','tepat 2')]):
 x=210+370*i
 card(d,(x-168,110,x+168,347),[blue,green,warm][i]);text(d,x,155,'Catatan '+code,28);text(d,x,250,values,36)
save(81,im,'A 1 or2, B2 or3, C exactly2; total6 yields A1 B3 or A2 B2.')
im,d=base(460,'Isi tiga catatan tentang satu buku')
for i,(code,labels) in enumerate([('A',['Tema','Judul']),('B',['Judul','Nama penulis']),('C',['Tema'])]):
 x=210+370*i;card(d,(x-166,110,x+166,420),'white');text(d,x,154,'Catatan '+code,29)
 for j,label in enumerate(labels):
  y=246+103*j;card(d,(x-139,y-35,x+139,y+35),[blue,green,warm][j]);text(d,x,y,label,27)
save(89,im,'A theme/title, B title/author, C theme only; AB or BC cover all.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='200',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='200',cards=cards),ensure_ascii=False,indent=2)+'\n')
