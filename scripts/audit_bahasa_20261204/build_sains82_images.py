"""Original sensory observation diagrams. All sound strips are symbolic records, not acoustic waveforms."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-82';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sains-olimpiade-ipa/02-pancaindra-sebagai-alat-pengamatan';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#253e4d';blue='#477fac';red='#d66065';yellow='#edc44d';green='#6aa569';pale='#fffdf7';bg='#eaf6f4';grey='#94a9b3';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';colors={'B':blue,'R':red,'Y':yellow,'G':green}
def tx(d,x,y,t,z=24,c=ink):d.multiline_text((x,y),str(t),font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=4)
def rect(d,b,c=pale):d.rounded_rectangle(b,radius=8,fill=c,outline='#9bb6b6',width=3)
def ln(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def circ(d,x,y,r,c):d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=2)
def base(w,h,title):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);tx(d,w/2,36,title,29);return im,d
def organ(d,cx,cy,k,s=1):
 def pt(x,y):return cx+x*s,cy+y*s
 def el(x,y,rx,ry,c):d.ellipse((*pt(x-rx,y-ry),*pt(x+rx,y+ry)),fill=c,outline=ink,width=2)
 def l(v,c=ink,w=3):ln(d,[pt(*p)for p in v],c,max(1,int(w*s)))
 skin='#eac6ad'
 if k=='eye':
  d.polygon([pt(-50,0),pt(-33,-22),pt(0,-33),pt(33,-22),pt(50,0),pt(33,22),pt(0,33),pt(-33,22)],fill=pale,outline=ink);el(0,0,25,25,blue);el(0,0,10,10,ink)
 elif k=='ear':
  el(0,0,30,50,skin);d.arc((*pt(-16,-28),*pt(19,32)),90,400,fill=ink,width=max(2,int(4*s)));l([(-8,22),(3,10),(0,-9)],ink,3)
 elif k=='nose':
  d.polygon([pt(-14,-42),pt(15,12),pt(34,26),pt(10,38),pt(-31,29),pt(-17,14)],fill=skin,outline=ink);el(0,32,7,4,'#936e58')
 elif k=='hand':
  d.rounded_rectangle((*pt(-26,2),*pt(28,46)),radius=int(12*s),fill=skin,outline=ink,width=2)
  for j,(x,h) in enumerate([(-22,23),(-7,40),(8,46),(23,34)]):
   d.rounded_rectangle((*pt(x-7,-h),*pt(x+7,10)),radius=max(3,int(6*s)),fill=skin,outline=ink,width=2)
  l([(-23,28),(-45,5),(-38,-5),(-20,10)],ink,3)
 elif k=='tongue':
  el(0,-9,48,35,'#b65e65');d.rounded_rectangle((*pt(-22,-6),*pt(22,48)),radius=max(8,int(20*s)),fill='#e88b91',outline=ink,width=2);l([(0,2),(0,33)],'#a05057',3)
 else:raise ValueError(k)
def sh(d,x,y,k,c,s=1):
 col=colors[c];r=34*s
 if k=='C':circ(d,x,y,r,col)
 elif k=='T':d.polygon([(x,y-r),(x-r,y+r*.86),(x+r,y+r*.86)],fill=col,outline=ink)
 elif k=='S':d.rectangle((x-r,y-r,x+r,y+r),fill=col,outline=ink,width=2)
 else:raise ValueError(k)
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3] for x in(H/'sa1-02.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-sains-indra-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():assert p.read_bytes()==data,fn
 else:p.write_bytes(data)
 files[fn]=hashlib.sha256(data).hexdigest();cards[str(n)]={'file':fn,'answer':ans,'description':desc}
def grid(n,title,groups,ans,desc):
 w=1150;h=520 if len(groups)==4 else 330;im,d=base(w,h,title);cols=2 if len(groups)==4 else len(groups);rw=(w-45)/cols;rh=(h-90)/(2 if len(groups)==4 else 1)
 for i,items in enumerate(groups):
  x=18+(i%cols)*rw;y=75+(i//cols)*rh;rect(d,(x,y,x+rw-10,y+rh-10));tx(d,x+24,y+25,'PQRS'[i],22)
  gap=(rw-41)/len(items)
  for j,(k,c) in enumerate(items):sh(d,x+22+(j+.5)*gap,y+rh/2,k,c,min(1.1,gap/80))
 save(n,im,ans,desc)
def icons(n,title,ks,ans,desc):
 im,d=base(960,320,title)
 for i,k in enumerate(ks):
  x=20+i*235;rect(d,(x,76,x+220,302));organ(d,x+110,179,k,1.12);tx(d,x+110,280,'PQRS'[i],22)
 save(n,im,ans,desc)
def table(n,title,headers,rows,ans,desc,w=1150,widths=None):
 h=80+80*(len(rows)+1)+9;im,d=base(w,h,title);rect(d,(20,76,w-20,h-10));available=w-60
 widths=widths or [1]*len(headers);z=sum(widths);edges=[30]
 for a in widths:edges.append(edges[-1]+a*available/z)
 def cell(x1,x2,y,t,z=23):
  t=str(t);f=ImageFont.truetype(font,z)
  while max((f.getlength(a)for a in t.splitlines()),default=0)>x2-x1-16 and z>13:z-=1;f=ImageFont.truetype(font,z)
  tx(d,(x1+x2)/2,y,t,z)
 for j,t in enumerate(headers):cell(edges[j],edges[j+1],116,t,21)
 for i,row in enumerate(rows):
  y=76+80*(i+1);ln(d,[(30,y),(w-30,y)],'#9fb9bb',2)
  for j,t in enumerate(row):cell(edges[j],edges[j+1],y+40,t,23)
 save(n,im,ans,desc)
def soundstrip(n,title,rows,ans,desc):
 # H=one strong sound, L=one soft sound; vertical symbols intentionally constant in each class.
 w=1030;h=95+145*len(rows);im,d=base(w,h,title)
 for i,(label,seq) in enumerate(rows):
  y=76+145*i;rect(d,(20,y,w-20,y+132));tx(d,65,y+64,label,24)
  gap=(w-130)/max(len(a[1])for a in rows)
  for j,v in enumerate(seq):
   x=120+(j+.5)*gap;dy=80 if v=='H'else 35;ln(d,[(x,y+109-dy),(x,y+109)],blue,12)
   tx(d,x,y+119,str(j+1),15)
 save(n,im,ans,desc)
def seqstrip(n,title,rows,ans,desc,graphic=False):
 w=1100;h=90+112*len(rows);im,d=base(w,h,title);m=max(len(v)for _,v in rows)
 for i,(lab,seq) in enumerate(rows):
  y=77+i*112;tx(d,51,y+46,lab,23);gap=(w-115)/m
  for j,v in enumerate(seq):
   x=90+j*gap;rect(d,(x,y,x+gap-12,y+94))
   if graphic and v in 'GB':organ(d,x+(gap-12)/2,y+44,'eye' if v=='G' else 'ear',.56)
   else:tx(d,x+(gap-12)/2,y+47,v,30)
 save(n,im,ans,desc)
icons(2,'Empat bagian tubuh',['eye','ear','nose','hand'],'Q','Q ear.')
grid(5,'Empat bentuk',[[('C','Y')],[('T','R')],[('T','Y')],[('S','Y')]],'R','R yellow triangle.')
im,d=base(900,250,'Catatan bunyi')
rect(d,(30,78,870,225))
for i in range(4):circ(d,180+i*180,154,28,blue)
save(8,im,'empat','Four symbols.')
im,d=base(980,340,'Empat pola pada kartu')
for i,l in enumerate('PQRS'):
 x=20+i*240;rect(d,(x,76,x+224,310));d.rectangle((x+36,113,x+188,250),fill='#dce8ed',outline=ink,width=2)
 if l=='P':
  for j in range(3):ln(d,[(x+49,136+j*40),(x+175,136+j*40)],blue,9)
 elif l=='Q':
  for a in range(3):
   for b in range(3):circ(d,x+63+a*47,141+b*40,8,blue)
 elif l=='S':
  for a,b in [(0,0),(1,1),(2,0)]:sh(d,x+62+a*50,145+b*65,'T','G',.5)
 tx(d,x+112,287,l,22)
save(11,im,'P','P stripes, Q dots, R plain, S triangles.')
table(14,'Empat catatan',['Kartu','Hasil pengamatan'],[['P','Warna biru'],['Q','Kain terasa halus'],['R','Aroma roti tercium'],['S','Terdengar tepuk tangan']],'S','S hearing.',widths=[1,3])
im,d=base(920,340,'Dua pola titik')
for i,l in enumerate('PQ'):
 x=25+i*445;rect(d,(x,76,x+425,315));d.rectangle((x+65,110,x+360,260),fill='#e3e7df',outline=ink,width=2)
 for j,c in enumerate(('R','B','R','G','B','Y')if l=='P'else('R','R','B','R','R','G')):
  circ(d,x+123+(j%3)*92,145+(j//3)*76,17,colors[c])
 tx(d,x+212,295,l,22)
save(17,im,'Q','P 2 red, Q 4 red.')
icons(20,'Empat bagian tubuh',['eye','ear','nose','tongue'],'S','S tongue.')
table(23,'Empat peristiwa',['Kartu','Kegiatan dan ciri'],[['P','Melihat warna balok'],['Q','Merasakan kain aman yang halus'],['R','Mendengar suara bel'],['S','Mencatat aroma roti yang tercium']],'Q','Q safe tactile texture.',widths=[1,3])
im,d=base(960,330,'Dua catatan posisi bola')
for i,l in enumerate(('Awal','Akhir')):
 x=20+i*470;rect(d,(x,76,x+455,308));d.rectangle((x+180,162,x+280,244),fill='#a28b70',outline=ink,width=2);circ(d,x+(115 if i==0 else 345),205,40,red);tx(d,x+227,285,l,21)
save(26,im,'letak bola berubah','Ball left then right of box.')
table(29,'Empat kata dari catatan',['Kartu','Ciri'],[['P','Manis'],['Q','Asin'],['R','Bulat'],['S','Asam']],'R','R visual shape, others taste.')
grid(31,'Empat bentuk dan warna',[[('C','B')],[('T','B')],[('S','R')],[('C','R')]],'P dan S','Different color circles P/S.')
table(34,'Ciri dan indra yang dipilih',['Kartu','Ciri','Indra'],[['P','Warna merah','Pendengaran'],['Q','Tekstur halus','Penciuman'],['R','Bunyi ketuk','Pendengaran'],['S','Aroma harum','Penglihatan']],'R','Only R correct modality.')
soundstrip(37,'Empat tanda bunyi',[('', 'HLLH')],'kuat, pelan, pelan, kuat','HLLH, categorical height.')
table(40,'Catatan empat alat peraga',['Alat','Bentuk sudah terlihat','Bunyi sudah dicatat'],[['P','Ya','Ya'],['Q','Ya','Belum'],['R','Belum','Ya'],['S','Belum','Belum']],'Q','Q form yes sound not recorded.')
table(43,'Warna dan tekstur bahan',['Kartu','Warna','Tekstur'],[['P','Hijau','Halus'],['Q','Merah','Kasar'],['R','Kuning','Halus'],['S','Hijau','Kasar']],'S','S green rough.')
table(46,'Catatan dua benda',['Kartu','Warna','Ciri kedua'],[['P','Biru','Aroma lembut'],['Q','Biru','Tekstur kasar']],'P','P color and smell, no taste.')
grid(49,'Empat susunan bentuk',[[('C','B'),('C','B'),('T','Y')],[('C','B'),('C','B'),('C','B'),('T','Y'),('S','R')],[('C','B'),('C','B'),('C','B'),('T','Y')],[('C','B'),('C','B'),('C','B'),('T','Y'),('T','Y')]],'R','R exactly 3 circles 1 triangle no square.')
table(52,'Laporan mengenai gambar',['Kartu','Informasi yang ditulis'],[['P','Biru dan persegi'],['Q','Biru, persegi, terasa lembut'],['R','Biru, persegi, beraroma harum'],['S','Biru, persegi, rasanya manis']],'P','P no claim nonvisual.',widths=[1,4])
seqstrip(55,'Urutan tanda pengamatan',[('P','GGBBB'),('Q','GBGBB'),('R','BGGBB'),('S','GBBGB')],'Q','Q eye ear eye ear ear.',graphic=True)
table(58,'Laporan aroma makanan',['Kartu','Awal: aroma tercium','Akhir: aroma tercium'],[['P','Ya','Ya'],['Q','Tidak','Ya'],['R','Ya','Tidak'],['S','Tidak','Tidak']],'R','R yes then no.')
grid(61,'Empat kartu bentuk',[[('C','B'),('C','B'),('C','B'),('T','Y')],[('C','B'),('C','R'),('T','Y')],[('C','B'),('C','B'),('T','B')],[('C','B'),('C','B'),('T','Y')]],'S','S exactly 2 blue circles + 1 yellow triangle no red.')
table(63,'Warna dan tekstur',['Kartu','Warna','Tekstur'],[['P','Biru','Halus'],['Q','Biru','Kasar'],['R','Kuning','Kasar'],['S','Hijau','Kasar']],'Q','Q blue and rough.')
soundstrip(65,'Empat catatan bunyi',[('P','HHLLL'),('Q','HLHL'),('R','LHLHL'),('S','HLHLH')],'R','R 5 sounds, 2 strong non-adjacent.')
table(67,'Catatan dua waktu',['Kartu','Warna awal','Warna akhir','Bunyi awal','Bunyi akhir'],[['P','Biru','Biru','Ya','Ya'],['Q','Biru','Biru','Ya','Tidak'],['R','Merah','Biru','Ya','Tidak'],['S','Biru','Biru','Tidak','Ya']],'Q','Q color unchanged, sound yes then no.')
table(69,'Catatan warna dan penerangan',['Kartu','Warna terlihat','Penerangan'],[['P','Merah','A'],['Q','Merah','B'],['R','Biru','A'],['S','Biru','C']],'P dan R','P/R color differs and same light A.')
seqstrip(71,'Lima peristiwa pada setiap catatan',[('P','BGGBB'),('Q','GBGBB'),('R','BGBGB'),('S','BGGBG')],'P','P first sound, two consecutive light, ends sound.',graphic=True)
# Combined source table + option report labels.
im,d=base(1170,660,'Catatan Dita dan Riko')
rect(d,(25,75,1145,235));tx(d,280,112,'Dita',23);tx(d,875,112,'Riko',23)
for x,label in [(280,'Merah • dua garis'),(875,'Merah • tiga garis')]:tx(d,x,179,label,24)
for i,(label,t)in enumerate([('P','Keduanya merah; garis 2 dan 3'),('Q','Keduanya merah dengan tiga garis'),('R','Mereka melihat warna yang berbeda'),('S','Dita belum melihat bentuk apa pun')]):
 y=255+i*96;rect(d,(25,y,1145,y+84));tx(d,65,y+42,label,25);tx(d,600,y+42,t,23)
save(73,im,'P','P reports both color and differing line counts.')
table(75,'Empat kartu hasil pengamatan',['Kartu','Bentuk','Bunyi','Tekstur'],[['P','Bulat','—','Halus'],['Q','—','Tik','Halus'],['R','Bulat','Tik','—'],['S','Bulat','Tik','Halus']],'S','S all3 categories.')
table(77,'Tiga catatan per paket',['Paket','Catatan 1','Catatan 2','Catatan 3'],[['P','Bentuk bulat','Warna merah','Garis tiga'],['Q','Bentuk bulat','Bunyi tik','Aroma roti'],['R','Bentuk bulat','Warna merah','Bunyi tik'],['S','Warna merah','Bunyi tik','Tekstur halus']],'R','R only visual and auditory both.')
seqstrip(79,'Lima catatan, satu kosong',[('', ['B','G','?','G','B'])],'B','Known 2B2G. Missing B.')
# Rows with three time-step states, two separate markings.
table(81,'Tanda pada tiga waktu',['Catatan','Waktu 1','Waktu 2','Waktu 3'],[['P','Lampu','Lampu','Bunyi'],['Q','Lampu','Lampu + bunyi','Bunyi'],['R','Bunyi','Lampu + bunyi','Bunyi'],['S','Lampu','Lampu + bunyi','Lampu']],'Q','Q light, both, sound.')
table(83,'Tiga ciri benda',['Kartu','Warna','Tekstur','Bunyi tercatat?'],[['P','Merah','Kasar','Belum'],['Q','Biru','Halus','Belum'],['R','Merah','Halus','Belum'],['S','Merah','Halus','Ya']],'R','R red smooth sound unknown.')
table(85,'Dua pengamatan',['Kartu','Warna awal','Warna akhir','Bunyi awal','Bunyi akhir'],[['P','Merah','Merah','Ya','Ya'],['Q','Merah','Hijau','Ya','Tidak'],['R','Merah','Hijau','Tidak','Tidak'],['S','Merah','Hijau','Ya','Ya']],'S','S change color + sound both.')
table(87,'Tiga kartu benda',['Kartu','Bentuk','Warna','Tekstur menurut guru'],[['P','Bulat','Biru','Halus'],['Q','Bulat','Biru','Kasar'],['R','Persegi','Biru','Kasar']],'Q','Q all three.')
soundstrip(89,'Catatan bunyi P dan Q',[('P','HHLHL'),('Q','LHLHL')],'P memiliki satu bunyi kuat lebih banyak daripada Q','P 3 strong, Q2, each 5 total.')
table(91,'Kertas dan keadaan melihat',['Kartu','Kertas yang sama?\n(ID)','Penerangan','Warna tampak'],[['P','A','1','Merah'],['Q','B','1','Kuning'],['R','C','2','Biru'],['S','A','2','Merah gelap']],'P dan S','P/S paper A, different light 1/2.')
table(93,'Dua kalimat pada tiap kartu',['Kartu','Kalimat pertama','Kalimat kedua'],[['P','Pintu tampak terbuka','Pasti didorong Rani'],['Q','Pintu tampak terbuka','Bunyi tik terdengar'],['R','Pintu tampak terbuka','Dinding tampak putih'],['S','Bunyi tik terdengar','Pasti dari jam dinding']],'Q','Q one visual one heard, no inference.',w=1200,widths=[1,3,3])
table(95,'Catatan sebuah benda',['Kartu','Warna','Bunyi','Tekstur'],[['P','Kuning','Tik','Belum diketahui'],['Q','Belum diketahui','Tik','Belum diketahui'],['R','Kuning','Belum diketahui','Belum diketahui'],['S','Kuning','Tik','Tebakan: halus']],'P','P color/sound known and texture unknown.')
seqstrip(97,'Empat catatan peristiwa',[('P','BBGBB'),('Q','BGGBBB'),('R','BGBGB'),('S','BGBBBG')],'S','S four B, two G, ends G.')
table(100,'Catatan ciri benda',['Kartu','Bentuk','Warna','Bunyi','Rasa'],[['P','Belum diketahui','Biru','Belum diketahui','Belum diketahui'],['Q','Segitiga','Biru','Tik','Belum diketahui'],['R','Segitiga','Biru','Belum diketahui','Belum diketahui'],['S','Segitiga','Biru','Belum diketahui','Tebakan: manis']],'R','R known form/color, sound & taste unknown.',w=1280)
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'sa1-02.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'82','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original schematic sensory records, pictograms and fictional data; no sensory testing or exposure procedures.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
