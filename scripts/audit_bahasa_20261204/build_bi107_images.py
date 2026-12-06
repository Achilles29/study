"""Original SD2 short reading cards and textual comparisons."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-107';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/03-membaca-lancar-teks-pendek';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'bi2-03.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-bindo-membaca-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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
def sentence(n,title,body,ans,desc,w=1100,h=360):
 im,d=base(w,h,title);rect(d,(45,90,w-45,h-25))
 tx(d,w/2,(h+65)/2,body,36)
 save(n,im,ans,desc)
sentence(4,'Kartu keterangan tas','Riko membawa tas biru.','biru','literal last word')
im,d=base(1100,405,'Kartu cerita');rect(d,(70,85,1030,385));tx(d,550,139,'Siang yang Tenang',38);line(d,[(130,179),(970,179)],'#a0b7c7',2);tx(d,550,276,'Kucing itu tidur.\nIa berbaring di dekat jendela.',31)
save(5,im,'Kucing','body first word Kucing')
im,d=base(1100,405,'Kalimat contoh dan kartu kata');rect(d,(50,90,1050,195),'#dceaf3');tx(d,550,142,'Dina menata buku.',37)
for i,k in enumerate(['Dina','menata','...']):
 x=80+i*330;rect(d,(x,245,x+285,365));tx(d,x+142,305,k,33)
save(10,im,'buku','last word source buku')
im,d=base(1100,520,'Halaman buku cerita rekaan');rect(d,(50,85,1050,490));# simple illustration above caption
d.rectangle((500,180,558,330),fill='#ac8155',outline=ink,width=3);d.ellipse((370,99,690,230),fill=green,outline=ink,width=2)
# rabbit using ellipses
d.ellipse((364,278,450,330),fill='#ccd9e3',outline=ink,width=2);d.ellipse((354,240,410,293),fill='#ccd9e3',outline=ink,width=2)
d.ellipse((356,210,369,251),fill='#ccd9e3',outline=ink,width=2);d.ellipse((379,208,392,250),fill='#ccd9e3',outline=ink,width=2);d.ellipse((371,257,378,264),fill=ink)
line(d,[(230,333),(800,333)],green,4);tx(d,550,417,'Kelinci duduk di bawah pohon.',33)
save(11,im,'di bawah pohon','caption beneath fictional picture')
im,d=base(1100,455,'Tiga kartu benda')
for i,(lab,t)in enumerate([('Payung','Rafi membawa payung.'),('Topi','Topi milik Sita.'),('Buku','Buku ada di meja.')]):
 x=30+i*355;cx=x+170;rect(d,(x,82,x+340,424));tx(d,cx,126,lab,28)
 if i==0:
  d.pieslice((cx-58,161,cx+58,267),180,360,fill=blue,outline=ink,width=2);line(d,[(cx,215),(cx,293),(cx+23,293)],ink,4)
 elif i==1:
  d.ellipse((cx-50,195,cx+50,258),fill=red,outline=ink,width=2);rect(d,(cx-75,245,cx+75,272),red)
 else:
  rect(d,(cx-65,183,cx+65,290),green);line(d,[(cx,183),(cx,290)],ink,4)
 tx(d,cx,360,t,20)
save(18,im,'payung','Rafi carries umbrella')
im,d=base(1100,330,'Kartu kalimat');rect(d,(50,90,1050,295));words=['Rani','menyusun','empat','kartu.'];pos=[190,430,690,890]
for x,k in zip(pos,words):tx(d,x,190,k,40)
line(d,[(620,225),(760,225)],ink,4)
save(24,im,'menyusun','underlined empat preceded menyusun')
sentence(31,'Dua kalimat','Nisa membawa buku. Riko membawa pensil.','Nisa membawa buku. / Riko membawa pensil.','boundary after buku',w=1340)
sentence(34,'Kartu cerita','Ayah membeli apel dan pir.','apel lalu pir','literal order apple then pear')
sentence(39,'Bacaan pendek','Tono melihat kucing putih.','kucing putih','noun and modifier intact')
table(42,'Label dua kotak',['Isi kotak','Tanda kelompok'],[['Buku cerita','Kelompok P'],['Buku gambar','Kelompok Q']],'Kelompok P','direct label book type to group')
sentence(55,'Papan aturan rekaan','Dilarang berlari di dalam kelas.','berlari di dalam kelas','explicit prohibition only')
table(56,'Keterangan dua buku',['Buku','Pemilik'],[['Buku merah','Nino'],['Buku biru','Lala']],'merah','red Nino')
table(65,'Teks sumber dan catatan baca',['Sumber','Catatan baca'],[['Ibu menaruh buku di rak.','Ibu menaruh kartu di rak.'],['Ayah menaruh kartu di meja.','Ayah menaruh pita di meja.'],['Dita menaruh pita di kotak.','Dita menaruh buku di kotak.']],'benda yang diletakkan tiap tokoh saling tertukar','items cycle; actors/locations same',w=1320)
table(67,'Catatan awal dan laporan',['Bagian','Isi'],[['Awal','P berisi 3 kartu. Q berisi 2 kartu.'],['Perpindahan','Satu kartu berpindah dari P ke Q.'],['Laporan Nia','P berisi 2 kartu. Q berisi 3 kartu.']],'cocok; kelompok P tinggal dua kartu dan Q sekarang tiga kartu','3-1, 2+1',w=1300,widths=[1,3])
table(79,'Cerita perpindahan benda',['Bagian','Isi'],[['Awal','Kelompok P berisi satu bintang dan dua kotak.'],['Kejadian','Rani memindahkan bintang dari P ke Q.']],'benda yang dipindahkan Rani berada di kelompok Q','star from P to Q',w=1350,widths=[1,3])
im,d=base(1100,350,'Tiga tempat kartu pada halaman')
for i in range(3):
 x=60+i*345;rect(d,(x,105,x+285,272));tx(d,x+142,188,'?',50)
tx(d,115,315,'Kiri halaman',22);tx(d,985,315,'Kanan halaman',22)
save(87,im,'Siti, Raka, Tono','3 blank slots page-relative labels')
table(96,'Petunjuk kode dan hasil',['Jenis buku','Kode sesuai petunjuk','Kode pada catatan'],[['Buku cerita','P','Q'],['Buku gambar','Q','P']],'buku cerita menjadi P dan buku gambar menjadi Q','swap both codes')
table(100,'Kartu sumber dan catatan baca',['Bagian','Isi'],[['Sumber','Nita memberi dua kartu kepada Bimo.\nBimo menyimpan satu kartu dan memajang satu kartu.'],['Catatan baca','Bimo memberi dua kartu kepada Nita.\nNita menyimpan kedua kartu.']],'Nita memberi dua kartu kepada Bimo; Bimo menyimpan satu dan memajang satu','correct actor and action',w=1370,widths=[1,4])
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'bi2-03.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'107','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original short reading cards, title and caption examples, textual source comparisons and fictional diagrams.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
