"""Original SD1 paper-card comparison figures; no actual software or machine control."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-101';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/05-kesalahan-dan-perbaikan';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'ko1-05.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-koding-perbaikan-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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
compare(3,'Pesanan dan hasil',[('Pesanan','ctqs'),('Hasil','ccqs')],'posisi 2','target triangle; actual circle at2')
table(7,'Isi paket',['Bentuk','Target','Hasil'],[['Lingkaran',2,2],['Kotak',2,1],['Segitiga',1,1],['Bintang',1,1]],'kotak','only square deficit')
compare(11,'Susunan kartu hasil',[('Hasil','BCA')],'A dan C','B left; C middle; A right')
im,d=base(1120,390,'Empat kartu hasil');gap=270
for i,(k,dot) in enumerate([('c',1),('q',1),('c',1),('q',0)]):
 x=25+i*gap;cx=x+125;rect(d,(x,80,x+250,365));shape(d,cx,181,k,55)
 if dot:d.ellipse((cx-10,258,cx+10,278),fill=ink)
 tx(d,cx,335,'PQRS'[i],28)
save(15,im,'Q','square Q incorrectly dotted')
compare(20,'Dua baris simbol',[('Target','cqst'),('Hasil','ctsq')],'dua posisi','mismatch2,4')
table(25,'Daftar isi kartu pajangan',['Bagian','Status'],[['Judul','Ada'],['Nomor','Ada'],['Gambar','Belum ada'],['Tepi hias','Ada']],'gambar','picture absent')
compare(32,'Target dan hasil salinan',[('Target','cqst'),('Hasil','csqt')],'tukar posisi 2 dan 3 pada hasil','swap2,3')
table(35,'Empat catatan pengujian',['Baris','Target','Hasil'],[['P','B','B'],['Q','A','B'],['R','A','A'],['S','B','A']],'Q','first mismatch Q')
im,d=base(1120,420,'Dua kelompok kartu')
for j,(lab,seq,nums)in enumerate([('P','cc',[1,2]),('Q','qc',[3,4])]):
 x=30+j*550;rect(d,(x,85,x+510,390),'#dceaf3');tx(d,x+255,115,'Kelompok '+lab,27)
 for i,(k,num)in enumerate(zip(seq,nums)):
  X=x+35+i*235;rect(d,(X,155,X+205,359));shape(d,X+102,235,k,54);tx(d,X+102,330,num,27)
save(38,im,'kartu 4','circle card4 in Q')
table(41,'Isi empat kartu',['Kartu','Huruf','Angka','Bentuk'],[['P','A',1,'Kotak'],['Q','B',2,'Bintang'],['R','C','Belum ada','Lingkaran'],['S','D',4,'Segitiga']],'R','missing number')
table(44,'Catatan perubahan angka',['Kartu','Nilai awal','Hasil tercatat'],[['A',1,3],['B',3,4]],'B','3+2=5 not4')
compare(47,'Kelompok yang disalin',[('Target','cqs'),('P','cqs'),('Q','cqt')],'kelompok Q','third shape Q mismatch')
table(50,'Perbandingan kartu',['Kartu','Target angka','Hasil angka','Target bentuk','Hasil bentuk'],[['A',1,1,'Lingkaran','Lingkaran'],['B',2,3,'Kotak','Kotak'],['C',3,3,'Segitiga','Segitiga'],['D',4,4,'Bintang','Lingkaran']],'angka B menjadi 2 dan bentuk D menjadi bintang','B number D shape')
table(53,'Catatan pemilahan angka',['Baris','Angka','Hasil'],[['P',1,'P'],['Q',2,'P'],['R',3,'P'],['S',4,'Q']],'R','3 should Q')
compare(56,'Isi kedua kelompok',[('P','ccq'),('Q','cq')],'satu lingkaran pada Q','Q missing circle')
table(59,'Dua catatan uji',['Percobaan','Masukan','Target','Hasil'],[['1','A','P','P'],['2','A','P','Q']],'percobaan kedua tidak sesuai target; perlu diketahui penyebab perbedaan','same input, different output')
compare(63,'Pola target dan hasil',[('Target','cq sccq'.replace(' ','')),('Hasil','cqs csq'.replace(' ',''))],'ke-5 menjadi lingkaran','target c q s c c q actual c q s c s q')
table(66,'Catatan petunjuk dan pelaksanaan',['Langkah','Target','Salinan','Hasil'],[[1,'Tambah kotak','Tambah kotak','Kotak'],[2,'Tambah titik','Tambah garis','Garis'],[3,'Tambah bintang','Tambah bintang','Bintang'],[4,'Tambah lingkaran','Tambah lingkaran','Lingkaran']],'langkah 2','source mismatch at step2')
table(69,'Empat kombinasi kartu',['Bentuk','Pola','Hasil uji'],[['Lingkaran','Titik','Terima'],['Lingkaran','Polos','Tolak'],['Kotak','Titik','Terima'],['Kotak','Polos','Belum diuji']],'kotak polos','missing test')
table(72,'Uji aturan angka',['Angka','Target','Hasil salinan'],[[i,'Tanda'if i%2==0 else 'Tanpa tanda','Tanda'if i in (2,4) else 'Tanpa tanda']for i in range(1,7)],'6','only6 mismatch')
im,d=base(1120,385,'Empat kartu hasil');gap=270
for i,(lab,k) in enumerate(zip('ABAB','cqqq')):
 x=25+i*gap;cx=x+125;rect(d,(x,82,x+250,362));tx(d,cx,130,lab,37);shape(d,cx,229,k,50);tx(d,cx,333,i+1,24)
save(75,im,'ganti bentuk di bawah kartu ke-3 menjadi lingkaran','ABAB; c q q q')
table(78,'Jejak papan angka',['Langkah','Perintah','Nilai tercatat sesudahnya'],[[0,'Awal',1],[1,'Tambah 2',3],[2,'Tambah 1',4],[3,'Kurangi 2',3],[4,'Tambah 1',4]],'langkah 3','first mismatch 4-2=2 not3')
compare(81,'Hasil awal dan calon revisi',[('Awal','ssqs'),('P','sqqq'),('Q','sqqs'),('R','qqqs'),('S','ssqq')],'Q','Q only target and one edit')
table(84,'Empat hasil uji',['Baris','Angka','Target','Hasil'],[['P',1,'P','P'],['Q',2,'P','P'],['R',3,'Q','P'],['S',4,'Q','Q']],'belum; baris R berbeda dari target','R only mismatch')
table(87,'Dua aturan: bintang → L; bergaris → M',['Kartu','Bentuk','Pola'],[['P','Bintang','Garis'],['Q','Bintang','Polos'],['R','Kotak','Garis'],['S','Kotak','Polos']],'P','both true only P')
compare(90,'Isi paket: target dan hasil',[('P target','csq'),('P hasil','cq'),('Q target','qcs'),('Q hasil','qcss')],'satu bintang dari Q ke P','P missing star, Q extra star')
compare(93,'Hasil awal dan pilihan sesudah ditukar',[('Awal','1432'),('P','4132'),('Q','1342'),('R','1234'),('S','1423')],'R','swap positions2,4')
table(96,'Catatan sebelum dan setelah revisi',['Baris','Angka','Target','Sebelum','Sesudah'],[['P',1,'A','B','A'],['Q',2,'A','A','A'],['R',3,'B','A','B'],['S',4,'B','A','A']],'S','S still mismatch')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'ko1-05.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'101','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original paper-card comparison, fictional checklists and arithmetic traces; #63 replaced to remove answer shown in image.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
