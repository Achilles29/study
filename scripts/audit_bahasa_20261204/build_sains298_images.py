"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-298';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/02-pancaindra-dan-respons-tubuh'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'sains3-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sains3-indra-{n:03}-v{2 if n==61 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



im,d=base('Ilustrasi bagian depan mata',570,1100)
d.ellipse((170,145,930,435),fill='white',outline=ink,width=4);d.ellipse((420,175,680,410),fill='#b98750',outline=ink,width=4);d.ellipse((495,237,605,347),fill='#222222')
d.line((660,235,785,130,985,130),fill=ink,width=4);label(d,880,102,'Iris',32)
d.line((550,345,550,490,735,490),fill=ink,width=4);label(d,830,490,'Pupil',30)
save(14,im,'Original simplified front-eye cross-section icon, labeled iris and pupil, no copied medical illustration.')
im,d=base('Jalur cahaya menuju mata',480,1200)
rr(d,(90,160,255,355),warm);label(d,172,255,'Buku',30)
d.line((255,258,525,258),fill='#bc8a32',width=9);d.polygon([(530,258),(507,244),(507,272)],fill='#bc8a32')
d.rectangle((535,110,620,410),fill='#536674',outline=ink,width=4);label(d,576,443,'Papan buram',24)
d.ellipse((820,195,1090,320),fill='white',outline=ink,width=4);d.ellipse((920,210,1030,305),fill='#87c9b1',outline=ink,width=3);d.ellipse((957,239,993,277),fill=ink);label(d,955,365,'Mata',28)
save(39,im,'Book and eye with an opaque board between them; ray stops at board.')
im,d=base('Bagian dalam model pendengaran',420,1380)
for i,t in enumerate(['Telinga','Saraf\npendengaran','Otak']):
 x=70+i*450;rr(d,(x,135,x+340,345),blue);label(d,x+170,240,t,35)
 if i<2:
  d.line((x+350,240,x+430,240),fill=ink,width=6);d.polygon([(x+430,240),(x+410,227),(x+410,253)],fill=ink)
save(55,im,'Three anatomical labels and direction only, no specific functions shown.')
im,d=base('Katalog empat keping',600,1320)
for i,(shape,texture) in enumerate([('bulat','licin'),('bulat','beralur'),('persegi','licin'),('persegi','beralur')]):
 x=40+i*310;rr(d,(x,100,x+285,535),blue);label(d,x+142,142,chr(80+i),32)
 box=(x+57,195,x+228,365)
 if shape=='bulat':d.ellipse(box,fill=warm,outline=ink,width=4)
 else:d.rectangle(box,fill=warm,outline=ink,width=4)
 if texture=='beralur':
  for yy in [245,270,295,320]:d.line((x+94,yy,x+191,yy),fill=ink,width=5)
 label(d,x+142,425,shape+'\n'+texture,28)
save(61,im,'P and Q round, R and S square; P/R smooth and Q/S grooved; labels included.')
im,d=base('Banyak tulisan dikenali dari 10 kartu',620,1280)
rows=[['Ukuran huruf','Cahaya redup','Cahaya cukup'],['Kecil','2','6'],['Besar','8','9']]
for j,row in enumerate(rows):
 for i,v in enumerate(row):
  x=48+393*i;y=115+145*j;d.rectangle((x,y,x+393,y+145),fill=blue if j==0 else 'white',outline=ink,width=3);label(d,x+196,y+72,v,29)
save(62,im,'2 by 2 hypothetical results plus headers; comparisons not computed.')
im,d=base('Catatan dua sisi pengamatan',640,1400)
for j,(title,seq) in enumerate([('Nala: mulai dari kiri',['★','☾','●']),('Dito: mulai dari kanan',['☾','▲','●'])]):
 y=125+j*247;label(d,700,y,title,31)
 for i,symbol in enumerate(seq):
  x=385+i*230;rr(d,(x,y+45,x+180,y+190),blue);label(d,x+90,y+118,symbol,66)
save(91,im,'Two separate sequences in reading order; no assembled five-card row.')
assert set(map(int,cards))=={14,39,55,61,62,91}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='298',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='298',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,960),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,285));x=(i%2)*700;y=(i//2)*320;sheet.paste(im,(x+(700-im.width)//2,y));label(ImageDraw.Draw(sheet),x+350,y+305,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
