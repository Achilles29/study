"""Original simple scene sketches for visual narratives."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math,json,hashlib,io
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-52';S.mkdir(exist_ok=True)
assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-rupa/04-menggambar-pengalaman';out=ROOT/folder/'gambar'
ink='#284459';green='#89c39b';yellow='#ffcf70';blue='#94c9e6';rose='#ed9b9a';wood='#caa383';white='#ffffff';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def line(d,xy,w=5,c=ink):d.line(xy,fill=c,width=w,joint='curve')
def box(d,xy,c=white,w=3):d.rectangle(xy,fill=c,outline=ink,width=w)
def oval(d,xy,c=yellow,w=3):d.ellipse(xy,fill=c,outline=ink,width=w)
def person(d,x,y,pose='stand'):
 oval(d,(x-25,y-53,x+25,y-3),'#f4ceaa');d.arc((x-25,y-56,x+25,y-5),180,350,fill=ink,width=7)
 for ex in [-9,9]:d.ellipse((x+ex-2,y-29,x+ex+2,y-25),fill=ink)
 d.arc((x-8,y-26,x+8,y-13),10,170,fill=ink,width=2)
 d.rounded_rectangle((x-23,y,x+23,y+54),radius=8,fill=blue,outline=ink,width=3)
 line(d,[(x-14,y+54),(x-20,y+91),(x-37,y+91)]);line(d,[(x+14,y+54),(x+20,y+91),(x+37,y+91)])
 if pose=='book':line(d,[(x-23,y+9),(x-38,y+42),(x-14,y+39)]);line(d,[(x+23,y+9),(x+38,y+42),(x+14,y+39)]);book(d,x,y+38)
 elif pose=='reach':line(d,[(x+22,y+10),(x+42,y+27),(x+64,y+9)]);line(d,[(x-22,y+10),(x-29,y+48)])
 else:line(d,[(x-23,y+9),(x-35,y+42)]);line(d,[(x+23,y+9),(x+35,y+42)])
def book(d,x,y):
 d.polygon([(x-43,y-16),(x-7,y-15),(x,y-7),(x+7,y-15),(x+43,y-16),(x+40,y+21),(x,y+16),(x-40,y+21)],fill=white,outline=ink,width=3);line(d,[(x,y-7),(x,y+16)],3)
 for a in [-24,11]:line(d,[(x+a,y-2),(x+a+12,y)],2)
def flower(d,x,y,r=14,c=rose):
 for dx,dy in [(0,-r),(r,0),(0,r),(-r,0)]:oval(d,(x+dx-r,y+dy-r,x+dx+r,y+dy+r),c,2)
 oval(d,(x-r//2,y-r//2,x+r//2,y+r//2),yellow,2)
def pot(d,x,y):
 line(d,[(x,y-92),(x,y-23)],5,'#267c61');oval(d,(x-33,y-63,x,y-41),green);oval(d,(x,y-72,x+31,y-48),green);flower(d,x,y-92,13)
 d.polygon([(x-39,y-29),(x+39,y-29),(x+25,y+30),(x-25,y+30)],fill=wood,outline=ink,width=3);box(d,(x-43,y-35,x+43,y-22),wood)
def can(d,x,y):
 oval(d,(x-43,y-23,x-4,y+23),white);d.rounded_rectangle((x-20,y-25,x+36,y+25),radius=8,fill=blue,outline=ink,width=3);line(d,[(x+32,y+5),(x+64,y-27),(x+74,y-27)],8);oval(d,(x+66,y-35,x+84,y-19),blue)
def tree(d,x,y):
 box(d,(x-13,y-126,x+13,y),wood);oval(d,(x-60,y-178,x+60,y-75),green)
def shelf(d,x,y):
 box(d,(x,y,x+104,y+160),wood)
 for rr in [0,1]:
  box(d,(x+8,y+8+rr*76,x+96,y+68+rr*76),white)
  for i,c in enumerate([blue,rose,yellow,green]):box(d,(x+12+i*20,y+19+rr*76,x+27+i*20,y+64+rr*76),c,2)
def bench(d,x,y):
 box(d,(x-83,y-40,x+83,y-13),wood);box(d,(x-88,y+2,x+88,y+17),wood);line(d,[(x-65,y+17),(x-65,y+51)],7);line(d,[(x+65,y+17),(x+65,y+51)],7)
def ball(d,x,y):oval(d,(x-26,y-26,x+26,y+26),yellow);d.arc((x-17,y-26,x+17,y+26),80,280,fill=ink,width=3);d.arc((x-26,y-13,x+26,y+13),0,180,fill=ink,width=3)
def table(d,x,y):box(d,(x-99,y,x+99,y+13),wood);line(d,[(x-86,y+13),(x-86,y+80)],7);line(d,[(x+86,y+13),(x+86,y+80)],7)
def paper(d,x,y,finished=False):
 box(d,(x-42,y-38,x+42,y+38),white)
 if finished:line(d,[(x,y+24),(x,y-7)],3,'#267c61');flower(d,x,y-10,9)
def pencil(d,x,y):line(d,[(x-12,y+20),(x+14,y-17)],9,'#e3a038');line(d,[(x-12,y+20),(x-16,y+28)],4)
def scene(k):
 im=Image.new('RGB',(380,270),'#f8fbfc');d=ImageDraw.Draw(im)
 if k=='read':person(d,190,125,'book')
 elif k=='ball':person(d,150,124);ball(d,235,203)
 elif k=='bloom':person(d,145,124,'reach');flower(d,218,130,17);line(d,[(218,147),(218,190)],4,'#267c61')
 elif k=='rain':
  person(d,190,139,'reach');d.pieslice((99,18,281,120),180,360,fill=rose,outline=ink,width=3);line(d,[(190,80),(190,185)],4)
  for x,y in [(47,38),(76,86),(305,47),(334,113),(61,170),(320,184)]:line(d,[(x,y),(x-10,y+25)],4,'#458cc3')
 elif k=='ready':table(d,190,161);paper(d,169,119);pencil(d,245,118)
 elif k=='draw':
  person(d,125,105,'reach');table(d,230,177);paper(d,226,137,True);pencil(d,192,123)
 elif k=='display':box(d,(105,44,275,211),wood,5);paper(d,190,127,True)
 elif k=='garden':
  line(d,[(15,228),(365,228)],5,'#49965b');person(d,187,118)
  for x,y in [(68,195),(298,184),(335,208)]:line(d,[(x,y),(x,228)],4,'#267c61');flower(d,x,y,10)
 elif k=='room':shelf(d,252,54);person(d,84,112);table(d,175,201)
 elif k=='water':
  person(d,87,125,'reach');can(d,157,136);pot(d,270,201)
  for x,y in [(229,121),(241,135),(250,149)]:line(d,[(x,y),(x+5,y+10)],4,'#458cc3')
 elif k in ('closed','open'):
  if k=='open':
   box(d,(66,45,314,105),blue);box(d,(66,106,314,218),white)
   for i,c in enumerate([rose,green,yellow,blue,'#b9a4d9']):box(d,(91+i*43,125,116+i*43,202),c)
  else:box(d,(66,84,314,206),blue);box(d,(75,95,305,180),blue);box(d,(171,176,209,197),yellow)
 elif k in ('pot','coveredpot'):pot(d,190,190); 
 elif k in ('under','under_empty','inside'):
  if k!='inside':tree(d,292,227)
  else:shelf(d,250,50)
  person(d,140,124,'book' if k!='under_empty' else 'stand')
 elif k=='prep':table(d,190,171);pot(d,115,138);can(d,248,143)
 elif k=='stored':
  pot(d,104,204);box(d,(202,64,341,220),wood);box(d,(212,76,331,209),white);line(d,[(212,143),(331,143)],5);can(d,254,114)
 elif k=='unrelated':pot(d,111,198);ball(d,268,206)
 elif k.startswith('bench'):
  if k!='bench_notree':tree(d,300,229)
  bench(d,140,174);person(d,140,109,'stand' if k=='bench_nobook' else 'book')
  if k=='bench_cover':flower(d,146,148,32)
 elif k.startswith('goal'):
  person(d,68,123);line(d,[(275,216),(275,116),(340,116),(340,216)],8)
  for x in [292,309,326]:line(d,[(x,121),(x,215)],2,'#839aad')
  for y in [140,160,180,200]:line(d,[(278,y),(340,y)],2,'#839aad')
  if k!='goal_noball':ball(d,137,209)
  a,b=(260,178) if k=='goal_reverse' else (178,260)
  line(d,[(a,182),(b,182)],6,'#247ca0');sgn=1 if b>a else -1;d.polygon([(b,182),(b-15*sgn,171),(b-15*sgn,193)],fill='#247ca0')
  if k=='goal_cover':flower(d,309,159,40)
 elif k.startswith('decor'):
  pot(d,108,207);can(d,254,217)
  x,y={'decor_pot':(114,194),'decor_corner':(310,68),'decor_can':(256,204)}[k];flower(d,x,y,29)
 else:raise ValueError(k)
 if k=='coveredpot':flower(d,222,181,29)
 return im
files={};records={}
def card(n,title,kinds,ans,desc):
 cols=2 if len(kinds)==4 or len(kinds)==2 else 3;rows=math.ceil(len(kinds)/cols);w=1000;h=86+rows*350
 im=Image.new('RGB',(w,h),'#edf4f8');d=ImageDraw.Draw(im);d.text((28,20),title,font=ImageFont.truetype(font,32),fill=ink)
 for i,k in enumerate(kinds):
  cw=(950-(cols-1)*15)//cols;x=25+(i%cols)*(cw+15);y=81+(i//cols)*350
  d.rounded_rectangle((x,y,x+cw,y+328),radius=15,fill=white,outline='#a0b8c7',width=3);d.text((x+14,y+8),'PQRS'[i],font=ImageFont.truetype(font,30),fill=ink)
  pic=scene(k);pic.thumbnail((cw-16,270),Image.LANCZOS);im.paste(pic,(x+(cw-pic.width)//2,y+48))
 name=f'revisi-pengalaman-{n:03}.png';p=out/name;b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue()
 if p.exists():assert p.read_bytes()==data,name
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();records[str(n)]=dict(file=name,description=desc,answer=ans)
card(4,'Dua kegiatan',['read','ball'],'P','P anak membaca buku terbuka; Q anak dan bola.')
card(8,'Dua suasana',['bloom','rain'],'Q','P anak dan bunga; Q anak dengan payung dan garis hujan.')
card(12,'Tahap membuat gambar',['ready','draw','display'],'R','P alat siap; Q anak menggambar; R hasil dipajang.')
card(16,'Dua tempat',['garden','room'],'P','P anak di kebun bunga; Q anak di ruangan dengan rak dan meja.')
card(20,'Tiga kegiatan',['read','ball','water'],'R','P membaca; Q bermain bola; R menyiram pot.')
card(25,'Kotak krayon',['closed','open'],'Q','P kotak tertutup; Q kotak terbuka dengan krayon terlihat.')
card(29,'Dua rancangan bunga',['pot','coveredpot'],'P','P bunga dan pot utuh; Q pot tertutup sebagian oleh hiasan.')
card(34,'Pilihan adegan',['ball','draw','garden'],'Q','P bermain bola; Q menggambar; R di taman.')
card(43,'Tiga suasana',['under','inside','under_empty'],'P','P membaca di dekat pohon; Q membaca di ruangan; R berada di dekat pohon tanpa buku.')
card(52,'Empat kartu cerita',['stored','prep','water','unrelated'],'Q-R-P','P penyiram disimpan di rak; Q pot dan penyiram siap di meja; R anak menyiram; S pot dan bola.')
card(64,'Empat rancangan membaca',['bench_nobook','bench_notree','bench_cover','bench_read'],'S','P tanpa buku; Q tanpa pohon; R hiasan menutupi buku; S buku, bangku, pohon utuh.')
card(82,'Empat sketsa lapangan',['goal_noball','goal_reverse','goal_right','goal_cover'],'R','P tanpa bola; Q panah menjauhi gawang; R panah menuju gawang, bola dan gawang utuh; S gawang tertutup hiasan.')
card(96,'Tiga rancangan hiasan',['decor_pot','decor_corner','decor_can'],'Q','P hiasan menutup pot; Q hiasan di sudut kosong; R hiasan menutup penyiram.')
assert len(records)==13
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='52',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original schematic scene pictograms, not photos or copied artwork',cards=records),ensure_ascii=False,indent=2)+'\n')
for i,n in enumerate(records):
 im=Image.open(out/records[n]['file']);im.thumbnail((1000,790));im.save(S/f'preview-{n}.png')
print(len(records))
