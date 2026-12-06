"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-182';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/informatika-dan-literasi-digital/06-jejak-digital-dan-izin';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'digital2-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-digital2-izin-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
 im,d=base(182+len(data)*95,title);xs=[int(1160*(i+.5)/len(headers))for i in range(len(headers))]
 for x,h in zip(xs,headers):text(d,x,108,h,24)
 for i,row in enumerate(data):
  y=155+i*95;card(d,(25,y,1135,y+80),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),27)
 return im




save(28,table('Tiga lembar karya',['Lembar','Catatan guru'],[['A','Disimpan'],['B','Dipajang'],['C','Dipajang']]),'One retained example, two displayed, all three remain.')
save(34,table('Catatan calon poster',['Kartu','Izin karya','Privasi'],[['P','Sesuai','Belum sesuai'],['Q','Belum jelas','Sesuai'],['R','Sesuai','Sesuai']]),'Only R has both conditions.')
save(61,table('Empat calon poster',['Kartu','Tema gambar','Izin','Tanda pembuat'],[['P','Bunga','Ada','Belum ada'],['Q','Awan','Ada','Ada'],['R','Bunga','Ada','Ada'],['S','Bunga','Belum jelas','Ada']]),'Only R has all criteria; all free of personal data per prompt.')
save(69,table('Persetujuan dua pembuat',['Karya','Pembuat 1','Pembuat 2'],[['P','Poster dan buku','Poster kelas'],['Q','Buku','Buku dan poster'],['R','Buku','Buku']]),'Book use both makers on Q and R.')
save(83,table('Tiga lembar satu karya',['Lembar','Catatan','Izin asal'],[['A','Galeri kelas','Poster kelas'],['B','Galeri kelas','Poster kelas'],['C','Disimpan guru','Poster kelas']]),'Three identical approved paper copies retain same purpose limit.')
save(86,table('Catatan kekurangan',['Kekurangan','Jumlah kartu'],[['Izin belum sesuai','3'],['Tanda belum lengkap','4'],['Keduanya','2']]),'Overlap two; union five.')
save(98,table('Label yang tercetak',['Kartu','Label'],[['P','POSTER'],['Q','BUKU'],['R','KEDUANYA']]),'All labels wrong, P actual book only.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='182',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='182',cards=cards),ensure_ascii=False,indent=2)+'\n')
