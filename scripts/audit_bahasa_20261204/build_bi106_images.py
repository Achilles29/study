"""Original SD2 illustrative choices and fictional communication notes."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-106';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/02-berbicara-sopan-dan-bertanya-untuk-klarifikasi';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'bi2-02.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-bindo-klarifikasi-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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
im,d=base(1100,400,'Dua meja yang mungkin dimaksud')
for i,(k,lab)in enumerate([('c','Meja bundar'),('q','Meja persegi')]):
 cx=275+i*550;rect(d,(cx-225,80,cx+225,378));shape(d,cx,210,k,85);tx(d,cx,340,lab,29)
save(5,im,'“Bu, di meja bundar atau meja persegi?”','two distinct tabletop shapes')
im,d=base(980,370,'Dua tempat duduk dalam gambar')
for i,(lab,col)in enumerate([('Adik', '#dceaf3'),('Kosong',pale)]):
 x=90+i*430;rect(d,(x,100,x+350,310),col);tx(d,x+175,205,lab,38)
save(6,im,'“Boleh aku duduk di sini?”','one occupied named Adik one empty')
table(10,'Usul permainan dari kelompok',['Usul','Permainan'],[[1,'Tebak gambar'],[2,'Menyusun kartu']],'“Bagaimana kalau kita mencoba congklak?”','two existing suggestions, propose new respectfully')
im,d=base(1160,370,'Kartu di antara dua baki')
rect(d,(55,105,370,322),'#dceaf3');tx(d,212,213,'Baki P',34);rect(d,(790,105,1105,322),'#dceaf3');tx(d,947,213,'Baki Q',34)
rect(d,(475,145,685,285));shape(d,580,214,'s',43);save(32,im,'“Maksudnya baki P atau baki Q?”','two trays equidistant from card')
im,d=base(1120,430,'Kedua kartu sama ukuran')
for j,(cl,lab)in enumerate([(red,'Merah'),(yellow,'Kuning')]):
 cx=280+j*560;d.rectangle((cx-150,100,cx+150,350),fill=cl,outline=ink,width=3);tx(d,cx,225,lab,38,ink)
save(34,im,'“Kedua kartunya sama besar. Yang merah atau kuning?”','two equal 300x250 cards')
im,d=base(1100,470,'Dua gambar rancangan lemari')
for j,lab in enumerate('PQ'):
 x=75+j*540;rect(d,(x,82,x+410,445));tx(d,x+205,113,'Lemari '+lab,28)
 for i,t in enumerate(['Rak atas','Rak tengah','Rak bawah']):
  y=151+i*94;rect(d,(x+27,y,x+383,y+80),'#dceaf3'if i==0 else pale);tx(d,x+205,y+40,t,25)
save(38,im,'“Rak atas di lemari P atau Q, Bu?”','two top shelves in fictional drawing')
table(40,'Pengumuman latihan rekaan',['Bagian','Keterangan'],[['Kegiatan','Membaca cerita'],['Hari','Jumat'],['Jam','09.00'],['Tempat','Belum tertulis']],'“Bu, di mana latihan akan diadakan?”','only location missing')
im,d=base(1160,480,'Dua poster bertema taman')
for j,(title,sub)in enumerate([('Taman Pelangi','Poster 1'),('Taman Bintang','Poster 2')]):
 x=35+j*550;rect(d,(x,85,x+535,445));tx(d,x+267,125,sub,25);tx(d,x+267,185,title,32)
 for i,k in enumerate('cst'):shape(d,x+145+i*120,308,k,42)
save(49,im,'judul poster yang dimaksud','different titles same theme')
table(54,'Dua tugas kartu',['Tugas','Kegiatan'],[['P','Menyalin judul'],['Q','Mencocokkan bentuk']],'“Bu, tugas P atau Q yang harus saya kerjakan lebih dahulu?”','priority unspecified')
table(60,'Aturan permainan kertas',['Bagian','Aturan'],[['Jumlah pemain','Dua'],['Bermain','Bergiliran'],['Pemain pertama','Belum ditentukan']],'“Bagaimana kalau kita undi siapa yang mulai?”','start not specified')
im,d=base(1160,500,'Tiga kartu tertutup sebagian')
for j,(lab,size,shown)in enumerate([('A',150,'Lingkaran'),('B',150,'Belum terlihat'),('C',220,'Belum terlihat')]):
 cx=205+j*375;rect(d,(cx-165,85,cx+165,464));tx(d,cx,126,lab,28)
 d.rectangle((cx-size/2,250-size/2,cx+size/2,250+size/2),fill=blue if lab=='A'else '#c6cdd3',outline=ink,width=3)
 if lab=='A':shape(d,cx,250,'c',35)
 else:tx(d,cx,250,'?',40)
 tx(d,cx,401,('Kecil'if size==150 else 'Besar')+'\n'+shown,20)
save(64,im,'“Apakah kartu B bergambar bintang?”','A small circle B small unknown C large unknown')
table(68,'Kartu informasi latihan',['Bagian','Keterangan'],[['Hari','Rabu'],['Jam mulai','Tertutup'],['Judul bacaan','Tertutup']],'“Latihannya mulai pukul berapa, dan judul bacaan apa yang dipakai?”','two missing fields')
table(72,'Tiga pesan sesuai urutan',['Pesan','Isi'],[[1,'Membaca Rabu, 09.00, ruang A'],[2,'Ubah ruang menjadi B'],[3,'Ubah hari menjadi Kamis; jam tetap']],'“Kita membaca Kamis pukul sembilan di ruang B.”','latest Thu 09 B',widths=[1,3])
table(73,'Petunjuk dua teman',['Tokoh','Isi pesan'],[['Raka','Bintang bukan di kotak P'],['Sari','Bintang bukan di kotak R']],'“Jadi, bintangnya di kotak Q, benar?”','Q sole remaining')
table(79,'Rancangan undangan',['Bagian','Isi'],[['Acara','Baca cerita'],['Hari','Selasa'],['Jam mulai','Belum tertulis'],['Tempat','Belum tertulis']],'“Bu, pukul berapa kegiatan dimulai, dan di mana tempatnya?”','two missing invitation fields')
table(86,'Perubahan jadwal rekaan',['Kegiatan','Jadwal awal','Jadwal terbaru'],[['Membaca','08.00','08.00'],['Menggambar','09.00','10.00'],['Bermain','10.00','09.00']],'“Ada perubahan: bermain pukul sembilan, menggambar pukul sepuluh. Membaca tetap pukul delapan.”','swap9/10, preserve8')
table(92,'Pengumuman kegiatan baca cerita',['Bagian','Keterangan'],[['Acara','Membaca cerita'],['Mulai','09.00'],['Kartu harus siap','15 menit sebelum mulai']],'“Bu, berarti kartu harus siap pukul 08.45, lima belas menit sebelum pukul sembilan, benar?”','08.45 deadline')
table(96,'Daftar pilihan poster rekaan',['Kartu','Tema cerita'],[['P','Hewan'],['Q','Tumbuhan']],'“Pada daftar, P untuk cerita hewan dan Q untuk cerita tumbuhan. Maksudmu memilih Q?”','Q plant theme')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'bi2-02.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'106','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original fictional classroom visual choices and announcement notes, no real maps, people or identifying data.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
