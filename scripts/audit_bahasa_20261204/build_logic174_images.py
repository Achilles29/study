"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-174';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/logika-dan-berpikir-kritis/06-sebab-akibat-dan-penjelasan-lain';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'logika2-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-logika2-sebab-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
im,d=base(350,'Dua contoh judul')
for i,(lab,word,z,c)in enumerate([('A','Taman',30,'#222222'),('B','Taman',58,'#245f9f')]):
 x=40+i*570;card(d,(x,100,x+525,300),'#ffffff');text(d,x+262,126,lab,25);text(d,x+262,220,word,z,c)
save(17,im,'Same word Taman; A black small title, B blue large title.')
save(31,table('Panjang pita sebelum dan sesudah',['Pita','Awal (petak)','Akhir (petak)'],[('P',4,7),('Q',7,9)]),'P4 to7, Q7 to9.')
def title_examples():
 im,d=base(460,'Empat contoh judul')
 for i,(lab,size,col)in enumerate([('A',27,'#222222'),('B',27,'#245f9f'),('C',48,'#222222'),('D',48,'#245f9f')]):
  x=35+(i%2)*570;y=90+(i//2)*180;card(d,(x,y,x+530,y+150),'#ffffff');text(d,x+65,y+36,lab,24);text(d,x+265,y+78,'Taman',size,col);text(d,x+265,y+124,('Kecil'if size==27 else 'Besar')+' • '+('Hitam'if col=='#222222'else 'Biru'),20)
 return im
save(35,title_examples(),'A small black, B small blue, C large black, D large blue with same word.')
save(38,table('Jumlah simbol yang dikenali',['Versi','Catatan 1','Catatan 2','Catatan 3'],[('A',4,5,4),('B',6,6,7)]),'A4,5,4 B6,6,7.')
im,d=base(450,'Dua satuan petak')
for row,(lab,qty,w)in enumerate([('Kecil',10,76),('Besar',5,152)]):
 y=165+row*130;text(d,110,y+32,lab,26)
 for i in range(qty):
  x=205+i*w;d.rectangle((x,y,x+w,y+65),fill=blue if row==0 else green,outline=ink,width=3)
text(d,580,401,'1 petak besar = 2 petak kecil',25)
save(49,im,'Equal overall width 10×small vs 5×large.')
save(65,table('Jumlah kata yang dikenali',['Contoh','Ukuran huruf','Warna teks','Kata'],[('A','Kecil','Hitam',8),('B','Kecil','Biru',5),('C','Besar','Hitam',12),('D','Besar','Biru',7)]),'A8, B5, C12, D7; paired color.')
save(67,table('Perubahan panjang gambar',['Pita','Awal','Akhir'],[('P',3,7),('Q',6,9),('R',2,6)]),'P3→7,Q6→9,R2→6.')
save(74,table('Empat catatan hasil',['Versi','Catatan 1','Catatan 2'],[('P',3,7),('Q',5,6)]),'P3,7 Q5,6.')
save(78,table('Tiga contoh judul',['Contoh','Ukuran','Warna teks'],[('A','Besar','Hitam'),('B','Kecil','Biru'),('C','Besar','Biru')]),'Compare color fixed large A,C.')
save(84,table('Panjang gambar sebelum dan sesudah',['Pita','Awal','Akhir'],[('P',4,10),('Q',7,11)]),'P4→10,Q7→11.')
save(86,table('Catatan dua ciri',['Bintang','Bingkai','Tanda'],[('Ya','Tidak','×'),('Tidak','Ya','×'),('Ya','Ya','✓'),('Tidak','Tidak','×')]),'AND truth conditions on printed cards.')
save(87,table('Catatan warna dan bentuk',['Merah','Bintang','Tanda'],[('Ya','Tidak','✓'),('Tidak','Ya','✓'),('Ya','Ya','×'),('Tidak','Tidak','×')]),'Exact-one truth conditions on paper.')
im,d=base(320,'Panjang garis gambar')
for j in range(11):
 x=80+j*100;d.line((x,180,x,218),fill=ink,width=3);text(d,x,245,str(j),22)
d.line((80,199,1080,199),fill='#a6aeb9',width=3);d.line((280,199,980,199),fill=azure,width=10)
text(d,630,130,'Garis yang diukur',25)
save(91,im,'Static line on number markers2–9, length7.')
im,d=base(460,'Dua pasang garis')
for i,(lab,val)in enumerate([('P',[5,2]),('Q',[8,3])]):
 y=120+i*165;text(d,90,y+47,lab,32)
 for j,k in enumerate(val):
  yy=y+j*70
  for m in range(k):
   x=195+m*88;d.rectangle((x,yy,x+88,yy+46),fill=blue if j==0 else green,outline=ink,width=3)
  text(d,1010,yy+23,str(k)+' petak',23)
save(96,im,'P bars5,2; Q bars8,3; all blocks same size.')
save(100,table('Prediksi resep pola',['Gambar','Resep A','Resep B'],[('1',2,2),('2',3,3),('3',4,4),('4',8,5)]),'Predictions same first3; fourth 8 vs5.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='174',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='174',cards=cards),ensure_ascii=False,indent=2)+'\n')
