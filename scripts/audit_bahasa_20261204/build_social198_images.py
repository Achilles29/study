"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-198';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sosial-olimpiade-ips/06-barang-jasa-dan-proses-produksi';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'social2-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sosial2-barang-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)





im,d=base(490,'Kelengkapan tiga sampul')
for i,(label,rows) in enumerate([('P',['Judul','Nama penulis']),('Q',['Judul','Ilustrasi']),('R',['Judul','Nama penulis','Ilustrasi'])]):
 x=210+370*i
 card(d,(x-168,106,x+168,455),'white')
 text(d,x,150,label,36)
 for j,name in enumerate(rows):
  y=220+j*85
  card(d,(x-137,y-30,x+137,y+30),[blue,green,warm][j])
  text(d,x,y,name,24)
save(93,im,'P: title and author; Q: title and illustration; R: all three.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='198',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='198',cards=cards),ensure_ascii=False,indent=2)+'\n')
