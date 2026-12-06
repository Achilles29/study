"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-260';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-musik/04-teknik-vokal-awal'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'musik3-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-musik3-vokal-{n:03}-v{2 if n==88 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
im,d=base('Dua frasa dan jeda',490)
for x,t,c in [(80,'Frasa pertama',blue),(760,'Frasa kedua',warm)]:
 rr(d,(x,170,x+260,330),c,19);label(d,x+130,250,t,28)
rr(d,(430,170,670,330),'white',19);label(d,550,250,'Jeda',34)
arrow(d,(350,250),(421,250),'#5f8395',6);arrow(d,(680,250),(751,250),'#5f8395',6)
save(4,im,'Two phrase cards separated by labelled rest, no actual breath instruction.')
im,d=base('Perbandingan tinggi nada',540,1200)
for y in [170,280,390]:d.line((220,y,1020,y),fill='#cbd8df',width=3)
d.ellipse((410,116,530,224),fill=blue,outline=ink,width=4);label(d,470,170,'Contoh',21)
d.ellipse((725,336,845,444),fill=warm,outline=ink,width=4);label(d,785,390,'P',31)
label(d,115,170,'Tinggi',26);label(d,115,390,'Rendah',26)
save(27,im,'Example high, recorded P low; no volume/tempo information.')
def strip(n,title,labels,blocks,desc):
 im,d=base(title,460,1500);x0=47;cw=(1500-94)/len(labels);y=150
 for i,t in enumerate(labels):
  x=x0+i*cw;label(d,x+cw/2,111,t,25);d.rectangle((x,y,x+cw,y+134),fill='white',outline=ink,width=3)
 for a,b,t,c in blocks:
  rr(d,(x0+(a-1)*cw+5,y+10,x0+b*cw-5,y+124),c,11);label(d,x0+(a+b-1)*cw/2,y+66,t,26)
 save(n,im,desc)
strip(61,'Pita dua frasa',[str(i)for i in range(1,10)],[(1,2,'Kata 1',blue),(3,4,'Kata 2',blue),(5,6,'Kata 3',blue),(7,8,'Jeda','white'),(9,9,'Awal',warm)],'Words occupy1–6, gap7–8, second phrase starts9.')
table(75,'Tiga catatan klip',[('Klip','Kata (K)','Nada (N)','Waktu (W)'),('A','Belum','Ya','Ya'),('B','Ya','Ya','Belum'),('C','Ya','Belum','Belum')],'Missing A K, B W, C N and W; four criteria.')
table(76,'Dua pita delapan ketukan',[('Ketukan','1','2','3','4','5','6','7','8'),('A','●','●','●','●','—','—','●','●'),('B','●','●','—','—','●','●','●','●')],'A sounds1-4,7-8; B1-2,5-8. A silence5-6, B silence3-4.',1450,28)
table(80,'Tiga catatan klip',[('Kode','Tanda batas','Tempo','Kata akhir lengkap'),('P','Tidak','Tempo awal','3 dari 5'),('Q','Ya','Lebih lambat','5 dari 5'),('R','Ya','Tempo awal','4 dari 5')],'P/R comparable on tempo, outcome 3 vs4 of5.',1500,26)
table(100,'Rubrik tiga kriteria',[('Nama','Kata utuh','Nada awal','Waktu masuk'),('Rani','Ya','Tidak','Ya'),('Dito','Tidak','Ya','Ya'),('Sari','Ya','Ya','Tidak')],'Weighted scores 3,3,4; Sari missing time only.',1400,28)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'musik3-04.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='260',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='260',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,3*250),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,228));x=(i%3)*400;y=(i//3)*250;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+239,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
