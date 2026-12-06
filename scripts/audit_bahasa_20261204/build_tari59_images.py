"""Original relative body-level and arm-position diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,hashlib,json,io
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-59';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-tari/03-tinggi-rendah-gerak';out=ROOT/folder/'gambar'
ink='#233a55';blue='#4386b5';bg='#edf4f8';white='#ffffff';gold='#efc756';green='#48936f';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(d,p,t,z=27,c=ink):d.text(p,t,font=ImageFont.truetype(font,z),fill=c,anchor='mm')
def ln(d,pts,c=ink,w=5):d.line(pts,fill=c,width=w,joint='curve')
def arrow(d,p,q):
 ln(d,[p,q],blue,7);x,y=q;a=math.atan2(y-p[1],x-p[0]);d.polygon([q,(x-18*math.cos(a-.46),y-18*math.sin(a-.46)),(x-18*math.cos(a+.46),y-18*math.sin(a+.46))],fill=blue)
def card(d,x,y,w,h,label):
 d.rounded_rectangle((x,y,x+w,y+h),radius=13,fill=white,outline='#a6bccb',width=3)
 txt(d,(x+24,y+24),label,24)
def person(d,x,f,level,arms='open',scale=1):
 # Each person has the same scale and ground reference.
 h={'H':-155,'M':-114,'L':-64}[level];s=scale
 def p(a,b):return (x+a*s,f+b*s)
 head=p(0,h-19)
 d.ellipse((head[0]-17*s,head[1]-17*s,head[0]+17*s,head[1]+17*s),fill='#f2c798',outline=ink,width=3)
 shoulder=h+8;hip=h+51
 ln(d,[p(0,h-2),p(0,hip)],blue,max(5,int(18*s)))
 for direction in [-1,1]:
  if level=='H':leg=[p(0,hip),p(direction*16,-51),p(direction*22,-3)]
  elif level=='M':leg=[p(0,hip),p(direction*34,-37),p(direction*23,-3)]
  else:leg=[p(0,hip),p(direction*36,-2),p(direction*42,-15),p(direction*9,-4)]
  ln(d,leg,ink,max(4,int(8*s)))
  if arms=='open':end=(direction*60,shoulder);mid=(direction*29,shoulder)
  elif arms=='up':end=(direction*40,shoulder-70);mid=(direction*22,shoulder-32)
  else:end=(direction*13,shoulder+43);mid=(direction*25,shoulder+22)
  ln(d,[p(direction*3,shoulder),p(*mid),p(*end)],blue,max(4,int(8*s)))
 if level=='L':ln(d,[p(-65,2),p(65,2)],green,5)
def base(w,h,title):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);txt(d,(w/2,35),title,31);return im,d
files={};records={}
def save(n,im,ans,desc):
 name=f'revisi-tari-level-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data,name
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();records[str(n)]=dict(file=name,description=desc,answer=ans)
def series(n,title,groups,ans,desc):
 # group = (label,[(level,arms,floor mark),...]); common baseline within and across groups
 cols=max(len(seq) for _,seq in groups);w=max(760,cols*215+100);h=76+len(groups)*290
 im,d=base(w,h,title)
 for j,(label,seq) in enumerate(groups):
  y=75+j*290;card(d,20,y,w-40,272,label);f=y+235
  ln(d,[(65,f),(w-65,f)],ink,3)
  for i,(l,a,m) in enumerate(seq):
   x=60+(w-120)*(i+.5)/len(seq);person(d,x,f,l,a,.90)
   if m:txt(d,(x,f+21),m,20)
 save(n,im,ans,desc)
def seq(s,arms='open',marks=None):return [(l,arms,marks[i] if marks else '') for i,l in enumerate(s)]
series(4,'Tiga pose tari',[(' ',seq('HML',marks='PQR'))],'P','P tinggi, Q sedang, R rendah, garis lantai sama.')
series(8,'Awal dan akhir',[(' ',seq('LH',marks=['Awal','Akhir']))],'lebih tinggi','Awal duduk, akhir tegak.')
series(13,'Tiga kartu pose',[(' ',seq('MLH',marks='PQR'))],'Q','P sedang, Q rendah, R tinggi.')
im,d=base(900,560,'Arah tanda')
for i,k in enumerate('PQRS'):
 x=34+i%2*432;y=76+i//2*233;card(d,x,y,400,215,k);cx=x+200;cy=y+114
 if k=='P':arrow(d,(cx,cy+58),(cx,cy-58))
 elif k=='Q':arrow(d,(cx,cy-58),(cx,cy+58))
 elif k=='R':arrow(d,(cx-75,cy),(cx+75,cy))
 else:d.ellipse((cx-13,cy-13,cx+13,cy+13),fill=blue)
save(16,im,'Q','Q panah turun; P atas, R kanan, S titik tetap.')
series(20,'Dua bentuk pose',[(' ',[('L','up','P'),('H','near','Q')])],'P','P duduk tangan atas, Q tegak tangan dekat tubuh.')
series(23,'Empat kartu pose',[(' ',seq('MHML',marks=['1','2','3','4']))],'pose sedang','1 dan 3 sedang, 2 tinggi, 4 rendah.')
series(26,'Dua tahap pada tanda lantai',[(' ',[('H','open','A'),('L','near','A')])],'tanda tempat penari','A tetap, tinggi dan tangan berubah.')
series(29,'Dua rangkaian pose',[('P',[('H','near','Awal'),('H','open','Akhir')]),('Q',[('H','near','Awal'),('M','open','Akhir')])],'P','P posisi badan sama; Q badan merendah. Keduanya tangan berubah.')
series(34,'Tiga tahap tari',[(' ',seq('HLM',marks=['1','2','3']))],'tinggi, rendah, sedang','1 tinggi, 2 rendah, 3 sedang.')
def directions(n,title,items,ans,desc):
 w=900;h=76+math.ceil(len(items)/2)*294;im,d=base(w,h,title)
 for i,(k,di,l) in enumerate(items):
  x=27+i%2*426;y=76+i//2*294;card(d,x,y,410,276,k);f=y+242
  ln(d,[(x+175,f),(x+375,f)],ink,3);person(d,x+278,f,l,'near',.86)
  p,q=(x+55,y+117),(x+149,y+117)
  arrow(d,p,q) if di=='right' else arrow(d,q,p)
 save(n,im,ans,desc)
directions(41,'Arah langkah dan pose',[('P','right','L'),('Q','left','L'),('R','left','H'),('S','right','M')],'Q','Q kiri rendah; P kanan rendah; R kiri tinggi; S kanan sedang.')
series(46,'Dua pola tiga pose',[('P',seq('HLH',marks='123')),('Q',seq('HLL',marks='123'))],'P','P tinggi rendah tinggi; Q tinggi rendah rendah.')
directions(52,'Arah langkah dan pose akhir',[('P','right','H'),('Q','right','L')],'Arah langkah sama; posisi badan pada akhir berbeda.','Kedua panah kanan; P tinggi, Q rendah.')
series(60,'Empat hitungan',[(' ',seq('HMLL',marks='1234'))],'3','Pertama kali rendah pada 3; tetap rendah pada 4.')
series(64,'Empat rancangan',[('P',[('H','open','1'),('L','near','2'),('H','open','3')]),('Q',seq('HHH',marks='123')),('R',seq('HLL',marks='123')),('S',seq('HLH',marks='123'))],'S','Hanya S badan tinggi rendah tinggi dan semua tangan terbuka.')
series(73,'Empat pose',[(' ',[('H','open','P'),('H','near','Q'),('L','open','R'),('L','near','S')])],'P dan R','P tinggi terbuka, Q tinggi dekat, R rendah terbuka, S rendah dekat.')
series(82,'Empat rangkaian',[('P',seq('HLMH',marks='1234')),('Q',seq('HMLL',marks='1234')),('R',seq('HMLM',marks='1234')),('S',[('H','open','1'),('M','near','2'),('L','open','3'),('M','open','4')])],'R','R H-M-L-M terbuka; P tidak turun dua kali; Q akhir sama rendah; S tangan berubah.')
series(91,'Dua penari pada tiga hitungan',[('A',seq('HLM',marks='123')),('B',seq('LHM',marks='123'))],'2','1 A tinggi B rendah; 2 A rendah B tinggi; 3 keduanya sedang.')
series(96,'Tanda lantai tiap pose',[('P',seq('HLL',marks='BBA')),('Q',seq('HLL',marks='AAB')),('R',seq('HML',marks='AAB')),('S',seq('HLH',marks='AAB'))],'Q','Q H di A, L di A, L di B; P awal B, R pose kedua sedang, S akhir tinggi.')
assert len(records)==18
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='59',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original relative level, gesture and sequence schematics; not physical training instructions',cards=records),ensure_ascii=False,indent=2)+'\n')
ns=list(records)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1500,1440),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/records[n]['file']);a.thumbnail((740,690));x=i%2*750;y=i//2*720;sheet.paste(a,(x+(750-a.width)//2,y+22));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(records))
