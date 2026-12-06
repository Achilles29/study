"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-169';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/logika-dan-berpikir-kritis/01-fakta-pendapat-dan-pertanyaan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'logika2-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-logika2-fakta-{n:03}'+('-v2' if n==25 else '')+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)


red='#c75757'; azure='#468bad'; yellow='#eaba5d';leaf='#74a76f'
def circle(d,x,y,r=46,c=azure):d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
def square(d,x,y,r=46,c=red):d.rectangle((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
def tri(d,x,y,r=46,c=yellow):d.polygon([(x,y-r),(x-r,y+r),(x+r,y+r)],fill=c,outline=ink,width=3)
def flower(d,x,y,r=45):
 for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
  a=x+dx*r*.55;b=y+dy*r*.55;circle(d,a,b,int(r*.45),yellow)
 circle(d,x,y,int(r*.29),red);d.line((x,y+r,x,y+r*2),fill=leaf,width=8)
 d.ellipse((x-45,y+r*1.4,x,y+r*1.7),fill=leaf,outline=ink,width=2)
def umbrella(d,x,y,c):
 d.pieslice((x-85,y-85,x+85,y+85),180,360,fill=c,outline=ink,width=3)
 d.line((x,y,x,y+115),fill=ink,width=6);d.arc((x,y+90,x+50,y+140),0,180,fill=ink,width=6)
im,d=base(300,'Label: empat lingkaran')
for i in range(5):circle(d,180+i*200,175,c=azure)
save(10,im,'Printed erroneous label four; five circles.')
im,d=base(410,'Label: dua payung')
for x,c in [(230,red),(580,azure),(930,yellow)]:umbrella(d,x,195,c)
save(25,im,'Three umbrella illustrations with label claiming two.')
im,d=base(305,'Kartu bentuk')
for x in [180,380]:square(d,x,170,c=red)
for x in [580,780,980]:tri(d,x,170)
save(38,im,'Two red squares and three gold triangles.')
im,d=base(280,'Empat kotak')
for i,c in enumerate([red,red,azure,red]):square(d,230+i*230,160,c=c)
save(54,im,'Three red squares, one blue square.')
im,d=base(414,'Kartu gambar bunga')
for x in [385,775]:flower(d,x,170,65)
save(61,im,'Two stylized flowers, no other flowers.')
im,d=base(410,'Tiga kartu sumber')
for i,k in enumerate('PQR'):
 x=30+375*i;card(d,(x,95,x+350,365),[blue,green,warm][i]);text(d,x+175,130,k,31)
 if k=='P':
  for a in [x+100,x+175,x+250]:flower(d,a,220,30)
 elif k=='Q':
  d.rectangle((x+55,205,x+295,234),fill=azure,outline=ink,width=3);text(d,x+175,270,'Panjang 7 cm',24)
 else:text(d,x+175,245,'Nia: Aku paling\nmenyukai biru.',24)
save(68,im,'P flower count picture, Q length label, R Nia stated fictional preference.')
im,d=base(410,'Membandingkan satuan panjang')
text(d,95,137,'P',29);text(d,95,247,'Q',29)
for i in range(8):
 x=160+i*70;d.rectangle((x,112,x+70,162),fill=blue,outline=ink,width=3)
for i in range(6):
 x=160+i*140;d.rectangle((x,222,x+140,272),fill=green,outline=ink,width=3)
text(d,580,343,'Satu batang panjang = dua batang pendek',25)
save(88,im,'Eight short blocks, six long blocks twice width; diagram starts aligned.')
im,d=base(390,'Kartu dengan sebagian tertutup')
card(d,(100,90,1060,345),'#ffffff')
for x in [225,440,655]:
 circle(d,x,218,r=57,c=azure)
 for dx in [-17,17]:
  for dy in [-17,17]:circle(d,x+dx,218+dy,r=6,c='#ffffff')
d.rectangle((760,82,1070,355),fill='#d9dde1',outline='#7a8791',width=4)
text(d,915,218,'Tertutup\nkertas',26)
save(91,im,'Three visible buttons and opaque paper covering remaining part, no inferred contents.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='169',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='169',cards=cards),ensure_ascii=False,indent=2)+'\n')
