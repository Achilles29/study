"""Original illustrations and fictional records of ordinary materials, no real-world safety certification."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-93';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sosial-olimpiade-ips/05-kebutuhan-dan-pilihan';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'so1-05.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-sosial-pilihan-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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

table(3,'Daftar harga toko rekaan',['Barang','Harga uang mainan'],[['Pensil','Rp1.000'],['Penggaris','Rp2.000'],['Buku tulis','Rp3.000'],['Krayon','Rp4.000']],'penggaris','Rp2.000 matches ruler')
im,d=base(960,340,'Kupon permainan')
for i in range(4):
 x=40+i*225;rect(d,(x,115,x+205,280),yellow);tx(d,x+102,177,'1',50);tx(d,x+102,243,'POIN',21)
save(7,im,'empat poin','four coupons one point each')
table(11,'Daftar bahan menggambar',['Barang','Tersedia?'],[['Krayon','Ya'],['Kertas gambar','Belum'],['Pensil','Ya']],'kertas gambar','only drawing paper missing')
table(15,'Empat paket',['Paket','Isi'],[['P','Kartu hias'],['Q','Buku cerita'],['R','Penggaris'],['S','Krayon']],'R','ruler only R')
table(21,'Perlengkapan pameran',['Wajib','Tambahan'],[['Kertas karya','Pita hias'],['Label nama','—']],'pita hias','ribbon additional')
im,d=base(1000,440,'Kartu kosong dalam dua kotak')
for i,N in enumerate([2,4]):
 x=40+i*470;rect(d,(x,100,x+450,385));tx(d,x+225,150,'PQ'[i],30)
 for j in range(N):
  a=x+85+(j%2)*145;b=190+(j//2)*88;rect(d,(a,b,a+120,b+72),'#fff6dc')
save(26,im,'Q','P has two, Q four')
table(31,'Harga toko rekaan',['Barang','Harga'],[['Buku tulis','Rp3.000'],['Pensil','Rp2.000'],['Kartu hias','Rp4.000'],['Pita','Rp1.000']],'Rp5.000','3000+2000')
table(34,'Isi paket',['Kode','Bahan'],[['P','Kertas dan pita'],['Q','Kertas dan pensil'],['R','Kertas, pensil, pita'],['S','Pensil dan pita']],'Q','exact both no extra')
table(37,'Harga pensil (uang mainan)',['Barang','Harga'],[['Pensil P','Rp3.000'],['Pensil Q','Rp4.000']],'Pensil P','4000-3000=1000')
table(40,'Bahan wajib kegiatan',['Kegiatan','Bahan wajib'],[['Membuat gambar','Kertas dan krayon'],['Membuat kolase tempel','Kertas dan lem'],['Menempel label','Kertas dan lem']],'membuat gambar','only no glue')
table(43,'Catatan poin Sari',['Hari','Poin disisihkan'],[['Senin','2'],['Selasa','1'],['Rabu','3']],'dua poin','8-(2+1+3)=2')
table(46,'Catatan alat kelas',['Kode','Dapat digunakan?','Izin guru?'],[['P','Belum','Ya'],['Q','Ya','Tidak'],['R','Belum diperiksa','Ya'],['S','Ya','Ya']],'S','both yes')
table(50,'Paket toko rekaan',['Kode','Isi dan harga satuan','Total'],[['P','Karton Rp4.000 + pensil Rp2.000','Rp6.000'],['Q','Karton Rp5.000 + pensil Rp2.000','Rp7.000'],['R','Karton Rp4.000 + pita Rp1.000','Rp5.000'],['S','Pensil Rp2.000 + kartu Rp2.000','Rp4.000']],'P','P contains both <=6000',widths=[.4,2.7,1])
table(54,'Catatan alat dua proyek',['Proyek','Perlu','Tersedia'],[['A','3','3'],['B','5','4']],'Proyek B','B short one')
table(59,'Barang penyimpan kartu',['Kode','Fungsi atau kapasitas'],[['P','Kotak: 4 kartu'],['Q','Penanda buku'],['R','Kotak: 6 kartu'],['S','Kotak: 5 kartu']],'R','only R can fit six')
table(65,'Kekurangan alat tiap proyek',['Proyek','Pensil kurang','Buku kurang'],[['P','3','0'],['Q','2','1'],['R','0','2']],'Proyek Q','limit 2 pencils 1 book')
table(68,'Isi dan harga paket',['Paket','Kertas','Pensil','Harga (kupon)'],[['P','3','1','4'],['Q','1','2','3'],['R','2','2','5'],['S','4','1','8']],'P dan R','3+2=5 1+2=3 4+5=9')
table(71,'Tempat penyimpanan (ukuran bagian dalam)',['Kode','Panjang × lebar (kotak)','Harga kupon'],[['P','8 × 3','3'],['Q','4 × 8','4'],['R','9 × 5','5'],['S','6 × 6','3']],'Q','4x8 rotates fits, <=4',widths=[.6,2,1])
table(74,'Alat untuk dua proyek',['Proyek','Penggaris perlu','Penggaris ada','Pensil perlu','Pensil ada'],[['A','3','2','4','5'],['B','2','2','5','2']],'1 penggaris dan 2 pensil','5-4=1; 9-7=2',widths=[.7,1.4,1.4,1,1])
table(77,'Kotak penyimpanan',['Kode','Kapasitas (kartu)','Harga (kupon)'],[['P','3','3'],['Q','4','2'],['R','8','6']],'dua kotak Q','8 capacity, 4 cost, 2 remain')
table(81,'Saldo kupon pada akhir hari',['Hari','Kupon tersimpan'],[['Senin','4'],['Selasa','6'],['Rabu','8'],['Harga kartu hias','3']],'Rabu','threshold 8 on Wednesday')
table(85,'Paket toko rekaan',['Paket','Pensil','Penghapus','Harga'],[['P','2','1','Rp5.000'],['Q','1','1','Rp4.000'],['R','1','2','Rp3.000']],'P dan Q','(3,2,9000)')
table(89,'Pilihan jadwal papan',['Jadwal','Giliran pertama (menit)','Giliran kedua (menit)'],[['P','0–5','6–11'],['Q','1–6','8–13'],['R','2–7','6–11'],['S','3–8','10–15']],'Q','gap2 end13',widths=[.7,1.6,1.6])
table(93,'Set kotak penyimpanan',['Set','Kartu besar','Kartu kecil','Harga kupon'],[['P','5','5','5'],['Q','6','3','6'],['R','6','4','7'],['S','8','6','8']],'R','capacity >=6 and >=4 cost <=7')
table(97,'Dua toko rekaan',['Toko','Harga buku (kupon)','Harga penggaris (kupon)'],[['P','4','2'],['Q','3','4']],'buku Q dan penggaris P','3+2=5 min',widths=[.6,1.5,1.8])
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'so1-05.txt').read_text().splitlines()if '[GAMBAR:1]'in x}-{63}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'93','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original fictional price, inventory and schedule illustrations; original #63 price card retained.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
