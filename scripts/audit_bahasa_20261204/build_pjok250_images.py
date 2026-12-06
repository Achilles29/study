"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-250';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/pjok/02-permainan-bola-kecil-modifikasi'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'pjok3-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pjok3-bolakecil-{n:03}-v{2 if n==97 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
im,d=base('Dua kartu giliran',475)
for x,t,c in [(320,'Giliran bermain',green),(780,'Giliran menunggu',warm)]:
 rr(d,(x-200,145,x+200,327),c,25);label(d,x,236,t,31)
save(7,im,'Cards giliran bermain and menunggu; no physical field layout.')
im,d=base('Dua keranjang pada gambar',495)
for x,w,t in [(295,165,'P'),(815,105,'Q')]:
 d.ellipse((x-w,150,x+w,216),fill='#ebc878',outline=ink,width=4)
 d.polygon([(x-w,183),(x+w,183),(x+w*.77,347),(x-w*.77,347)],fill='#e9cc88',outline=ink,width=4)
 for k in range(-3,4):
  xx=x+w*k/4;d.line((xx,190,x+w*.76*k/4,342),fill='#9c793d',width=3)
 label(d,x,415,t,34)
save(20,im,'Basket P wider than Q; two stylized same-purpose items.')
im,d=base('Dua keadaan bola pada ilustrasi',545,1250)
for x,t,held in [(315,'P',True),(935,'Q',False)]:
 rr(d,(x-230,128,x+230,412),'white',20)
 by=250 if held else 177
 d.ellipse((x-47,by-47,x+47,by+47),fill='#e9ba67',outline=ink,width=3)
 for side in [-1,1]:
  xx=x+side*73
  d.ellipse((xx-26,234,xx+26,331),fill='#edc6a5',outline=ink,width=3)
  d.line((xx,320,xx+side*61,373),fill='#be936d',width=19)
 label(d,x,467,t,34)
save(28,im,'P ball between two stylized hands, Q ball above hands not yet received.')
im,d=base('Siklus empat kartu peran',630,1300)
nodes=[(270,170,'Pengirim','A'),(1030,170,'Penerima','B'),(1030,444,'Pengamat','C'),(270,444,'Pencatat','D')]
for x,y,t,k in nodes:
 rr(d,(x-170,y-60,x+170,y+60),blue,20);label(d,x,y-18,t,31);label(d,x,y+28,k,30)
for a,b in [((441,170),(859,170)),((1030,231),(1030,383)),((859,444),(441,444)),((270,383),(270,231))]:arrow(d,a,b)
label(d,650,300,'Satu putaran = pindah satu peran',27)
save(62,im,'Initial A sender, B receiver, C observer, D recorder; cycle roles.')
table(75,'Catatan waktu video (detik)',[('Percobaan','Dilepas','Ditangkap'),('1','17','18'),('2','19','20'),('3','20','21'),('4','22','23')],'Release17,19,20,22; catch18,20,21,23, cutoff20 in prompt.')
table(91,'Catatan empat tangkapan pada model',[('Kode','Detik tangkapan','Pantulan','Area'),('P','11','1','Dalam'),('Q','12','0','Dalam'),('R','9','1','Dalam'),('S','9','0','Luar')],'P11/1/in, Q12/0/in, R9/1/in, S9/0/out.',1450,27)
table(97,'Dua catatan hasil',[('Kode','Keterangan arah','Keterangan posisi akhir'),('P','Ke luar sisi kiri area','Sebelum area'),('Q','Menuju area','Setelah area')],'P direction not aligned and endpoint before; Q direction aligned endpoint beyond. Data, not technique.',1560,27)
table(100,'Tiga rencana pembagian',[('Rencana','Banyak kelompok','Tokoh per kelompok'),('P','4','3'),('Q','3','4'),('R','6','2')],'P4×3, Q3×4, R6×2; constraints in prompt.')
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'pjok3-02.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='250',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='250',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,3*250),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,228));x=(i%3)*400;y=(i//3)*250;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+239,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
