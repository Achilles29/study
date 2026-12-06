"""Original fictional classroom privacy-literacy cards and consent checklists with no actual personal information."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-104';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/08-privasi-dan-penggunaan-aman';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'ko1-08.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-koding-privasi-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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
im,d=base(1160,420,'Empat kartu jenis informasi')
for i,(lab,txt)in enumerate([('P',''),('Q','Jenis data:\nNama lengkap'),('R','Jenis data:\nAlamat rumah'),('S','Jenis data:\nNomor telepon')]):
 x=25+i*280;cx=x+130;rect(d,(x,88,x+260,392));tx(d,cx,126,lab,28)
 if not txt:
  for j in range(4):
   X=cx-46+(j%2)*92;Y=204+(j//2)*64;d.ellipse((X-18,Y-18,X+18,Y+18),fill=blue)
 else:tx(d,cx,244,txt,25)
save(3,im,'kartu P','nonpersonal dots vs category labels only')
table(7,'Catatan izin karya',['Anggota','Persetujuan'],[['P','Setuju'],['Q','Setuju'],['R','Belum ditanya'],['S','Setuju']],'anggota R','only R pending')
table(11,'Empat rancangan pajangan',['Kartu','Isi yang direncanakan'],[['P','Judul, gambar bentuk, nama lengkap'],['Q','Judul, gambar bentuk'],['R','Gambar bentuk, alamat'],['S','Judul, gambar bentuk, nomor telepon']],'kartu Q','Q only title and shape',widths=[1,3])
table(15,'Batas izin karya rekaan',['Karya','Pembaca yang disetujui'],[['W','Kelompok kecil'],['X','Guru saja'],['Y','Seluruh kelas'],['Z','Belum ada izin']],'guru saja','X teacher only')
table(20,'Daftar bagian jawaban',['Bagian','Dibutuhkan untuk tugas?'],[['Nama bentuk','Ya'],['Jumlah','Ya'],['Nama pribadi','Tidak'],['Alamat','Tidak']],'dua','two yes')
table(25,'Rencana latihan di kelas',['Kegiatan','Status'],[['Mencocokkan kartu bentuk','Disetujui'],['Menggunakan layanan X','Belum diperiksa'],['Mendaftarkan akun Y','Belum diperiksa'],['Membagikan foto','Belum diperiksa']],'mencocokkan kartu bentuk','only approved paper exercise')
table(32,'Karya untuk pajangan',['Karya','Pembuat setuju','Guru memeriksa'],[['P','Ya','Ya'],['Q','Ya','Belum'],['R','Belum','Ya'],['S','Belum','Belum']],'karya P','P only both yes')
table(35,'Empat versi kartu',['Versi','Bagian yang disiapkan'],[['P','Judul, nama lengkap'],['Q','Judul, alamat'],['R','Judul saja'],['S','Judul, nomor telepon']],'versi R','R title only')
table(38,'Dua tujuan penggunaan karya',['Karya','Untuk belajar','Untuk pajangan umum'],[['P','Setuju','Setuju'],['Q','Setuju','Belum setuju'],['R','Belum setuju','Setuju'],['S','Belum setuju','Belum setuju']],'karya Q','learn yes public not yes')
table(41,'Rancangan poster',['Rancangan','Gambar bentuk','Jumlah','Kolom identitas'],[['P','Ada','Ada','Ada'],['Q','Ada','Ada','Tidak ada']],'rancangan Q','only Q no identity')
table(44,'Pembaca yang disetujui',['Kartu','Batas pembaca','Jumlah pembaca'],[['P','Satu guru',1],['Q','Dua guru',2],['R','Empat teman',4],['S','Seluruh kelas',20]],'kartu P','minimum 1')
table(47,'Izin kegiatan rekaan',['Kegiatan','Guru','Orang tua'],[['P','Setuju','Belum'],['Q','Belum','Setuju'],['R','Belum','Belum'],['S','Setuju','Setuju']],'kegiatan S','S both')
table(50,'Empat rancangan catatan tugas',['Catatan','Isi yang direncanakan'],[['P','Bentuk, angka, nama lengkap'],['Q','Bentuk, angka, alamat'],['R','Bentuk, angka'],['S','Bentuk, angka, nomor telepon']],'tiga catatan','P Q S extra personal type',widths=[1,3])
table(53,'Tujuan dan data rancangan',['Kegiatan','Tujuan','Informasi yang diminta'],[['P','Menyebut bentuk','Nama bentuk'],['Q','Menghitung titik','Jumlah titik'],['R','Menyebut warna','Warna dan alamat'],['S','Menulis judul','Judul cerita']],'kegiatan R','address unrelated')
table(56,'Persetujuan empat anggota',['Anggota','Izin pajangan'],[['P','Setuju'],['Q','Belum ditanya'],['R','Setuju'],['S','Belum menjawab']],'dua anggota','Q S pending')
table(59,'Dua cara membuat karya',['Kegiatan','Bahan','Status guru'],[['P','Kartu gambar kertas','Disetujui'],['Q','Rekaman suara','Belum diperiksa']],'gunakan kegiatan P yang sudah disetujui','P only approved')
table(63,'Dua pemeriksaan per karya',['Karya','Izin pembuat untuk kelas','Pemeriksaan guru'],[['P','Ya','Ya'],['Q','Ya','Belum'],['R','Ya','Ya'],['S','Belum','Ya']],'P dan R','both P R')
table(66,'Bagian empat rancangan kartu',['Kartu','Judul','Gambar','Data pribadi'],[['P','Ada','Ada','Tidak ada'],['Q','Ada','Ada','Kolom nama'],['R','Tidak ada','Ada','Tidak ada'],['S','Ada','Ada','Tidak ada']],'P dan S','P S only both and no data')
table(69,'Izin kegiatan kelas',['Kegiatan','Jenis','Guru','Orang tua'],[['P','Kertas','Setuju','Belum'],['Q','Kertas','Belum','Setuju'],['R','Digital','Setuju','Setuju'],['S','Digital','Setuju','Belum']],'P dan R','paper P; digital R both')
table(72,'Tiga karya belum semua siap',['Karya','Izin pembuat','Guru memeriksa'],[['P','Ya','Belum'],['Q','Ya','Ya'],['R','Belum','Belum']],'tiga','1+0+2 missing')
table(75,'Empat bagian pada rancangan',['Bagian','Status dalam rancangan'],[['Gambar','Ada'],['Judul','Ada'],['Alamat rumah','Ada kolom'],['Tanggal lahir','Ada kolom']],'dua bagian','two unnecessary data-category columns')
table(78,'Batas pembaca tiap karya',['Karya','Izin pembaca'],[['P','Seluruh kelas'],['Q','Seluruh kelas'],['R','Guru saja'],['S','Belum memberi izin']],'karya R','R teacher only')
im,d=base(1160,435,'Empat usul isi kartu')
for i,(lab,seq,extra)in enumerate([('P','c',False),('Q','cq',False),('R','ss',False),('S','ct',True)]):
 x=25+i*280;cx=x+130;rect(d,(x,85,x+260,405));tx(d,cx,118,'Usul '+lab,26)
 for j,k in enumerate(seq):
  X=cx if len(seq)==1 else cx-62+j*124;shape(d,X,217,k,42)
 tx(d,cx,347,'Kolom identitas'if extra else 'Tanpa data pribadi',21)
save(81,im,'usul Q','Q two distinct no personal column')
table(84,'Empat lembar tugas',['Lembar','Isi yang direncanakan'],[['P','Jawaban'],['Q','Jawaban, kolom nomor telepon'],['R','Jawaban'],['S','Jawaban, kolom alamat']],'Q dan S','Q S extra categories',widths=[1,3])
table(87,'Tiga syarat untuk pajangan',['Karya','Pembuat setuju','Guru memeriksa','Tanpa data pribadi'],[['P','Belum','Ya','Ya'],['Q','Ya','Ya','Tidak'],['R','Ya','Belum','Ya'],['S','Ya','Ya','Ya']],'karya R','R only teacher check absent')
table(90,'Rencana mencocokkan bentuk',['Pilihan','Bahan','Tiga bentuk?','Tanpa data pribadi?'],[['P','Kartu kertas','Ya','Ya'],['Q','Perangkat','Ya','Ya'],['R','Gambar kertas','Ya','Ya'],['S','Kertas','Ya','Tidak']],'P dan R','P R paper all criteria')
table(93,'Rancangan pajangan dan catatan terpisah',['Rancangan','Isi pajangan','Catatan guru'],[['P','Judul, dua bentuk, kolom identitas','Terpisah'],['Q','Judul, dua bentuk','Terpisah'],['R','Dua bentuk tanpa judul','Terpisah'],['S','Judul, dua bentuk, kolom alamat','Terpisah']],'rancangan Q','complete no personal fields',widths=[1,3,1.3])
table(96,'Tiga syarat kegiatan digital rekaan',['Kegiatan','Guru setuju','Orang tua setuju','Data dijelaskan'],[['P','Ya','Belum','Ya'],['Q','Belum','Ya','Ya'],['R','Ya','Ya','Ya'],['S','Ya','Ya','Belum jelas']],'kegiatan S','only both permissions, missing data clarity')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'ko1-08.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'104','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original fictional paper cards, data-category labels, consent and audience checklists; no real information about any individual.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
