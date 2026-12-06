"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-163';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-tari/03-gerak-dari-kegiatan-harian';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'tari2-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-tari2-harian-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def foot(d,x,y,t,c):
 d.rounded_rectangle((x-28,y-55,x+28,y+55),radius=22,fill=c,outline=ink,width=3);text(d,x,y,t,27)
def table(title,heads,rows,xs=None,headz=26,z=29):
 if xs is None:xs=[int(1160*(i+.5)/len(heads))for i in range(len(heads))]
 im,d=base(180+len(rows)*91,title)
 for x,t in zip(xs,heads):text(d,x,105,t,headz)
 for i,row in enumerate(rows):
  y=163+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d














import math,itertools as it
red='#c85151';yellow='#eac763';orange='#ed9e57';bcolor='#367ca6';leaf='#77ac71';greenline='#477348';pink='#d99ab3'
def leaficon(d,x,y,r=36):
 pts=[(x,y-r),(x+r*.65,y-r*.25),(x+r*.6,y+r*.25),(x,y+r*.85),(x-r*.6,y+r*.25),(x-r*.65,y-r*.25)]
 d.polygon(pts,fill=leaf,outline=greenline,width=3)
 d.line((x,y-r*.8,x,y+r*1.1),fill=greenline,width=3)
 for k in [-.25,.15]:d.line((x-r*.48,y+r*k,x,y+r*(k+.23),x+r*.48,y+r*k),fill=greenline,width=2)
def flower(d,x,y,r=35,c=orange):
 for dx,dy in [(0,-1),(1,0),(0,1),(-1,0)]:
  cx=x+dx*r*.55;cy=y+dy*r*.55
  d.ellipse((cx-r*.45,cy-r*.45,cx+r*.45,cy+r*.45),fill=c,outline=ink,width=2)
 d.ellipse((x-r*.25,y-r*.25,x+r*.25,y+r*.25),fill=yellow,outline=ink,width=2)
def symbol(d,x,y,s,r=36):
 if s=='D':leaficon(d,x,y,r)
 elif s=='F':flower(d,x,y,r)
 elif s=='T':d.ellipse((x-r*.33,y-r*.33,x+r*.33,y+r*.33),fill=bcolor,outline=ink,width=2)
 elif s=='C':
  d.ellipse((x-r,y-r,x+r,y+r),fill='#efd7a8',outline=ink,width=2)
  pts=[]
  for k in range(100):
   a=.15*k;t=r*.80*k/100;pts.append((x+t*math.cos(a),y+t*math.sin(a)))
  d.line(pts,fill='#826448',width=3)
 elif s=='W':
  pts=[(x-r+2*r*i/80,y+r*.38*math.sin(4*math.pi*i/80))for i in range(81)]
  d.line(pts,fill=bcolor,width=5)
 elif s=='?':text(d,x,y,'?',35)
def bands(title,rows,cols,rs=None):
 im,d=base(125+len(rows)*110,title)
 w=890/cols
 for i,(lab,seq)in enumerate(rows):
  y=90+i*110;card(d,(25,y,1135,y+100),blue);text(d,95,y+50,lab,28)
  for k,s in enumerate(seq):
   x=210+w*(k+.5)
   symbol(d,x,y+52,s,min(35,w*.34) if rs is None else rs)
 return im,d
def single(title,seq):
 im,d=base(350,title);w=1085/len(seq)
 for i,s in enumerate(seq):
  x=35+i*w;cx=x+w/2;card(d,(x,110,x+w-12,310),blue);text(d,cx,147,str(i+1),27);symbol(d,cx,237,s,min(44,w*.34))
 return im,d

def book(d,x,y,r=38):
 d.polygon([(x-r,y-r*.65),(x,y-r*.4),(x+r,y-r*.65),(x+r,y+r*.55),(x,y+r*.78),(x-r,y+r*.55)],fill='#9ac4d7',outline=ink,width=3);d.line((x,y-r*.4,x,y+r*.78),fill=ink,width=3)
def eye(d,x,y,r=38):
 d.ellipse((x-r,y-r*.5,x+r,y+r*.5),fill='white',outline=ink,width=3);d.ellipse((x-r*.3,y-r*.3,x+r*.3,y+r*.3),fill=bcolor)
def wave(d,x,y,r=38):
 pts=[(x-r+2*r*i/80,y+r*.35*math.sin(2*math.pi*i/80))for i in range(81)];d.line(pts,fill=bcolor,width=6)
def palm(d,x,y,r=38):
 d.rounded_rectangle((x-r*.38,y-r*.05,x+r*.36,y+r*.85),radius=12,fill='#efc69b',outline=ink,width=2)
 for i in range(4):
  xx=x-r*.33+i*r*.21
  d.rounded_rectangle((xx,y-r*.7,xx+r*.16,y+r*.16),radius=5,fill='#efc69b',outline=ink,width=2)
def token(d,x,y,t):
 if t=='Ayun':wave(d,x,y)
 elif t=='Lihat':eye(d,x,y)
 elif t=='Jeda':
  for a in [-14,14]:d.rectangle((x+a-7,y-28,x+a+7,y+28),fill=bcolor)
 elif t in ['Ambil','Taruh','Rapikan','Ratakan']:book(d,x,y)
 elif t=='Sapa':palm(d,x,y)
def strip(title,seqs,cols=None,h=None):
 cols=cols or max(len(s)for l,s in seqs);gap=890/cols;h=h or (120+len(seqs)*191)
 im,d=base(h,title)
 for j,(lab,seq)in enumerate(seqs):
  y=90+j*191;text(d,90,y+80,lab,25)
  for k,t in enumerate(seq):
   x=200+k*gap;cx=x+gap/2;card(d,(x+5,y,x+gap-7,y+164),'white')
   if t:token(d,cx,y+62,t);text(d,cx,y+126,t,21 if gap<160 else 25)
   else:text(d,cx,y+80,'?',33)
 return im,d
im,d=strip('Satu motif dan tempat ulangannya',[('Pertama',['Ayun','Jeda','Lihat']),('Kedua',['','',''])],3)
save(7,im,'Ayun Jeda Lihat first, three blank cards for repeat.')
im,d=strip('Tiga kartu cerita Merapikan Rak',[('Urutan',['Ambil','Ambil','Taruh'])],3)
save(24,im,'Ambil twice, Taruh once.')
im,d=strip('Lima kemunculan pada motif',[('Urutan',['Ayun','Ayun','Ayun','Ayun','Lihat'])],5)
save(33,im,'Four Ayun tokens, one Lihat.')
im,d=strip('Dua motif Merapikan Rak',[('Urutan',['Ambil','Taruh','Rapikan','','',''])],6)
save(40,im,'First three cards Ambil Taruh Rapikan, next three blank.')
im,d=strip('Tiga jenis kartu cerita',[('Urutan',['Ambil','Ambil','Ambil','Taruh','Taruh','Taruh','Sapa'])],7)
save(49,im,'Three Ambil, three Taruh, one Sapa.')
im,d=table('Tiga versi olahan gerak mengelap',['Versi','Jangkauan','Tempo'],[['Awal','Kecil','Lambat'],['P','Besar','Lambat'],['Q','Kecil','Cepat'],['R','Besar','Cepat']],z=28)
save(65,im,'Initial small/slow, P large/slow, Q small/fast, R large/fast.')
im,d=table('Dua rancangan dan hasil pengamatan',['Rancangan','Jangkauan','Tempo','Hasil uji'],[['P','Besar','Lambat','Kurang\nmudah'],['Q','Kecil','Cepat','Lebih\nmudah']],xs=[125,425,695,990],headz=25,z=26)
save(72,im,'P large/slow less recognizable; Q small/fast more recognizable in given study.')
im,d=table('Empat rancangan tari',['Kartu','Sumber','Jangkauan','Tempo'],[['P','Menyapu','Besar','Cepat'],['Q','Menyapu','Kecil','Lambat'],['R','Menjemur','Besar','Lambat'],['S','Menjemur','Kecil','Cepat']],xs=[110,385,700,985],headz=25,z=28)
save(77,im,'Four combinations of source, span and tempo; no pair differs all three.')
im,d=strip('Tiga potongan yang akan disambung',[('P',['Ambil','Ratakan']),('Q',['Ratakan','Taruh']),('R',['Taruh','Sapa'])],2)
save(83,im,'P Ambil Ratakan, Q Ratakan Taruh, R Taruh Sapa.')
im,d=table('Sumber gagasan pada empat kartu',['Kartu','Sumber gagasan'],[['P','Menyapu'],['Q','Menjemur'],['R','Menyapu dan menjemur'],['S','Menyapu']],xs=[195,680],headz=28,z=29)
save(99,im,'P/S sweeping, Q drying, R both.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='163',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original symbolic activity and dance-story cards. No real tools, physical loads or hazardous movement instructions.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
