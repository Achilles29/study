"""Original grade-one exhibition illustrations; generic fictional layouts."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,math,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-56';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-rupa/08-pameran-kelas';out=ROOT/folder/'gambar'
ink='#243850';gold='#f5c94f';green='#71aa7b';lightgreen='#d6edd5';blue='#558fc4';red='#d85d61';sky='#dcecf9';white='#ffffff';bg='#f9f4e8';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(d,xy,t,size=26,c=ink,anchor='mm'):
 d.text(xy,t,font=ImageFont.truetype(font,size),fill=c,anchor=anchor)
def rect(d,b,c=white,w=3):
 d.rectangle(b,fill=c,outline=ink,width=w)
def circ(d,x,y,r,c):
 d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
def line(d,p,c=ink,w=4):
 d.line(p,fill=c,width=w,joint='curve')
def tri(d,x,y,r,c):
 d.polygon([(x,y-r),(x-r,y+r),(x+r,y+r)],fill=c,outline=ink,width=3)
def art(d,x,y,w=100,h=100,kind='bunga'):
 rect(d,(x,y,x+w,y+h),white)
 cx=x+w/2;cy=y+h/2;r=min(w,h)*.2
 if kind=='bunga':
  line(d,[(cx,cy),(cx,y+h*.83)],green,5)
  for i in range(5):
   a=math.pi*2*i/5;circ(d,cx+r*.78*math.cos(a),cy+r*.78*math.sin(a),r*.60,red)
  circ(d,cx,cy,r*.45,gold)
 elif kind=='bentuk':
  circ(d,cx-w*.20,cy,r*.80,blue);tri(d,cx+w*.19,cy,r*.8,gold)
 elif kind=='garis':
  line(d,[(x+w*.15,cy+h*.20),(cx-w*.10,cy-h*.17),(cx+w*.11,cy+h*.12),(x+w*.84,cy-h*.25)],blue,7)
 elif kind=='ikan':
  d.ellipse((cx-w*.28,cy-h*.2,cx+w*.22,cy+h*.2),fill=blue,outline=ink,width=3)
  d.polygon([(cx+w*.2,cy),(cx+w*.38,cy-h*.17),(cx+w*.38,cy+h*.17)],fill=blue,outline=ink,width=3);circ(d,cx-w*.17,cy-h*.02,max(3,r*.13),ink)
 elif kind=='kolase':
  for i,(dx,dy,c) in enumerate([(-.2,-.2,green),(.09,-.09,gold),(-.06,.19,red)]):
   xx=cx+dx*w;yy=cy+dy*h;rr=r*.85
   d.polygon([(xx-rr,yy-rr*.5),(xx+rr*.7,yy-rr),(xx+rr,yy+rr*.7),(xx-rr*.4,yy+rr)],fill=c,outline=ink,width=2)
 elif kind=='rumah':
  rect(d,(cx-w*.21,cy,cx+w*.21,cy+h*.28),sky);tri(d,cx,cy-h*.16,w*.24,red)
 elif kind=='daun':
  d.ellipse((cx-w*.25,cy-h*.28,cx+w*.25,cy+h*.27),fill=green,outline=ink,width=3);line(d,[(cx-w*.18,cy+h*.15),(cx+w*.18,cy-h*.15)],ink,3)
 elif kind=='burung':
  d.ellipse((cx-w*.25,cy-h*.15,cx+w*.12,cy+h*.18),fill=gold,outline=ink,width=2);circ(d,cx+w*.15,cy-h*.14,w*.10,gold);tri(d,cx+w*.31,cy-h*.12,w*.045,red)
 else:raise ValueError(kind)
def label(d,x,y,w=84,h=25,name='Nama',c=white,fg=ink):
 rect(d,(x,y,x+w,y+h),c,2);txt(d,(x+w/2,y+h/2),name,min(19,max(9,int(h*.55))),fg)
def arrow(d,p,q):
 line(d,[p,q],blue,8);x,y=q;a=math.atan2(y-p[1],x-p[0])
 d.polygon([q,(x-18*math.cos(a-.5),y-18*math.sin(a-.5)),(x-18*math.cos(a+.5),y-18*math.sin(a+.5))],fill=blue)
def topview(d,k,complex=False):
 # simple fictional plan, no real location; blue strip must remain clear
 rect(d,(18,25,362,245),'#f1e7d4');d.rectangle((18,121,362,176),fill=sky)
 txt(d,(45,188),'Pintu',13);txt(d,(335,188),'Pintu',13)
 for xx in [20,359]:line(d,[(xx,121),(xx,176)],blue,5)
 if complex:
  # cards 1,2 in upper-left of board
  rect(d,(35,37,193,102),'#edf4f8');art(d,44,46,58,47,'garis');art(d,125,46,58,47,'bentuk')
  txt(d,(73,39),'2' if k=='Q' else '1',13);txt(d,(155,39),'1' if k=='Q' else '2',13)
 x,y=(217,108) if k=='P' else (217,42)
 rect(d,(x,y,x+119,y+73),'#d4ad88')
 txt(d,(x+59,y+60),'Meja',14)
 if complex:
  xx,yy=(72,210) if k=='S' else (x+61,y+23)
  tri(d,xx,yy,17,gold)
def basic(n,k):
 im=Image.new('RGB',(380,270),bg);d=ImageDraw.Draw(im)
 if n==8:
  art(d,52,62,139,150,'bunga');art(d,205 if k=='P' else 152,62 if k=='P' else 87,124,150,'ikan')
 elif n==20:
  txt(d,(190,31),'Bentuk Geometri' if k=='P' else 'Gambar Hewan',22)
  for i,x in enumerate([24,140,256]):
   rect(d,(x,68,x+100,214),white)
   if k=='P':
    if i==0:circ(d,x+50,141,30,blue)
    elif i==1:tri(d,x+50,141,31,red)
    else:rect(d,(x+21,112,x+79,170),green)
   else:art(d,x+8,88,84,105,['ikan','burung','ikan'][i])
 elif n==29:topview(d,'Q' if k=='P' else 'P')
 elif n==34:
  c,fg=(white,ink) if k!='S' else ('#fff7d5','#d2c784')
  rect(d,(30,76,350,191),c);txt(d,(190,112),'Ikan Biru' if k=='Q' else 'Ikan Merah',31,fg)
  txt(d,(190,155),'Dino' if k=='P' else 'Dina',28,fg)
 elif n==52:
  art(d,111,38,158,160,'ikan' if k!='S' else 'bunga')
  if k=='P':label(d,146,132,118,38,'Dina')
  elif k=='R':
   label(d,131,211,118,38,'Dina');rect(d,(168,215,224,245),'#ded7bd',2)
  else:label(d,131,211,118,38,'Dina')
 elif n==82:topview(d,k,True)
 elif n==96:
  # titles separated, lower labels; icons represent artwork
  rect(d,(16,24,364,246),'#f6f0de')
  txt(d,(130,45),'Gambar' if k!='P' else 'Kolase',20);txt(d,(305,45),'Kolase' if k!='P' else 'Gambar',20)
  line(d,[(244,62),(244,231)],'#8496aa',3)
  for i,(x,kind) in enumerate([(37,'garis'),(139,'bentuk'),(264,'kolase')],1):
   art(d,x,78,82,112,kind)
   if not(k=='R' and i==2):label(d,x,142 if(k=='S' and i==2)else 202,82,24,['Ari','Ria','Dina'][i-1])
 else:raise ValueError(n)
 return im
files={};records={}
def save(n,im,ans,desc):
 name=f'revisi-pameran-{n:03}.png';p=out/name;b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue()
 if p.exists():assert p.read_bytes()==data,name
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();records[str(n)]=dict(file=name,description=desc,answer=ans)
def single(n,title,ans,desc):
 im=Image.new('RGB',(780,430),'#edf4f8');d=ImageDraw.Draw(im);txt(d,(27,21),title,32,anchor='lt')
 d.rounded_rectangle((25,82,755,405),radius=16,fill=bg,outline='#adc0cd',width=3)
 if n==4:
  for i,(x,k) in enumerate(zip([80,310,540],'PQR')):
   txt(d,(x+70,114),k,27);art(d,x,140,140,167,['bunga','ikan','garis'][i])
   if k!='Q':label(d,x+15,327,110,34,['Ria','Dina','Ari'][i])
 elif n==12:
  rect(d,(105,118,675,377),'#e9e2d3')
  for x,y,t in [(119,134,'P'),(532,134,'Q'),(532,288,'R'),(119,288,'S')]:
   rect(d,(x,y,x+129,y+62),white);txt(d,(x+65,y+31),t,30)
  arrow(d,(316,240),(527,319))
 elif n==16:
  for i,(x,k) in enumerate(zip([58,285,512],'PQR')):
   txt(d,(x+104,115),k,27);rect(d,(x,141,x+206,361),white)
   if k=='P':
    for xx,yy,c in [(x+45,190,red),(x+103,190,red),(x+161,190,red),(x+45,249,red),(x+161,249,red),(x+45,309,gold)]:circ(d,xx,yy,18,c)
    rect(d,(x+99,253,x+111,327),green)
   elif k=='Q':
    line(d,[(x+103,235),(x+103,329)],green,8);circ(d,x+103,224,21,gold);circ(d,x+75,212,20,red);circ(d,x+131,212,20,red);circ(d,x+43,300,19,red);circ(d,x+160,300,19,red);circ(d,x+160,260,19,red)
   else:art(d,x+8,149,190,204,'bunga')
 elif n==25:
  txt(d,(116,125),'Karya',23);rect(d,(61,181,171,291),gold)
  for x,y,w,h,k in [(221,163,85,145,'P'),(352,196,140,80,'Q'),(550,162,152,151,'S')]:
   txt(d,(x+w/2,124),k,26);rect(d,(x,y,x+w,y+h),white)
 elif n==43:
  for xx,title in [(40,'P — Hewan'),(403,'Q — Tumbuhan')]:
   rect(d,(xx,105,xx+337,381),'#f8eed6');txt(d,(xx+169,132),title,26)
  for i,(xx,k) in enumerate([(61,'ikan'),(216,'bunga'),(424,'daun'),(579,'bunga')],1):
   art(d,xx,170,136,150,k);txt(d,(xx+68,346),str(i),27)
 else:raise ValueError(n)
 save(n,im,ans,desc)
def card(n,title,labels,ans,desc):
 cols=2;rows=math.ceil(len(labels)/cols);top=86 if n!=52 else 300
 im=Image.new('RGB',(1000,top+rows*340),'#edf4f8');d=ImageDraw.Draw(im);txt(d,(28,21),title,32,anchor='lt')
 if n==52:
  txt(d,(410,162),'Awal',26);art(d,478,81,180,180,'ikan');label(d,520,173,120,38,'Dina')
 for i,k in enumerate(labels):
  cw=467;x=25+i%cols*(cw+15);y=top-5+i//cols*340
  d.rounded_rectangle((x,y,x+cw,y+323),radius=14,fill=white,outline='#a0b8c7',width=3);txt(d,(x+14,y+8),k,28,anchor='lt')
  pic=basic(n,k);pic.thumbnail((cw-16,266),Image.LANCZOS);im.paste(pic,(x+(cw-pic.width)//2,y+48))
 save(n,im,ans,desc)
single(4,'Tiga karya dan label','Q','Karya P dan R memiliki kartu nama di bawahnya; Q belum.')
card(8,'Dua cara menyusun gambar','PQ','P','P karya berdampingan tidak tertutup; Q karya tumpang tindih.')
single(12,'Denah sudut pajangan','R','Panah menuju papan R, bukan P/Q/S.')
single(16,'Proses membuat bunga','R','P potongan terpisah, Q susunan belum lengkap dan potongan lepas, R bunga lengkap di alas.')
card(20,'Dua papan karya','PQ','P','P berisi lingkaran, segitiga, dan persegi; Q gambar hewan.')
single(25,'Ukuran karya dan ruang pajang','S','Karya persegi pada skala yang sama dengan ruang. P terlalu sempit; Q terlalu pendek; S cukup lebar dan tinggi.')
card(29,'Jalur dan meja pajangan','PQ','P','P jalur biru di antara dua pintu bebas; Q jalur tertutup sebagian oleh meja.')
card(34,'Empat rancangan kartu informasi','PQRS','R','P Ikan Merah–Dino; Q Ikan Biru–Dina; R Ikan Merah–Dina gelap pada terang; S teks terang pada bidang terang.')
single(43,'Kelompok karya di dua papan','kartu 2','Hewan: 1 ikan, 2 bunga; Tumbuhan: 3 daun, 4 bunga.')
card(52,'Menata ulang kartu nama','PQRS','Q','Awal label menutupi ikan. P menutup gambar, Q label Dina utuh di bawah ikan, R nama tertutup, S gambar berubah menjadi bunga.')
card(82,'Empat denah pajangan','PQRS','R','P meja masuk jalur; Q urutan 2 lalu 1; R jalur bebas, 1 lalu 2, model berada di meja; S model di luar meja.')
card(96,'Empat rancangan papan','PQRS','Q','Garis dan bentuk pada Gambar, kolase pada Kolase; P judul kelompok tertukar, R label kedua hilang, S label kedua menutup gambar, Q semua terpenuhi.')
assert len(records)==12
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='56',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original exhibition and art arrangement diagrams',cards=records),ensure_ascii=False,indent=2)+'\n')
for j,ns in enumerate([[4,8,12,16],[20,25,29,34],[43,52,82,96]]):
 sheet=Image.new('RGB',(1200,1120),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns):
  a=Image.open(out/records[str(n)]['file']);a.thumbnail((590,535));x=i%2*600;y=i//2*560;sheet.paste(a,(x+(600-a.width)//2,y+19));sd.text((x+10,y+3),str(n),fill='black')
 sheet.save(S/f'kontak-{j+1}.png')
print(len(records))
