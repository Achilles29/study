"""Original SD1 paper-only input, rule, output and state diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-102';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/06-mesin-mengikuti-aturan';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'ko1-06.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-koding-mesin-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():
  if p.read_bytes()!=data and n in {3,11}:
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
def compare(n,title,rows,ans,desc):
 cols=max(len(seq)for _,seq in rows);w=1160;h=100+len(rows)*132;im,d=base(w,h,title);gap=(w-215)/cols
 for i in range(cols):tx(d,195+(i+.5)*gap,78,str(i+1),22)
 for j,(lab,seq)in enumerate(rows):
  y=92+j*132;tx(d,94,y+53,lab,23)
  for i,k in enumerate(seq):
   x=195+i*gap;rect(d,(x,y,x+gap-12,y+107));shape(d,x+(gap-12)/2,y+53,k,35)
 save(n,im,ans,desc)
def arrow(d,x,y,X,Y):
 line(d,[(x,y),(X,Y)],ink,4);ang=math.atan2(Y-y,X-x);d.polygon([(X,Y),(X-15*math.cos(ang-.5),Y-15*math.sin(ang-.5)),(X-15*math.cos(ang+.5),Y-15*math.sin(ang+.5))],fill=ink)
def chain(n,title,values,ans,desc):
 w=1200;h=335;im,d=base(w,h,title);gap=(w-50)/len(values)
 for i,(lab,val)in enumerate(values):
  x=25+i*gap;X=x+gap-42;cx=(x+X)/2;rect(d,(x,120,X,285),'#dceaf3' if 'aturan' in lab.lower() or lab in ['P','Q']else pale);tx(d,cx,94,lab,23)
  if val in ['c','q','s','t']:shape(d,cx,204,val,44)
  else:tx(d,cx,204,val,34 if len(str(val))<5 else 25)
  if i<len(values)-1:arrow(d,X+2,205,x+gap-3,205)
 save(n,im,ans,desc)
chain(3,'Model mesin kertas',[('Masukan','2'),('Aturan','Tidak ditampilkan'),('Hasil','Q')],'kartu huruf Q','input2, output Q')
table(7,'Daftar fungsi mesin gambar',['Bentuk masukan','Huruf hasil'],[['Lingkaran','P'],['Segitiga','Q'],['Kotak','R'],['Bintang','S']],'huruf R','square R')
im,d=base(700,350,'Papan hitung: nilai sebelum kartu');rect(d,(140,95,560,320));tx(d,350,207,'4',80);save(11,im,'5','4+1')
im,d=base(1160,580,'Aturan dan pilihan kartu')
for i,(s,l)in enumerate([('c','A'),('s','B'),('q','C')]):
 x=30+i*375;rect(d,(x,80,x+350,260),'#dceaf3');shape(d,x+82,170,s,45);arrow(d,x+142,170,x+215,170);tx(d,x+278,170,l,40)
for i,(s,l)in enumerate(zip('csq','PQR')):
 x=30+i*375;rect(d,(x,310,x+350,548));shape(d,x+175,408,s,54);tx(d,x+175,510,'Kartu '+l,25)
save(15,im,'kartu Q','star Q yields B')
chain(20,'Tiga bagian model',[('1. Masukan','3'),('2. Aturan','Tambah 1'),('3. Hasil','4')],'2','rule box2')
im,d=base(700,380,'Isi papan sebelum kartu KOSONG');rect(d,(100,92,600,345))
for x in [230,350,470]:d.ellipse((x-22,180,x+22,224),fill=ink)
save(25,im,'nol','3 cleared to0')
table(32,'Dua model',['Model','Aturan'],[['P','Tambah 1 pada angka'],['Q','Tambah 2 pada angka']],'4, 5','3+1 and3+2')
table(35,'Perubahan huruf menjadi bentuk',['Masukan','Keluaran'],[['A','Kotak'],['B','Lingkaran'],['C','Bintang']],'kotak, bintang, lingkaran','A C B')
im,d=base(1160,570,'Aturan tanda dan empat kartu')
rect(d,(30,75,1130,244),'#dceaf3')
for i,(s,l)in enumerate([('q','Titik'),('c','Garis')]):
 cx=260+i*570;shape(d,cx,162,s,42);arrow(d,cx+62,162,cx+155,162);tx(d,cx+226,162,l,30)
for i,(s,l)in enumerate(zip('qqcq','PQRS')):
 x=26+i*280;rect(d,(x,300,x+256,540));shape(d,x+128,410,s,54);tx(d,x+128,506,'Kartu '+l,24)
save(38,im,'kartu R','R circle gives line others square dot')
table(41,'Catatan dua percobaan',['Uji','Masukan','Keluaran'],[[1,'A','Bintang'],[2,'B','Lingkaran']],'keluaran C belum diketahui','no C evidence')
compare(44,'Empat bentuk masuk',[('Kartu','cq tq'.replace(' ',''))],'dua kartu','square positions2,4')
chain(47,'Dua model yang terhubung',[('Masukan','2'),('P','Tambah 1'),('Q','Gandakan'),('Hasil','?')],'6','2->3->6')
chain(50,'Nilai awal dan urutan kartu',[('Awal','2'),('Kartu 1','+1'),('Kartu 2','+1'),('Kartu 3','−1')],'3','2+1+1-1')
table(53,'Aturan tanda',['Aturan','Angka 1–3','Angka 4–6'],[['P','Nol tanda','Satu tanda'],['Q','Satu tanda','Dua tanda']],'satu dan dua','4 P1 Q2')
table(56,'Nilai kedua papan',['Papan','Nilai sebelum kartu'],[['P',1],['Q',4]],'3 dan 6','1+2,4+2')
def shape_numbers(n,title,spec,ans,desc):
 w=1160;im,d=base(w,390,title);gap=(w-45)/len(spec)
 for i,(lab,k,num)in enumerate(spec):
  x=25+i*gap;cx=x+(gap-14)/2;rect(d,(x,86,x+gap-14,362));shape(d,cx,182,k,47);tx(d,cx,265,num,30);tx(d,cx,331,lab,24)
 save(n,im,ans,desc)
shape_numbers(59,'Empat kartu masukan',[('P','c',2),('Q','q',1),('R','s',3),('S','t',2)],'dua kartu','2 at P and S')
table(63,'Empat masukan pada dua model',['Masukan','Hasil P','Hasil Q'],[[1,'A','A'],[2,'B','B'],[3,'A','B'],[4,'B','B']],'angka 3','only3 difference')
table(66,'Hubungan bentuk dan label',['Bentuk','Label'],[['Lingkaran','P'],['Kotak','Q'],['Segitiga','Q'],['Bintang','R']],'kotak dan segitiga','only Q square, triangle')
table(69,'Catatan nilai papan',['Langkah','Perintah','Nilai tercatat'],[[0,'Awal',1],[1,'Tambah 2',3],[2,'Tambah 1',5],[3,'Kurang 1',4],[4,'Tambah 2',6]],'langkah 2','3+1 not5')
table(72,'Dua nilai awal',['Papan','Nilai awal'],[['P',2],['Q',4]],'P=1, Q=1','A then B sets both1')
table(75,'Aturan dua model',['Model 1: Bentuk','Huruf','Model 2: Huruf','Jumlah titik'],[['Bintang','A','A','1'],['Kotak','B','B','2'],['Lingkaran','C','C','0']],'tiga titik','star A1, square B2')
compare(78,'Lima kartu dari kiri ke kanan',[('Masukan','AAABA')],'1','2->3->4->4->0->1')
table(81,'Empat rancangan',['Rancangan','Angka 1','Angka 2','Angka 3','Angka 4'],[['P','Bintang','Lingkaran','Bintang','Lingkaran'],['Q','Lingkaran','Bintang','Lingkaran','Bintang'],['R','Lingkaran','Bintang','Bintang','Lingkaran'],['S','Lingkaran','Lingkaran','Lingkaran','Bintang']],'rancangan Q','only Q c s c s')
table(84,'Empat kartu',['Kartu','Bentuk','Angka'],[['P','Lingkaran',1],['Q','Kotak',1],['R','Lingkaran','Belum terlihat'],['S','Lingkaran',2]],'kartu R','unknown number for circle')
shape_numbers(87,'Empat kartu masukan',[('P','s',1),('Q','q',2),('R','s',3),('S','q',2)],'P dan R','two stars diff nums')
table(90,'Aturan dua papan terhubung',['Masukan P','Hasil P','Masukan Q','Hasil Q'],[[1,2,1,2],[2,3,2,5],[3,1,3,4]],'4','2 to3,3 to4')
table(93,'Catatan tiga langkah',['Langkah','Kartu','Nilai sebelum','Nilai sesudah'],[[1,'A',2,4],[2,'Tertutup',4,3],[3,'C',3,3]],'B','4 to3 only B')
table(96,'Tujuan: dua lingkaran dan satu bintang',['Karya','Lingkaran','Bintang','Jumlah simbol'],[['P',2,1,3],['Q',3,0,3],['R',1,1,2],['S',2,2,4]],'karya Q','Q count3 but wrong types')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'ko1-06.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'102','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original fictional paper models, input/rule/output, state and result tables; no prior image.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
