"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-264';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-musik/08-refleksi-pertunjukan'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#264e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'musik3-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-musik3-refleksi-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
 d.polygon([b,(b[0]-47*math.cos(ang-.60),b[1]-47*math.sin(ang-.60)),(b[0]-47*math.cos(ang+.60),b[1]-47*math.sin(ang+.60))],fill=c)
table(33,'Catatan waktu masuk',[('Pemain','Alat','Target','Rekaman'),('Rani','Triangel','5','5'),('Danu','Marakas','5','6'),('Bimo','Rebana','3','3')],'Actual and target beats; Danu one late.',1250,29)
table(50,'Catatan tiga bagian',[('Bagian','Temuan'),('Pembuka','Awal masuk tepat'),('Tengah','Iringan menutupi melodi'),('Penutup','Akhir serempak')],'Only middle reports dynamics balance issue.',1250,29)
table(69,'Kartu kegiatan',[('Kode','Sasaran','Durasi'),('A','Waktu masuk','3 menit'),('B','Tanda akhir','2 menit'),('C','Nada tengah','4 menit')],'A+B five and both relevant; C not relevant.',1250,29)
table(74,'Isi map catatan',[('Map','Saat ini','Target'),('A','Rebana','Seruling'),('B','Seruling','Marakas'),('C','Marakas','Rebana')],'Three-cycle requires two swaps.',1250,29)
table(83,'Model kartu kegiatan',[('Kode','Durasi','Poin manfaat'),('P','2 menit','1'),('Q','3 menit','2'),('R','4 menit','3')],'Fictional points only; P/R feasible four.',1250,29)
table(84,'Catatan enam pendengar',[('Uji','Melodi dikenali','Belum dikenali'),('Pertama','4 orang','2 orang'),('Kedua','4 orang','2 orang')],'Same observed results, no improvement in count.',1300,29)
table(96,'Komentar sebelum kurasi',[('Kategori','Jumlah catatan'),('Waktu masuk','2'),('Melodi tertutup','3'),('Penyimpanan alat','1')],'One exact duplicate in melody category alone; final counts 2,2,1.',1250,29)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'musik3-08.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='264',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='264',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,3*250),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,228));x=(i%3)*400;y=(i//3)*250;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+239,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
