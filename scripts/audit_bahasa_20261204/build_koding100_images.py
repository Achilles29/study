"""Original illustrations and fictional records of ordinary materials, no real-world safety certification."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-100';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/04-kondisi-sederhana';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#283d51';blue='#4690b8';yellow='#efc85b';green='#6da781';red='#c9625d';grey='#a0aab0';brown='#b18459';pale='#fffdf6';bg='#eff5f8';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def tx(d,x,y,t,z=24,c=ink):d.multiline_text((x,y),str(t),font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=4)
def rect(d,b,c=pale):d.rounded_rectangle(b,radius=9,fill=c,outline='#a0b7c7',width=3)
def line(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def ellipse(d,b,c):d.ellipse(b,fill=c,outline=ink,width=2)
def base(w,h,t):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);tx(d,w/2,36,t,29);return im,d
def drop(d,x,y,s=1):
 d.polygon([(x,y-31*s),(x-18*s,y-2*s),(x-18*s,y+12*s),(x,y+25*s),(x+18*s,y+12*s),(x+18*s,y-2*s)],fill=blue,outline=ink);d.ellipse((x-18*s,y-8*s,x+18*s,y+28*s),fill=blue,outline=ink,width=2)
def state(d,x,y,k,s=1):
 if k=='round':ellipse(d,(x-43*s,y-43*s,x+43*s,y+43*s),green)
 elif k=='flat':d.rounded_rectangle((x-60*s,y-20*s,x+60*s,y+20*s),radius=int(15*s),fill=green,outline=ink,width=3)
 elif k=='square':rect(d,(x-40*s,y-40*s,x+40*s,y+40*s),green)
 elif k=='oval':ellipse(d,(x-52*s,y-31*s,x+52*s,y+31*s),green)
 elif k=='unknown':tx(d,x,y,'?',38)
 else:raise ValueError(k)
def star(d,x,y,r=50,c=yellow):
 pts=[(x+(r if j%2==0 else r*.45)*math.cos(j*math.pi/5-math.pi/2),y+(r if j%2==0 else r*.45)*math.sin(j*math.pi/5-math.pi/2))for j in range(10)]
 d.polygon(pts,fill=c,outline=ink)
def item(d,x,y,k,s=1):
 def pt(a,b):return(x+a*s,y+b*s)
 def p(v,c):d.polygon([pt(*a)for a in v],fill=c,outline=ink)
 def r(a,b,c,e,fill):d.rectangle((*pt(a,b),*pt(c,e)),fill=fill,outline=ink,width=2)
 def l(v,col=ink,w=3):line(d,[pt(*a)for a in v],col,w)
 if k=='wood':
  p([(-55,-35),(45,-35),(65,-56),(-35,-56)],'#c69d73');r(-55,-35,45,40,brown);p([(45,-35),(65,-56),(65,16),(45,40)],'#966744')
  l([(-42,-13),(26,-13)],'#8c613b',2);l([(-42,3),(26,3)],'#8c613b',2)
 elif k=='sponge':
  rect(d,(*pt(-65,-35),*pt(65,35)),yellow)
  for a,b,radius in [(-40,-17,5),(-14,-20,7),(28,-16,6),(43,10,6),(-45,15,8),(-9,15,5),(17,6,7)]:ellipse(d,(*pt(a-radius,b-radius),*pt(a+radius,b+radius)),'#d69e31')
 elif k=='stone':ellipse(d,(*pt(-56,-32),*pt(56,35)),grey);l([(-30,-15),(-10,-20),(10,-16)],'#d5dadf',4)
 elif k=='ruler':
  r(-85,-17,85,17,blue)
  for i in range(11):l([(-75+15*i,-15),(-75+15*i,4 if i%5==0 else -5)],pale,2)
 elif k=='spoon':
  ellipse(d,(*pt(-35,-54),*pt(35,9)),grey);rect(d,(*pt(-10,0),*pt(10,67)),grey)
 elif k in ('boxplastic','boxcard'):
  c=blue if k=='boxplastic'else brown
  p([(-64,-15),(-30,-42),(64,-42),(30,-15)],'#b6cdd9' if k=='boxplastic' else '#d7b28e')
  p([(-64,-15),(30,-15),(30,45),(-64,45)],c);p([(30,-15),(64,-42),(64,17),(30,45)],'#669eb6' if k=='boxplastic'else '#946b49')
 elif k=='sheet':
  p([(-62,-42),(60,-42),(78,29),(-46,44)],'#d9bc91')
 elif k=='fold':
  p([(-67,-36),(1,-36),(1,44),(-67,44)],'#e8c68b');p([(1,-36),(60,-56),(60,23),(1,44)],'#b38351');l([(1,-36),(1,44)],ink,4)
 elif k=='ball':ellipse(d,(*pt(-46,-46),*pt(46,46)),green)
 elif k=='flat':rect(d,(*pt(-65,-16),*pt(65,16)),yellow)
 else:raise ValueError(k)
names={'wood':'Balok kayu','sponge':'Spons','stone':'Batu','ruler':'Penggaris plastik','spoon':'Sendok logam','boxplastic':'Kotak plastik','boxcard':'Kotak karton','sheet':'Lembar karton','fold':'Kertas terlipat','ball':'Bola','flat':'Busa pipih'}
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'ko1-04.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-koding-kondisi-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():
  if p.read_bytes()!=data and n in {11,35,66}:
   old=json.loads((S/'MEDIA-SOURCE.json').read_text())['files'][fn];assert hashlib.sha256(p.read_bytes()).hexdigest()==old;p.write_bytes(data)
  else:assert p.read_bytes()==data,fn
 else:p.write_bytes(data)
 files[fn]=hashlib.sha256(data).hexdigest();cards[str(n)]={'file':fn,'answer':ans,'description':desc}
def table(n,title,heads,rows,ans,desc,w=1170,widths=None):
 h=74+82*(len(rows)+1)+12;im,d=base(w,h,title);rect(d,(20,76,w-20,h-10));weights=widths or [1]*len(heads);edges=[30]
 for z in weights:edges.append(edges[-1]+(w-60)*z/sum(weights))
 def cell(a,b,y,t,z=23):
  t=str(t);f=ImageFont.truetype(font,z)
  while max(f.getlength(x)for x in t.splitlines())>b-a-16 and z>13:z-=1;f=ImageFont.truetype(font,z)
  tx(d,(a+b)/2,y,t,z)
 for j,t in enumerate(heads):cell(edges[j],edges[j+1],116,t,21)
 for i,row in enumerate(rows):
  y=76+82*(i+1);line(d,[(30,y),(w-30,y)],'#a7bcc9',2)
  for j,t in enumerate(row):cell(edges[j],edges[j+1],y+41,t)
 save(n,im,ans,desc)


def shp(d,x,y,k,r=36):
 if k=='circle':ellipse(d,(x-r,y-r,x+r,y+r),blue)
 elif k=='square':d.rectangle((x-r,y-r,x+r,y+r),fill=green,outline=ink,width=3)
 elif k=='triangle':d.polygon([(x,y-r),(x+r,y+r),(x-r,y+r)],fill=red,outline=ink)
 elif k=='star':
  pts=[(x+(r if j%2==0 else .43*r)*math.cos(j*math.pi/5-math.pi/2),y+(r if j%2==0 else .43*r)*math.sin(j*math.pi/5-math.pi/2))for j in range(10)];d.polygon(pts,fill=yellow,outline=ink)
 else:raise ValueError(k)
def grid(n,title,rows,cols,marks,ans,desc,footer=None):
 cell=118;w=max(700,cols*cell+100);h=80+rows*cell+65+(35 if footer else 0);im,d=base(w,h,title);x=(w-cols*cell)/2;y=78
 for r in range(rows):
  for c in range(cols):
   a=x+c*cell;b=y+r*cell;k=marks.get((c,r),'')
   fill='#f2f5f6' if not k else ('#f4dddd' if k=='X'else '#d9efda'if k.startswith('MULAI') else pale)
   d.rectangle((a,b,a+cell,b+cell),fill=fill,outline='#7392a9',width=3)
   center=(a+cell/2,b+cell/2)
   if k in ('circle','square','triangle','star'):shp(d,*center,k,34)
   elif k=='bluecircle':shp(d,*center,'circle',34)
   elif k:tx(d,*center,k,21 if len(k)>1 else 38)
 tx(d,w/2,78+rows*cell+28,'Satu panah = satu petak; arah mengikuti halaman.',20)
 if footer:tx(d,w/2,78+rows*cell+58,footer,19)
 save(n,im,ans,desc)

def pattern(d,x,y,k,mode,r=48):
 if mode=='plain':shp(d,x,y,k,r);return
 size=r*2+4;mask=Image.new('L',(size,size));q=ImageDraw.Draw(mask)
 if k=='circle':q.ellipse((2,2,size-3,size-3),fill=255)
 elif k=='square':q.rectangle((2,2,size-3,size-3),fill=255)
 else:raise ValueError(k)
 tile=Image.new('RGB',(size,size),'#a2c4d5'if k=='circle'else '#b8d8ac');q=ImageDraw.Draw(tile)
 if mode=='stripe':
  for i in range(-size,size*2,17):q.line([(i,0),(i+size,size)],fill=ink,width=4)
 elif mode=='dot':
  for i in range(11,size,19):
   for j in range(11,size,19):q.ellipse((i-3,j-3,i+3,j+3),fill=ink)
 d._image.paste(tile,(int(x-r-2),int(y-r-2)),mask)
 if k=='circle':d.ellipse((x-r,y-r,x+r,y+r),outline=ink,width=3)
 else:d.rectangle((x-r,y-r,x+r,y+r),outline=ink,width=3)
def cards4(n,title,spec,ans,desc,number=None,w=1160):
 h=375;im,d=base(w,h,title);gap=(w-40)/len(spec)
 for i,(lab,k,pat,num)in enumerate(spec):
  x=20+i*gap;cx=x+(gap-12)/2;rect(d,(x,82,x+gap-12,354))
  if k:pattern(d,cx,185,k,pat,46)
  if num is not None:tx(d,cx,275 if k else 203,num,32 if k else 55)
  if lab:tx(d,cx,327,lab,24)
 save(n,im,ans,desc)
im,d=base(700,390,'Kartu terpilih')
rect(d,(215,90,485,352));shp(d,350,219,'circle',75)
save(3,im,'A','circle input')
im,d=base(700,390,'Pola pada kartu')
rect(d,(215,90,485,352));pattern(d,350,219,'square','stripe',79)
save(7,im,'G','striped card')
def binary(n,title,condition,yes,no,ans,desc):
 w=1000;h=460;im,d=base(w,h,title)
 rect(d,(270,88,730,204),'#dceaf3');tx(d,500,145,condition,27)
 for x,lab,t in [(250,'Ya',yes),(750,'Tidak',no)]:
  line(d,[(500,204),(500,245),(x,245),(x,320)],ink,4);d.polygon([(x,320),(x-7,306),(x+7,306)],fill=ink)
  tx(d,x+(-37 if lab=='Ya' else 50),278,lab,23);rect(d,(x-165,320,x+165,428));tx(d,x,374,t,29)
 save(n,im,ans,desc)
binary(11,'Bagan pemeriksaan angka','Angka = 1?','P','Q','Ya, menuju P','1 equals1')
cards4(15,'Kartu terpilih',[('',None,None,5)],'B','5 odd',w=700)
im,d=base(1150,370,'Jumlah titik pada kartu')
for i,N in enumerate([1,3,2,4]):
 x=25+i*280;cx=x+132;rect(d,(x,88,x+267,342))
 for j in range(N):ellipse(d,(cx+(j%2-.5)*66-19,142+(j//2)*66,cx+(j%2-.5)*66+19,180+(j//2)*66),blue)
 tx(d,cx,311,'PQRS'[i],27)
save(21,im,'R','dots counts 1,3,2,4')
table(26,'Aturan bentuk',['Bentuk masukan','Huruf keluaran'],[['Bintang','P'],['Kotak','Q'],['Lingkaran','R'],['Segitiga','S']],'Q','square Q')
cards4(32,'Empat kartu bentuk dan isi',[('P','circle','plain',None),('Q','square','dot',None),('R','circle','dot',None),('S','square','plain',None)],'R','circle dotted only')
binary(35,'Bagan pemilih bentuk','Bulat?','L','K','K','triangle not round')
cards4(38,'Empat kartu angka',[('',None,None,2),('',None,None,4),('',None,None,5),('',None,None,7)],'dua kartu','2 and4 <5')
cards4(41,'Bentuk dan angka',[('P','square','plain',2),('Q','circle','plain',4),('R','triangle','plain',4),('S','square','plain',4)],'S','square4')
table(44,'Aturan gambar dan angka',['Gambar','Angka','Keluaran'],[['Bulan','1','A'],['Bulan','2','B'],['Bintang','1','C'],['Bintang','2','D']],'B','moon2')
def serial(n,title,cond1,out1,cond2,out2,out3,ans,desc):
 w=1240;h=510;im,d=base(w,h,title)
 nodes=[((30,170,300,280),cond1,'#dceaf3'),((390,170,670,280),cond2,'#dceaf3'),((30,370,300,475),out1,pale),((390,370,670,475),out2,pale),((865,170,1210,280),out3,pale)]
 for b,t,c in nodes:
  rect(d,b,c);x,y,X,Y=b;tx(d,(x+X)/2,(y+Y)/2,t,22)
 def arrow(a,b):
  line(d,[a,b],ink,4);q=b;ang=math.atan2(q[1]-a[1],q[0]-a[0]);d.polygon([q,(q[0]-14*math.cos(ang-.5),q[1]-14*math.sin(ang-.5)),(q[0]-14*math.cos(ang+.5),q[1]-14*math.sin(ang+.5))],fill=ink)
 arrow((165,280),(165,370));tx(d,193,325,'Ya',20)
 arrow((300,225),(390,225));tx(d,345,194,'Tidak',18)
 arrow((530,280),(530,370));tx(d,560,325,'Ya',20)
 arrow((670,225),(865,225));tx(d,768,193,'Tidak',20)
 save(n,im,ans,desc)
serial(47,'Dua pertanyaan berurutan','Bintang?','P','Bergaris?','R','S','R','not star yes stripe')
cards4(50,'Lima kartu masukan',[('',None,None,i)for i in [3,1,3,5,3]],'tiga titik','three values3')
cards4(53,'Empat kartu dari kiri ke kanan',[(k,None,None,v)for k,v in zip('PQRS',[2,4,6,1])],'Q','first>=4 Q')
cards4(56,'Empat kartu bentuk dan pola',[('P','circle','stripe',None),('Q','circle','plain',None),('R','square','stripe',None),('S','square','plain',None)],'tiga kartu','P,Q,R satisfy inclusive OR')
serial(59,'Bagan pilihan bentuk','Bintang?','P','Kotak?','R','S','S','neither star nor square')
table(62,'Nilai dua syarat',['Baris','Syarat 1','Syarat 2'],[['P','Ya','Tidak'],['Q','Ya','Ya'],['R','Tidak','Ya'],['S','Tidak','Tidak']],'Q','both yes')
cards4(64,'Empat kartu skor',[('1','star','plain',3),('2','star','plain',2),('3','square','plain',3),('4','star','plain',3)],'lima poin','2+1+0+2')
im,d=base(1230,625,'Dua tahap aturan pemilah kartu')
rect(d,(30,80,1200,260),'#dceaf3');tx(d,615,108,'1. Pilih berdasarkan warna (satu pilihan saja)',26)
for i,(a,b,c)in enumerate([('Biru','Baki P','#bfd7ed'),('Merah','Baki Q','#f0c5c0'),('Selain keduanya','LA IN'.replace(' ',''),'#e7e7e7')]):
 x=55+i*391;rect(d,(x,148,x+365,237),c);tx(d,x+182,173,a,23);tx(d,x+182,211,'→ '+b,23)
rect(d,(30,285,1200,595),'#e5eedb');tx(d,615,315,'2. Bila hasil tahap 1 adalah baki P atau Q, periksa baki terpilih',24)
rect(d,(350,359,880,429));tx(d,615,394,'Ada ruang kosong?',26)
line(d,[(615,429),(615,453),(310,453),(310,506)],ink,4);d.polygon([(310,506),(303,492),(317,492)],fill=ink)
line(d,[(615,453),(920,453),(920,506)],ink,4);d.polygon([(920,506),(913,492),(927,492)],fill=ink)
tx(d,270,479,'Ya',21);tx(d,970,479,'Tidak',21)
rect(d,(75,506,545,578));tx(d,310,542,'Masuk baki terpilih',23)
rect(d,(685,506,1155,578));tx(d,920,542,'TUNDA',26)
save(66,im,'TUNDA','blue selects P; P full => defer not Q; other colors LAIN')
serial(68,'Tiga kelompok angka','Angka < 3?','K','Angka > 4?','B','M','M','4 is middle')
cards4(70,'Empat kartu bernomor',[('P','star','plain',1),('Q','star','plain',2),('R','square','plain',2),('S','circle','plain',3)],'Q','independent count P2 Q1 R0 S0')
cards4(73,'Tiga ciri tiap kartu',[('P','square','dot',1),('Q','circle','dot',2),('R','square','plain',2),('S','square','dot',2)],'S','exact square2 dotted')
table(76,'Catatan pengujian',['Baris','Angka','Keluaran tercatat'],[['P','1','A'],['Q','3','A'],['R','4','A'],['S','6','B']],'R','expected B at4')
cards4(79,'Lima kartu dengan isi berbeda',[
 ('1','circle','dot',None),('2','square','dot',None),('3','circle','plain',None),('4','circle','dot',None),('5','square','plain',None)],'2 P, 1 Q, 2 R','two dotted circles one dotted square other two')
cards4(82,'Empat calon masukan',[('P','star','plain',None),('Q','square','plain',None),('R','star','plain',None),('S','triangle','plain',None)],'S','triangle not allowed')
table(85,'Dua program kondisi',['Program','Jika kondisi benar → A','Jika kondisi salah → B'],[['P','Angka < 5','Lainnya'],['Q','Angka ≤ 5','Lainnya']],'B, A','5 not <5 but <=5',widths=[.6,1.5,1.5])
table(87,'Data empat kartu',['Kartu','Bentuk','Isi'],[['P','Kotak','Titik'],['Q','Lingkaran','Titik'],['R','Kotak','Belum terlihat'],['S','Kotak','Polos']],'R','R shape known fill unknown')
im,d=base(1150,650,'Dua keputusan menggunakan nilai terkini')
for i,(c,a,b)in enumerate([('Nilai < 3?','Tambah 3','Tidak berubah'),('Nilai > 4?','Kurangi 1','Tidak berubah')]):
 y=82+i*277;rect(d,(20,y,1130,y+220),'#dceaf3');tx(d,575,y+28,'Tahap '+str(i+1),25)
 rect(d,(50,y+67,345,y+182));tx(d,197,y+125,c,25)
 for x,lab,t in [(480,'Ya',a),(810,'Tidak',b)]:
  rect(d,(x,y+67,x+280,y+182),pale);tx(d,x+140,y+92,lab,22);tx(d,x+140,y+148,t,24)
 if i==0:
  line(d,[(575,y+220),(575,y+272)],ink,4);d.polygon([(575,y+272),(565,y+255),(585,y+255)],fill=ink);tx(d,710,y+246,'gunakan nilai hasil',18)
save(90,im,'empat','2<3 =>5; 5>4 =>4')
table(93,'Empat keluaran belum diisi',['Baris','Angka','Keluaran'],[['P','1','?'],['Q','2','?'],['R','3','?'],['S','4','?']],'S','4>=4')
table(97,'Aturan bentuk dan angka',['Bentuk','Angka','Label'],[['Bulat','1','P'],['Bulat','2','Q'],['Kotak','1','R'],['Kotak','2','S']],'P, S, Q, R','C1 S2 C2 S1')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'ko1-04.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'100','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original paper sorting cards, fictional conditional rule tables and flowcharts; replaced ambiguous #66.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
