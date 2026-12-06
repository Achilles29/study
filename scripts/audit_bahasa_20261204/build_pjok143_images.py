"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-143';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/pjok/07-kebersihan-diri-dan-lingkungan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'pjok2-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pjok2-bersih-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def foot(d,x,y,t,c):
 d.rounded_rectangle((x-28,y-55,x+28,y+55),radius=22,fill=c,outline=ink,width=3);text(d,x,y,t,27)
def table(title,heads,rows,xs=None,headz=26,z=29):
 if xs is None:xs=[int(1160*(i+.5)/len(heads))for i in range(len(heads))]
 im,d=base(180+len(rows)*91,title)
 for x,t in zip(xs,heads):text(d,x,105,t,headz)
 for i,row in enumerate(rows):
  y=147+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d


def icons(title,labels):
 im,d=base(415,title)
 for i,lab in enumerate(labels):
  x=25+i*284;card(d,(x,100,x+264,375),blue)
  if lab=='Sikat gigi':
   d.rounded_rectangle((x+115,160,x+147,280),radius=13,fill='#83b1c5',outline=ink,width=3)
   d.rectangle((x+113,143,x+149,180),fill='#dce6e6',outline=ink,width=2)
   for yy in range(147,177,5):d.line((x+149,yy,x+170,yy),fill=ink,width=2)
  elif lab=='Sapu kecil':
   d.line((x+133,151,x+133,240),fill=ink,width=10);d.polygon([(x+133,216),(x+85,280),(x+181,280)],fill='#c9ae73',outline=ink)
  elif lab=='Lap meja':
   d.rounded_rectangle((x+75,160,x+190,265),radius=8,fill='#e1c485',outline=ink,width=3)
   d.line((x+75,212,x+190,212),fill=ink,width=2)
  else:
   d.polygon([(x+80,236),(x+183,236),(x+163,280),(x+100,280)],fill='#83b1c5',outline=ink);d.line((x+133,236,x+133,150),fill=ink,width=9)
  text(d,x+132,331,lab,27)
 return im,d
def options(title,rows,z=25):
 im,d=base(665,title)
 for i,(lab,body)in enumerate(rows):
  y=97+i*135;card(d,(25,y,1135,y+121),blue);text(d,88,y+60,lab,34);text(d,640,y+60,body,z)
 return im,d
im,d=icons('Empat alat kebersihan',['Sikat gigi','Sapu kecil','Lap meja','Pengki'])
save(6,im,'Toothbrush private care')
im,d=base(440,'Dua bagian area yang diperiksa')
for i,(lab,body)in enumerate([('Meja','Sudah rapi'),('Lantai','Dua bungkus bekas')]):
 x=35+i*575;card(d,(x,100,x+530,400),blue);text(d,x+265,145,lab,33)
 if i==0:d.rectangle((x+115,200,x+415,240),fill='#bba27a',outline=ink,width=3);d.line((x+145,240,x+145,295),fill=ink,width=8);d.line((x+385,240,x+385,295),fill=ink,width=8)
 else:
  for cx in (x+187,x+340):d.polygon([(cx-35,239),(cx-17,204),(cx+35,215),(cx+25,264),(cx-32,271)],fill='#d3aa71',outline=ink)
 text(d,x+265,352,body,28)
save(18,im,'Table tidy floor two wrappers')
im,d=table('Empat kegiatan',['Kartu','Kegiatan'],[('A','Merapikan buku di rak'),('B','Bersiap membuka bekal'),('C','Menulis nama pada buku'),('D','Memilih cerita untuk dibaca')],[140,680],26,27)
save(26,im,'B before eating')
im,d=base(550,'Dua rak sikat pribadi')
for i,lab in enumerate(['P','Q']):
 x=30+i*580;card(d,(x,100,x+540,500),blue);text(d,x+270,140,lab,34)
 centers=[x+145,x+400] if i==0 else [x+226,x+314]
 for j,cx in enumerate(centers):
  d.rounded_rectangle((cx-17,240,cx+17,405),radius=16,fill=['#d4ac72','#7daec3'][j],outline=ink,width=3)
  d.rounded_rectangle((cx-44,202,cx+44,265),radius=14,fill='#f7f7ed',outline=ink,width=3)
  for xx in range(cx-32,cx+37,8):d.line((xx,218,xx,248),fill='#7894a0',width=2)
  text(d,cx,451,['A','B'][j],24)
save(34,im,'P heads separated Q touch, labels A/B')
im,d=base(450,'Tiga kartu gambar kertas')
for i,(lab,c,pattern)in enumerate([('Bersih dan kering','white',''),('Basah','#d2eaf1','drop'),('Berminyak','#f5ddab','dot')]):
 x=25+i*380;card(d,(x,100,x+355,405),blue)
 d.polygon([(x+119,145),(x+226,145),(x+257,176),(x+257,300),(x+119,300)],fill=c,outline=ink,width=3)
 if pattern=='drop':
  for j in range(3):d.ellipse((x+135+j*35,215,x+155+j*35,243),fill='#78b1ca',outline=ink)
 if pattern=='dot':
  for j in range(3):d.ellipse((x+150+j*26,210+(j%2)*20,x+176+j*26,236+(j%2)*20),fill='#cfad60')
 text(d,x+178,357,lab,27)
save(38,im,'clean dry vs wet vs oily cards')
im,d=table('Kartu kegiatan di sekolah',['Kartu','Kegiatan'],[('A','Sebelum membuka bekal'),('B','Menata jadwal pelajaran'),('C','Sesudah menggunakan toilet'),('D','Sesudah membuang sampah')],[140,690],26,27)
save(46,im,'A C D')
im,d=table('Penataan alat milik Nara',['Alat','Nama pemilik','Rak sekarang'],[('Sikat gigi','Nara','Nara'),('Handuk','Nara','Nara'),('Botol','Nara','Bima')],[160,575,970],26,27)
save(53,im,'Only bottle located wrong')
im,d=table('Catatan dua proses',['Tahap','A','B'],[('Membasahi','Sesuai','Belum teramati'),('Memakai sabun','Sesuai','Terlihat'),('Menggosok','Durasi/cakupan sesuai','Belum teramati'),('Membilas','Sesuai','Terlihat'),('Mengeringkan','Sesuai','Belum teramati')],[200,585,965],26,23)
save(61,im,'A complete B 3 stages unknown')
im,d=table('Pemeriksaan perlengkapan',['Tempat','Air','Sabun','Pengering','Akses aman'],[('P','Ya','Belum','Ya','Ya'),('Q','Ya','Ya','Ya','Ya'),('R','Ya','Ya','Belum','Ya'),('S','Ya','Ya','Ya','Belum')],[100,310,535,780,1035],23,26)
save(71,im,'only Q all requirements')
im,d=table('Rancangan kartu pengingat',['Rancangan','Label P','Label Q','Label R'],[('P','Kertas bersih','Sisa makanan','Residu'),('Q','Kertas kering','Sisa makanan','Residu'),('R','Kertas bersih\nserta kering','Sisa makanan','Tisu bekas,\nkertas berminyak'),('S','Warna biru','Warna hijau','Warna jingga')],[110,390,710,995],25,23)
save(82,im,'R labels and both conditions for P; add paper word in stem')
im,d=table('Dua tempat cuci tangan',['Tempat','Air','Sabun','Pengering','Akses aman'],[('P','Ya','Ya','Belum','Ya'),('Q','Ya','Belum','Ya','Ya')],[100,310,535,780,1035],24,26)
save(94,im,'P missing clean dryer; Q soap')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='143',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original everyday hygiene diagrams, personal equipment, labels and observations; no transmission models.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
