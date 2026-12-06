"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-181';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/informatika-dan-literasi-digital/05-mengenali-sumber-dan-fakta-dasar';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'digital2-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-digital2-sumber-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
 im,d=base(181+len(data)*95,title);xs=[int(1160*(i+.5)/len(headers))for i in range(len(headers))]
 for x,h in zip(xs,headers):text(d,x,108,h,24)
 for i,row in enumerate(data):
  y=155+i*95;card(d,(25,y,1135,y+80),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),27)
 return im



im,d=base(440,'Dua versi karya')
for i,n in enumerate([8,8]):
 y=135+i*170;text(d,130,y+35,'Versi '+str(i+1),27)
 for j in range(n):
  x=270+j*105
  if i==1 and j>=6:star(d,x,y+35,35)
  else:circle(d,x,y+35,32)
save(33,im,'Version 1 eight circles, version2 six circles and two stars.')
im,d=base(465,'Petak pada kartu pola')
for i,(name,a,b) in enumerate([('P',2,4),('Q',1,3)]):
 x=70+i*570;card(d,(x,95,x+500,425),blue);text(d,x+250,130,'Kartu '+name,29)
 for j in range(a):d.rectangle((x+40+j*85,190,x+40+(j+1)*85,275),fill=yellow,outline=ink,width=3)
 for j in range(b):d.rectangle((x+40+j*85,303,x+40+(j+1)*85,388),fill=azure,outline=ink,width=3)
save(64,im,'Printed color-cell counts, not physical scaling.')
im,d=base(390,'Jumlah bintang pada kartu')
for i,(label,n) in enumerate([('P',3),('Q',4),('R',2)]):
 x=20+i*380;card(d,(x,100,x+365,350),blue);text(d,x+182,145,label,30)
 for j in range(n):star(d,x+60+j*80,250,33)
save(65,im,'P=3 Q=4 R=2 stars.')
save(76,table('Label jumlah',['Kartu','Label tercetak'],[['P','1'],['Q','2'],['R','3']]),'Actual counts hidden, one correct label, P not1.')
save(84,table('Ringkasan katalog',['Ciri','Jumlah'],[['Seluruh kartu','10'],['Bergambar','8'],['Berjudul','5']]),'Marginal counts only, overlap unknown.')
im,d=base(460,'Pita pada diagram')
for i,(name,n) in enumerate([('P',6),('Q',6),('R',4)]):
 y=105+i*110;text(d,130,y+40,name,32)
 for j in range(n):d.rectangle((250+j*93,y,250+(j+1)*93,y+75),fill=azure,outline=ink,width=3)
save(97,im,'P/Q six equal cells, R four.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='181',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='181',cards=cards),ensure_ascii=False,indent=2)+'\n')
