"""Original illustrations and fictional records of ordinary materials, no real-world safety certification."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-97';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/01-instruksi-langkah-demi-langkah';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'ko1-01.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-koding-instruksi-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():
  if n==85 and p.read_bytes()!=data:
   prior=json.loads((S/'MEDIA-SOURCE.json').read_text())['files'][fn];assert hashlib.sha256(p.read_bytes()).hexdigest()==prior
   p.write_bytes(data)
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
grid(3,'Papan empat bentuk',2,2,{(0,0):'circle',(1,0):'star',(0,1):'square',(1,1):'triangle'},'bintang','(0,0)+right=(1,0) star')
im,d=base(880,510,'Tumpukan kartu (tampak atas miring)')
for i,k in enumerate(['square','star','circle','triangle']):
 x=170+65*i;y=270-54*i;rect(d,(x,y,x+225,y+157),pale);shp(d,x+112,y+75,k,40);tx(d,x+39,y+137,['1','2','3','4'][i],20)
tx(d,440,465,'Kartu 4 berada di lapisan teratas.',22)
save(7,im,'segitiga','triangle top')
table(11,'Langkah membuat kartu',['Urutan','Tindakan'],[['1','Menyiapkan kertas'],['2','Menulis judul'],['3','Menambahkan gambar'],['4','Menaruh kartu di kotak']],'menambahkan gambar','step3 after title')
grid(15,'Kisi petunjuk',3,3,{(1,1):'MULAI',(1,0):'Q',(0,1):'P',(2,1):'R',(1,2):'S'},'Q','above start')
grid(21,'Papan token bintang',3,3,{(1,1):'star',(1,0):'Q',(0,1):'P',(2,1):'R',(1,2):'S'},'S','below star')
def shapesets(n,title,rows,ans,desc,vertical=False,initial=None):
 w=1160;h=(475 if vertical else 370)+(130 if initial else 0);im,d=base(w,h,title)
 if initial:
  rect(d,(20,72,w-20,182));tx(d,155,126,'Awal',23)
  for j,k in enumerate(initial):shp(d,390+j*125,125,k,31)
 start=205 if initial else 78
 for i,seq in enumerate(rows):
  gap=(w-40)/len(rows);x=20+i*gap;rect(d,(x,start,x+gap-10,h-16));cx=x+(gap-10)/2
  if vertical:
   for j,k in enumerate(seq):shp(d,cx,start+55+102*j,k,36)
  else:
   for j,k in enumerate(seq):shp(d,cx+(j-(len(seq)-1)/2)*75,start+105,k,28)
  tx(d,cx,h-42,'PQRS'[i],26)
 save(n,im,ans,desc)

im,d=base(1160,420,'Empat susunan kartu')
for i,seq in enumerate([['circle','star'],['star','circle'],['star','circle'],['square','circle']]):
 x=20+i*285;rect(d,(x,82,x+270,400));cx=x+135
 for j,k in enumerate(seq):shp(d,cx if i!=1 else cx+(j-.5)*94,151+j*100 if i!=1 else 205,k,38)
 tx(d,cx,365,'PQRS'[i],26)
save(26,im,'R','P reversed Q side-by-side R vertical star above circle')
grid(32,'Dua langkah pada kisi',3,3,{(0,2):'MULAI',(1,1):'R',(1,2):'P',(0,1):'Q',(2,1):'S'},'R','right up')
shapesets(35,'Susunan kiri ke kanan',[['circle','triangle','square'],['triangle','circle','square'],['square','circle','triangle'],['triangle','square','circle']],'Q','triangle circle square')
table(38,'Legenda kode bentuk',['Kode','Tindakan (tambahkan di ujung kanan)'],[['P','Tambahkan bintang'],['Q','Tambahkan lingkaran'],['R','Tambahkan kotak']],'bintang, kotak, lingkaran','P R Q',widths=[.6,2.5])
im,d=base(700,400,'Arah awal token')
ellipse(d,(220,88,480,348),pale);tx(d,350,218,'↑',124)
save(41,im,'bawah halaman','up plus two right quarter turns down')
grid(44,'Papan token',3,4,{(3,0):'MULAI',(1,1):'Q',(1,0):'P',(2,1):'R',(1,2):'S'},'Q','start3,0 ->1,1')
shapesets(47,'Tumpukan bentuk (atas ke bawah)',[['square','circle','star'],['star','square','circle'],['circle','star','square'],['star','circle','square']],'S','top star middle circle bottom square',vertical=True)
grid(50,'Kisi tiga perintah',4,4,{(1,1):'MULAI',(2,1):'P',(2,2):'Q',(1,2):'R',(2,0):'S'},'P','down right up')
shapesets(53,'Hapus bentuk tengah, tambah bintang',[['square','triangle','star'],['circle','square','star'],['circle','triangle','star'],['star','triangle','circle']],'R','remove square and append star',initial=['circle','square','triangle'])
# #56 separate board and program rows
im,d=base(1060,640,'Papan dan tiga program')
cell=102;x=80;y=92;mk={(0,2):'MULAI',(2,1):'star'}
for r in range(4):
 for c in range(4):
  a=x+c*cell;b=y+r*cell;d.rectangle((a,b,a+cell,b+cell),fill=pale,outline='#7392a9',width=3)
  k=mk.get((c,r),'')
  if k=='star':shp(d,a+51,b+51,k,41)
  elif k:tx(d,a+51,b+51,k,20)
for i,(k,pr)in enumerate([('P','↑ ↑ →'),('Q','↑ → →'),('R','→ → ↓')]):
 rect(d,(567,105+i*140,1010,220+i*140));tx(d,630,160+i*140,k,28);tx(d,827,160+i*140,pr,38)
tx(d,530,573,'Setiap panah memindahkan token satu petak.',23)
save(56,im,'Q','start(0,2), Q->(2,1); P(1,0) R(2,3)')
shapesets(59,'Tukar bentuk pertama dan terakhir',[['circle','star','square'],['star','square','circle'],['circle','square','star'],['square','star','circle']],'P','reverse endpoints',initial=['square','star','circle'])
grid(61,'Papan token rekaan',3,3,{(0,2):'MULAI',(0,1):'bluecircle',(1,1):'X',(2,1):'star'},'↑ ↑ → → ↓','visit blue circle, avoid X, finish star','X = petak dilarang pada permainan.')
grid(64,'Papan lima panah',4,4,{(0,1):'MULAI',(2,2):'S',(2,1):'P',(1,0):'Q',(1,2):'R'},'S','net right2 down1')
table(67,'Empat kartu instruksi',['Kode','Perintah'],[['A','Siapkan kertas'],['B','Tulis angka'],['C','Lingkari angka'],['D','Simpan kartu']],'C; angka belum diberi lingkaran','C missing')
grid(70,'Papan putaran dan maju',4,4,{(1,2):'MULAI →',(0,1):'Q',(2,1):'P',(0,2):'R',(3,1):'S'},'Q','start/right, advance right then up then left2')
table(73,'Empat program kartu',['Kode','Langkah 1','Langkah 2','Langkah 3'],[['P','Siapkan dua bentuk','Nomori keduanya','Simpan keduanya'],['Q','Siapkan dua bentuk','Simpan keduanya','Nomori keduanya'],['R','Simpan dua bentuk','Siapkan dua bentuk','Nomori keduanya'],['S','Siapkan dua bentuk','Nomori satu bentuk','Simpan keduanya']],'P','prepare both number both store both',widths=[.5,1.5,1.5,1.5])
grid(76,'Papan token dan petak A',3,3,{(0,2):'MULAI',(1,2):'A',(2,0):'star'},'→ ↑ ↑ →','A one right then up2 then right')
grid(79,'Papan M dan K',3,4,{(1,1):'MULAI ↑',(2,1):'R',(1,0):'P',(2,0):'Q',(3,1):'S'},'R','M K M K M net right1')
table(81,'Pilihan program',['Kode','Perintah pertama','Perintah kedua'],[['P','Pindahkan bintang ke kanan','Isi segitiga di tengah'],['Q','Pindahkan lingkaran ke kanan','Isi segitiga di kiri'],['R','Pindahkan lingkaran ke kanan','Isi segitiga di kanan'],['S','Pindahkan lingkaran ke kanan','Biarkan kiri kosong']],'Q','star center unchanged and target filled',widths=[.5,2.2,2])
table(85,'Empat program susunan',['Kode','Perintah pertama','Perintah kedua'],[['P','Tukar posisi 1 dan 2','Ganti posisi 3 dengan bintang'],['Q','Tukar posisi 1 dan 3','Ganti posisi 2 dengan bintang'],['R','Tukar posisi 1 dan 3','Ganti posisi 3 dengan bintang'],['S','Ganti posisi 1 dengan bintang','Tukar posisi 2 dan 3']],'R','R yields square triangle star',widths=[.5,2,2])
grid(88,'Dua program berbeda',3,4,{(0,1):'MULAI ↑',(1,0):'P',(2,1):'S',(2,0):'Q',(1,1):'R'},'P dan S','A up+right; B right2')
grid(91,'Panah yang hilang',3,4,{(0,2):'MULAI',(2,2):'star'},'→','up right down right')
im,d=base(960,310,'Dua kartu bulat pada papan')
for i,(k,t)in enumerate([('circle','P'),('circle','Q'),(None,'T')]):
 x=25+i*310;rect(d,(x,88,x+290,275));tx(d,x+145,252,t,26)
 if k:shp(d,x+145,162,k,54)
 else:tx(d,x+145,164,'Kosong',24)
save(95,im,'sebut kode Q pada perintah','distinct card labels')
grid(97,'Papan program STOP',3,4,{(0,2):'MULAI',(0,1):'P',(1,1):'Q',(2,1):'R',(2,2):'S'},'Q','right up before STOP; ignore remaining')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'ko1-01.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'97','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original tabletop token puzzles, shape instructions and fictional grids; replaced old #61 with accessible marked tile.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
