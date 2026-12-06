"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-184';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/informatika-dan-literasi-digital/08-membuat-media-untuk-menjelaskan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'digital2-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-digital2-media-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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

def table(title,headers,data):
 im,d=base(184+len(data)*95,title);xs=[int(1160*(i+.5)/len(headers))for i in range(len(headers))]
 for x,h in zip(xs,headers):text(d,x,108,h,24)
 for i,row in enumerate(data):
  y=155+i*95;card(d,(25,y,1135,y+80),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),27)
 return im






im,d=base(450,'Tahapan karya bentuk')
for i,n in enumerate('PQR'):
 x=30+i*380;card(d,(x,95,x+350,410),'#ffffff');text(d,x+175,135,n,32)
 if i>=1:tri(d,x+175,250,65,azure)
 if i==2:text(d,x+175,355,'SEGITIGA',27)
save(8,im,'Blank paper, triangle, triangle with title; static art.')
im,d=base(650,'Rancangan halaman 12 petak')
y0=100;hh=43;x0=235;x1=760;y=y0
for name,count,c in [('Judul',2,green),('Gambar',4,blue),('Teks',5,warm),('Sumber',1,'#e4d9ee')]:
 d.rectangle((x0,y,x1,y+hh*count),fill=c,outline=ink,width=3)
 for j in range(1,count):d.line((x0,y+hh*j,x0+35,y+hh*j),fill=ink,width=2)
 text(d,(x0+x1)//2,y+hh*count/2,name,29);text(d,880,y+hh*count/2,str(count)+' petak',25);y+=hh*count
save(64,im,'Blocks of heights 2,4,5,1 fill 12 cells.')
def book(d,x,y,r=48):
 d.rounded_rectangle((x-r,y-r*.7,x+r,y+r*.7),radius=8,fill=blue,outline=ink,width=3);d.line((x,y-r*.62,x,y+r*.62),fill=ink,width=3)
 for j in range(3):
  yy=y-23+j*18;d.line((x-r+10,yy,x-9,yy),fill=ink,width=2);d.line((x+9,yy,x+r-10,yy),fill=ink,width=2)
def graph(title,rows,legend):
 im,d=base(180+len(rows)*115,title)
 for i,(lab,n)in enumerate(rows):
  y=115+i*115;text(d,140,y+38,lab,30)
  for j in range(n):book(d,310+j*155,y+38,53)
 text(d,580,140+len(rows)*115,legend,26)
 return im
save(66,graph('Buku dalam dua kategori',[('P',3),('Q',2)],'1 gambar buku = 2 buku'),'Legend explicitly two, P6 Q4.')
im,d=base(310,'Lebar rancangan 12 petak');x=76
for j in range(12):
 c=blue if j<5 else green if j<11 else '#ffffff';d.rectangle((x+j*84,135,x+(j+1)*84,215),fill=c,outline=ink,width=3)
text(d,x+2.5*84,100,'Gambar A',27);text(d,x+8*84,100,'Gambar B',27)
save(73,im,'5+6 filled, one empty cell.')
save(80,graph('Piktogram sebelum koreksi',[('A',4),('B',3),('C',1)],'1 gambar buku = 2 buku'),'Before correction counts A4 B3 C1, legend two.')
save(82,table('Tiga rancangan',['Poster','Judul terlihat','Isi sesuai','Gambar relevan'],[['A','Ya','Ya','Tidak'],['B','Tidak','Ya','Ya'],['C','Ya','Ya','Ya']]),'C all three.')
im,d=base(440,'Dua piktogram')
for i,(lab,n,k) in enumerate([('P',4,1),('Q',2,2)]):
 y=110+i*160;text(d,100,y+55,lab,30)
 for j in range(n):book(d,230+j*150,y+55,49)
 text(d,940,y+55,'1 simbol = '+str(k)+' buku',25)
save(95,im,'P 4*1, Q 2*2, both 4.')
save(98,table('Dua catatan keterangan',['Keterangan','Petunjuk'],[['X','Untuk C'],['Y','Bukan untuk A'],['Z','Belum ditentukan']]),'One-to-one, X C, Y cannot A, Z A.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='184',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='184',cards=cards),ensure_ascii=False,indent=2)+'\n')
