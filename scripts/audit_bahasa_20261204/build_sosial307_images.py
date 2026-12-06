"""Original diagrams for social studies grade 3."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-307';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sosial-olimpiade-ips/03-peta-arah-dan-lingkungan-kabupaten-kota'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'sosial3-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sosial3-peta-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)



im,d=base('Empat simbol pada denah',680,1000)
for x,y in [(300,220),(700,220),(300,460),(700,460)]:
 d.rectangle((x-170,y-100,x+170,y+100),fill='white',outline=ink,width=3)
pts=[]
for i in range(10):
 t=-math.pi/2+i*math.pi/5;r=72 if i%2==0 else 31;pts.append((300+r*math.cos(t),220+r*math.sin(t)))
d.polygon(pts,fill=ink)
d.polygon([(700,145),(630,285),(770,285)],fill='#496e9e')
d.ellipse((235,395,365,525),fill='#6d9c65')
d.rectangle((635,395,765,525),fill='#ad79b4')
arrow(d,910,220,910,130);label(d,910,99,'U',31)
label(d,500,630,'Arah utara ke atas',26)
save(68,im,'Star upper left, triangle upper right, circle lower left, square lower right, north arrow.')
im,d=base('Jadwal kendaraan permainan',710,1560)
rows=[['Titik','Waktu P','Waktu Q','Berangkat','Waktu naik','Biaya total'],['A','2 menit','5 menit','5 dan 9','3 menit','2 token'],['B','4 menit','3 menit','4 dan 8','3 menit','2 token'],['C','1 menit','6 menit','5 dan 9','1 menit','1 token'],['D','2 menit','3 menit','3 dan 7','1 menit','3 token']]
widths=[130,230,230,280,260,270]
for j,row in enumerate(rows):
 x=80;y=115+j*100
 for i,v in enumerate(row):
  w=widths[i];d.rectangle((x,y,x+w,y+100),fill=blue if j==0 else 'white',outline=ink,width=3);label(d,x+w//2,y+50,v,29);x+=w
label(d,780,660,'Angka jadwal menunjukkan menit sejak permainan dimulai.',26)
save(95,im,'Exact original times for P/Q, departure choices, vehicle durations and combined cost.')
assert set(map(int,cards))=={68,95}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='307',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='307',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,490),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,445));x=i*700;sheet.paste(im,(x+(700-im.width)//2,0));label(ImageDraw.Draw(sheet),x+350,468,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
