"""Original schematic paper-folding diagrams, not photos."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,math,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-54';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-rupa/06-bentuk-dari-kertas';out=ROOT/folder/'gambar'
ink='#273d55';gold='#ffdd76';green='#9bd6ad';blue='#a4cfe9';red='#c64750';pink='#ee9ca8';navy='#536b92';white='#ffffff';bg='#f9f4e8';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def rect(d,b,c=gold):d.rectangle(b,fill=c,outline=ink,width=4)
def line(d,pts,c=ink,w=5):d.line(pts,fill=c,width=w,joint='curve')
def dash(d,p,q,c=red,w=4):
 x,y=p;xx,yy=q;dist=math.hypot(xx-x,yy-y)
 for j in range(0,int(dist),17):
  k=min(dist,j+9);line(d,[(x+(xx-x)*j/dist,y+(yy-y)*j/dist),(x+(xx-x)*k/dist,y+(yy-y)*k/dist)],c,w)
def arrow(d,p,q,c=navy):
 line(d,[p,q],c,5);x,y=q;a=math.atan2(y-p[1],x-p[0]);d.polygon([q,(x-15*math.cos(a-.45),y-15*math.sin(a-.45)),(x-15*math.cos(a+.45),y-15*math.sin(a+.45))],fill=c)
def txt(d,xy,t,size=25,c=ink):d.text(xy,t,font=ImageFont.truetype(font,size),fill=c,anchor='mm')
def blank(n):
 return Image.new('RGB',(380,270),bg)
def star(d,x,y,r=19):
 pts=[(x+r*(1 if i%2==0 else .45)*math.cos(-math.pi/2+i*math.pi/5),y+r*(1 if i%2==0 else .45)*math.sin(-math.pi/2+i*math.pi/5))for i in range(10)]
 d.polygon(pts,fill=navy,outline=ink)
def scene(n,k):
 im=blank(n);d=ImageDraw.Draw(im)
 if n==8:
  line(d,[(25,210),(355,210)],'#8797a3',4);txt(d,(190,235),'meja',20)
  if k=='P':line(d,[(80,205),(300,205)],navy,9)
  else:line(d,[(95,205),(190,65),(285,205)],navy,9)
 elif n==12:
  rect(d,(53,43,327,227),blue)
  if k=='P':
   for x in [145,235]:dash(d,(x,43),(x,227))
  else:dash(d,(53,135),(327,135));dash(d,(190,43),(190,227))
 elif n==16:
  rect(d,(54,42,326,228));dash(d,(190,42),(190,228))
  if k=='P':arrow(d,(68,135),(173,135));arrow(d,(208,135),(312,135))
  elif k=='Q':arrow(d,(160,135),(70,135));arrow(d,(220,135),(312,135))
  else:arrow(d,(68,135),(173,135));arrow(d,(312,135),(207,135))
 elif n==20:
  if k=='P':pts=[(55,110),(325,110)]
  elif k=='Q':pts=[(55,145),(90,77),(125,145),(160,77),(195,145),(230,77),(265,145),(300,77),(325,145)]
  else:pts=[(x,110+24*math.sin((x-55)/270*math.pi*4))for x in range(55,326,3)]
  d.polygon(pts+[(325,220),(55,220)],fill=green,outline=ink,width=4)
 elif n==25:
  rect(d,(70,65,310 if k=='P' else 260,205),pink);dash(d,(190,65),(190,205))
 elif n==29:
  if k=='P':pts=[(50,195),(190,75),(330,195)]
  elif k=='Q':pts=[(43,195),(92,85),(141,195),(190,85),(239,195),(288,85),(337,195)]
  else:pts=[(50+x,195-110*math.sin(math.pi*x/280))for x in range(0,281,4)]
  line(d,pts,navy,9)
 elif n==43:
  rect(d,(40,73,340,197),gold);xs={'P':[100,220],'Q':[140,240],'R':[160,220]}[k]
  for x in xs:dash(d,(x,73),(x,197))
 elif n==64:
  left=[(190,58),(152,36),(120,58),(105,91),(118,120),(84,144),(105,182),(142,190),(163,225),(190,211)]
  d.polygon(left,fill=pink,outline=ink,width=3)
  right=[(380-x,y) for x,y in left]
  if k=='Q':right[4]=(229,108)
  if k=='R':right=[(190+(x-190)*.68,y) for x,y in right]
  d.polygon(right,fill=pink,outline=ink,width=3);dash(d,(190,27),(190,245))
  for x,y in [(144,85),(236,146 if k=='P' else 85)]:d.ellipse((x-13,y-13,x+13,y+13),fill=blue,outline=ink,width=3)
 elif n==82:
  rect(d,(90,35,290,235),gold)
  if k in 'PR':dash(d,(90,135),(290,135))
  if k in 'QR':dash(d,(190,35),(190,235))
  if k=='S':dash(d,(90,35),(290,235));dash(d,(290,35),(90,235))
 elif n==96:
  if k=='S':
   rect(d,(40,74,290,196),gold);rect(d,(305,74,355,196),gold)
   for x in [90,140,190,240]:dash(d,(x,74),(x,196))
  else:
   rect(d,(40,74,340,196),gold)
   xs={'P':[100,160,220,280],'Q':[90,140,190,240,290],'R':[75,130,190,235,290]}[k]
   for x in xs:dash(d,(x,74),(x,196))
 elif n==52:
  # All four options use same right-side display position except S shows both open.
  if k=='P':rect(d,(190,38,285,232),gold)
  elif k=='Q':rect(d,(190,38,285,232),green);star(d,238,135)
  elif k=='R':rect(d,(190,38,285,232),green)
  else:rect(d,(95,38,285,232));dash(d,(190,38),(190,232));star(d,238,135)
 else:raise ValueError(n)
 return im
files={};records={}
def save(n,im,ans,desc):
 name=f'revisi-lipatan-{n:03}.png';p=out/name;b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue()
 if p.exists():assert p.read_bytes()==data,name
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();records[str(n)]=dict(file=name,description=desc,answer=ans)
def card(n,title,labels,ans,desc):
 cols=2 if len(labels) in (2,4) else 3;rows=math.ceil(len(labels)/cols)
 top=86
 if n==52:top=340
 im=Image.new('RGB',(1000,top+rows*340),'#edf4f8');d=ImageDraw.Draw(im);d.text((28,20),title,font=ImageFont.truetype(font,32),fill=ink)
 if n==52:
  rect(d,(355,81,585,301),gold);dash(d,(470,81),(470,301));star(d,528,188,25);arrow(d,(375,255),(562,255));txt(d,(240,188),'awal',25);txt(d,(708,188),'muka kuning',24)
 for i,k in enumerate(labels):
  cw=(950-(cols-1)*15)//cols;x=25+i%cols*(cw+15);y=top-5+i//cols*340
  d.rounded_rectangle((x,y,x+cw,y+323),radius=14,fill=white,outline='#a0b8c7',width=3);d.text((x+14,y+8),k,font=ImageFont.truetype(font,30),fill=ink)
  pic=scene(n,k);pic.thumbnail((cw-16,266),Image.LANCZOS);im.paste(pic,(x+(cw-pic.width)//2,y+48))
 save(n,im,ans,desc)
def single(n,title,ans,desc):
 im=Image.new('RGB',(780,430),'#edf4f8');d=ImageDraw.Draw(im);d.text((28,20),title,font=ImageFont.truetype(font,31),fill=ink)
 if n==4:
  rect(d,(250,100,520,370));dash(d,(385,100),(385,370));arrow(d,(480,233),(298,233))
 else:
  rect(d,(272,104,532,364))
  for pos,t in [((242,91),'A'),((562,91),'B'),((562,380),'C'),((242,380),'D')]:txt(d,pos,t,31)
 save(n,im,ans,desc)
single(4,'Lipatan di tengah','persegi panjang','Persegi dengan garis putus-putus vertikal di tengah, panah dari kanan ke kiri.')
card(8,'Kartu dilihat dari samping','PQ','Q','P profil datar di meja; Q bentuk tenda dengan dua tepi bawah menapak meja.')
card(12,'Bekas lipatan pada lembar','PQ','P','P dua garis sejajar; Q dua garis berpotongan.')
card(16,'Arah dua lipatan','PQR','R','P kedua panah ke kanan; Q kedua panah ke luar; R kiri dan kanan menuju garis tengah.')
card(20,'Tiga karakter tepi kertas','PQR','Q','P tepi atas lurus; Q bergerigi; R bergelombang halus.')
card(25,'Pasangan bidang kiri–kanan','PQ','P','P dua bidang sama lebar; Q sisi kanan lebih sempit.')
card(29,'Profil lipatan dilihat dari samping','PQR','Q','P satu tekukan; Q tekukan bolak-balik; R bentuk lengkung.')
single(34,'Empat sudut persegi','B–D','Persegi A kiri atas, B kanan atas, C kanan bawah, D kiri bawah.')
card(43,'Tiga bidang pada pita','PQR','Q','P bidang kiri lebih sempit; Q tiga bidang sama lebar; R bidang tengah lebih sempit.')
card(52,'Lipat bagian kiri ke kanan','PQRS','R','Awal kuning dengan bintang kanan, panah kiri ke kanan. P kuning polos; Q hijau bertanda; R hijau polos; S lembar masih terbuka.')
card(64,'Melengkapi bentuk cermin','PQRS','S','P tanda kecil kanan lebih rendah; Q lekuk kanan berbeda; R sisi kanan lebih sempit; S seluruh bagian cermin.')
card(82,'Bekas garis setelah lipat dan buka','PQRS','R','P mendatar; Q tegak; R mendatar dan tegak; S dua diagonal.')
card(96,'Pola bidang kipas','PQRS','Q','P empat garis; Q lima garis dengan jarak sama; R lima garis tak sama jarak; S satu bidang terpisah.')
assert len(records)==13
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='54',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original paper fold schematic diagrams',cards=records),ensure_ascii=False,indent=2)+'\n')
for j,ns in enumerate([[4,8,12,16,20,25],[29,34,43,52],[64,82,96]]):
 sheet=Image.new('RGB',(1200,((len(ns)+1)//2)*530),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns):
  a=Image.open(out/records[str(n)]['file']);a.thumbnail((590,505));x=i%2*600;y=i//2*530;sheet.paste(a,(x+(600-a.width)//2,y+19));sd.text((x+10,y+3),str(n),fill='black')
 sheet.save(S/f'kontak-{j+1}.png')
print(len(records))
