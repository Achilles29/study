"""Original diagrams for social studies grade 3."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-310';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sosial-olimpiade-ips/06-produksi-dan-perjalanan-barang'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'sosial3-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sosial3-produksi-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)






im,d=base('Jadwal pemakaian peti',800,1400)
rows=[['Kiriman','Berangkat (pagi)','Kembali (akhir hari)'],['A','Senin','Rabu'],['B','Senin','Kamis'],['C','Selasa','Rabu'],['D','Rabu','Kamis'],['E','Rabu','Jumat'],['F','Kamis','Jumat']]
widths=[280,450,530]
for j,row in enumerate(rows):
 x=70;y=100+j*87
 for i,v in enumerate(row):
  w=widths[i];d.rectangle((x,y,x+w,y+87),fill=blue if j==0 else 'white',outline=ink,width=3);label(d,x+w//2,y+43,v,29);x+=w
label(d,700,753,'Peti baru dapat dipakai lagi pagi berikutnya.',27)
save(81,im,'Exact six departure-return intervals, day-end rules, no peak count shown.')
im,d=base('Tiga peti dan satu kantong',760,1400)
for i,num in enumerate([6,5,4]):
 x=65+i*440;rr(d,(x,125,x+390,405),blue)
 label(d,x+195,169,f'Peti {i+1}',30)
 for k in range(num):
  xx=x+77+(k%3)*90; yy=220+(k//3)*70
  d.ellipse((xx,yy,xx+48,yy+48),fill='#7396a5',outline=ink,width=2)
 label(d,x+195,372,f'{num} barang',27)
rr(d,(240,490,1160,670),warm);label(d,700,530,'Kantong tambahan',30);label(d,700,603,'1 P     +     2 Q     +     3 R',32)
label(d,700,720,'Isi setiap peti hanya satu jenis, ketiga jenis berbeda.',27)
save(83,im,'Three unknown types represented by 6,5,4 neutral counters; additional bag known 1P 2Q 3R.')
assert set(map(int,cards))=={81,83}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='310',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='310',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,490),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,445));x=i*700;sheet.paste(im,(x+(700-im.width)//2,0));label(ImageDraw.Draw(sheet),x+350,468,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
