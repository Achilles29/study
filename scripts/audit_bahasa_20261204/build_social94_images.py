"""Original illustrations and fictional records of ordinary materials, no real-world safety certification."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-94';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sosial-olimpiade-ips/06-pekerjaan-saling-membantu';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'so1-06.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-sosial-kerja-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():
  if n in {11,26,41} and p.read_bytes()!=data:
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


def flow(n,title,rows,ans,desc):
 w=1160;h=95+145*len(rows);im,d=base(w,h,title)
 for i,(label,cells)in enumerate(rows):
  y=90+145*i
  tx(d,51,y+55,label,24)
  gap=1045/len(cells)
  for j,t in enumerate(cells):
   x=100+gap*j;rect(d,(x,y,x+gap-36,y+110),'#fffdf6');z=22 if len(cells)<5 else 17
   while max(ImageFont.truetype(font,z).getlength(k)for k in t.splitlines())>gap-52 and z>13:z-=1
   tx(d,x+(gap-36)/2,y+55,t,z)
   if j+1<len(cells):
    a=x+gap-32;b=x+gap-7;line(d,[(a,y+55),(b,y+55)],ink,3);d.polygon([(b,y+55),(b-9,y+49),(b-9,y+61)],fill=ink)
 save(n,im,ans,desc)
im,d=base(1150,360,'Hasil pekerjaan')
for i,lab in enumerate('PQRS'):
 x=28+i*278;rect(d,(x,85,x+265,335));tx(d,x+132,302,lab,27)
 cx=x+132;cy=190
 if i==0:
  rect(d,(cx-66,cy-48,cx+66,cy+49),'#a8d2e5');line(d,[(cx,cy-48),(cx,cy+49)],ink,4)
  for z in [-25,-6,13]:
   line(d,[(cx-48,cy+z),(cx-12,cy+z)],pale,4);line(d,[(cx+12,cy+z),(cx+48,cy+z)],pale,4)
 elif i==1:
  d.polygon([(cx-43,cy-53),(cx-15,cy-65),(cx+15,cy-65),(cx+43,cy-53),(cx+81,cy-15),(cx+55,cy+13),(cx+35,cy-6),(cx+35,cy+62),(cx-35,cy+62),(cx-35,cy-6),(cx-55,cy+13),(cx-81,cy-15)],fill=green,outline=ink)
  d.arc((cx-16,cy-74,cx+16,cy-38),0,180,fill=ink,width=3)
 elif i==2:
  d.polygon([(cx-70,cy-17),(cx+70,cy-17),(cx+43,cy+50),(cx-43,cy+50)],fill=brown,outline=ink);d.arc((cx-53,cy-69,cx+53,cy+22),180,360,fill=ink,width=4)
  for z in [-5,10,24,39]:line(d,[(cx-44,cy+z),(cx+44,cy+z)],pale,3)
 else:
  rect(d,(cx-65,cy-55,cx+65,cy+55),'#d7e9f5');ellipse(d,(cx+18,cy-40,cx+43,cy-15),yellow)
  d.polygon([(cx-55,cy+41),(cx-20,cy-10),(cx+7,cy+18),(cx+32,cy-3),(cx+55,cy+41)],fill=green,outline=ink)
save(3,im,'Q','book, shirt, basket, illustration')
table(7,'Pembagian tugas pameran',['Petugas','Tugas'],[['P','Menulis keterangan'],['Q','Mencatat pengunjung'],['R','Menerima karya'],['S','Memberi penjelasan']],'Petugas R','R receives artworks')
flow(11,'Perjalanan buku',[(' ',['Tim percetakan\nmembuat buku','Petugas pengantar\nmembawa buku','Penjual buku\nmelayani pembeli','Pembaca\nmembaca buku'])],'Tim percetakan','first produces books')
im,d=base(1150,360,'Empat kegiatan')
for i,lab in enumerate('PQRS'):
 x=22+i*282;rect(d,(x,80,x+267,335));tx(d,x+133,301,lab,27)
 cx=x+133
 def person(xx,yy,c=blue):
  ellipse(d,(xx-16,yy-40,xx+16,yy-8),'#e4b992');rect(d,(xx-23,yy-4,xx+23,yy+39),c)
 if i==0:
  person(cx-40,166);rect(d,(cx+4,155,cx+79,215),'#fffdf6')
  for z in [165,181,197]:line(d,[(cx+15,z),(cx+68,z)],ink,2)
  tx(d,cx,263,'Menulis cerita',19)
 elif i==1:
  person(cx-40,166,green);rect(d,(cx+9,160,cx+69,221),brown);tx(d,cx,263,'Membuat keranjang',18)
 elif i==2:
  person(cx-45,166);rect(d,(cx+4,148,cx+75,215),'#d3b592');tx(d,cx,263,'Membawa kotak',18)
 else:
  person(cx-57,166,green);person(cx+60,166,blue);rect(d,(cx-22,133,cx+22,179),'#fffdf6');tx(d,cx,156,'i',24);tx(d,cx,263,'Menjelaskan karya',18)
save(15,im,'S','four distinct duties, guide in S')
table(21,'Hasil pekerjaan perajin',['Perajin','Barang yang dihasilkan'],[['P','Tempat pensil'],['Q','Keranjang'],['R','Kartu hias'],['S','Sampul buku']],'Perajin P','pencil case P')
flow(26,'Perjalanan kartu ucapan',[(' ',['Perajin\nmembuat kartu','Pengantar membawa\nkartu ke toko','Penjual\nmenawarkan kartu','Pembeli\nmenerima kartu'])],'pengantar membawa kartu ke toko','step2 before seller')
table(32,'Catatan persiapan buku',['Kegiatan','Status'],[['Menulis cerita','Selesai'],['Menyiapkan gambar','Belum selesai'],['Mencetak buku','Menunggu isi lengkap'],['Mengantar buku ke toko','Menunggu buku dicetak']],'menyiapkan gambar','dependency missing content')
table(35,'Tugas membuat kartu undangan',['Petugas','Target','Selesai'],[['P','4','3'],['Q','5','3'],['R','3','3']],'tiga kartu','1+2+0')
table(38,'Kemampuan dan hari tersedia',['Nama','Bisa membantu','Hari tersedia'],[['Rani','Membuat label','Selasa'],['Dito','Membuat label','Rabu'],['Mila','Menggambar','Selasa'],['Reno','Menata karya','Selasa']],'Rani','label Tuesday')
im,d=base(1100,420,'Hubungan empat tugas pameran')
for x,y,t in [(40,90,'P\nDaftar karya'),(40,247,'Q\nDaftar judul'),(480,165,'R\nCocokkan\ndaftar'),(840,165,'S\nTulis label')]:
 rect(d,(x,y,x+220,y+115));tx(d,x+110,y+58,t,24)
for a,b in [((260,148),(480,222)),((260,305),(480,222)),((700,222),(840,222))]:
 line(d,[a,b],ink,4);d.polygon([b,(b[0]-14,b[1]-8),(b[0]-14,b[1]+8)],fill=ink)
save(41,im,'Petugas P dan Q','P and Q feed R')
table(44,'Kemajuan persiapan buku',['Kelompok','Bagian tugas','Selesai'],[['P','4','2'],['Q','4','3'],['R','4','4'],['S','4','1']],'Kelompok Q','half<3<4')
table(47,'Jumlah label',['Petugas','Target','Selesai'],[['P','4','3'],['Q','5','6'],['R','3','2'],['S','5','5']],'Petugas S','exact target')
table(50,'Catatan kiriman karya',['Kiriman','Jumlah dikirim','Jumlah diterima'],[['P','5','5'],['Q','4','3'],['R','6','Belum dicatat'],['S','Belum dicatat','5']],'Kiriman R','sent known received unknown')
flow(53,'Empat urutan tugas',[('P',['Gambar','Nomor','Tulisan','Bagikan']),('Q',['Nomor','Tulisan','Gambar','Bagikan']),('R',['Gambar','Tulisan','Nomor','Bagikan']),('S',['Tulisan','Gambar','Bagikan','Nomor'])],'R','both prepared before numbering before distribution')
flow(56,'Catatan jumlah label',[(' ',['Dibuat\n10 lembar','Diserahkan\n10 lembar','Diterima\n8 lembar'])],'penyerahan dan penerimaan','first difference 10 to8')
table(59,'Empat pekerjaan dalam perjalanan buku',['Kode','Pekerjaan'],[['P','Menulis cerita'],['Q','Mengantar buku jadi'],['R','Membuat ilustrasi'],['S','Menjual buku']],'P dan R','content creation P and R')
flow(64,'Dua jalur perjalanan kartu',[('A',['Pembuat kartu','Toko P','Pembaca']),('B',['Pembuat kartu','Petugas pengantar','Pembaca'])],'jalur B saja','only A passes P')
table(68,'Jadwal tiga petugas',['Kode','Pencatat','Pembuat label','Penata'],[['P','09.00–09.20','09.10–09.30','09.20–09.45'],['Q','09.00–09.30','09.00–09.20','09.20–09.40'],['R','09.00–09.20','09.05–09.25','09.30–09.50'],['S','09.00–09.25','09.00–09.25','09.30–10.00']],'R','both finish before start of arrangement end<10')
table(71,'Kemampuan tiga petugas',['Nama','Tugas yang dapat dilakukan'],[['Nia','Menggambar, mencatat'],['Raka','Mencatat'],['Dito','Menata']],'Nia','only drawer, rest unique')
table(74,'Empat catatan pameran',['Catatan','Isi'],[['Penerimaan kelompok B','4 karya diterima'],['Persiapan kelompok A','5 karya disiapkan'],['Jadwal pameran','Senin pukul 09.00'],['Jumlah pengunjung','12 orang']],'catatan penerimaan kelompok B','direct B receipt four',widths=[1.6,1.4])
table(77,'Waktu tiap pekerjaan',['Petugas','Mulai','Selesai'],[['Penulis','09.00','09.30'],['Ilustrator','09.15','09.40'],['Pembuat sampul','09.10','09.45']],'09.45','max end')
table(81,'Ketersediaan dan kemampuan',['Nama','Hari tersedia','Tugas yang dapat dilakukan'],[['Dina','Senin, Selasa','Menerima buku, menata rak'],['Raka','Senin','Menerima buku, menata rak'],['Nino','Senin, Selasa','Menerima buku'],['Mila','Selasa','Menerima buku, menata rak']],'Dina','both tasks both days',widths=[.8,1.2,2])
table(85,'Hasil pekerjaan',['Petugas','Barang','Jumlah'],[['P','Label','7'],['Q','Label','5'],['R','Kartu gambar','4'],['S','Kartu gambar','2']],'dua kartu gambar','7+5=12;8-(4+2)=2')
table(89,'Catatan kiriman',['Kiriman','Selesai dibuat','Diserahkan','Diterima'],[['P','8','7','7'],['Q','8','8','6'],['R','8','8','8'],['S','8','8','Belum dicatat']],'Q','made=handed >received')
table(93,'Kemampuan dan hari tersedia',['Nama','Tugas','Hari'],[['Nia','P','Selasa'],['Dito','Q','Rabu'],['Raka','P','Rabu'],['Mila','Q','Selasa']],'P oleh Nia, Q oleh Dito','Nia P Tue; Dito Q Wed')
im,d=base(1200,630,'Kemampuan dan rencana pembagian tugas')
rect(d,(24,80,1176,245));tx(d,600,106,'Kemampuan',23)
for i,(a,b)in enumerate([('Nia','Cerita, gambar'),('Raka','Cerita, judul'),('Dito','Sampul'),('Mila','Gambar, judul')]):
 x=36+i*282;tx(d,x+141,150,a,23);tx(d,x+141,200,b,20)
rect(d,(24,262,1176,610));headers=['Rencana','Cerita','Gambar','Judul','Sampul']
xs=[102,330,558,786,1040]
for x,t in zip(xs,headers):tx(d,x,293,t,21)
for i,row in enumerate([['P','Nia','Nia','Mila','Dito'],['Q','Raka','Dito','Mila','Nia'],['R','Raka','Nia','Mila','—'],['S','Raka','Nia','Mila','Dito']]):
 y=326+i*65;line(d,[(35,y),(1165,y)],'#a7bcc9',2)
 for x,t in zip(xs,row):tx(d,x,y+33,t,22)
save(97,im,'S','S distinct, all feasible, none missing')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'so1-06.txt').read_text().splitlines()if '[GAMBAR:1]'in x}-{61}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'94','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original fictional role, task, quantity, dependency and schedule illustrations; original #61 rice chain retained, #64 replaced.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
