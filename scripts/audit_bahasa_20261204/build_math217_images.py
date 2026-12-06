"""Original place value math diagrams; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-217';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/matematika/01-bilangan-cacah-sampai-10-000';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'math3-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-math3-bilangan-{n:03}-v2'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)













im,d=base(380,'Garis bilangan')
y=206;d.line((90,y,1070,y),fill=ink,width=5)
d.polygon([(1070,y),(1044,y-15),(1044,y+15)],fill=ink);d.polygon([(90,y),(116,y-15),(116,y+15)],fill=ink)
for i in range(5):
 x=170+205*i;d.line((x,y-22,x,y+22),fill=ink,width=4)
 text(d,x,y+68,['5.870','5.970','6.070','?','6.270'][i],27)
d.arc((580,127,785,207),185,355,fill='#3678a1',width=6)
text(d,682,99,'+100',26,c='#3678a1')
save(11,im,'Five equally spaced marks 5870,5970,6070,unknown,6270; step100.')
im,d=base(620,'Kartu nilai tempat')
for i in range(2):
 x=370+420*i
 card(d,(x-160,109,x+160,279),blue);text(d,x,194,'1.000',49)
for i in range(5):
 x=154+213*i
 card(d,(x-88,345,x+88,512),warm);text(d,x,430,'100',42)
save(26,im,'Two 1000 cards and five 100 cards.')
im,d=base(420,'Tabel nilai tempat')
for i,(label,val,c) in enumerate([('Ribuan','8',blue),('Ratusan','5',warm),('Puluhan','0',green),('Satuan','6',blue)]):
 x=176+270*i;card(d,(x-125,110,x+125,348),c)
 text(d,x,152,label,25);d.line((x-100,183,x+100,183),fill='#90a9b9',width=3);text(d,x,256,val,59)
save(36,im,'Place value table ribuan8 ratusan5 puluhan0 satuan6.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='217',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='217',cards=cards),ensure_ascii=False,indent=2)+'\n')
