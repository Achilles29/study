"""Original interview note cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-211';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-indonesia/03-bertanya-serta-melaporkan-hasil-wawancara-sederhana';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'indo3-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-indo3-wawancara-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)













def two(title,heading1,body1,heading2,body2,n,description):
 im,d=base(490,title)
 for x,heading,body,c in [(302,heading1,body1,blue),(858,heading2,body2,warm)]:
  card(d,(x-260,105,x+260,450),c);text(d,x,153,heading,27)
  d.line((x-217,185,x+217,185),fill='#90a9b9',width=3)
  text(d,x,310,body,27)
 save(n,im,description)
two('Catatan pameran kelas','Catatan A','Hari: Jumat\nMulai: pukul 08.00\nTempat: aula','Catatan B','Hari: Sabtu\nMulai: pukul 08.00\nTempat: aula',34,'Same time and venue; Friday vs Saturday.')
two('Letak buku','Jawaban pustakawan','Rak atas: puisi\nRak tengah: pengetahuan\nRak bawah: cerita','Catatan kelompok','Rak atas: cerita\nRak tengah: pengetahuan\nRak bawah: puisi',78,'Correct upper poetry, middle knowledge, lower stories; notes reversed top/bottom.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='211',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='211',cards=cards),ensure_ascii=False,indent=2)+'\n')
