"""Original schematic faces used only as agreed theatrical glyphs, not real emotion inference."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-61';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-tari/05-ekspresi-wajah-sederhana';out=ROOT/folder/'gambar'
ink='#253950';red='#aa465b';blue='#3e84b5';bg='#edf5fa';pale='#fffdf8';skin='#f7d3a7';green='#589b76';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(d,p,t,z=24,c=ink):d.text(p,t,font=ImageFont.truetype(font,z),fill=c,anchor='mm')
def ln(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def ellipse(d,b,c,edge=ink,w=3):d.ellipse(b,fill=c,outline=edge,width=w)
def arrow(d,p,q,c=blue):
 ln(d,[p,q],c,6);x,y=q;a=math.atan2(y-p[1],x-p[0]);d.polygon([q,(x-16*math.cos(a-.48),y-16*math.sin(a-.48)),(x-16*math.cos(a+.48),y-16*math.sin(a+.48))],fill=c)
def face(d,x,y,mouth='N',eyes='o',brows='h',s=1):
 def p(a,b):return(x+a*s,y+b*s)
 def box(a,b,c,e):return(*p(a,b),*p(c,e))
 ellipse(d,box(-63,-63,63,63),skin,ink,max(2,int(3*s)))
 for sign in [-1,1]:
  ex=sign*24
  if eyes=='c':ln(d,[p(ex-9,-5),p(ex+9,-5)],ink,max(2,int(4*s)))
  elif eyes=='w':ellipse(d,box(ex-8,-15,ex+8,3),pale,ink,max(2,int(2*s)));ellipse(d,box(ex-3,-9,ex+3,-3),ink,ink,1)
  else:ellipse(d,box(ex-5,-11,ex+5,-1),ink,ink,1)
  if brows=='h':dy=-30;pts=[p(ex-11,dy),p(ex+11,dy)]
  elif brows=='s':pts=[p(ex-11,-25-7*sign),p(ex+11,-25+7*sign)]
  else:
   dy={'l':-21,'m':-33,'t':-47,'b':-38}[brows];pts=[p(ex-10,dy),p(ex+10,dy)]
  ln(d,pts,ink,max(2,int(4*s)))
 if mouth=='N':ln(d,[p(-20,27),p(20,27)],red,max(2,int(4*s)))
 elif mouth=='S':d.arc(box(-27,4,27,43),0,180,fill=red,width=max(3,int(5*s)))
 elif mouth=='F':d.arc(box(-27,18,27,57),180,360,fill=red,width=max(3,int(5*s)))
 elif mouth=='O':ellipse(d,box(-13,14,13,40),skin,red,max(3,int(4*s)))
 else:raise ValueError(mouth)
def base(w,h,title):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);txt(d,(w/2,35),title,30);return im,d
def card(d,x,y,w,h,k):
 d.rounded_rectangle((x,y,x+w,y+h),radius=13,fill=pale,outline='#a4bbc9',width=3)
 if k:txt(d,(x+(62 if len(k)>1 else 24),y+24),k,24)
files={};rec={}
def save(n,im,ans,desc):
 name=f'revisi-tari-ekspresi-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();rec[str(n)]=dict(file=name,answer=ans,description=desc)
def f(m='N',e='o',b='h',label=''):return (m,e,b,label)
def single(n,title,seq,ans,desc):
 im,d=base(900,340,title);card(d,25,75,850,240,'')
 for i,(m,e,b,k) in enumerate(seq):
  x=75+750*(i+.5)/len(seq);face(d,x,177,m,e,b,1.05);txt(d,(x,278),k,23)
 save(n,im,ans,desc)
def rows(n,title,groups,ans,desc,number=False):
 im,d=base(900,75+len(groups)*205,title)
 for j,(k,seq) in enumerate(groups):
  y=75+j*205;card(d,25,y,850,190,k)
  for i,(m,e,b,lab) in enumerate(seq):
   x=75+750*(i+.5)/len(seq)
   face(d,x,y+83,m,e,b,1.0 if len(seq)<=4 else .86)
   if lab or number:txt(d,(x,y+162),lab or str(i+1),21)
 save(n,im,ans,desc)
single(4,'Dua gambar mulut',[f('F',label='P'),f('S',label='Q')],'Q','P lengkung sedih, Q lengkung senyum.')
single(8,'Empat letak alis',[f(b='l',label='P'),f(b='m',label='Q'),f(b='t',label='R'),f(b='b',label='S')],'R','Bentuk mulut sama, R alis paling jauh di atas mata.')
single(12,'Dua bentuk mata',[f(e='c',label='P'),f(label='Q')],'P','P mata garis tertutup; Q mata terbuka.')
single(15,'Empat bentuk mulut',[f('S',label='P'),f('F',label='Q'),f('N',label='R'),f('O',label='S')],'S','S mulut bulat. P senyum, Q frown, R datar.')
single(19,'Dua bentuk mulut',[f('N',label='P'),f('S',label='Q')],'P','P mulut datar; Q senyum; mata sama.')
single(23,'Kartu awal dan akhir',[f('F',label='Awal'),f('S',label='Akhir')],'melengkung membentuk senyum','Awal mulut lengkung turun, akhir senyum.')
single(25,'Tiga bentuk alis',[f(label='P'),f(b='s',label='Q'),f(label='R')],'Q','P/R alis horizontal; Q alis miring.')
im,d=base(900,395,'Dua kartu pose')
for i,(k,eyes,brows,lab) in enumerate([('Awal','o','h','Depan'),('Akhir','w','s','Kanan')]):
 x=25+i*430;card(d,x,75,420,295,'');cx=x+210;txt(d,(cx,103),k,23);face(d,cx,190,'S',eyes,brows);txt(d,(cx,330),lab,23)
 if lab=='Depan':arrow(d,(cx,274),(cx,309))
 else:arrow(d,(cx-39,291),(cx+39,291))
save(29,im,'bentuk mulut','Awal terbuka horizontal brows, akhir mata terbuka lebih lebar alis miring; senyum sama, label arah depan/kanan.')
rows(34,'Dua pola perubahan',[('P',[f('N',label='Awal'),f('S',b='s',label='Akhir')]),('Q',[f('N',label='Awal'),f('S',label='Akhir')])],'Q','P alis berubah, Q alis tetap horizontal; kedua N→S.')
def seq(s):return[f(m)for m in s]
rows(37,'Tiga tahap ekspresi',[('P',seq('OSN')),('Q',seq('NSO')),('R',seq('NOS')),('S',seq('ONS'))],'R','R datar bulat senyum.',True)
single(42,'Empat kartu wajah',[f('S','c',label='P'),f('N',label='Q'),f('O',label='R'),f('F','c',label='S')],'P dan S','P dan S mata tertutup, mulut berbeda; Q/R terbuka.')
single(46,'Empat hitungan',[f('N',label='1'),f('N',label='2'),f('O',label='3'),f('S',label='4')],'3','Pertama bulat pada 3.')
single(56,'Dua adegan',[f('O',label='P: Bernyanyi'),f('O',label='Q: Terkejut')],'bentuk mulut yang sama dapat dipakai untuk dua adegan yang berbeda','Keduanya identik; label berbeda.')
def arrowfaces(n,title,groups,ans,desc):
 im,d=base(900,75+len(groups)*200,title)
 for j,(k,seq) in enumerate(groups):
  y=75+j*200;card(d,25,y,850,190,k)
  for i,(mouth,eyes,brows,a) in enumerate(seq):
   cx=255+i*400;face(d,cx,y+77,mouth,eyes,brows,.88)
   if a=='R':arrow(d,(cx-40,y+156),(cx+40,y+156))
   else:arrow(d,(cx+40,y+156),(cx-40,y+156))
 save(n,im,ans,desc)
arrowfaces(60,'Bentuk wajah dan arah tangan',[('P',[('S','o','h','R'),('S','o','h','R')]),('Q',[('S','o','h','R'),('N','o','h','L')]),('R',[('S','o','h','L'),('S','o','h','R')]),('S',[('S','o','h','R'),('S','o','h','L')])],'S','S senyum tetap, kanan lalu kiri.')
rows(64,'Empat pilihan tiga tahap',[('P',seq('NOS')),('Q',[f('N'),f('O','c'),f('S')]),('R',seq('NSO')),('S',seq('ONS'))],'P','P mata terbuka semua, N O S. Q menutup mata; R/S urutan lain.',True)
rows(71,'Kartu acuan dan pengganti',[('Acuan',[f('N')]),('P',[f('S',b='s')]),('Q',[f('S','c')]),('R',[f('S')]),('S',[f('N')])],'R','R hanya bentuk mulut menjadi senyum; P alis; Q mata; S masih datar.')
def smallbody(d,x,y,m,a):
 face(d,x,y-62,m,'o','h',.64)
 ln(d,[(x,y-21),(x,y+42)],blue,13)
 for sg in [-1,1]:
  ln(d,[(x,y+40),(x+sg*25,y+83)],ink,7)
  if a=='open':pts=[(x+sg*4,y-8),(x+sg*40,y-8),(x+sg*72,y-8)]
  else:pts=[(x+sg*4,y-8),(x+sg*20,y+16),(x+sg*11,y+34)]
  ln(d,pts,blue,7)
 ln(d,[(x-92,y+87),(x+92,y+87)],ink,3)
im,d=base(900,75+4*240,'Bentuk wajah dan tangan')
for j,(k,seq2) in enumerate([('P',[('O','near'),('S','open')]),('Q',[('O','near'),('S','near')]),('R',[('S','near'),('S','near')]),('S',[('O','near'),('O','near')])]):
 y=75+j*240;card(d,25,y,850,227,k)
 for i,(m,a) in enumerate(seq2):
  x=255+i*400;smallbody(d,x,y+116,m,a);txt(d,(x,y+216),str(i+1),19)
save(74,im,'Q','Q bulat→senyum, tangan dekat terus. P tangan berubah, R awal senyum, S akhir bulat.')
rows(78,'Lima hitungan',[('P',seq('NOSSS')),('Q',seq('NNOSS'[::-1])),('R',seq('NNOOS')),('S',seq('NNOSS'))],'S','S N N O S S; P satu netral, Q urutan terbalik, R dua bulat.',True)
rows(82,'Raut dua tokoh',[('A',seq('NOS')),('B',seq('OSS'))],'3','Pada 2 A bulat B senyum; 3 keduanya senyum.',True)
arrowfaces(90,'Raut dan arah pandang',[('P',[('S','o','h','R'),('N','c','h','R')]),('Q',[('S','o','h','R'),('N','o','h','L')]),('R',[('S','o','h','R'),('N','o','h','R')]),('S',[('S','o','h','R'),('O','o','h','R')])],'R','R mata terbuka, S→N, arah kanan tetap; P mata, Q arah, S mulut salah.')
single(95,'Empat kartu awal',[f('N',label='1'),f('S',label='2'),f('O',label='3'),f('S',label='4')],'ganti kartu 2 menjadi mulut datar','N S O S; hanya kartu 2 perlu N.')
assert len(rec)==21
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='61',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original fictitious theatrical facial glyphs and artistic gesture schematics; not claims about real personal emotions',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1500,1440),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((740,690));x=i%2*750;y=i//2*720;sheet.paste(a,(x+(750-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
