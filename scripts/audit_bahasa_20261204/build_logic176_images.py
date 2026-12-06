"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-176';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/logika-dan-berpikir-kritis/08-kesimpulan-dan-bukti';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'logika2-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-logika2-bukti-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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

def pane(title,data):
 im,d=base(410,title);w=1060/len(data)
 for i,(label,shape,size,c,num)in enumerate(data):
  x=int(50+(i+.5)*w);card(d,(int(x-w/2+7),100,int(x+w/2-7),370),blue);text(d,x,135,label,30)
  if shape=='flower':bloom(d,x,235,size)
  elif shape=='leaf':icon(d,x,235,'L',size)
  elif shape=='square':square(d,x,235,size,c)
  elif shape=='circle':circle(d,x,235,size,c)
  elif shape=='triangle':tri(d,x,235,size,c)
  elif shape=='star':star(d,x,235,size,c)
  elif shape=='heart':
   r=size;pts=[]
   for k in range(180):
    a=2*math.pi*k/180;xx=16*math.sin(a)**3;yy=13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a)
    pts.append((x+r*xx/17,235-r*yy/17))
   d.polygon(pts,fill=c,outline=ink,width=3)
  if num:text(d,x,331,num,25)
 return im

def table(title,headers,data):
 im,d=base(180+len(data)*95,title);xs=[int(1160*(i+.5)/len(headers))for i in range(len(headers))]
 for x,h in zip(xs,headers):text(d,x,108,h,24)
 for i,row in enumerate(data):
  y=155+i*95;card(d,(25,y,1135,y+80),blue)
  for x,t in zip(xs,row):
   color={'✓':'#24785c','×':'#ba4848'}.get(t,ink);text(d,x,y+40,str(t),27,color)
 return im


im,d=base(495,'Satu kartu gambar pensil')
card(d,(95,85,1065,450),'#ffffff')
for i in range(4):
 y=145+i*85;d.rectangle((260,y-15,735,y+15),fill=yellow,outline=ink,width=3);d.rectangle((230,y-15,260,y+15),fill='#d78b9c',outline=ink,width=3);d.polygon([(735,y-15),(800,y),(735,y+15)],fill='#d6b78a',outline=ink,width=3);d.polygon([(785,y-4),(800,y),(785,y+4)],fill=ink)
save(2,im,'Four identical pencil drawings in a single card.')
def unknown_shapes(title,seq):
 im,d=base(340,title);w=1060/len(seq)
 for i,k in enumerate(seq):
  cx=int(50+(i+.5)*w);text(d,cx,105,str(i+1),24);card(d,(int(cx-w/2+6),143,int(cx+w/2-6),275),'#dfe4e7' if k=='?'else '#ffffff')
  icon(d,cx,208,k,int(min(43,w*.28)))
 return im
save(23,unknown_shapes('Dua bentuk diketahui, empat belum',['*','*','?','?','?','?']),'Two visible stars, four unknown types represented by ?. No physical hidden item.')
save(32,unknown_shapes('Lima bentuk diketahui',['*','*','*','O','O','?']),'3 stars,2 circles,1 unknown.')
im,d=base(410,'Panjang tiga garis pada gambar')
for i,n in enumerate([3,3,4]):
 y=105+i*95;text(d,140,y+30,'Garis '+str(i+1),24)
 for j in range(n):
  x=280+j*126;d.rectangle((x,y,x+126,y+58),fill=blue,outline=ink,width=3)
 text(d,1000,y+29,str(n)+' petak',24)
save(37,im,'Three static lines with lengths3,3,4 same units.')
im,d=base(430,'Empat kartu dua sisi')
for i,k in enumerate('PQRS'):
 x=38+i*280;card(d,(x,100,x+245,370),'#ffffff');text(d,x+122,138,k,30)
 if k in 'PQ':
  square(d,x+122,235,55,red if k=='P'else azure);text(d,x+122,320,'Sisi warna: '+('merah'if k=='P'else 'biru'),18)
 else:
  if k=='R':star(d,x+122,235,55,'#aab5bd')
  else:circle(d,x+122,235,55,'#aab5bd')
  text(d,x+122,320,'Sisi bentuk: '+('bintang'if k=='R'else 'lingkaran'),18)
save(69,im,'P red side, Q blue side, R star shape side, S circle shape side; shape fill neutral and not the opposite color.')
im,d=base(455,'Tiga daftar gambar')
for i,(k,seq)in enumerate([('P','AB'),('Q','BCD'),('R','AD')]):
 y=145+i*105;text(d,120,y,k,29)
 for j,a in enumerate(seq):
  x=265+j*260;card(d,(x,y-40,x+210,y+40),[blue,green,warm][i]);text(d,x+105,y,a,32)
save(74,im,'P AB, Q BCD, R AD; four unique labels.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='176',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='176',cards=cards),ensure_ascii=False,indent=2)+'\n')
