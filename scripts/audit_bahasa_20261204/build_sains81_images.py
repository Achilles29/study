"""Original illustrative observations and fictional evidence cards, grade1 Sains."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-81';S.mkdir(exist_ok=True);assert not (S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sains-olimpiade-ipa/01-makhluk-hidup-dan-benda-sekitar';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#2a3c35';green='#5b9c63';yellow='#e8b750';blue='#5390c0';red='#d16658';brown='#af7851';pale='#fffdf8';bg='#edf5ec';grey='#919da5';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def tx(d,x,y,t,z=24,c=ink):d.multiline_text((x,y),str(t),font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=5)
def rect(d,b,c=pale):d.rounded_rectangle(b,radius=9,fill=c,outline='#91a996',width=3)
def line(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def ellipse(d,b,c,outline=ink,w=2):d.ellipse(b,fill=c,outline=outline,width=w)
def base(w,h,t):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);tx(d,w/2,35,t,29);return im,d
def plant(d,cx,cy,leaves=3,stem=68,s=1,kind='plant'):
 def pt(x,y):return(cx+x*s,cy+y*s)
 def poly(points,c):d.polygon([pt(*v)for v in points],fill=c,outline=ink)
 def e(x,y,rx,ry,c):ellipse(d,(*pt(x-rx,y-ry),*pt(x+rx,y+ry)),c)
 poly([(-39,9),(39,9),(30,47),(-30,47)],brown);line(d,[pt(-39,10),pt(39,10)],ink,3)
 line(d,[pt(0,8),pt(0,8-stem)],'#41724a',max(3,round(6*s)))
 for j in range(leaves):
  y=1-stem*(j+1)/(leaves+1);sgn=-1 if j%2==0 else 1
  x=sgn*20;e(x,y,22,10,green);line(d,[pt(0,y+3),pt(x,y)],'#41724a',2)
 if kind in ('flower','pepper'):
  if kind=='flower':
   for a in range(0,360,72):
    t=math.radians(a);e(0+15*math.cos(t),8-stem+15*math.sin(t),13,13,red)
   e(0,8-stem,10,10,yellow)
  else:e(18,-stem*.42,7,21,red)
def icon(d,cx,cy,k,s=1):
 def pt(x,y):return(cx+x*s,cy+y*s)
 def e(x,y,rx,ry,c):ellipse(d,(*pt(x-rx,y-ry),*pt(x+rx,y+ry)),c)
 def p(v,c):d.polygon([pt(*x)for x in v],fill=c,outline=ink)
 def r(x1,y1,x2,y2,c):d.rectangle((*pt(x1,y1),*pt(x2,y2)),fill=c,outline=ink,width=2)
 def l(v,c=ink,w=3):line(d,[pt(*x)for x in v],c,w)
 if k in ('plant','flower','pepper'):plant(d,cx,cy+20*s,3,78,s,k)
 elif k=='tree':
  r(-10,0,10,53,brown);e(0,-31,47,40,green);e(-24,-5,28,28,green);e(26,-5,29,26,green)
 elif k=='stone':e(0,12,51,31,grey);l([(-29,-4),(-14,-14),(2,-16)],'#c7d0d5',4)
 elif k=='ball':e(0,0,45,45,blue);l([(-42,5),(0,-15),(42,5)],pale,4);l([(0,-45),(0,-15),(0,42)],pale,4)
 elif k=='butterfly':
  e(-29,-20,30,34,yellow);e(29,-20,30,34,yellow);e(-23,19,23,23,red);e(23,19,23,23,red);e(0,0,9,47,brown);l([(-4,-44),(-20,-58)],ink,3);l([(4,-44),(20,-58)],ink,3)
 elif k in ('cat','toycat','rabbit'):
  col='#ddae83' if k!='toycat' else '#bdc5cf'
  e(0,20,37,34,col);e(-24,46,15,10,col);e(24,46,15,10,col);e(0,-25,29,25,col)
  if k=='rabbit':
   e(-12,-60,10,33,col);e(12,-60,10,33,col)
  else:p([(-25,-35),(-28,-64),(-7,-40)],col);p([(25,-35),(28,-64),(7,-40)],col);l([(25,24),(47,13),(52,-10)],brown,7)
  e(-10,-29,3,3,ink);e(10,-29,3,3,ink);e(0,-20,4,3,red)
  if k=='toycat':l([(-17,11),(-10,16),(-3,11),(4,16),(11,11)],ink,2)
 elif k=='fish':
  e(0,0,45,29,blue);p([(-38,0),(-70,-32),(-70,32)],blue);e(24,-7,5,5,ink);p([(-5,5),(-22,25),(10,21)],'#8fc2d4')
 elif k in ('bird','duck','chick','chicken'):
  col=yellow if k in ('chick','duck') else '#c38c60' if k=='chicken' else '#80a6cb'
  e(-5,15,42 if k!='chick' else 29,30 if k!='chick' else 24,col)
  e(27,-21,23,22,col);e(33,-25,4,4,ink);p([(47,-25),(65,-16),(47,-9)],yellow)
  e(-6,15,24,14,'#cf9a45' if k in ('duck','chick')else '#b17b4c' if k=='chicken'else blue)
  l([(-12,40),(-12,56),(-24,58)],brown,4);l([(15,41),(15,56),(27,58)],brown,4)
  if k=='chicken':
   for x in (12,25,38):e(x,-49,8,13,red)
   p([(-30,5),(-62,-40),(-66,7)],brown)
 elif k=='egg':e(0,0,35,47,'#e8d9b7')
 elif k=='pot':p([(-46,-25),(46,-25),(34,47),(-34,47)],brown);e(0,-25,46,13,'#694936')
 elif k=='book':r(-43,-49,43,49,blue);l([(-31,-48),(-31,48)],pale,4);r(-18,-23,30,6,pale)
 elif k=='bench':
  r(-61,-35,61,-12,brown);r(-61,5,61,22,brown);l([(-51,20),(-51,51)],ink,6);l([(51,20),(51,51)],ink,6);l([(-51,-16),(-51,6)],ink,6);l([(51,-16),(51,6)],ink,6)
 elif k=='umbrella':
  d.pieslice((*pt(-61,-54),*pt(61,48)),180,360,fill=red,outline=ink,width=3);l([(0,-3),(0,45),(12,53),(20,48)],ink,4)
 elif k=='basket':
  p([(-55,-10),(55,-10),(43,45),(-43,45)],brown);d.arc((*pt(-38,-56),*pt(38,17)),180,360,fill=ink,width=4)
  for x in range(-32,33,16):l([(x,-5),(x,38)],'#e5bc8c',2)
 elif k=='car':
  r(-56,-12,56,28,red);p([(-30,-12),(-15,-44),(30,-44),(47,-12)],red);e(-32,29,14,14,ink);e(34,29,14,14,ink);r(-13,-37,23,-17,'#bcd8e4')
 elif k=='paperleaf':
  r(-47,-47,47,47,pale);e(0,0,31,17,green);l([(-27,19),(27,-19)],ink,3)
 elif k=='paperflower':
  r(-48,-48,48,48,pale);l([(0,10),(0,37)],green,5)
  for a in range(0,360,72):e(17*math.cos(math.radians(a)),-10+17*math.sin(math.radians(a)),13,13,red)
  e(0,-10,10,10,yellow)
 elif k=='seed':e(0,0,37,23,brown)
 else:raise ValueError(k)
names={'plant':'Tanaman','flower':'Bunga hidup','pepper':'Tanaman cabai','stone':'Batu','ball':'Bola','tree':'Pohon','cat':'Kucing','toycat':'Boneka kucing','rabbit':'Kelinci','fish':'Ikan','bird':'Burung','duck':'Bebek','chick':'Anak ayam','chicken':'Ayam besar','egg':'Telur','pot':'Pot kosong','book':'Buku kertas','bench':'Bangku','umbrella':'Payung','basket':'Keranjang','car':'Mobil mainan','paperleaf':'Hiasan daun','paperflower':'Hiasan kertas','seed':'Biji kering','butterfly':'Kupu-kupu'}
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'sa1-01.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-sains-hidup-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():assert p.read_bytes()==data,fn
 else:p.write_bytes(data)
 files[fn]=hashlib.sha256(data).hexdigest();cards[str(n)]={'file':fn,'answer':ans,'description':desc}
def icons(n,title,ks,ans,desc,letters=None):
 m=len(ks);w=max(950,m*205+50);im,d=base(w,340,title);cw=(w-50)/m
 for i,k in enumerate(ks):
  x=25+i*cw;rect(d,(x,80,x+cw-10,318));icon(d,x+(cw-10)/2,186,k,.86 if m>4 else 1)
  tx(d,x+(cw-10)/2,272,names[k],18);tx(d,x+(cw-10)/2,298,(letters or 'PQRSTU')[i],22)
 save(n,im,ans,desc)
def trays(n,title,groups,ans,desc,labels='PQRS'):
 m=len(groups);w=1200;h=510 if m==4 else 330;im,d=base(w,h,title)
 cols=2 if m==4 else m;cw=(w-45)/cols;hh=(h-91)/(2 if m==4 else 1)
 for i,ks in enumerate(groups):
  x=18+(i%cols)*cw;y=75+(i//cols)*hh;rect(d,(x,y,x+cw-10,y+hh-10));tx(d,x+21,y+22,labels[i],22)
  gap=(cw-34)/len(ks)
  for j,k in enumerate(ks):
   xx=x+20+(j+.5)*gap;icon(d,xx,y+hh/2-8,k,min(.82,gap/135));tx(d,xx,y+hh-31,names[k],14 if len(ks)>3 else 17)
 save(n,im,ans,desc)
def table(n,title,headers,rows,ans,desc,w=1060):
 h=75+78*(len(rows)+1)+8;im,d=base(w,h,title);rect(d,(20,76,w-20,h-10));cw=(w-60)/len(headers)
 for j,t in enumerate(headers):tx(d,30+(j+.5)*cw,115,t,20 if len(t)<18 else 17)
 for i,row in enumerate(rows):
  y=76+78*(i+1);line(d,[(29,y),(w-29,y)],'#a2b7a1',2)
  for j,t in enumerate(row):tx(d,30+(j+.5)*cw,y+39,t,23 if len(str(t))<16 else 18)
 save(n,im,ans,desc)
def two_plants(n,title,counts,ans,desc,labels=('P','Q'),stems=(70,110),bottoms=(240,240)):
 im,d=base(920,365,title)
 for i,(c,stem,b) in enumerate(zip(counts,stems,bottoms)):
  x=25+i*445;rect(d,(x,77,x+425,341));plant(d,x+212,b,c,stem,1.25);tx(d,x+212,315,labels[i],22)
 save(n,im,ans,desc)
icons(2,'Empat objek',['stone','ball','butterfly','pot'],'R','R butterfly only.')
two_plants(8,'Tanaman yang sama pada dua waktu',(3,3),'batangnya menjadi lebih tinggi','Second stem longer, pot same.',('Hari 1','Hari 8'),(55,105))
trays(11,'Empat baki gambar',[['plant','tree'],['fish','cat'],['bird','book'],['pot','ball']],'Q','Q fish and cat.')
icons(14,'Empat gambar taman',['tree','bird','flower','bench'],'S','S bench; other living organisms.')
icons(17,'Empat kartu',['tree','duck','umbrella','ball'],'R dan S','R umbrella S ball, other living.')
icons(20,'Tiga kartu ayam',['chick','chicken','egg'],'P lalu Q','P chick Q larger hen R egg.')
two_plants(23,'Tanaman yang sama',(2,3),'daun','Second plant has extra new leaf.',('P','Q'),(80,80))
icons(26,'Empat kartu peraga',['pepper','fish','bird','basket'],'P','P pepper plant.')
# #31 floor height schematic
im,d=base(960,450,'Dua tanaman dan alasnya')
for i,(n,stem,soil) in enumerate([('P',3,240),('Q',5,337)]):
 x=30+i*470;rect(d,(x,76,x+445,420));line(d,[(x+25,386),(x+420,386)],ink,3)
 d.rectangle((x+128,soil+48,x+312,385),fill='#afbcc4',outline=ink,width=3);plant(d,x+220,soil,2,stem*19,1)
 tx(d,x+72,soil-36,str(stem)+' satuan',18);line(d,[(x+115,soil-stem*19+7),(x+115,soil+7)],ink,2)
 tx(d,x+220,401,n,23)
save(31,im,'Q','P higher platform, stem3; Q lower platform, stem5. P top higher relative floor.')
table(34,'Catatan kegiatan yang terlihat',['Benda','Kegiatan makan'],[['P','✓'],['Q','—'],['R','✓'],['S','—']],'P dan R','Only P/R marked.')
trays(37,'Baki peraga',[['plant','tree','ball'],['fish','bird','pot'],['plant','duck','ball'],['pot','ball','book']],'R','R plant duck ball.')
icons(40,'Dua benda berbentuk bunga',['flower','paperflower'],'P','P live rooted flower vs paper flower.',letters='PQ')
# #43 two paired scenes
im,d=base(1200,690,'Dua urutan catatan')
for i,l in enumerate('PQ'):
 y=80+i*293;rect(d,(20,y,1180,y+280));tx(d,44,y+30,l,23)
 for j in range(2):
  xx=330+j*500;tx(d,xx,y+28,'Awal' if j==0 else 'Akhir',19)
  if l=='P':plant(d,xx,y+211,2+j,84,1.2)
  else:
   cy=y+(205 if j==0 else 158);plant(d,xx,cy,2,74,1.05);d.rectangle((xx-90,cy+48,xx+90,cy+62),fill=brown,outline=ink,width=3);line(d,[(xx-68,cy+62),(xx-68,y+266)],ink,5);line(d,[(xx+68,cy+62),(xx+68,y+266)],ink,5)
save(43,im,'P','P leaf count increases; Q identical plant moved to higher table.')
table(46,'Titik awal pengukuran',['Foto','Titik awal','Angka'],[['A','Permukaan tanah','4'],['B','Dasar meja','9'],['C','Permukaan tanah','6']],'A dan C','Only A/C same soil baseline.')
icons(49,'Set kartu',['tree','book','rabbit','stone'],'Q dan R','Q book paper, R rabbit.')
table(53,'Dua catatan perubahan',['Kartu','Yang dihitung','Awal','Akhir'],[['P','Daun tanaman sama','2','4'],['Q','Pot di rak','2','4']],'P saja','P leaves grow, Q pot number changed.')
icons(56,'Empat objek',['cat','toycat','car','tree'],'Q','Q toycat has label and stitch.')
im,d=base(1180,340,'Posisi hewan pada tiga catatan')
for i,loc in enumerate([0,1,1]):
 x=20+i*390;rect(d,(x,77,x+375,318));tx(d,x+187,102,f'Catatan {i+1}',20)
 for j,l in enumerate('PQ'):
  xx=x+105+j*163;d.rectangle((xx-43,232,xx+43,273),fill=brown,outline=ink,width=2);tx(d,xx,253,l,22)
 icon(d,x+105+loc*163,186,'rabbit',.57)
save(59,im,'posisi tercatat berubah sekali lalu sama pada dua gambar terakhir','Positions P,Q,Q.')
icons(61,'Enam objek',['plant','paperleaf','fish','toycat','bird','stone'],'P, R, dan T','Live P/R/T, imitations Q/S and stone U.')
table(64,'Tinggi batang (satuan)',['Tanaman','Awal','Akhir'],[['P','2','4'],['Q','3','7'],['R','8','9'],['S','4','7']],'Q','Growth 2,4,1,3; R final highest.')
im,d=base(1050,360,'Catatan satu tanaman')
for i,(l,day,c) in enumerate([('P',5,3),('Q',8,4),('R',2,2)]):
 x=20+i*345;rect(d,(x,75,x+333,337));tx(d,x+166,106,f'Tanggal {day}',21);plant(d,x+166,240,c,93,1.0);tx(d,x+166,315,l,22)
save(66,im,'R, P, Q','Dates R2 P5 Q8; leaves 2,3,4.')
trays(68,'Empat baki',[['bird','fish','stone','book'],['plant','tree','stone','ball'],['plant','duck','toycat','stone'],['bird','tree','stone','book']],'S','S 1 plant,1 animal,2 nonliving nonimitations.')
table(71,'Jumlah daun dan tinggi batang',['Tanaman','Tinggi awal','Tinggi akhir','Daun awal','Daun akhir'],[['P',5,7,2,2],['Q',6,6,2,4],['R',5,7,2,4],['S',7,9,2,4]],'R','Both increase; final height <=8.')
table(73,'Catatan empat benda',['Kartu','Awal','Akhir'],[['P','Daun hias 2','Satu daun ditempel'],['Q','Daun 2','Daun baru tumbuh'],['R','Pot di meja','Pot di rak'],['S','Pot merah','Pot dicat biru']],'Q','Q organically new leaf; P attached imitation.')
table(76,'Tiga pengamatan',['Objek','Awal','Tengah','Akhir'],[['Kelinci','Diam','Makan','Berpindah sendiri'],['Boneka','Diam','Dibawa orang','Diam']],'kelinci makan dan berpindah pada catatan berbeda; boneka hanya berpindah ketika dibawa','Accurate full sequence.')
table(79,'Empat catatan tinggi batang',['Catatan','Hari 1','Hari 2','Hari 3'],[['P',4,3,6],['Q',4,4,6],['R',4,4,4],['S',4,6,5]],'Q','Only Q ends higher and no recorded decrease.')
table(82,'Titik ukur dan angka',['Kartu','Awal: titik ukur','Angka','Akhir: titik ukur','Angka'],[['P','Tanah',4,'Tanah',6],['Q','Tanah',4,'Dasar pot',6],['R','Tanah',4,'Tanah',7],['S','Tanah',6,'Tanah',4]],'P','Only P same origin plus2.')
im,d=base(960,460,'Dua foto tanaman yang sama')
for i,(lab,cy) in enumerate([('Foto awal',320),('Foto akhir',210)]):
 x=20+i*470;rect(d,(x,77,x+455,430));tx(d,x+220,103,lab,22)
 d.rectangle((x+145,cy+46,x+295,400),fill='#b5c0c3',outline=ink,width=3);plant(d,x+220,cy,3,68,1)
save(84,im,'tinggi batang dari permukaan tanah pada kedua waktu','Same leaves, raised pot changes height from floor; comparable stem measurement needed.')
trays(86,'Kartu awal dan kartu akhir',[['plant','bird','book','stone'],['plant','bird','book','tree','flower']],'total bertambah satu; makhluk hidup bertambah dua','Stone removed, tree and flower added; total4->5, living2->4.',labels='PQ')
table(88,'Catatan empat objek',['Kartu','Catatan'],[['P','Bentuk hewan tiruan; bergerak dengan baterai'],['Q','Daun baru tumbuh dari batang'],['R','Makan; tubuh bertambah ukuran'],['S','Batu bergeser ketika didorong']],'R dan P','R growth and nutrition, P battery-powered imitation.',w=1160)
im,d=base(1180,350,'Empat catatan daun')
for i,(l,day,c) in enumerate([('P',2,4),('Q',1,2),('R',4,3),('S',7,3)]):
 x=18+i*291;rect(d,(x,78,x+280,325));tx(d,x+140,107,f'Tanggal {day}',20);plant(d,x+140,234,c,86,.92);tx(d,x+140,302,l,22)
save(90,im,'Q, R, S','Q day1 leaves2, R day4=3, S day7=3, P day2=4.')
table(92,'Catatan perubahan',['Kartu','Perubahan ukuran','Perubahan letak'],[['P','Balon mengembang','Balon dibawa'],['Q','Tanaman tumbuh','Pot dipindah'],['R','Mobil tetap','Mobil didorong'],['S','Anak kelinci tumbuh','Kelinci berjalan']],'S','S both biological growth and animal movement.')
table(95,'Isi empat paket catatan',['Paket','Catatan tumbuhan','Catatan hewan atau tiruan'],[['P','1 waktu','2 waktu; hewan bergerak'],['Q','2 waktu; daun baru','2 waktu; boneka dibawa'],['R','2 waktu; daun baru','2 waktu; hewan berjalan'],['S','2 tanaman berbeda','2 waktu; hewan berjalan']],'R','R growth same plant and animal movement across observations.',w=1190)
im,d=base(1100,610,'Dua catatan perubahan')
for i,l in enumerate('PQ'):
 y=78+i*260;rect(d,(20,y,1080,y+245));tx(d,47,y+26,l,22)
 for j,count in enumerate((3,5)):
  x=320+j*490;tx(d,x,y+23,'Awal'if j==0 else 'Akhir',19)
  if l=='P':
   for k in range(count):d.rectangle((x-37,y+218-(k+1)*32,x+37,y+218-k*32),fill=blue if k%2==0 else yellow,outline=ink,width=2)
  else:plant(d,x,y+185,count,112,1.0)
save(97,im,'angka perubahan sama, tetapi hanya Q mencatat pertumbuhan makhluk hidup','P blocks3->5, Q leaves3->5.')
table(100,'Empat catatan objek',['Kartu','Objek','Perubahan yang dilihat'],[['P','Biji kering','Diam dalam waktu singkat'],['Q','Mainan','Berputar karena alat'],['R','Tanaman','Daun baru tumbuh'],['S','Batu','Digeser oleh orang']],'R, Q, P','Organism visibly growing R, mechanical toy Q, unknown seed state P.')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'sa1-01.txt').read_text().splitlines()if '[GAMBAR:1]'in x}-{6,29,52}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'81','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original schematic pictures, classroom fictional records and observations, no experimental protocols','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
