"""Original diagrams for social studies grade 3."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-305';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sosial-olimpiade-ips/01-peran-tugas-dan-interaksi-sekitar'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'sosial3-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sosial3-peran-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)

im,d=base('Bagan hubungan tugas',650,1100)
pos={'A':(120,180),'B':(120,390),'C':(340,180),'D':(340,390),'E':(610,285),'F':(900,285),'G':(610,110),'H':(610,480)}
def dashed(d,x,y,xx,yy):
 dx=xx-x;dy=yy-y;ll=math.hypot(dx,dy);ux=dx/ll;uy=dy/ll
 for k in range(0,int(ll)-20,25):
  e=min(k+13,ll-20);d.line((x+k*ux,y+k*uy,x+e*ux,y+e*uy),fill='#b35a24',width=5)
 theta=math.atan2(dy,dx);size=18
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill='#b35a24')
for a,b in [('A','C'),('B','D'),('C','E'),('D','E'),('E','F'),('C','G'),('D','H')]:
 x,y=pos[a];xx,yy=pos[b];dx=xx-x;dy=yy-y;l=math.hypot(dx,dy);ux=dx/l;uy=dy/l
 (dashed if b in 'GH' else arrow)(d,x+45*ux,y+45*uy,xx-45*ux,yy-45*uy)
for t,(x,y) in pos.items():
 d.ellipse((x-43,y-43,x+43,y+43),fill=warm if t in 'GH' else blue,outline=ink,width=3);label(d,x,y,t,31)
label(d,550,590,'Tepat satu panah putus-putus berlaku',27)
save(69,im,'Five certain edges A-C B-D C-E D-E E-F; one of two dashed edges C-G or D-H.')
im,d=base('Cakupan kebutuhan ruang',650,1420)
rows=[['Rancangan','Jalur','Tenang','Perawatan','Informasi','Jadwal','Kupon'],['P','✓','✓','—','—','—','2'],['Q','✓','—','✓','—','—','3'],['R','—','—','✓','✓','—','2'],['S','—','—','—','✓','✓','1']]
widths=[220,160,160,220,200,160,180]
for j,row in enumerate(rows):
 x=60;y=105+j*92
 for i,v in enumerate(row):
  w=widths[i];d.rectangle((x,y,x+w,y+92),fill=blue if j==0 else ('#e1f0dd' if v=='✓' else 'white'),outline=ink,width=3);label(d,x+w//2,y+46,v,28 if i==0 else 25);x+=w
label(d,710,600,'✓ = kebutuhan terpenuhi   — = belum tercakup',25)
save(78,im,'Four designs with exact five need coverage and costs; no solution shown.')
assert set(map(int,cards))=={69,78}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='305',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='305',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,490),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,445));x=i*700;sheet.paste(im,(x+(700-im.width)//2,0));label(ImageDraw.Draw(sheet),x+350,468,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
