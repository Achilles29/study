"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-263';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-musik/07-ansambel-sederhana'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'musik3-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-musik3-ansambel-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
table(10,'Catatan pemain',[('Pemain','Tugas','Masuk pada'),('Ayu','Melodi','Ketukan 1'),('Bimo','Iringan','Ketukan 3')],'Roles and start counts, no pitch or exact durations.',1250,29)
table(32,'Pola empat ketukan',[('Ketukan','1','2','3','4'),('A','●','—','●','—'),('B','—','●','—','●')],'Alternating disjoint one-beat events.',1100,29)
table(66,'Model kode tugas',[('Ketukan','1','2','3','4','5','6','7','8'),('A','●','●','●','●','—','—','—','—'),('B','—','—','●','●','●','●','—','—'),('C','—','—','—','—','●','●','●','●')],'A/C disjoint; B overlaps both.',1450,27)
table(67,'Catatan tiga saluran',[('Saluran','Tanda masuk','Melodi'),('P','Terbaca','Tidak jelas'),('Q','Terbaca','Jelas'),('R','Belum terbaca','Tidak jelas')],'Only Q has clear melody; R needs readable cue. No real layout.',1450,30)
table(75,'Catatan lima pendengar',[('Versi','Dinamika drum','Saluran','Melodi dikenali'),('P','Kuat','Lama','3 dari 5'),('Q','Lembut','Lama','4 dari 5'),('R','Lembut','Baru','5 dari 5')],'P/Q differ volume, Q/R channel; fictional records.',1490,28)
table(94,'Kartu alat dalam model',[('Pemain','Bagian 1–2','Bagian 3'),('A','P','Q'),('B','Q','R'),('C','R','P')],'Cycle P A→C, Q B→A, R C→B.',1200,29)
table(96,'Hasil delapan kesempatan',[('Versi','Waktu masuk tepat','Melodi jelas'),('P','8 dari 8','4 dari 8'),('Q','7 dari 8','7 dari 8'),('R','6 dari 8','8 dari 8')],'Q meets both thresholds, R needs one timing success.',1300,29)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'musik3-07.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='263',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='263',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,3*250),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,228));x=(i%3)*400;y=(i//3)*250;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+239,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
