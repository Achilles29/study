"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-172';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/logika-dan-berpikir-kritis/04-urutan-dan-kendala-sederhana';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'logika2-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-logika2-urutan-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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


import math
def star(d,x,y,r=42,c=yellow):
 pts=[(x+math.cos(-math.pi/2+k*math.pi/5)*(r if k%2==0 else r*.43),y+math.sin(-math.pi/2+k*math.pi/5)*(r if k%2==0 else r*.43))for k in range(10)]
 d.polygon(pts,fill=c,outline=ink,width=3)
def icon(d,x,y,k,r=38):
 if k=='L':
  d.ellipse((x-r,y-r*.55,x+r,y+r*.55),fill=leaf,outline=ink,width=3);d.line((x-r,y+r*.7,x+r,y-r*.7),fill=ink,width=3)
 elif k=='B':d.rounded_rectangle((x-r,y-r*.65,x+r,y+r*.65),radius=18,fill='#a6aeb9',outline=ink,width=3)
 elif k=='*':star(d,x,y,r)
 elif k=='O':circle(d,x,y,r,azure)
 elif k=='T':tri(d,x,y,r,red)
 else:text(d,x,y,k,30)
def strip(title,seq):
 im,d=base(335,title);w=1060/len(seq);r=int(min(39,w*.30))
 for i,k in enumerate(seq):
  cx=int(50+(i+.5)*w);text(d,cx,105,str(i+1),23)
  card(d,(int(cx-w/2+6),140,int(cx+w/2-6),270),'#d4d8db' if k=='_' else '#ffffff')
  if k!='_':icon(d,cx,204,k,r)
 return im

def bloom(d,x,y,r=35):
 for dx,dy in [(1,0),(0,1),(-1,0),(0,-1)]:circle(d,x+dx*r*.55,y+dy*r*.55,int(r*.45),yellow)
 circle(d,x,y,int(r*.29),red)
def draw_strip(title,seq):
 im,d=base(330,title);w=1060/len(seq);r=int(min(44,w*.30))
 for i,k in enumerate(seq):
  cx=int(50+(i+.5)*w);text(d,cx,105,str(i+1),23)
  card(d,(int(cx-w/2+6),142,int(cx+w/2-6),272),'#ffffff')
  if k=='F':bloom(d,cx,205,r)
  else:icon(d,cx,205,k,r)
 return im
def letters(title,seq):
 im,d=base(315,title);w=1060/len(seq)
 for j,k in enumerate(seq):
  cx=int(50+(j+.5)*w);text(d,cx,105,str(j+1),23);card(d,(int(cx-w/2+6),142,int(cx+w/2-6),265),blue);text(d,cx,203,k,32)
 return im
save(3,draw_strip('Tiga kotak gambar',['*','O','T']),'Star at1, circle at2, triangle at3.')
save(8,draw_strip('Pita gambar',['*','L','O','F','T']),'Star, leaf, circle, flower, triangle; right neighbor of circle flower.')
def line(title,start,end,labels,icons=False):
 im,d=base(355,title)
 left=100;right=1060;gap=(right-left)/(end-start);y=245
 d.line((left,y,right,y),fill=ink,width=5)
 for n in range(start,end+1):
  x=left+(n-start)*gap;d.line((x,y-15,x,y+15),fill=ink,width=4);text(d,x,y+45,str(n),24)
  if n in labels:
   if icons:icon(d,x,150,labels[n],32)
   else:text(d,x,159,labels[n],29)
 return im
save(17,line('Tiga simbol pada garis angka',0,2,{0:'*',1:'O',2:'T'},True),'Star at0, circle1, triangle2, equally spaced.')
save(24,draw_strip('Tiga kartu gambar',['*','L','O']),'Star then leaf then circle.')
save(31,letters('Empat kotak kartu',['C','?','?','D']),'C first, D last; two middle unknown.')
save(33,draw_strip('Lima kartu gambar',['O','L','*','F','T']),'Leaf #2, triangle #5; two intervening symbols.')
save(50,line('Empat titik pada gambar',1,4,{1:'P',2:'Q',3:'R',4:'S'}),'P,Q,R,S at equally spaced marks1–4.')
save(58,line('Tanda pada garis gambar',1,5,{1:'T',3:'R',4:'S'}),'T1,R3,S4, equal printed gaps.')
save(67,line('Enam tanda angka',1,6,{2:'P',5:'Q'}),'P2 and Q5 on equally spaced number line.')
save(78,letters('Lima kotak kartu',['A','?','?','?','E']),'A first, E last, three unfilled middle boxes.')
save(84,line('Tanda pada garis angka',0,10,{2:'*',10:'O'},True),'Star2 and circle10, printed unit intervals.')
save(92,line('Lima tanda angka pada gambar',1,5,{1:'P',5:'Q'}),'P1,Q5, equal spacing.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='172',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='172',cards=cards),ensure_ascii=False,indent=2)+'\n')
