"""Original fictional SD1 AI-literacy examples and paper assessment evidence. No real personal data."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-103';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/07-mengenali-ai';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'ko1-07.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-koding-ai-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():
  if p.read_bytes()!=data and n in {47,59}:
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
def shaped_labels(n,title,spec,ans,desc):
 w=1160;im,d=base(w,425,title);gap=(w-45)/len(spec)
 for i,(lab,k,txt)in enumerate(spec):
  x=25+i*gap;cx=x+(gap-14)/2;rect(d,(x,86,x+gap-14,398));shape(d,cx,180,k,47);tx(d,cx,279,txt,21);tx(d,cx,365,lab,24)
 save(n,im,ans,desc)
shaped_labels(3,'Dua contoh dan satu perkiraan baru',[('Contoh 1','c','Lingkaran'),('Contoh 2','s','Bintang'),('Gambar baru','t','Perkiraan: lingkaran')],'tidak, gambar baru segitiga tetapi perkiraan lingkaran','new triangle predicted circle')
shaped_labels(7,'Empat gambar contoh',[('1','c','Lingkaran'),('2','q','Kotak'),('3','c','Lingkaran'),('4','t','Segitiga')],'dua','circles1,3')
shaped_labels(11,'Gambar dan label perkiraan',[('P','c','Lingkaran'),('Q','t','Kotak'),('R','q','Kotak'),('S','s','Bintang')],'Q','Q triangle mislabeled square')
im,d=base(1160,440,'Dua kelompok gambar lingkaran')
for j,(lab,radii)in enumerate([('P',[45,45,45]),('Q',[30,50,70])]):
 x=30+j*550;rect(d,(x,85,x+520,412));tx(d,x+260,120,'Kelompok '+lab,27)
 for i,r in enumerate(radii):shape(d,x+90+i*170,266,'c',r)
save(15,im,'kelompok Q','P equal sizes Q 3 distinct')
table(20,'Empat catatan uji',['Catatan','Kecocokan'],[[1,'✓ Cocok'],[2,'✓ Cocok'],[3,'× Tidak cocok'],[4,'✓ Cocok']],'tiga','3 checkmarks')
shaped_labels(25,'Empat contoh dengan label',[('P','c','Bintang'),('Q','t','Lingkaran'),('R','q','Kotak'),('S','s','Segitiga')],'R','only R correct')
table(32,'Uji dua ukuran',['Ukuran','Jumlah gambar','Perkiraan cocok'],[['Kecil',3,1],['Besar',3,3]],'gambar besar','3>1')
table(35,'Koleksi contoh bentuk',['Bentuk','Ukuran kecil','Ukuran besar'],[['Lingkaran','Ada','Ada'],['Kotak','Ada','Ada'],['Segitiga','Ada','Belum ada'],['Bintang','Belum ada','Ada']],'segitiga','small yes large no')
table(38,'Empat hasil perkiraan',['Kartu','Label rujukan','Perkiraan'],[['P','Lingkaran','Lingkaran'],['Q','Kotak','Segitiga'],['R','Bintang','Bintang'],['S','Segitiga','Kotak']],'dua','Q S mismatch')
im,d=base(1160,440,'Dua gambar uji dari kotak yang sama')
for j,(lab,pred)in enumerate([('Gambar 1','Perkiraan: kotak'),('Gambar 2','Perkiraan: segitiga')]):
 x=30+j*550;rect(d,(x,80,x+520,414));tx(d,x+260,120,lab,27);shape(d,x+260,244,'q',82)
 if j==1:
  d.rectangle((x+262,150,x+363,335),fill='#dfe4e6',outline='#7d8790',width=2);tx(d,x+313,240,'Penutup',17)
 tx(d,x+260,378,pred,24)
save(41,im,'bagian bentuk yang terlihat','same square partial cover')
im,d=base(1120,440,'Dua gambar dengan ukuran sama')
for j,(co,lab,pred)in enumerate([(red,'Merah','Segitiga'),(blue,'Biru','Kotak')]):
 x=30+j*540;rect(d,(x,82,x+510,414));tx(d,x+255,120,lab,26);cx=x+255;cy=243;r=80;d.polygon([(cx,cy-r),(cx+r,cy+r),(cx-r,cy+r)],fill=co,outline=ink);tx(d,cx,376,'Perkiraan: '+pred,25)
save(44,im,'gambar merah cocok, gambar biru tidak cocok pada dua uji ini','same triangles, red true, blue false')
im,d=base(1160,620,'Contoh awal dan empat kartu baru')
rect(d,(25,76,1135,230),'#dceaf3')
tx(d,270,107,'Contoh kotak: hijau',24);tx(d,875,107,'Contoh lingkaran: biru',24)
for cx,col,sh in [(270,green,'q'),(875,blue,'c')]:
 if sh=='q':d.rectangle((cx-42,126,cx+42,210),fill=col,outline=ink,width=3)
 else:d.ellipse((cx-42,126,cx+42,210),fill=col,outline=ink,width=3)
for i,(lab,sh,col,cname)in enumerate([('P','q',green,'Hijau'),('Q','c',blue,'Biru'),('R','q',blue,'Biru'),('S','c',green,'Hijau')]):
 x=25+i*280;cx=x+130;rect(d,(x,280,x+260,590))
 if sh=='q':d.rectangle((cx-52,340,cx+52,444),fill=col,outline=ink,width=3)
 else:d.ellipse((cx-52,340,cx+52,444),fill=col,outline=ink,width=3)
 tx(d,cx,485,cname,24);tx(d,cx,550,'Kartu '+lab,26)
save(47,im,'kartu R','blue square not green')
table(50,'Empat hasil uji per model',['Model','Jumlah gambar','Cocok','Tidak cocok'],[['P',4,4,0],['Q',4,2,2]],'dua','4-2')
table(53,'Dua penataan gambar',['Kartu','Uji pertama','Uji kedua'],[['P','Cocok','Cocok'],['Q','Tidak cocok','Tidak cocok'],['R','Cocok','Cocok'],['S','Cocok','Tidak cocok']],'S','S differs')
table(56,'Uji pada enam bentuk',['Bentuk rujukan','Perkiraan'],[['Bintang','Bintang'],['Bintang','Kotak'],['Bintang','Bintang'],['Kotak','Kotak'],['Kotak','Kotak'],['Kotak','Kotak']],'tidak, satu dari tiga bintang diberi label kotak','one of3 stars fails')
table(59,'Riwayat dan usul judul rekaan',['Catatan lama','Usul judul'],[['Cerita laut','Petualangan Laut'],['Cerita laut','Ikan di Karang'],['—','Kapal Kecil di Laut'],['—','Bulan dan Bintang']],'Bulan dan Bintang','only space topic')
table(63,'Koleksi contoh bentuk dan warna',['Bentuk','Merah','Biru'],[['Lingkaran','Ada','Ada'],['Kotak','Ada','Ada'],['Segitiga','Ada','Belum ada']],'segitiga biru','only missing combo')
table(66,'Catatan empat gambar segitiga',['Baris','Ukuran','Warna','Perkiraan'],[['P','Kecil','Merah','Cocok'],['Q','Kecil','Biru','Tidak cocok'],['R','Besar','Merah','Cocok'],['S','Besar','Biru','Cocok']],'P dan Q','small fixed colors different')
table(69,'Empat tampilan bintang',['Baris','Ukuran','Latar','Perkiraan'],[['P','Kecil','Polos','Cocok'],['Q','Kecil','Garis','Tidak cocok'],['R','Besar','Polos','Cocok'],['S','Besar','Garis','Cocok']],'R dan S','large fixed backgrounds different')
table(72,'Hasil dua model',['Kartu','Rujukan','Hasil P','Hasil Q'],[[1,'A','A','A'],[2,'B','A','B'],[3,'C','C','A'],[4,'A','B','C']],'kartu 3','P only correct row3')
table(75,'Jumlah contoh per kelas',['Kelas','Lingkaran','Segitiga'],[['A',5,1],['B',3,3]],'kelas B, tiga dan tiga','B equal 3 and3')
table(78,'Catatan jenis dan ukuran',['Bentuk','Kecil','Besar'],[['Lingkaran','Cocok','Cocok'],['Kotak','Tidak cocok','Belum diuji']],'kotak besar','missing q large')
table(81,'Empat gambar uji',['Kartu','Bentuk sebenarnya','Perkiraan'],[['P','Kotak','Kotak'],['Q','Lingkaran','Bintang'],['R','Segitiga','Segitiga'],['S','Bintang','Lingkaran']],'Q dan S','mismatch Q S')
table(84,'Perbandingan kecocokan',['Model','Gambar kecil','Gambar besar'],[['1','4 dari 4 cocok','Belum diuji'],['2','3 dari 4 cocok','Belum diuji']],'model 1 lebih banyak cocok pada uji gambar kecil, hasil gambar besar belum diketahui','4 vs3; no large evidence')
table(87,'Dua warna dan dua latar',['Baris','Warna','Latar'],[['P','Merah','Polos'],['Q','Biru','Polos'],['R','Merah','Garis'],['S','Biru','Garis']],'Q dan S','blue fixed background changes')
table(90,'Lima catatan tiap model',['Kartu','P','Q'],[[1,'Cocok','Cocok'],[2,'Tidak cocok','Cocok'],[3,'Cocok','Cocok'],[4,'Cocok','Tidak cocok'],[5,'Tidak cocok','Cocok']],'P tiga, Q empat','P1,3,4 Q1,2,3,5')
table(93,'Catatan bentuk dan perkiraan',['Baris','Bentuk sebenarnya','Perkiraan'],[['P','Kotak','Kotak'],['Q','Lingkaran','Segitiga'],['R','Belum terlihat','Bintang'],['S','Bintang','Bintang']],'R','no reference R')
table(96,'Uji dua kelompok ukuran',['Model','Gambar kecil: cocok','Gambar besar: cocok'],[['P','3 dari 3','1 dari 3'],['Q','1 dari 3','3 dari 3']],'P lebih banyak cocok pada gambar kecil, Q lebih banyak cocok pada gambar besar','3 vs1; 1 vs3')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'ko1-07.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'103','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original fictional shape labels, limited evidence, comparison tables and story title records; no real personal data.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
