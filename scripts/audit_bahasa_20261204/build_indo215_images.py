"""Original evidence comparison cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-215';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-indonesia/07-menyampaikan-pendapat-dengan-alasan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'indo3-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-indo3-pendapat-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)













def comparisons(n,title,states,desc):
 im,d=base(470,title)
 w=336 if len(states)==3 else 450
 for i,(lab,lines,color) in enumerate(states):
  x=580+(i-(len(states)-1)/2)*(w+24)
  card(d,(int(x-w/2),108,int(x+w/2),430),color)
  text(d,x,155,lab,31)
  d.line((x-w/2+24,194,x+w/2-24,194),fill='#90a9b9',width=3)
  text(d,x,306,lines,24)
 save(n,im,desc)
comparisons(61,'Hasil uji sampul majalah',[('A','Judul terbaca\nRuang gambar\ntidak cukup',warm),('B','Judul sulit dibaca\nRuang gambar\ncukup',blue),('C','Judul terbaca\nRuang gambar\ncukup',green)],'C only both criteria.')
comparisons(74,'Hasil pemeriksaan rencana',[('A','Bahan lengkap\nWaktu tidak cukup',warm),('B','Bahan belum lengkap\nWaktu cukup',blue)],'Neither option meets both criteria.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='215',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='215',cards=cards),ensure_ascii=False,indent=2)+'\n')
