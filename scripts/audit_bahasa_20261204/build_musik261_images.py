"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-261';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-musik/05-alat-musik-ritmis'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'musik3-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-musik3-ritmis-{n:03}-v{2 if n==3 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
im,d=base('Marakas',530)
for cx,cy,col in [(440,220,warm),(660,220,green)]:
 rr(d,(cx-23,cy+70,cx+23,432),'#a87a56',12)
 d.ellipse((cx-92,cy-94,cx+92,cy+101),fill=col,outline=ink,width=5)
 d.arc((cx-80,cy-65,cx+80,cy+60),195,345,fill=ink,width=5)
save(1,im,'Original stylized pair of maracas, no construction or technical instructions.')
im,d=base('Empat alat musik',540,1440)
for i,t in enumerate(['Tamborin','Kendang','Pianika','Gitar']):
 x=30+i*356;rr(d,(x,110,x+325,480),'white',20);cx=x+162
 if i==0:
  d.ellipse((cx-114,158,cx+114,386),fill='#f0ce91',outline=ink,width=5)
  d.ellipse((cx-76,196,cx+76,348),fill='white',outline=ink,width=4)
  for k in range(8):
   ang=2*math.pi*k/8;xx=cx+97*math.cos(ang);yy=272+97*math.sin(ang)
   d.ellipse((xx-16,yy-13,xx+16,yy+13),fill='#a4b7bf',outline=ink,width=3)
 elif i==1:
  d.polygon([(cx-113,190),(cx+113,190),(cx+75,347),(cx-75,347)],fill='#ae845f',outline=ink)
  d.ellipse((cx-113,155,cx+113,226),fill=warm,outline=ink,width=4)
  d.ellipse((cx-75,317,cx+75,369),fill=warm,outline=ink,width=4)
  for dx in [-65,-25,25,65]:d.line((cx+dx,223,cx+dx*.65,338),fill='#594d40',width=3)
 elif i==2:
  rr(d,(cx-117,219,cx+117,331),blue,10);d.line((cx-115,274,cx-140,274,cx-140,204,cx-114,204),fill=ink,width=10);rr(d,(cx-115,192,cx-90,214),ink,5)
  for k in range(9):
   d.rectangle((cx-100+k*22,244,cx-79+k*22,314),fill='white',outline=ink,width=2)
  for k in [0,1,3,4,5,7]:d.rectangle((cx-86+k*22,244,cx-72+k*22,282),fill=ink)
 else:
  d.ellipse((cx-80,260,cx+80,391),fill=warm,outline=ink,width=4)
  d.ellipse((cx-58,221,cx+58,323),fill=warm,outline=ink,width=4)
  d.rectangle((cx-17,147,cx+17,298),fill='#b98d63',outline=ink,width=3)
  d.ellipse((cx-24,275,cx+24,323),fill=ink)
  for dx in [-8,-2,5,11]:d.line((cx+dx,153,cx+dx,344),fill='#e3cba0',width=2)
 label(d,cx,442,t,27)
save(3,im,'Original labelled stylized tambourine with metal jingles, drum, melodica keys, guitar.')
table(61,'Pita delapan ketukan',[('Ketukan','1','2','3','4','5','6','7','8'),('Kendang','●','—','—','●','—','—','●','—'),('Marakas','—','●','—','●','—','●','—','●')],'Only columns3 and5 are empty; both present4.',1510,27)
table(63,'Catatan tiga rekaman',[('Klip','Ukuran wadah','Bahan isi','Pola gerak'),('P','Ukuran I','Jenis I','Pola X'),('Q','Ukuran I','Jenis II','Pola X'),('R','Ukuran II','Jenis II','Pola X')],'P/Q differ only in generic material labels; no actual build or quantity data.',1490,28)
im,d=base('Pita durasi dua sampel',540,1400)
x0=215;cw=180
for i in range(6):label(d,x0+(i+.5)*cw,102,str(i+1),29)
for j,(name,ls) in enumerate([('A',[(1,1),(3,3)]),('B',[(5,6)])]):
 y=145+j*165;label(d,105,y+55,name,32)
 for i in range(6):d.rectangle((x0+i*cw,y,x0+(i+1)*cw,y+115),fill='white',outline=ink,width=3)
 for start,end in ls:
  rr(d,(x0+(start-1)*cw+8,y+10,x0+end*cw-8,y+105),blue if name=='A'else warm,12)
  label(d,x0+(start+end-1)*cw/2,y+57,'Bunyi',26)
save(73,im,'A one-beat samples at1,3 and B one two-beat sample at5–6; silence2 and4.')
table(91,'Tiga sampel iringan',[('Kode','Durasi contoh','Narator terdengar?'),('A','1 ketukan','Tidak jelas'),('B','1 ketukan','Jelas'),('C','2 ketukan (dering)','Jelas')],'B short clear, C longer clear, A obscures narrator; fictional data.',1500,29)
table(96,'Catatan waktu dan dinamika',[('Klip','Waktu awal bunyi (detik)','Dinamika'),('P','0, 2, 4','Lembut'),('Q','0, 2, 4','Kuat'),('R','0, 1, 2','Lembut'),('S','0, 1, 2','Kuat')],'P/Q both two-second spacing; P/R same dynamics with shorter interval.',1500,28)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'musik3-05.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='261',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='261',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,3*250),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,228));x=(i%3)*400;y=(i//3)*250;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+239,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
