"""Original illustrations and fictional records of ordinary materials, no real-world safety certification."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-99';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/03-memecah-tugas';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'ko1-03.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-koding-tugas-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():assert p.read_bytes()==data,fn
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

def tree(n,title,root,branches,ans,desc):
 w=1240;h=650;im,d=base(w,h,title)
 def node(b,t,z=22,c=pale):
  rect(d,b,c);x,y,X,Y=b
  while max(ImageFont.truetype(font,z).getlength(k)for k in t.splitlines())>X-x-16 and z>14:z-=1
  tx(d,(x+X)/2,(y+Y)/2,t,z)
 rootbox=(w/2-205,80,w/2+205,170);node(rootbox,root,24,'#dbe9f3')
 gap=(w-70)/len(branches)
 for i,(name,children)in enumerate(branches):
  x=35+gap*i;cx=x+gap/2
  b=(x+12,234,x+gap-12,319)
  line(d,[(w/2,170),(w/2,204),(cx,204),(cx,234)],ink,3);node(b,name,23,'#e1eddc')
  sub=(gap-10)/len(children)
  for j,t in enumerate(children):
   a=x+5+j*sub;cc=a+sub/2;ch=(a+4,406,a+sub-4,604)
   line(d,[(cx,319),(cx,365),(cc,365),(cc,406)],ink,3);node(ch,t,19)
 save(n,im,ans,desc)
def dependency(n,title,nodes,edges,ans,desc,w=1180,h=465):
 im,d=base(w,h,title)
 for key,b,t in nodes:
  rect(d,b,'#e1eddc' if 'Selesai' in t else pale)
  x,y,X,Y=b;z=22
  while max(ImageFont.truetype(font,z).getlength(k)for k in t.splitlines())>X-x-14 and z>14:z-=1
  tx(d,(x+X)/2,(y+Y)/2,t,z)
 boxes={k:b for k,b,t in nodes}
 for a,b in edges:
  x,y,X,Y=boxes[a];xx,yy,XX,YY=boxes[b]
  p=(X,(y+Y)/2);q=(xx,(yy+YY)/2)
  line(d,[p,q],ink,4);ang=math.atan2(q[1]-p[1],q[0]-p[0]);d.polygon([q,(q[0]-14*math.cos(ang-.5),q[1]-14*math.sin(ang-.5)),(q[0]-14*math.cos(ang+.5),q[1]-14*math.sin(ang+.5))],fill=ink)
 save(n,im,ans,desc)
table(3,'Daftar persiapan kartu',['Bagian','Status'],[['Gambar bentuk','Selesai'],['Judul kartu','Belum'],['Nomor kartu','Selesai']],'judul kartu','only title missing')
tree(7,'Bagian tugas kartu nama','Siapkan kartu nama',[('Kertas',['Pilih\nukuran']),('Tulisan',['Tulis\nnama']),('Hiasan',['Pilih pola\nbingkai'])],'hiasan','frame selection belongs decoration')
im,d=base(1160,330,'Empat kartu bentuk')
for i,k in enumerate(['star','circle','triangle','square']):
 x=24+i*284;rect(d,(x,80,x+272,306));shp(d,x+136,170,k,59);tx(d,x+136,262,'PQRS'[i],26)
save(11,im,'P','star P')
dependency(15,'Tiga tahap poster',[('P',(30,162,356,292),'Pilih tema'),('Q',(427,162,753,292),'Pilih gambar'),('R',(824,162,1150,292),'Tata gambar\npada poster')],[('P','Q'),('Q','R')],'menata gambar pada poster','choose theme then pictures then arrange',h=380)
table(21,'Daftar menyiapkan pita',['Tugas','Status'],[['Pilih bentuk','Selesai'],['Pilih urutan','Belum'],['Siapkan kertas','Selesai'],['Tata bentuk','Belum']],'dua bagian','2 not done')
table(26,'Isi empat paket',['Paket','Kartu yang ada'],[['P','A, B, C'],['Q','B, C'],['R','A, B'],['S','A, C']],'Q','Q missing only A')
table(33,'Isi paket bentuk',['Paket','Lingkaran','Segitiga','Bintang'],[['P','Belum','Ada','Ada'],['Q','Ada','Ada','Belum'],['R','Ada','Belum','Ada'],['S','Ada','Ada','Ada']],'Paket R','triangle only missing R')
tree(35,'Pohon tugas buku mini','Buku mini',[('Isi buku',['Pilih\ntokoh','Tulis\nkalimat','Buat\ngambar']),('Sampul',['Tulis judul\ndepan','Tentukan\nwarna'])],'menulis judul depan','title belongs cover')
table(38,'Empat bagian papan',['Bagian','Wajib?','Status'],[['Gambar','Ya','Selesai'],['Tulisan','Ya','Belum'],['Bingkai hias','Tidak','Belum'],['Tanda hias','Tidak','Selesai']],'tulisan','mandatory missing text')
dependency(41,'Bagan penataan kartu',[('P',(30,85,260,190),'P\nSiapkan kartu'),('Q',(30,270,260,375),'Q\nTentukan urutan'),('R',(470,175,700,285),'R\nTata kartu'),('S',(915,175,1145,285),'S\nPeriksa hasil')],[('P','R'),('Q','R'),('R','S')],'P dan Q','P and Q direct prereqs R')
table(44,'Waktu tugas seorang pemain',['Tugas','Menit'],[['Siapkan kartu','3'],['Tata bentuk','4'],['Tulis label','5']],'12 menit','3+4+5')
table(47,'Catatan persediaan',['Jenis','Target','Tersedia'],[['Kartu huruf','6','4'],['Kartu bentuk','4','3']],'dua kartu huruf dan satu kartu bentuk','6-4=2;4-3=1')
dependency(50,'Bagan tugas awal',[('P',(60,90,350,200),'P\nSiapkan kertas'),('Q',(60,255,350,365),'Q\nPilih gambar'),('R',(720,172,1080,288),'R\nSusun karya')],[('P','R'),('Q','R')],'P dan Q','only P Q have no required predecessors')
im,d=base(1240,720,'Rancangan dan empat hasil')
# top band shows three provided parts with labels
for i,(lab,t,kind)in enumerate([('Judul','CERITA',None),('A','Baris tengah','star'),('B','Baris bawah','circle')]):
 x=26+i*405;rect(d,(x,80,x+392,246));tx(d,x+196,107,lab,23)
 if kind:
  for j in range(3):shp(d,x+130+j*65,166,kind,25)
  tx(d,x+196,220,t,19)
 else:tx(d,x+196,172,t,40)
for i,seq in enumerate([('CERITA','circle','star'),('CERITA','star','circle'),('','star','circle'),('CERITA','star','square')]):
 x=24+i*305;rect(d,(x,280,x+292,700));tx(d,x+146,310,'PQRS'[i],26)
 tx(d,x+146,370,seq[0] or '(kosong)',25)
 for j,k in enumerate(seq[1:]):
  for z in range(3):shp(d,x+70+z*76,455+j*133,k,29)
save(53,im,'Q','title top and A stars then B circles')
dependency(56,'Status dan hubungan tugas',[('P',(30,85,290,186),'Daftar kosong\nSelesai'),('Q',(30,255,290,356),'Kumpulkan buku\nSelesai'),('R',(440,171,720,281),'Pencatatan\nBelum selesai'),('S',(870,171,1150,281),'Penataan buku\nBelum selesai')],[('P','R'),('Q','R'),('R','S')],'penataan buku','R waiting on neither completed input, S waits on unfinished R')
tree(59,'Bagian tugas kartu cerita','Kartu cerita',[('Isi',['Pilih tokoh','Tulis kalimat']),('Tampilan',['Pilih bentuk\nbingkai','Pilih warna\ntepi'])],'memilih tokoh dan menulis kalimat','both under content')
dependency(62,'Prasyarat proyek kartu',[('P',(30,90,225,193),'P'),('Q',(30,277,225,380),'Q'),('R',(425,90,640,193),'R'),('S',(425,277,640,380),'S'),('T',(920,174,1145,289),'T')],[('P','R'),('Q','S'),('R','T'),('S','T')],'R dan S','completed P,Q unlock R,S only')
table(64,'Empat rencana tugas',['Kode','Urutan'],[['P','P, R, Q, S'],['Q','Q, P, R, S'],['R','P, Q, S, R'],['S','R, P, Q, S']],'Q','P,Q before R,S last')
table(67,'Keadaan kartu',['Kartu','Angka','Gambar'],[['P','Ada','Ada'],['Q','Belum','Ada'],['R','Ada','Belum']],'angka kartu Q dan gambar kartu R','only two missing cells')
table(70,'Pilihan jadwal (menit mulai–selesai)',['Kode','P','Q','R'],[['P','0–6','0–7','6–11'],['Q','0–6','2–9','7–12'],['R','0–6','0–7','7–12'],['S','0–6','0–7','10–15']],'R','R start>=6,7 and end<15')
tree(73,'Pohon tugas proyek','Kartu pameran',[('Isi',['Tentukan\ntokoh','Tulis\nkalimat']),('Gambar',['Pilih\nbentuk','Gambar\ntokoh']),('Pemeriksaan',['Cek\nkalimat','Cek\ngambar'])],'enam tugas','3 branches 2 leaves each')
table(76,'Pilihan pembagian baris',['Kode','Orang 1: atas','Orang 2: bawah'],[['P','3 bintang','3 bulatan'],['Q','2 bintang','4 bulatan'],['R','3 bulatan','3 bintang'],['S','3 bintang','3 segitiga']],'P','both exact')
table(79,'Catatan hasil dari tim',['Tim','Judul','Gambar'],[['A','2','0'],['B','0','2'],['C','0','1']],'masih kurang satu gambar','2 titles and 3 images; need 2 and4')
table(81,'Durasi tiga tugas mandiri',['Tugas','Menit'],[['P','4'],['Q','7'],['R','3']],'P dan R oleh orang pertama; Q oleh orang kedua','4+3=7 vs7; min makespan7')
table(84,'Daftar empat rencana',['Kode','Tugas yang ditulis'],[['P','Judul, judul, bentuk, penanda'],['Q','Judul, kalimat, bentuk, penanda'],['R','Judul, kalimat, bentuk'],['S','Kalimat, bentuk, bentuk, penanda']],'Q','exact required set once')
dependency(87,'Empat tugas dan arah prasyarat',[('P',(30,85,230,190),'P'),('Q',(30,270,230,375),'Q'),('R',(465,175,665,285),'R'),('S',(905,175,1145,285),'S')],[('P','R'),('Q','R'),('R','S')],'S','S depends transitively all remaining')
table(90,'Kartu yang masih dibutuhkan',['Paket','Bintang kurang','Kotak kurang'],[['A','1','2'],['B','2','1']],'Paket B saja','stock2 stars1 square fits B only')
im,d=base(1180,550,'Daftar tugas dan pelaksana')
rect(d,(25,78,565,528));rect(d,(615,78,1155,528));tx(d,295,110,'Empat tugas wajib',25);tx(d,885,110,'Rencana pembagian',25)
for i,t in enumerate(['Menyiapkan kartu','Menulis kode','Menata kartu','Memeriksa kecocokan']):tx(d,295,185+i*95,t,24)
for i,t in enumerate(['Nia — Menyiapkan kartu','Raka — Menulis kode','Dito — Menata kartu']):tx(d,885,185+i*110,t,22)
save(93,im,'memeriksa kecocokan','check not assigned')
dependency(97,'Prasyarat lima tugas',[('P',(30,85,225,191),'P'),('Q',(30,240,225,346),'Q'),('R',(430,315,650,421),'R'),('S',(430,110,650,216),'S'),('T',(920,215,1145,321),'T')],[('P','S'),('Q','S'),('R','T'),('S','T')],'Q','P,R done; Q independent; S waits Q; T waits S')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'ko1-03.txt').read_text().splitlines()if '[GAMBAR:1]'in x}-{31}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'99','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original fictional task trees, dependency charts, task checklists and allocation; retained #31.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
