"""Original diagrams for social studies grade 3."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-317';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/05-menguji-dan-mendebug-program'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'koding3-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-koding3-uji-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)









im,d=base('Enam kartu perintah yang akan diperbaiki',570,1400)
for j,c in enumerate('MKMKMM'):
 x=80+j*210;rr(d,(x,130,x+185,305),blue if c=='M'else warm);label(d,x+92,212,c,52);label(d,x+92,345,str(j+1),25)
label(d,700,435,'M: maju satu petak mengikuti hadap. K: putar kanan seperempat.',25)
label(d,700,505,'Satu tindakan hanya menukar dua kartu yang bertetangga.',26)
save(64,im,'Original six cards M,K,M,K,M,M; legend and swap condition, no corrected sequence shown.')
im,d=base('Tambahan nilai pada tiga pita',590,1280)
for j,(name,vals)in enumerate([('P',[1,0,2,1]),('Q',[1,1,0,2]),('R',[1,0,1,2])]):
 y=105+j*140;label(d,120,y+45,name,35)
 for i,v in enumerate(vals):
  x=270+i*240;rr(d,(x,y,x+155,y+90),blue);label(d,x+78,y+43,f'+{v}',34)
 if j==0:
  for i in range(4):label(d,348+i*240,y-21,str(i+1),21)
label(d,640,554,'Semua pita mulai dari nilai 0.',26)
save(72,im,'Three increment sequences P 1/0/2/1, Q 1/1/0/2, R 1/0/1/2. No cumulative values.')
im,d=base('Hasil pada tiga jenis kartu',660,1180)
for i,t in enumerate('PQR'):label(d,400+i*300,115,'Kartu '+t,31)
for j,(name,vals)in enumerate([('A','MMM'),('B','MBB'),('C','BMB'),('D','BBM')]):
 y=164+j*113;label(d,140,y+43,'Versi '+name,28)
 for i,c in enumerate(vals):
  x=400+i*300;rr(d,(x-105,y,x+105,y+87),warm if c=='M'else blue);label(d,x,y+42,'merah'if c=='M'else'biru',25,'#a02727'if c=='M'else'#24559b')
save(83,im,'Table of exactly A MMM, B MBB, C BMB, D BBM under P/Q/R, no erased result marked.')
assert set(map(int,cards))=={64,72,83}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='317',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='317',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,980),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,465));x=i%2*700;y=i//2*490;sheet.paste(im,(x+(700-im.width)//2,y))
sheet.save(S/'contact.jpg')
