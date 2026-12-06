"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-175';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/logika-dan-berpikir-kritis/07-pilihan-adil-dan-konsekuensi';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'logika2-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-logika2-adil-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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

im,d=base(440,'Dua puluh stiker')
for i in range(20):
 x=180+(i%10)*88;y=141+(i//10)*104;star(d,x,y,29)
text(d,580,376,'Empat kelompok akan menerima jumlah sama.',24)
save(31,im,'Twenty stars in two rows of ten.')
im,d=base(350,'Enam kartu yang tersedia')
for i in range(6):
 x=100+i*162;card(d,(x,125,x+110,265),blue);icon(d,x+55,195,'*',33)
save(44,im,'Six identical illustrated available cards.')
im,d=base(370,'Rencana awal pembagian')
for i,(lab,n)in enumerate(zip('ABCD',[2,1,1,0])):
 x=50+280*i;card(d,(x,95,x+250,325),blue);text(d,x+125,134,lab,31)
 for j in range(n):card(d,(x+45+j*90,182,x+105+j*90,255),warm)
 text(d,x+125,290,f'{n} kartu',25)
save(52,im,'Groups A2 B1 C1 D0.')
save(69,table('Tiga rencana pembagian kartu',['Rencana','A','B','C'],[('P',4,4,0),('Q',3,3,2),('R',2,2,2)]),'P4,4,0 Q3,3,2 R2,2,2, total stock8 in prompt.')
im,d=base(440,'Empat buku, isi tugas sama')
for i,(label,size)in enumerate([('Huruf besar',48),('Huruf besar',48),('Huruf biasa',25),('Huruf biasa',25)]):
 x=38+i*280;card(d,(x,102,x+245,375),'#ffffff');d.line((x+24,110,x+24,363),fill=ink,width=4);text(d,x+127,145,label,22);text(d,x+127,244,'A B C',size)
save(74,im,'Two large-print and two regular-print books, identical title content.')
save(86,table('Empat rencana buku latihan',['Rencana','Dipahami semua','Halaman','Biaya (koin)'],[('P','Ya',9,8),('Q','Ya',11,6),('R','Ya',8,9),('S','Tidak',7,5)]),'P yes9,8; Q yes11,6; R yes8,9; S no7,5.')
save(96,table('Empat rencana untuk enam kartu',['Rencana','A','B','C'],[('I',2,2,2),('II',3,2,1),('III',4,1,1),('IV',3,3,0)]),'Four distributions exactly6; only I within spread1 and min1.')
im,d=base(405,'Empat potongan gambar')
for i,k in enumerate([3,3,2,2]):
 x=70+(i%2)*570;y=120+(i//2)*130
 for j in range(k):d.rectangle((x+j*90,y,x+(j+1)*90,y+67),fill=[blue,green,warm,'#e4dcf1'][i],outline=ink,width=3)
 text(d,x+k*90+110,y+32,str(k)+' petak',23)
save(97,im,'Four separate equal-unit strips length3,3,2,2, no arrangement pre-solved.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='175',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='175',cards=cards),ensure_ascii=False,indent=2)+'\n')
