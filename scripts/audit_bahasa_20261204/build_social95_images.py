"""Original illustrations and fictional records of ordinary materials, no real-world safety certification."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-95';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sosial-olimpiade-ips/07-keberagaman-hidup-rukun';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'so1-07.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-sosial-rukun-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():
  if n in {38,61,71} and p.read_bytes()!=data:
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


def panel(title,labels='PQRS',w=1160,h=360):
 im,d=base(w,h,title);boxes=[]
 for i,l in enumerate(labels):
  gap=(w-40)/len(labels);x=20+i*gap;rect(d,(x,78,x+gap-10,h-18));cx=x+(gap-10)/2;tx(d,cx,h-45,l,24);boxes.append(cx)
 return im,d,boxes
def book(d,x,y,c=blue,s=1):
 rect(d,(x-65*s,y-45*s,x+65*s,y+45*s),c);line(d,[(x,y-44*s),(x,y+44*s)],ink,3)
 for a in [-22,0,22]:
  line(d,[(x-48*s,y+a*s),(x-12*s,y+a*s)],pale,4);line(d,[(x+12*s,y+a*s),(x+48*s,y+a*s)],pale,4)
def pic(d,x,y,s=1):
 rect(d,(x-65*s,y-45*s,x+65*s,y+45*s),'#dae9ef');ellipse(d,(x+22*s,y-33*s,x+42*s,y-14*s),yellow)
 d.polygon([(x-55*s,y+36*s),(x-25*s,y-15*s),(x+1*s,y+15*s),(x+24*s,y-8*s),(x+55*s,y+36*s)],fill=green,outline=ink)
def shape(d,x,y,kind,pat,c):
 shape_im=Image.new('L',(116,116));q=ImageDraw.Draw(shape_im)
 if kind=='circle':q.ellipse((4,4,111,111),fill=255)
 elif kind=='square':q.rectangle((4,4,111,111),fill=255)
 else:q.polygon([(57,4),(111,111),(4,111)],fill=255)
 tile=Image.new('RGB',(116,116),c);q=ImageDraw.Draw(tile)
 if pat=='stripe':
  for z in range(-120,146,18):q.line([(z,0),(z+116,116)],fill=ink,width=4)
 elif pat=='dot':
  for a in range(14,116,23):
   for b in range(14,116,23):q.ellipse((a-4,b-4,a+4,b+4),fill=ink)
 d._image.paste(tile,(int(x-58),int(y-58)),shape_im)
 if kind=='circle':d.ellipse((x-54,y-54,x+53,y+53),outline=ink,width=3)
 elif kind=='square':d.rectangle((x-54,y-54,x+53,y+53),outline=ink,width=3)
 else:d.polygon([(x-1,y-54),(x+53,y+53),(x-54,y+53)],outline=ink,width=3)
im,d,xs=panel('Pilihan kegiatan',['Raka','Sari','Nino','Dita'])
for i,x in enumerate(xs):
 if i==0:pic(d,x,178)
 elif i==1:book(d,x,178)
 elif i==2:
  for a,b,c in [(-54,0,blue),(0,0,green),(-25,-55,yellow)]:rect(d,(x+a,178+b,x+a+50,228+b),c)
 else:tx(d,x,178,'♫',86)
 tx(d,x,271,['Menggambar','Membaca','Menyusun balok','Bernyanyi'][i],19)
save(3,im,'Sari','Sari reading preference')
im,d,xs=panel('Empat kartu bentuk')
for x,k,p,c in zip(xs,['circle','circle','square','triangle'],['dot','stripe','stripe','dot'],[yellow,blue,green,red]):shape(d,x,190,k,p,c)
save(7,im,'Q','striped circle Q')
im,d,xs=panel('Cara menyampaikan ide')
for i,x in enumerate(xs):
 if i==0:
  rect(d,(x-80,117,x+80,220));tx(d,x,169,'Halo!',32)
 elif i==1:
  rect(d,(x-65,117,x+65,220));tx(d,x,169,'IDE',34)
 elif i==2:pic(d,x,169)
 else:
  ellipse(d,(x-45,120,x+45,210),yellow);tx(d,x+74,169,'←',45)
 tx(d,x,261,['Berbicara','Menulis kata','Menggambar','Menunjuk benda'][i],19)
save(11,im,'R','visual drawing R')
im,d=base(1000,300,'Bagan giliran')
for i,l in enumerate('PQRS'):
 x=25+i*245;rect(d,(x,94,x+215,235),yellow if i==0 else pale);tx(d,x+108,165,l,46)
 if i<3:
  line(d,[(x+219,165),(x+242,165)],ink,3);d.polygon([(x+242,165),(x+233,158),(x+233,172)],fill=ink)
save(15,im,'Q','P→Q→R→S')
im,d,xs=panel('Kartu petunjuk')
tx(d,xs[0],180,'BUKU',40);book(d,xs[1],180)
pic(d,xs[2],167);tx(d,xs[2],250,'BUKU',32)
book(d,xs[3],167);tx(d,xs[3],250,'BUKU',32)
save(21,im,'S','both matching book word and book illustration')
table(26,'Pilihan tugas',['Nama','Tugas dipilih'],[['Dina','Membaca cerita'],['Mila','Menulis keterangan'],['Nia','Menggambar'],['Tio','Menunjukkan karya']],'Mila','writing captions')
im,d,xs=panel('Petunjuk mengambil kartu buku',h=420)
tx(d,xs[0],196,'AMBIL\nBUKU',42)
book(d,xs[1],198)
book(d,xs[2],170);tx(d,xs[2],261,'AMBIL BUKU',15)
book(d,xs[3],170);tx(d,xs[3],260,'AMBIL\nBUKU',35)
save(32,im,'S','large text plus picture')
table(35,'Minat kegiatan',['Anak','Membaca','Menggambar','Pilihan lain'],[['Raka','Ya','Tidak','—'],['Nia','Ya','Ya','—'],['Mila','Tidak','Ya','—'],['Dito','Tidak','Tidak','Musik']],'Nia','both reading and drawing')
table(38,'Nama panggilan untuk label karya',['Nama','Panggilan pilihan'],[['Nurul','Lulu'],['Nanda','Nana'],['Nuria','Nuri'],['Rulan','Rul']],'Lulu','Nurul prefers Lulu')
table(41,'Daftar izin memajang karya',['Karya','Gambar','Nama panggilan'],[['P','Ya','Tidak'],['Q','Ya','Ya'],['R','Tidak','Ya'],['S','Tidak','Tidak']],'Karya Q','both permitted')
table(44,'Pilihan kegiatan',['Kode','Bentuk petunjuk','Musik?'],[['P','Gambar','Ya'],['Q','Tulisan saja','Tidak'],['R','Gambar','Tidak'],['S','Suara','Ya']],'R','picture no music')
table(47,'Peran dipilih',['Anggota','Pilihan'],[['P','Membaca'],['Q','Menggambar'],['R','Membaca']],'penulis judul','no title writer')
table(50,'Waktu dua kegiatan (menit)',['Rencana','Mendengar cerita','Menggambar'],[['P','6','6'],['Q','4','5'],['R','7','5'],['S','10','Tidak ada']],'Q','4+5<=10 and both')
table(53,'Jadwal papan (menit mulai–selesai)',['Jadwal','Giliran A','Giliran B','Giliran C'],[['P','0–4','4–8','8–12'],['Q','0–4 dan 8–12','4–8','Tidak ada'],['R','0–4','4–7','7–11'],['S','0–4','3–7','7–11']],'P','all exactly4 within12 no overlap')
table(56,'Pilihan seni empat anak',['Anak','Pilihan'],[['Nia','Menggambar'],['Raka','Menggambar'],['Mila','Musik'],['Dito','Tari']],'dua anak memilih menggambar dan dua pilihan lain berbeda','drawing twice music dance')
table(59,'Peran pilihan',['Anak','Pilihan'],[['Nia','Membaca atau menggambar'],['Reno','Membaca'],['Mila','Menggambar'],['Dito','Menulis judul']],'Reno','read only')
im,d,xs=panel('Kartu petunjuk pilihan bentuk',h=450)
for i,x in enumerate(xs):
 if i==0:
  ellipse(d,(x-90,126,x-10,206),red);ellipse(d,(x+8,126,x+88,206),green);tx(d,x,275,'Pilih merah',20)
 elif i==1:
  shape(d,x,175,'circle','stripe',blue);tx(d,x,282,'LINGKARAN',14)
 elif i==2:
  shape(d,x,175,'circle','stripe',blue);tx(d,x,285,'LINGKARAN',33)
 else:tx(d,x,188,'LINGKARAN',33)
save(61,im,'R','patterned shape and large text, not color only')
def plans(n,title,preferences,heads,rows,ans,desc):
 w=1240;h=665;im,d=base(w,h,title);rect(d,(24,78,w-24,264));tx(d,w/2,104,'Pilihan anggota',24)
 gap=(w-72)/len(preferences)
 for i,(name,pr)in enumerate(preferences):
  x=36+(i+.5)*gap;tx(d,x,155,name,23);tx(d,x,211,pr,20)
 rect(d,(24,282,w-24,h-18));gap=(w-64)/len(heads)
 for i,hd in enumerate(heads):tx(d,32+(i+.5)*gap,314,hd,22)
 for i,row in enumerate(rows):
  y=346+72*i;line(d,[(35,y),(w-35,y)],'#a7bcc9',2)
  for j,t in enumerate(row):tx(d,32+(j+.5)*gap,y+35,t,21)
 save(n,im,ans,desc)
plans(64,'Pilihan gambar dan rencana pembagian',[('P','Bintang atau daun'),('Q','Daun saja'),('R','Bintang saja'),('S','Bintang atau daun')],['Rencana','Anak P','Anak Q','Anak R','Anak S'],[['P','Bintang','Bintang','Bintang','Daun'],['Q','Bintang','Daun','Bintang','Daun'],['R','Daun','Daun','Daun','Bintang'],['S','Bintang','Bintang','Bintang','Bintang']],'Q','allowed choices and both types')
table(68,'Versi aturan permainan',['Kode','Tujuan','Pola','Tulisan'],[['P','Memilih warna','Ada','Besar'],['Q','Memasangkan gambar sama','Tidak ada','Besar'],['R','Memasangkan gambar sama','Ada','Kecil'],['S','Memasangkan gambar sama','Ada','Besar']],'S','same goal plus both preferences',widths=[.5,2.5,1,1])
plans(71,'Pilihan peran dan rencana pembagian',[('Lia','Membaca atau\nmenggambar'),('Nino','Membaca'),('Mila','Menggambar'),('Raka','Menggambar atau\nsusun bentuk')],['Rencana','Lia','Nino','Mila','Raka'],[['P','Membaca','Membaca','Menggambar','Menggambar'],['Q','Membaca','Menggambar','Menggambar','Susun bentuk'],['R','Membaca','Membaca','Menggambar','Susun bentuk'],['S','Menggambar','Membaca','Susun bentuk','Menggambar']],'R','each chooses allowed task and all covered')
table(74,'Pilihan jadwal (menit mulai–selesai)',['Jadwal','Nia membaca','Raka membaca','Lia menunjukkan'],[['P','0–4','3–7','7–10'],['Q','0–4','4–8','8–11'],['R','0–4','4–8','8–10'],['S','0–4','4–8','11–14']],'Q','4+4+3 no overlap within13')
table(77,'Izin penggunaan karya',['Karya','Papan kelas','Buletin keluarga'],[['P','Ya','Tidak'],['Q','Tidak','Ya'],['R','Ya','Ya'],['S','Ya','Belum dicatat']],'Karya R','both yes')
table(81,'Pilihan kegiatan',['Kode','Kegiatan','Petunjuk gambar','Waktu (menit)'],[['P','Teka-teki bentuk','Ada','7'],['Q','Cerita','Ada','6'],['R','Teka-teki bentuk','Tidak ada','7'],['S','Teka-teki bentuk','Ada','9']],'P','common type picture time<=8',widths=[.5,1.6,1.4,1])
table(85,'Pilihan ruang',['Anak','Ruang baca','Ruang gambar'],[['Nia','Ya','Tidak'],['Mila','Tidak','Ya'],['Raka','Ya','Tidak'],['Dito','Ya','Ya']],'Dito','two fixed readers, Dito must join picture')
table(89,'Rencana poster',['Kode','Rumah','Pohon','Tulisan','Kertas'],[['P','Tidak ada','Ada','Besar','5'],['Q','Ada','Ada','Kecil','6'],['R','Ada','Ada','Besar','7'],['S','Ada','Ada','Besar','6']],'S','both icons large text <=6')
table(93,'Dua aturan permainan',['Aturan','Bilangan tersedia','Cara mendapat poin'],[['A','3, 4, 6','Pilih bilangan terbesar'],['B','3, 4, 6','Pilih bilangan terkecil']],'putaran pertama saja','6 largest')
table(97,'Pilihan tiap anggota',['Anggota','Peran yang dipilih'],[['Nia','Menggambar'],['Mila','Menulis atau membaca'],['Raka','Membaca']],'Nia menggambar, Mila menulis, Raka membaca','distinct preference assignment')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'so1-07.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'95','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original fictional preferences, marks, consent, schedules, task plans and communication cards.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
