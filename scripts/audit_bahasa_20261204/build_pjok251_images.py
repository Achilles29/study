"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-251';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/pjok/03-permainan-bola-besar-modifikasi'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'pjok3-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pjok3-bolabesar-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
def arrow(d,a,b,c=ink,width=5):
 d.line((*a,*b),fill=c,width=width);ang=math.atan2(b[1]-a[1],b[0]-a[0])
 d.polygon([b,(b[0]-20*math.cos(ang-.48),b[1]-20*math.sin(ang-.48)),(b[0]-20*math.cos(ang+.48),b[1]-20*math.sin(ang+.48))],fill=c)
im,d=base('Kartu permainan bola kaki',500)
d.rectangle((310,120,790,385),fill='#dce8eb',outline=ink,width=5)
for x in range(350,790,55):d.line((x,122,x,381),fill='#a3b7c0',width=3)
for y in range(160,380,47):d.line((314,y,786,y),fill='#a3b7c0',width=3)
d.line((310,385,310,120,790,120,790,385),fill=ink,width=12)
d.ellipse((503,309,595,401),fill='white',outline=ink,width=3);d.polygon([(550,320),(572,341),(559,366),(534,364),(522,342)],fill='#536a7b')
label(d,550,455,'Gawang rekaan',30)
save(4,im,'Conceptual soccer goal and ball, no physical layout or distance.')
im,d=base('Garis pada dua ilustrasi',550,1350)
for i,t in enumerate(['A','B']):
 x=45+i*670;rr(d,(x,120,x+590,460),'white',20);label(d,x+295,157,t,32)
 if t=='A':d.line((x+100,289,x+490,289),fill='#4f92ae',width=10)
 else:d.line((x+100,330,x+200,220,x+300,322,x+400,220,x+490,330),fill='#4f92ae',width=10)
 # Symbol ball and motion illustration, not route through real place
 d.ellipse((x+66,260 if t=='A'else 300,x+133,327 if t=='A'else 367),fill=warm,outline=ink,width=3)
save(17,im,'A straight line with ball icon, B zigzag line with ball icon; conceptual movement type.')
table(32,'Kartu kesiapan dan giliran',[('Peserta','Siap?','Sudah mendapat giliran?'),('P','Ya','Ya'),('Q','Ya','Belum'),('R','Belum','Belum')],'Only P both ready and turn; Q not turn, R not ready.',1350,27)
table(61,'Tiga klip model',[('Klip','Urutan lengkap?','Bola tetap dikuasai?'),('Merah','Ya','Tidak'),('Biru','Ya','Ya'),('Kuning','Tidak','Ya')],'Only blue both; red fails control, yellow fails stages.',1300,27)
im,d=base('Dua perubahan pada papan gerak',630,1350)
for i,(t,changed) in enumerate([('P','place'),('Q','face')]):
 x=65+i*665;rr(d,(x,114,x+600,552),'white',19);label(d,x+300,147,t,30)
 for j,tt in enumerate(['Awal','Akhir']):
  y=258+j*178;label(d,x+72,y,tt,25)
  x0=x+170;sz=112
  for k in range(2):d.rectangle((x0+k*sz,y-55,x0+(k+1)*sz,y+55),fill='white',outline=ink,width=2)
  cx=x0+sz/2+(sz if changed=='place' and j==1 else 0)
  d.ellipse((cx-36,y-36,cx+36,y+36),fill=blue,outline=ink,width=3)
  if changed=='face' and j==1:arrow(d,(cx+20,y),(cx-23,y),'#385e71',4)
  else:arrow(d,(cx,y+20),(cx,y-23),'#385e71',4)
save(63,im,'P token shifts to next cell, direction arrow same up; Q stays original cell but arrow turns left.')
table(80,'Pilihan waktu pada animasi',[('Detik tombol','Tambah dua detik'),('2','?'),('3','?'),('4','?'),('5','?')],'Given four button times; no answer time in diagram.')
table(92,'Catatan lima kesempatan',[('Kode','Pengiriman tepat','Penguasaan setelah penerimaan'),('P','4','2'),('Q','3','3')],'P4/2 Q3/3, five each.',1470,25)
table(100,'Kartu paket peran',[('Paket','Isi','Biaya token'),('P','Penggiring + pengirim','4'),('Q','Pengirim + pengamat','3'),('R','Penerima + pengamat','5'),('S','Penggiring + penerima','7')],'P G/S4, Q S/O3, R R/O5, S G/R7; four role coverage P+R9 minimum.',1400,26)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'pjok3-03.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='251',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='251',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,3*250),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,228));x=(i%3)*400;y=(i//3)*250;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+239,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
