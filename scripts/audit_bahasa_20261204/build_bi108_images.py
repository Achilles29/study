"""Original SD2 fictional instruction cards and schedule evidence."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-108';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/04-memahami-petunjuk-dan-informasi-sehari-hari';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'bi2-04.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-bindo-petunjuk-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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
def compare(n,title,rows,ans,desc):
 cols=max(len(seq)for _,seq in rows);w=1160;h=100+len(rows)*132;im,d=base(w,h,title);gap=(w-215)/cols
 for i in range(cols):tx(d,195+(i+.5)*gap,78,str(i+1),22)
 for j,(lab,seq)in enumerate(rows):
  y=92+j*132;tx(d,94,y+53,lab,23)
  for i,k in enumerate(seq):
   x=195+i*gap;rect(d,(x,y,x+gap-12,y+107));shape(d,x+(gap-12)/2,y+53,k,35)
 save(n,im,ans,desc)
im,d=base(1100,430,'Kartu tugas gambar');rect(d,(55,82,1045,402));d.ellipse((495,106,605,216),outline=ink,width=3);tx(d,550,321,'Warnai lingkaran dengan merah.',36);save(1,im,'warnai','literal imperative verb')
im,d=base(1100,365,'Dua wadah rekaan')
for i,lab in enumerate(['PITA','PENSIL']):
 x=70+i*540;rect(d,(x,105,x+430,328),'#dceaf3');tx(d,x+215,214,lab,39)
save(2,im,'pita','label PITA')
table(7,'Jadwal pojok baca',['Jam mulai','Kegiatan'],[['08.00','Menyusun kartu'],['09.00','Membaca cerita'],['10.00','Menggambar'],['11.00','Bernyanyi']],'membaca cerita','09 reading')
im,d=base(1080,400,'Papan pemberitahuan rekaan');rect(d,(75,85,1005,370),'#fff4d7');tx(d,540,218,'Lantai masih basah.\nTunggu arahan orang dewasa.',36);save(13,im,'lantai basah dan tunggu arahan orang dewasa','safe wording no walking across wet floor')
table(14,'Daftar persiapan kartu',['Urutan','Benda'],[[1,'Kertas'],[2,'Pensil'],[3,'Penggaris']],'penggaris','listed ruler only')
im,d=base(1120,360,'Empat pilihan kartu')
for i,(lab,k)in enumerate(zip('PQRS','csqt')):
 x=25+i*270;rect(d,(x,85,x+250,328));shape(d,x+125,180,k,52);tx(d,x+125,291,'Kartu '+lab,27)
save(16,im,'kartu Q','Q star')
table(18,'Pengumuman persiapan',['Hari','Benda yang disiapkan'],[['Senin','Kartu angka'],['Selasa','Buku cerita dan pensil'],['Rabu','Pita']],'pensil','Tuesday book and pencil')
im,d=base(1120,370,'Lembar latihan rekaan')
for i,lab in enumerate('PQRS'):
 x=28+i*275;rect(d,(x,165,x+250,335));tx(d,x+125,250,lab,43)
# Arrow points at Q without answer text.
x=28+275+125;line(d,[(x,85),(x,151)],ink,5);d.polygon([(x,165),(x-13,140),(x+13,140)],fill=ink)
save(21,im,'bagian Q','arrow Q')
im,d=base(1160,450,'Empat pilihan bentuk dan ukuran')
for i,(lab,k,r,size)in enumerate([('P','q',58,'Besar'),('Q','t',34,'Kecil'),('R','q',34,'Kecil'),('S','c',58,'Besar')]):
 x=20+i*285;cx=x+132;rect(d,(x,84,x+265,423));shape(d,cx,213,k,r);tx(d,cx,325,size,25);tx(d,cx,388,'Kartu '+lab,27)
save(27,im,'kartu R','only small square R')
table(30,'Undangan rekaan',['Bagian','Isi'],[['Kegiatan','Membaca bersama'],['Hari','Selasa'],['Jam','09.00'],['Tempat','Ruang cerita']],'ruang cerita','place field')
table(31,'Daftar langkah persiapan',['Langkah','Kegiatan','Status'],[[1,'Menyiapkan lembar','Selesai'],[2,'Memilih dua bentuk','Belum'],[3,'Menulis judul','Belum'],[4,'Memeriksa hasil','Belum']],'memilih dua bentuk','first unfinished step2')
im,d=base(1160,445,'Empat kartu gambar')
for i,(lab,k)in enumerate(zip('PQRS',['c','s','q',None])):
 x=25+i*280;cx=x+130;rect(d,(x,85,x+260,413));tx(d,cx,120,'Kartu '+lab,26);rect(d,(x+30,163,x+230,347),'#ffffff')
 if k:shape(d,cx,255,k,51)
save(36,im,'kartu S','S empty drawing field')
table(46,'Dua jadwal kelompok',['Kelompok','Jadwal awal','Jadwal terbaru'],[['A','Senin','Senin'],['B','Selasa','Rabu']],'Rabu','B updated Rabu')
im,d=base(1100,365,'Label dua wadah rekaan')
for i,(lab,t)in enumerate([('P','PENSIL'),('Q','PENGHAPUS')]):
 x=65+i*540;rect(d,(x,85,x+460,335));tx(d,x+230,140,'Wadah '+lab,29);rect(d,(x+55,190,x+405,300),'#dceaf3');tx(d,x+230,245,t,35)
save(51,im,'wadah Q','Q eraser label')
table(61,'Empat langkah kartu pajangan',['Langkah','Kegiatan'],[[1,'Siapkan lembar'],[2,'Tulis judul'],[3,'Tambahkan gambar'],[4,'Periksa hasil']],'Tia menambahkan gambar; Riko menulis judul lalu menambahkan gambar','Tia step3 Riko2,3')
im,d=base(1160,450,'Persediaan kartu untuk pasangan')
for j,(Label,N)in enumerate([('Kartu judul',2),('Kartu gambar',5)]):
 y=85+j*167;tx(d,130,y+70,Label,24)
 for i in range(N):
  x=270+i*166;rect(d,(x,y,x+145,y+140))
  if j==0:tx(d,x+72,y+65,'Judul',22)
  else:shape(d,x+72,y+70,'s',35)
save(67,im,'dua pasangan dapat memperoleh kedua kartu; satu pasangan belum mendapat kartu judul','2 title 5 picture for3 pairs')
im,d=base(1160,365,'Tiga petak pada papan kertas')
for i,k in enumerate('PQR'):
 x=70+i*390;rect(d,(x,94,x+240,298),'#dceaf3'if k=='R'else pale);tx(d,x+120,130,k,29)
 if k=='R':shape(d,x+120,222,'s',45)
 if i<2:
  line(d,[(x+240,196),(x+360,196)],ink,4);d.polygon([(x+360,196),(x+343,188),(x+343,204)],fill=ink)
save(70,im,'R ke Q, lalu Q ke P','paper row P Q R end R, reverse via Q')
table(79,'Tiga tahap tugas',['Langkah','Kegiatan'],[[1,'Siapkan lembar'],[2,'Tulis judul'],[3,'Cocokkan gambar']],'P perlu menulis judul terlebih dahulu; Q dapat lanjut mencocokkan gambar','P next2, Q next3')
table(82,'Catatan pilihan kegiatan rekaan',['Peserta','Membaca','Menggambar'],[['A','Ya','Tidak'],['B','Ya','Ya'],['C','Tidak','Ya'],['D','Ya','Tidak'],['E','Ya','Ya'],['F','Tidak','Tidak']],'B dan E','both yes B E')
table(91,'Dua catatan karya rekaan',['Karya','Isi awal','Perubahan tercatat'],[['P','Judul','Gambar ditambahkan'],['Q','Judul dan gambar','Judul dihapus']],'P lengkap, Q belum lengkap','P gains image; Q loses title')
im,d=base(1160,375,'Empat petak dari kiri halaman')
for i in range(4):
 x=22+i*285;rect(d,(x,95,x+265,300));tx(d,x+132,139,'Petak '+str(i+1),24);tx(d,x+132,226,'?',48)
tx(d,105,342,'Kiri halaman',22);tx(d,1055,342,'Kanan halaman',22)
save(92,im,'Sela, Nisa, Rafi, Dito','four slots page-left diagram')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'bi2-04.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'108','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original fictional instruction and schedule cards, labels, shapes and paper puzzle models; no actual access or machinery.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
