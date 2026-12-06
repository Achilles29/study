"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-296';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/informatika-dan-literasi-digital/08-etika-privasi-dan-keseimbangan-layar'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'digital3-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-digital3-etika-{n:03}-v{2 if n==98 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)


def table(n,title,rows,desc,width=1400,height=650,widths=None):
 im,d=base(title,height,width)
 widths=widths or [(width-100)//len(rows[0])]*len(rows[0]);rh=(height-150)//len(rows)
 for ri,row in enumerate(rows):
  x=50;y=100+ri*rh
  for ci,v in enumerate(row):
   cw=widths[ci];d.rectangle((x,y,x+cw,y+rh),fill=blue if ri==0 else 'white',outline=ink,width=2);label(d,x+cw//2,y+rh//2,str(v),29);x+=cw
 save(n,im,desc)

table(68,'Jumlah peserta per kelompok rekaan',[('Kelompok','Kelas','Jumlah peserta'),('R','A',2),('S','A',3),('T','A',4),('U','B',6),('V','B',2)],'Whole-group counts only, no personal records or identities, no grouped totals shown.',1300,700,[350,300,550])
table(85,'Bahan yang tersedia untuk video',[('Kartu','Bagian','Kupon','Izin publik'),('P','G + J',2,'Belum'),('Q','G + V',4,'Sudah'),('R','V + J',3,'Sudah'),('S','J',1,'Sudah'),('T','G',2,'Sudah')],'Fictional educational asset cards, coverage and approval, no personal content or manipulation.',1400,700,[200,300,260,540])
table(98,'Pilihan keluaran laporan',[('Panel','Isi','Baris'),('P','Grafik Senin, disetujui',3),('Q','Teks Senin, disetujui',2),('R','Grafik filter peserta, belum disetujui',2),('S','Teks Jumat',1),('T','Tabel internal, rincian peserta',4)],'Output types and approval only, no individual or subgroup result data.',1300,700,[160,890,150])
assert set(map(int,cards))=={68,85,98}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='296',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='296',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=i*400;sheet.paste(im,(x+(400-im.width)//2,0));label(ImageDraw.Draw(sheet),x+200,259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
