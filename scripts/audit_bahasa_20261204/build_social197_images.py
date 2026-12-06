"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-197';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sosial-olimpiade-ips/05-uang-harga-dan-keputusan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'social2-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sosial2-uang-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)




def packages(title,rows):
 im,d=base(520,title);text(d,580,88,'Harga rekaan dalam kupon permainan',24);w=1060/len(rows)
 for i,(lab,n,cost)in enumerate(rows):
  x=int(50+(i+.5)*w);card(d,(int(x-w/2+5),130,int(x+w/2-5),478),'white');text(d,x,177,lab,27)
  # fan of printed cards / covers, each separate line
  for j in range(n):
   dx=x+(j-(n-1)/2)*40
   d.rounded_rectangle((int(dx-34),222+j%2*21,int(dx+34),322+j%2*21),radius=5,fill=blue,outline=ink,width=3)
  text(d,x,382,f'{n} buah',28);text(d,x,441,f'{cost} kupon',31)
 return im
save(72,packages('Pilihan sampul buku',[('Satuan',1,2),('Paket kecil',3,5),('Paket besar',5,8)]),'Single 1/2, small3/5, large5/8; two minimum seven-item purchases cost12.')
save(85,packages('Dua paket kartu gambar',[('Paket A',4,5),('Paket B',3,5)]),'A four for5, B three for5; two B exact six at cost10.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='197',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='197',cards=cards),ensure_ascii=False,indent=2)+'\n')
