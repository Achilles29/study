"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-177';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/informatika-dan-literasi-digital/01-perangkat-program-dan-data';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'digital2-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-digital2-perangkat-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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



def labels(title,items):
 im,d=base(170+((len(items)+2)//3)*160,title)
 for i,(lab,txt)in enumerate(items):
  x=35+(i%3)*375;y=95+(i//3)*160
  card(d,(x,y,x+350,y+140),[blue,green,warm][i%3]);text(d,x+175,y+35,lab,28);text(d,x+175,y+88,txt,23)
 return im
save(37,labels('Tiga kartu peran',[('A','Data rekaman'),('B','Program pemutar'),('C','Speaker fisik')]),'A recording data, B player program, C physical speaker.')
save(61,table('Kecocokan program dengan data',['Program','Foto F','Foto G','Rekaman R'],[('A','✓','✓','×'),('B','✓','×','✓'),('C','×','✓','✓')]),'F,G or F,R or G,R allowed as stated; paper matrix.')
save(80,labels('Enam kartu paket belajar',[('P','Foto + teks\n2 keping'),('Q','Suara + teks\n2 keping'),('R','Teks saja\n2 keping'),('X','Program foto\n1 keping'),('Y','Program suara\n1 keping'),('Z','Program foto + suara\n3 keping')]),'Data packs P/Q/R and program cards X/Y/Z, no capture or hardware.')

im,d=base(430,'Papan ketik dan tulisan')
card(d,(80,96,690,305),'#ffffff');text(d,385,132,'Layar',26);text(d,385,220,'daun',50)
card(d,(750,105,1100,295),blue)
for j in range(3):
 for k in range(7):
  x=770+k*45;y=142+j*42;card(d,(x,y,x+37,y+32),'#ffffff')
text(d,925,333,'Papan ketik',24)
save(1,im,'Neutral illustration screen showing word daun and physical keyboard.')
im,d=base(425,'Layar dan isi tulisan')
d.rounded_rectangle((225,92,935,337),radius=20,fill=ink)
d.rounded_rectangle((248,115,912,315),radius=8,fill='#ffffff')
text(d,580,215,'mangga',58)
d.rectangle((545,337,615,365),fill=ink);d.rounded_rectangle((460,365,700,390),radius=8,fill=ink)
save(10,im,'Physical monitor shape displaying word mangga.')
save(41,table('Dua paket pada papan contoh',['Paket','Program pemutar','Data lagu','Keluaran bunyi'],[('A','Ada','Ada','Belum'),('B','Ada','Belum','Ada')]),'A lacks output device, B lacks song data.')
im,d=base(355,'Kartu asal dan dua salinan')
for j,(k,t)in enumerate([('Asal','BOLA'),('B','?'),('C','?')]):
 x=35+j*375;card(d,(x,105,x+350,298),blue);text(d,x+175,145,k,26);text(d,x+175,224,t,45)
save(64,im,'Initial source BOLA; B and C are unknown results.')
save(97,table('Susunan awal tiga kartu',['Kolom','Kartu saat ini','Isi kartu'],[('ALAT','C','Foto'),('ATURAN','A','Layar fisik'),('ISI','B','Tampilkan bentuk')]),'All three categories currently misassigned; ask minimum paper exchanges.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='177',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='177',cards=cards),ensure_ascii=False,indent=2)+'\n')
