"""Original procedure condition cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-212';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-indonesia/04-menulis-petunjuk-atau-prosedur';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'indo3-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-indo3-prosedur-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)













def conditions(n,title,states,desc):
 im,d=base(455,title)
 w=300 if len(states)==3 else 420
 for i,(lab,lines,color) in enumerate(states):
  x=580+(i-(len(states)-1)/2)*(w+35)
  card(d,(int(x-w/2),108,int(x+w/2),416),color)
  text(d,x,156,lab,30)
  d.line((x-w/2+28,194,x+w/2-28,194),fill='#90a9b9',width=3)
  text(d,x,294,lines,26)
 save(n,im,desc)
conditions(70,'Keadaan label',[('A','Kertas kering\nNama belum diperiksa',green),('B','Kertas masih basah\nNama belum diperiksa',blue)],'A dry and B wet; neither name checked.')
conditions(84,'Keadaan tiga label',[('A','Tulisan cocok\nKertas kering',green),('B','Tulisan cocok\nKertas basah',blue),('C','Belum cocok\nKertas kering',warm)],'A matches dry, B matches wet, C mismatch dry.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='212',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='212',cards=cards),ensure_ascii=False,indent=2)+'\n')
