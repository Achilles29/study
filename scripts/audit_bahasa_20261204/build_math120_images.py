"""Original SD2 data and pictograms diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-120';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/matematika/08-data-dan-diagram-gambar';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#283d51';blue='#4690b8';yellow='#efc85b';green='#6da781';red='#c9625d';pale='#fffdf6';bg='#eff5f8';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def tx(d,x,y,t,z=24,c=ink):d.multiline_text((x,y),str(t),font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=4)
def rect(d,b,c=pale):d.rounded_rectangle(b,radius=9,fill=c,outline='#a0b7c7',width=3)
def line(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def base(w,h,t):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);tx(d,w/2,36,t,29);return im,d
def shape(d,x,y,k,r=36):
 if k=='c':d.ellipse((x-r,y-r,x+r,y+r),fill=blue,outline=ink,width=2)
 elif k=='q':d.rectangle((x-r,y-r,x+r,y+r),fill=green,outline=ink,width=3)
 elif k=='t':d.polygon([(x,y-r),(x+r,y+r),(x-r,y+r)],fill=red,outline=ink)
 elif k=='s':
  pts=[(x+(r if j%2==0 else .43*r)*math.cos(j*math.pi/5-math.pi/2),y+(r if j%2==0 else .43*r)*math.sin(j*math.pi/5-math.pi/2))for j in range(10)]
  d.polygon(pts,fill=yellow,outline=ink)
 else:tx(d,x,y,k,42)
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'math2-08.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-mat2-data-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():assert p.read_bytes()==data,fn
 else:p.write_bytes(data)
 files[fn]=hashlib.sha256(data).hexdigest();cards[str(n)]={'file':fn,'answer':ans,'description':desc}
def icon(d,x,y,kind='dot',c=blue):
 if kind=='dot':d.ellipse((x-22,y-22,x+22,y+22),fill=c,outline=ink,width=2)
 elif kind=='star':shape(d,x,y,'s',25)
 elif kind=='tally':line(d,[(x,y-25),(x,y+25)],ink,5)
 elif kind=='book':
  d.rectangle((x-21,y-27,x+21,y+27),fill=c,outline=ink,width=2);line(d,[(x-14,y-27),(x-14,y+27)],ink,2)
 elif kind=='flower':
  for a in range(5):
   u=x+15*math.cos(a*math.tau/5);v=y+15*math.sin(a*math.tau/5);d.ellipse((u-10,v-10,u+10,v+10),fill=c,outline=ink,width=1)
  d.ellipse((x-7,y-7,x+7,y+7),fill=yellow,outline=ink)
 elif kind=='fish':
  d.ellipse((x-25,y-17,x+17,y+17),fill=c,outline=ink,width=2);d.polygon([(x+13,y),(x+32,y-17),(x+32,y+17)],fill=c,outline=ink);d.ellipse((x-16,y-4,x-10,y+2),fill=ink)
 elif kind=='q':
  d.rectangle((x-24,y-24,x+24,y+24),fill=c,outline=ink,width=2)
 elif kind=='half':
  d.pieslice((x-22,y-22,x+22,y+22),90,270,fill=c,outline=ink,width=2)
 else:shape(d,x,y,kind,24)
def card(n,title,data,unit,desc,kind='dot',color=None,foot=None):
 rowh=84;w=1160;h=94+rowh*len(data)+85+(38 if foot else 0)
 im,d=base(w,h,title);rect(d,(28,74,1132,78+rowh*len(data)))
 for i,(lab,k)in enumerate(data):
  y=78+i*rowh;tx(d,218,y+rowh/2,lab,26)
  if i:line(d,[(37,y),(1123,y)],'#b6c7d0',2)
  line(d,[(400,y+3),(400,y+rowh-3)],'#b6c7d0',2)
  if k is None:tx(d,690,y+rowh/2,'Belum dicatat',27,red)
  elif k==0:pass
  else:
   for j in range(k):icon(d,454+j*83,y+rowh/2,kind,color[i]if color else blue)
 yy=105+rowh*len(data)
 if unit is not None:
  if color:tx(d,580,yy+17,'Setiap gambar = '+unit,26)
  else:icon(d,360,yy+17,kind);tx(d,740,yy+17,'= '+unit,26)
 else:tx(d,580,yy+17,'Legenda tidak dicantumkan',25)
 if foot:tx(d,580,yy+58,foot,25)
 save(n,im,author[n],desc)
card(1,'Warna bola',[('Merah',3),('Biru',2)],'1 bola','red3 blue2',color=[red,blue])
card(2,'Buku yang dibaca',[('Dina',4),('Roni',2)],'1 buku','Dina4 Roni2','book')
card(3,'Bunga di kebun',[('Mawar',3),('Melati',2),('Tulip',1)],'1 bunga','3+2+1','flower',color=[red,'#ffffff',green])
card(4,'Pengamatan burung',[('Pipit',3),('Merpati',2),('Kutilang',1)],'1 burung','3,2,1','star')
card(5,'Kartu warna',[('Merah',3),('Kuning',3),('Hijau',1)],'1 kartu','3,3,1','q',[red,yellow,green])
card(6,'Tanaman',[('Cabai',2),('Tomat',0)],'1 tanaman','cabai2 tomat0')
card(7,'Ikan di kolam',[('Nila',2),('Mas',4),('Lele',3)],'1 ikan','2,4,3','fish')
card(9,'Pilihan permainan',[('Bola',4),('Lompat tali',2)],'1 anak','4,2')
card(10,'Buah di keranjang',[('Apel',5),('Jeruk',3)],'1 buah','5,3',color=[red,yellow])
card(12,'Catatan pengunjung',[('Pagi',4),('Sore',2)],'1 pengunjung','4,2','tally')
card(13,'Hewan peliharaan',[('Kucing',3),('Ikan',5),('Burung',2)],'1 hewan','3,5,2')
card(14,'Warna buku',[('Merah',2),('Biru',3),('Hijau',4)],'1 buku','2,3,4','book',[red,blue,green])
card(17,'Layang-layang',[('Merah',4),('Biru',3)],'1 layang-layang','4,3','q',[red,blue])
card(18,'Sepeda yang tercatat',[('A',2),('B',4)],'1 sepeda','2,4')
card(20,'Pengamatan serangga',[('Kupu-kupu',2),('Capung',3),('Lebah',2)],'1 serangga','2,3,2','star')
card(22,'Pilihan kegiatan',[('Membaca',3),('Menggambar',4),('Menyanyi',1)],'1 anak','3,4,1','tally')
card(26,'Ikan menurut warna',[('Merah',3),('Kuning',2),('Biru',1)],'1 ikan','3,2,1','fish',[red,yellow,blue])
card(29,'Pilihan seni',[('Tari',4),('Musik',3),('Seni rupa',2)],'1 anak','4,3,2')
card(31,'Buah yang dicatat',[('Apel',3),('Pir',2)],'2 buah','scale2:3,2')
card(32,'Buku pada rak',[('Rak A',4),('Rak B',3)],'2 buku','scale2:4,3','book')
card(34,'Dua kolam',[('Kolam A',4),('Kolam B',2)],'2 ikan','scale2:4,2','fish')
card(37,'Jumlah buku',[('Komik',5),('Cerita',3),('Sains',2)],'1 buku','5,3,2','tally')
def two(n,title,aa,bb,unitA,unitB,desc,kindA='dot',kindB='star'):
 im,d=base(1160,370,title)
 for i,(lab,k,unit,kind) in enumerate([('A',aa,unitA,kindA),('B',bb,unitB,kindB)]):
  x=30+i*580;rect(d,(x,88,x+520,350));tx(d,x+260,121,lab,32)
  for j in range(k):icon(d,x+60+j*81,205,kind)
  if unit is None:tx(d,x+260,303,'Tanpa legenda',27)
  else:icon(d,x+65,299,kind);tx(d,x+300,299,'= '+unit,26)
 save(n,im,author[n],desc)
two(38,'Dua kebun',4,3,'1 tanaman','2 tanaman','A4 one each, B3 two each')
card(45,'Empat baris piktogram',[('A',5),('B',4),('C',3),('D',2)],'2 kelereng','B4*2=8')
card(46,'Hewan peliharaan',[('Kucing',4),('Ikan',5),('Burung',3),('Kelinci',4)],'1 hewan','4,5,3,4')
card(53,'Catatan bunga',[('Bunga',3)],'? bunga','3 symbols =6 flowers','flower')
card(56,'Catatan lama',[('Buku',6)],'1 buku','6*1 old, new scale2','book')
card(61,'Piktogram buah',[('Apel',3),('Pir',2),('Jeruk',None)],'2 buah','6+4+?=18',foot='Total: 18 buah')
card(63,'Piktogram dua kategori',[('A',3),('B',2)],'? benda','5 equal symbols total25',foot='Total: 25 benda')
two(70,'Dua kebun',3,2,'2 tanaman','3 tanaman','A3*2 B2*3')
card(77,'Benda pada dua baris',[('A',4),('B',2)],'? benda','difference6 across2 symbols')
card(81,'Pilihan kegiatan',[('Membaca',3),('Menggambar',2),('Menyanyi',3)],'1 anak','8 choices vs5 participants',foot='Peserta: 5 anak')
card(87,'Piktogram belum lengkap',[('A',3),('B',1),('C',None)],'2 benda','6+2+?=13',foot='Total tertulis: 13 benda')
two(90,'Dua laporan',4,3,None,None,'different unknown legends')
im,d=base(1160,410,'Jumlah buku di dua rak')
for j,(lab,a,b)in enumerate([('Senin',6,4),('Selasa',4,6)]):
 y=135+130*j;tx(d,175,y,lab,32);tx(d,380,y,str(a),37);tx(d,820,y,str(b),37)
 line(d,[(52,y+62),(1108,y+62)],'#a6bac5',2)
tx(d,380,75,'Rak A',26);tx(d,820,75,'Rak B',26);save(91,im,author[91],'Mon A6 B4 Tue A4 B6')
card(92,'Pengunjung',[('Senin',5),('Selasa',7),('Rabu',None),('Kamis',6)],'1 pengunjung','5,7,?,6 total25',foot='Total: 25 pengunjung')
im,d=base(1160,275,'Deret dua belas kartu')
for i in range(12):
 x=35+i*91;col=red if i%3!=2 else blue
 d.rounded_rectangle((x,90,x+76,210),radius=6,fill=col,outline=ink,width=2);tx(d,x+38,150,'M' if i%3!=2 else 'B',31,'white');tx(d,x+38,241,i+1,19)
save(96,im,author[96],'red red blue repeated4')
im,d=base(1160,440,'Piktogram tiga kategori')
for i,(lab,seq) in enumerate([('A',['dot','dot','half']),('B',['dot']*3),('C',[])]):
 y=104+i*83;tx(d,210,y+24,lab,30)
 for j,k in enumerate(seq):icon(d,420+j*90,y+24,k)
 if not seq:tx(d,590,y+24,'Belum dicatat',27,red)
 line(d,[(40,y+64),(1120,y+64)],'#a6bac5',2)
icon(d,220,383,'dot');tx(d,390,383,'= 2 benda',27);icon(d,678,383,'half');tx(d,850,383,'= 1 benda',27);save(99,im,author[99],'A two full and half =5, B3 full=6')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'math2-08.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'120','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original data pictograms, tally charts, count table, and color sequence.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
