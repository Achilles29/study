"""Original editing cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-216';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-indonesia/08-merevisi-ejaan-dan-urutan-paragraf';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'indo3-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-indo3-ejaan-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)













im,d=base(665,'Tiga potongan cerita')
for i,(letter,lines,color) in enumerate([('A','Sesudah kartu selesai, kami\nmenyimpannya ke dalam map.',blue),('B','Pada hari senin, kami\nmenyiapkan kertas warna.',warm),('C','Kertas itu dilipat menjadi kartu,\nlalu kami menulis ucapan.',green)]):
 y=98+i*178;card(d,(78,y,1082,y+156),color);card(d,(100,y+42,210,y+114),'white');text(d,155,y+78,letter,31)
 text(d,640,y+78,lines,27)
save(61,im,'Unordered A after finish; B starts senin lowercase prepare paper; C fold and write.')
im,d=base(475,'Draf pengumuman')
card(d,(177,113,983,425),'#fff7e9')
text(d,580,178,'PAJANGAN KARYA',35)
d.line((225,228,935,228),fill='#90a9b9',width=4)
text(d,580,322,'Pada hari senin, karya kami\ndi pajang didepan kelas.',37)
save(90,im,'Deliberate three spelling mistakes: senin, di pajang, didepan.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='216',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='216',cards=cards),ensure_ascii=False,indent=2)+'\n')
