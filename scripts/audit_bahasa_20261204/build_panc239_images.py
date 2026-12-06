"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-239';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/pendidikan-pancasila/07-mengenal-wilayah-tempat-tinggal'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'panc3-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-panc3-wilayah-{n:03}-v{2 if n==92 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
def note(n,title,t,desc,color='white',h=510):
 im,d=base(title,h);rr(d,(135,105,965,h-65),color,22);label(d,550,(h+40)//2,t,35);save(n,im,desc)
def table(n,title,rows,desc,w=1250,z=29):
 h=155+len(rows)*85
 im,d=base(title,h,w)
 cell=(w-100)/len(rows[0])
 for r,row in enumerate(rows):
  for c,t in enumerate(row):
   x=50+c*cell;y=100+r*85
   d.rectangle((x,y,x+cell,y+85),fill=blue if r==0 else 'white',outline=ink,width=3)
   label(d,x+cell/2,y+42,t,z)
 save(n,im,desc)
im,d=base('Bagan wilayah rekaan',670,1240)
rr(d,(56,105,1184,590),green,22);label(d,620,153,'Kecamatan Contoh',34)
for i,(t,c)in enumerate([('Desa P',blue),('Kelurahan Q',warm)]):
 x=105+i*540;rr(d,(x,211,x+490,531),c,18);label(d,x+245,251,t,32)
 rr(d,(x+55,306,x+435,470),'white',14);label(d,x+245,388,'RW 01',32)
label(d,620,631,'Kotak di dalam kotak berarti bagian wilayah.',26)
save(14,im,'Nested fictional district, two branch labels, each RW01; no distance or population data.')
im,d=base('Dua jenis garis pada model',510,1160)
for x,t,c in [(125,'RW 01',blue),(610,'RW 02',warm)]:
 rr(d,(x,112,x+425,338),c,15);label(d,x+212,150,t,30)
for y in range(105,345,26):d.line((580,y,580,y+13),fill=ink,width=4)
d.ellipse((275,222,343,290),fill='white',outline=ink,width=3);d.rectangle((790,220,858,288),fill='white',outline=ink,width=3)
d.line((343,256,790,256),fill='#3b788d',width=5)
label(d,580,405,'Garis putus-putus: batas RW',27);label(d,580,457,'Garis utuh: hubungan simbol',27)
save(23,im,'Dashed divider between two fictional groups; solid link between two icons; legend explicit.')
im,d=base('Legenda denah rekaan',515)
for i,(shape,t) in enumerate([('square','Fasilitas umum'),('circle','Rumah model'),('dash','Batas RW')]):
 y=143+i*115
 if shape=='square':d.rectangle((158,y-32,230,y+40),fill=blue,outline=ink,width=3)
 elif shape=='circle':d.ellipse((158,y-32,230,y+40),fill=warm,outline=ink,width=3)
 else:
  for x in range(144,245,26):d.line((x,y,x+13,y),fill=ink,width=4)
 label(d,690,y+5,t,34)
save(39,im,'Legend square facility, circle model home, dashed line boundary.')
table(44,'Kartu wilayah rekaan',[('Tokoh','RW','Desa'),('Sari','02','Angin'),('Tono','02','Padi'),('Nita','03','Angin')],'Sari RW02 Angin; Tono RW02 Padi; Nita RW03 Angin.')
im,d=base('Sumber dan gambar ulang',550,1360)
for i,(title,arr,c)in enumerate([('Sumber',['Desa Mawar','RW 02','RT 04'],green),('Gambar ulang',['RT 04','RW 02','Desa Mawar'],warm)]):
 x=45+i*680;label(d,x+310,105,title,30)
 for j,t in enumerate(arr):
  pad=40+j*65;y=150+j*68
  rr(d,(x+pad,y,x+620-pad,490-j*17),[c,blue,'white'][j],15);label(d,x+310,y+33,t,26)
save(50,im,'Source Desa contains RW contains RT; redraw reverses outer and inner.')
table(62,'Tiga kartu wilayah rekaan',[('Kode','Desa','Kecamatan','RT/RW'),('P','Kembang','Utara','01/02'),('Q','Kembang','Selatan','01/02'),('R','Daun','Utara','01/02')],'P and Q same desa & RT/RW, R different desa.')
table(63,'Jarak pada papan model',[('Pasangan','Jarak petak','Desa'),('P dan Q','1','Berbeda'),('P dan R','5','Sama')],'Distance in abstract board tiles only, P-Q different desa, P-R same.')
table(65,'Rumah pada RW rekaan',[('RT','Jumlah rumah','Kosong'),('01','10','2'),('02','8','1')],'RT01 10 total2 empty; RT02 8 total1 empty.')
im,d=base('Cap pengenal kartu wilayah',600,1250)
rr(d,(80,120,770,440),green,20);label(d,425,161,'Cap kelompok B (3 kupon)',32)
for i,(t,c)in enumerate([('A • 2 kupon',blue),('D • 2 kupon',warm)]):
 x=130+i*315;rr(d,(x,220,x+280,388),c,15);label(d,x+140,304,t,28)
rr(d,(850,220,1160,388),blue,15);label(d,1005,304,'E • 2 kupon',28)
label(d,625,511,'Pilih paling banyak dua cap untuk mencakup A, D, E.',27)
save(66,im,'B covers A/D; E separate, prices A2,D2,B3,E2, choose ≤2.')
table(67,'Daftar sambungan kartu permainan',[('Sambungan','Menghubungkan','Biaya giliran','Tersedia'),('P','S → kartu antara','3','Ya'),('Q','kartu antara → M','4','Ya'),('R','S → M','5','Tidak')],'P and Q connect sequence; R unavailable. Abstract card game only.',1450,25)
table(68,'Dua daftar rumah model',[('Sumber','RT 01','RT 02'),('Daftar awal','A, B, C','D, E'),('Tambahan','C, F','—')],'Initial A,B,C and D,E; additional C,F.')
table(69,'Empat kartu rekaan',[('Kode','RT','RW','Desa'),('A','01','02','Padi'),('B','03','02','Padi'),('C','03','01','Padi'),('D','01','02','Daun')],'A/B match all, C wrong RW, D wrong desa.')
table(74,'Empat kartu lokasi rekaan',[('Kode','Desa','RW','RT'),('A','Melur','01','02'),('B','Melur','02','02'),('C','Jati','01','02'),('D','Melur','01','03')],'D unique matches Melur RW01 notRT02.')
table(80,'Bagian kecamatan model',[('Desa','Jumlah RW','RT pada tiap RW'),('Angin','2','2'),('Daun','3','3')],'Angin2x2, Daun3x3.')
table(82,'Daftar lama rumah rekaan',[('RT','Kartu rumah'),('01','A, B, C'),('02','D, E')],'Initial 3 and2; update A in stem.')
table(84,'Empat lokasi dalam model',[('Kode','RT','RW','Desa'),('P','01','01','Angin'),('Q','02','01','Angin'),('R','01','02','Angin'),('S','01','01','Daun')],'P and Q same RW diff RT; S other desa.')
table(87,'Data penghuni rekaan',[('RW','Jumlah rumah','Orang per rumah'),('01','4','3'),('01','3','2'),('02','6','3')],'RW01 4×3+3×2, RW02 6×3.')
table(91,'Sambungan pada permainan kartu',[('Sambungan dua arah','Biaya kupon'),('S ↔ X','2'),('S ↔ Y','1'),('S ↔ Z','4'),('X ↔ Z','2'),('Y ↔ Z','5')],'Abstract cards only; 5 undirected edges, costs as stem.')
im,d=base('Hubungan pada kartu rekaan',790,1320)
for j,title in enumerate(['Draf awal','Draf setelah catatan ditutup']):
 y0=100+j*325;rr(d,(60,y0,1260,y0+298),'white',15);label(d,320,y0+42,title,28)
 y=y0+190;left=210;mid=660;right=1110
 for a,x,col in [('P',left,blue),('R',mid,warm),('Q',right,green)]:
  rr(d,(x-60,y-43,x+60,y+43),col,10);label(d,x,y,a,34)
 d.line((left+60,y,mid-60,y),fill=ink,width=6);d.line((mid+60,y,right-60,y),fill=ink,width=6)
 if j==0:
  rr(d,(795,y0+68,1018,y0+139),warm,10);label(d,906,y0+104,'H: catatan pribadi',20)
 else:
  d.rectangle((795,y0+68,1030,y0+228),fill='#d9dce0',outline='#92a0aa',width=3)
  label(d,912,y0+129,'Bidang\npenutup',24)
save(92,im,'Abstract P–R–Q three nodes; H private note; second mask covers H and middle portion of R–Q, no facilities or locations.')
im,d=base('Arah relatif pada papan model',610,1150)
d.rectangle((75,100,575,540),fill=blue,outline=ink,width=4);d.rectangle((575,100,1075,540),fill=warm,outline=ink,width=4)
label(d,325,141,'RW 01 • barat',28);label(d,825,141,'RW 02 • timur',28)
# token pose arrow down
rr(d,(530,243,620,365),'#c8dbc7',12);d.ellipse((545,363,605,423),fill='#8eb59d',outline=ink,width=3)
d.line((575,433,575,487),fill=ink,width=5);d.polygon([(557,478),(593,478),(575,502)],fill=ink)
label(d,690,487,'Selatan',23)
for x,a,c in [(385,'A',green),(765,'B',green)]:
 d.ellipse((x-44,292,x+44,380),fill=c,outline=ink,width=3);label(d,x,336,a,34)
label(d,575,70,'Utara',26)
save(95,im,'Orientation board north top; RW01 west RW02 east; toy faces south (down), A west to toy right, B east to toy left.')
table(97,'Sambungan berkupon pada papan kartu',[('Sambungan','Biaya'),('S → 1','4'),('S → 2','5'),('1 → 2','3'),('2 → 1','4')],'Abstract directed card costs; select1 and2 required.')
table(98,'Cakupan RT sebelum dan sesudah',[('RT','Kartu rumah','RW awal','RW baru'),('01','A','01','01'),('02','B','01','02'),('03','C','02','02')],'RT02 changes RW01→02; other memberships unchanged.')
table(99,'Lima kartu wilayah rekaan',[('Kode','Desa / Kelurahan','RW'),('P','Desa Angin','01'),('Q','Desa Angin','02'),('R','Kelurahan Daun','03'),('S','Kelurahan Daun','03'),('T','Desa Angin','01')],'P/T Angin01, Q Angin02, R/S Daun03.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='239',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='239',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1500,2880),'white')
for i,name in enumerate(files):
 im=Image.open(out/name);im.thumbnail((490,350));sheet.paste(im,((i%3)*500,(i//3)*360))
sheet.save('/tmp/panc239-contact.png')
print(len(files))
