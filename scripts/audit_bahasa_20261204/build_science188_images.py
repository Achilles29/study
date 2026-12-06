"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-188';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sains-olimpiade-ipa/04-perubahan-karena-pemanasan-dan-pendinginan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'science2-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sains2-wujud-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)



def cube(d,x,y):
 d.polygon([(x,y-65),(x+65,y-30),(x,y+5),(x-65,y-30)],fill='#d9f4fb',outline=ink,width=3)
 d.polygon([(x-65,y-30),(x,y+5),(x,y+70),(x-65,y+35)],fill='#a9d5e5',outline=ink,width=3)
 d.polygon([(x+65,y-30),(x,y+5),(x,y+70),(x+65,y+35)],fill='#7eb6d1',outline=ink,width=3)
def drop(d,x,y):
 d.polygon([(x,y-65),(x-45,y+5),(x-40,y+40),(x,y+58),(x+40,y+40),(x+45,y+5)],fill='#78bddd',outline=ink,width=3)
def snow(d,x,y):
 for dx,dy in [(0,65),(56,32),(56,-32)]:
  d.line((x-dx,y-dy,x+dx,y+dy),fill='#6ea5c5',width=10)
def panels(title,items):
 im,d=base(440,title);w=1060/len(items)
 for i,(lab,kind,caption) in enumerate(items):
  x=int(50+(i+.5)*w);card(d,(int(x-w/2+6),90,int(x+w/2-6),400),'#ffffff')
  text(d,x,130,lab,28)
  if kind=='ice':cube(d,x,240)
  elif kind=='liquid':drop(d,x,240)
  elif kind=='snow':snow(d,x,240)
  else:text(d,x,240,'Lambang gas',24)
  text(d,x,355,caption,25)
 return im
save(62,panels('Pameran wujud air',[('P','ice','Es batu'),('Q','liquid','Genangan'),('R','snow','Salju'),('S','gas','Uap air')]),'P/R solid, Q liquid and S gas symbol.')
save(83,panels('Label wujud pada tiga panel',[('1','ice','Padat'),('2','liquid','Gas'),('3','ice','Padat')]),'Middle shows liquid droplet mislabeled gas; first and third ice correctly labeled solid.')
im,d=base(600,'Catatan jumlah gambar')
for x,t in [(200,'Halaman'),(580,'Air padat'),(960,'Air cair')]:text(d,x,104,t,25)
for i,(lab,a,b) in enumerate([('P',3,5),('Q',4,4),('R',6,1),('S',2,6)]):
 y=145+i*105;card(d,(30,y,1130,y+86),blue)
 for x,t in [(200,lab),(580,str(a)),(960,str(b))]:text(d,x,y+43,t,30)
save(94,im,'P 3+5, Q 4+4, R 6+1, S 2+6.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='188',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='188',cards=cards),ensure_ascii=False,indent=2)+'\n')
