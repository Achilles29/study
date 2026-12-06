"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-286';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/logika-dan-berpikir-kritis/06-sebab-akibat-dan-uji-sederhana'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'logika3-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-logika3-sebab-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
im,d=base('Tiga rancangan kartu',650,1350)
for n,cx,side,line in [('P',250,250,False),('Q',625,250,True),('R',1100,375,True)]:
 y=340;h=side//2;rr(d,(cx-h,y-h,cx+h,y+h),'white',9)
 if line:
  d.line((cx,y-h+10,cx,y+h-10),fill='#7f989f',width=4)
 for dx,dy in [(-h//2,-h//2),(h//2,-h//2),(-h//2,h//2),(h//2,h//2)]:
  d.ellipse((cx+dx-22,y+dy-22,cx+dx+22,y+dy+22),fill='#77aabd',outline=ink,width=3)
 label(d,cx,104,n,37);label(d,cx,590,('10 × 10 cm' if side==250 else '15 × 15 cm')+'\n'+('ada garis bantu' if line else 'tanpa garis bantu'),26)
save(31,im,'Examples P/Q square same size differing middle guide; R 1.5x side with guide; same four marks.')
def table(n,title,rows,desc,w=1250,h=650):
 im,d=base(title,h,w)
 cols=len(rows[0]);x0=50;y0=105;rh=(h-150)//len(rows);cw=(w-100)//cols
 for ri,row in enumerate(rows):
  for ci,v in enumerate(row):
   x=x0+ci*cw;y=y0+ri*rh
   d.rectangle((x,y,x+cw,y+rh),fill=blue if ri==0 else 'white',outline=ink,width=2)
   label(d,x+cw//2,y+rh//2,str(v),30)
 save(n,im,desc)
table(61,'Hasil empat keadaan pada permainan',[('Petunjuk','Pola bantu','Skor'),('Tidak','Tidak',1),('Ya','Tidak',3),('Tidak','Ya',3),('Ya','Ya',8)],'Four observations for two factors; combined actual8, no prediction disclosed.')
table(74,'Catatan peserta menurut status',[('Kelompok','Terdaftar','Absen','Berhasil','Belum'),('P',6,1,3,2),('Q',6,1,4,1)],'Two rows of registered/absent/success/incomplete counts without computed denominators.',1480,460)
assert set(map(int,cards))=={31,61,74}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='286',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='286',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=i*400;sheet.paste(im,(x+(400-im.width)//2,0));label(ImageDraw.Draw(sheet),x+200,259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
