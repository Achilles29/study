"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-167';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-tari/07-rangkaian-kelompok';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'tari2-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-tari2-rangkaian-{n:03}'+('-v2' if n==92 else '')+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)

def tiles(title,rows):
 im,d=base(160+len(rows)*125,title)
 for i,(label,seq) in enumerate(rows):
  y=145+i*125;text(d,110,y,label,25)
  w=min(190,850//len(seq));start=230
  for j,t in enumerate(seq):
   x=start+j*w;card(d,(x,y-43,x+w-10,y+43),({'Daun':green,'Awan':blue}[t] if title=='Empat kartu motif katalog' else [blue,green,warm][j%3]));text(d,x+(w-10)//2,y,t,25)
 return im
save(42,tiles('Pita motif pembuka dan penutup',[('Pembuka',['Daun','Awan','Bunga']),('Penutup',['Bunga','Awan','?'])]),'Opening leaf/cloud/flower, closing flower/cloud/blank.')
save(61,tiles('Tiga sketsa cerita tari',[('Sketsa 1',['Awan','Daun']),('Sketsa 2',['Awan','Bunga']),('Sketsa 3',['Bunga','Daun'])]),'Shared motif 1–2 cloud, 2–3 flower.')
save(67,tiles('Tiga pita motif',[('Pita 1',list('ABCD')),('Pita 2',list('CDEF')),('Pita 3',list('EFGH'))]),'Three sets printed as labeled strips.')
def boxes(title,n,rows):
 im,d=base(170+len(rows)*100,title);w=min(100,920//n)
 for j in range(n):text(d,190+j*w+w//2,103,str(j+1),22)
 for i,(label,seq) in enumerate(rows):
  y=140+i*100;text(d,90,y+34,label,25)
  for j,t in enumerate(seq):
   x=190+j*w;card(d,(x,y,x+w-5,y+70),green if t else '#ffffff');text(d,x+(w-5)//2,y+35,t,25)
 return im
save(76,boxes('Dua lembar tanda',6,[('A',list('PPPP')+['','']),('B',['','']+list('QQQQ'))]),'P at1–4, Q at3–6.')
save(85,boxes('Tanda bintang pada pita',12,[('A',['']*8+['★']*4),('B',['']*10+['★']*2)]),'Four stars A and two B at final boxes.')
save(92,tiles('Empat kartu motif katalog',[('Kartu',['Daun','Daun','Awan','Awan'])]),'Two identical leaf labels and two identical cloud labels.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='167',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='167',cards=cards),ensure_ascii=False,indent=2)+'\n')
