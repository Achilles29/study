"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-162';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-tari/02-tempo-serta-irama';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'tari2-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-tari2-waktu-{n:03}'+('-v2' if n in {78,100} else '')+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
  y=162+i*91;card(d,(25,y,1135,y+81),blue)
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

def boxes(title,rows,columns=8,leg=None,h=None):
 h=h or (160+len(rows)*112+(55 if leg else 0));im,d=base(h,title);w=890/columns
 for i in range(columns):text(d,205+w*(i+.5),88,str(i+1),22)
 for j,(lab,seq)in enumerate(rows):
  y=117+j*112;text(d,98,y+42,lab,24)
  for i,k in enumerate(seq):
   x=205+i*w
   card(d,(x+4,y,x+w-5,y+84),'#ffffff'if k==''else('#fff0d9'if k in ('D','Jeda','Diam') else blue))
   if k=='o':d.ellipse((x+w/2-14,y+28,x+w/2+14,y+56),fill=bcolor)
   elif k=='oo':
    for dx in [-18,18]:d.ellipse((x+w/2+dx-12,y+30,x+w/2+dx+12,y+54),fill=bcolor)
   elif k=='*':d.ellipse((x+w/2-13,y+29,x+w/2+13,y+55),fill=orange)
   elif k:text(d,x+w/2,y+42,k,21 if w>105 else 18)
 if leg:text(d,580,h-30,leg,24)
 return im,d
im,d=boxes('Empat kotak hitungan',[('Gerak',['o']*4)],4,'● = tanda awal gerak')
save(8,im,'Four boxes each one blue dot.')
im,d=boxes('Tanda mulai dalam lima hitungan',[('Mulai',['o','','o','','o'])],5,'● = awal; waktu selesai tidak ditandai')
save(23,im,'Start markers 1,3,5; no durations.')
im,d=boxes('Tiga gerak dan satu jeda',[('Kartu',['Gerak','Gerak','Gerak','Jeda'])],4)
save(26,im,'Three movement boxes and one rest, equal durations.')
im,d=base(320,'Empat motif, masing-masing dua hitungan')
x0=60;w=260
for i,lab in enumerate('ABCD'):
 x=x0+i*w;card(d,(x,104,x+240,275),blue);text(d,x+120,140,'Motif '+lab,25)
 for j in range(2):card(d,(x+22+j*101,179,x+112+j*101,250),'white')
save(32,im,'Four two-box motifs.')
im,d=boxes('Dua unit pada notasi kertas',[('Urutan',['Buka','Tutup','Diam','','',''])],6,'Tiga kotak pertama diulang pada tiga kotak berikut')
save(34,im,'First unit Buka/Tutup/Diam, second blank to infer.')
im,d=boxes('Isi rancangan sebelum diubah',[('Awal',['Gerak','Gerak','Diam','Gerak','Gerak','Diam'])],6)
save(49,im,'Four Gerak and two Diam in six boxes.')
im,d=boxes('Tanda gerak dalam empat ketukan',[('Mulai',['oo','oo','oo','Jeda'])],4,'● = satu awal gerak; satu kotak = satu ketukan')
save(51,im,'First 3 boxes two starts each; fourth Jeda.')
im,d=boxes('Acuan waktu Rita dan Sari',[('Rita',['R']*4+['','']),('Sari',['','']+['S']*4)],6)
save(53,im,'Rita occupies1–4, Sari3–6.')
im,d=boxes('Rencana dan salinan awal gerak',[('Rencana',['o','','o','','','o','','']),('Salinan',['','','o','','o','','','o'])],8,'● = tanda mulai; selang pada salinan tetap')
save(64,im,'Plan1,3,6 and copy3,5,8.')
im,d=base(535,'Notasi motif pada dua baris')
for i,(lab,wid,active)in enumerate([('A',2,[0]),('B',3,[0,1]),('C',4,[1])]):
 x=32+i*375;card(d,(x,85,x+350,292),'white');text(d,x+175,118,'Motif '+lab,27)
 for j,line in enumerate(['Kiri','Kanan']):
  y=161+j*58;text(d,x+57,y+22,line,19)
  for k in range(wid):
   xx=x+113+k*54;d.rectangle((xx,y,xx+51,y+44),fill=[orange,bcolor,leaf][i]if j in active else '#f3f5f6',outline='#91a6b1',width=2)
text(d,580,332,'Delapan hitungan yang akan diisi',28)
w=112
for j,line in enumerate(['Kiri','Kanan']):
 y=393+j*55;text(d,95,y+22,line,21)
 for k in range(8):
  x=185+k*w;d.rectangle((x,y,x+106,y+46),fill='white',outline='#8ba6b6',width=2)
  if j==0:text(d,x+53,367,str(k+1),18)
save(72,im,'A occupies only left row2, B both rows3, C right row4; blank 8-slot grid.')
im,d=base(400,'Garis waktu dua motif')
x0=175;dx=170
for k in range(6):
 x=x0+k*dx;d.line((x,110,x,330),fill='#cad6de',width=2);text(d,x,92,str(k),23)
for i,(lab,a,b,col)in enumerate([('A',1,3,orange),('B',2,5,bcolor)]):
 y=177+i*100;text(d,83,y+35,lab,27)
 d.rounded_rectangle((x0+a*dx,y,x0+b*dx,y+70),radius=8,fill=col,outline=ink,width=3)
text(d,580,371,'Waktu dalam detik',24)
save(74,im,'A from1 to3, B from2 to5, shared interval2–3.')
im,d=base(465,'Dua motif untuk ditempatkan pada notasi')
for i,lab in enumerate('AB'):
 x=90+i*565;card(d,(x,89,x+420,250),blue);text(d,x+210,126,'Motif '+lab,26)
 for j in range(3):card(d,(x+48+j*115,155,x+145+j*115,225),'white');text(d,x+96+j*115,190,lab,29)
text(d,580,291,'Enam hitungan yang akan diisi',26)
for j in range(6):
 x=105+j*162;text(d,x+75,333,str(j+1),23);card(d,(x,355,x+148,430),'white')
save(78,im,'Standalone A and B blocks of three boxes each and separate blank 6 slot time line.')
im,d=boxes('Tiga blok waktu, masing-masing dua hitungan',[('P',['P','P','','']),('Q',['','','','']),('R',['','','',''])],4,'P sudah ditempatkan; Q dan R belum ditata')
save(85,im,'P occupies1/2; Q/R blank.')
im,d=base(420,'Awal dua pola ulangan pada garis waktu')
x0=150;dx=94
for k in range(11):
 x=x0+k*dx;d.line((x,112,x,345),fill='#d4dde3',width=2);text(d,x,91,str(k),23)
for row,(lab,pts,col)in enumerate([('A',[0,3],orange),('B',[1,5],bcolor)]):
 y=174+row*105;text(d,72,y+32,lab,29)
 for i,(a,b)in enumerate(zip(pts,pts[1:])):
  d.rectangle((x0+a*dx,y,x0+b*dx,y+64),fill=col,outline=ink,width=3);text(d,x0+(a+b)*dx/2,y+32,'Motif '+str(i+1),25,'white'if lab=='B'else ink)
text(d,580,385,'Waktu dalam detik; pola berulang dengan durasi tetap',22)
save(100,im,'First A0–3 and first B1–5; continuation blank for inference.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='162',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original time and notation diagrams for dance learning, no actual physical exertion or sound instructions.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
