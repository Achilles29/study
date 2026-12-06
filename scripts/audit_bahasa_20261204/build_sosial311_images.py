"""Original diagrams for social studies grade 3."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-311';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sosial-olimpiade-ips/07-keberagaman-budaya-di-sekitar'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'sosial3-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sosial3-budaya-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)







im,d=base('Waktu yang tersedia',570,1300)
rows=[['Pelaku','Sabtu','Minggu'],['A','Pagi','Siang'],['B','Siang','Sore'],['C','Sore','Pagi']]
widths=[250,460,460]
for j,row in enumerate(rows):
 x=65;y=100+j*100
 for i,v in enumerate(row):
  w=widths[i];d.rectangle((x,y,x+w,y+100),fill=blue if j==0 else 'white',outline=ink,width=3);label(d,x+w//2,y+50,v,31);x+=w
label(d,650,535,'Setiap pelaku memilih satu sesi.',26)
save(69,im,'Available times A Sat morning Sun noon, B Sat noon Sun afternoon, C Sat afternoon Sun morning.')
im,d=base('Penilaian empat rancangan pameran',670,1400)
rows=[['Rancangan','Kejelasan\nmakna','Kesempatan\nmencoba','Kemudahan\nakses'],['P','3','2','2'],['Q','2','3','2'],['R','3','2','1'],['S','2','2','3']]
widths=[280,360,360,270]
for j,row in enumerate(rows):
 x=65;y=100+j*100
 for i,v in enumerate(row):
  w=widths[i];d.rectangle((x,y,x+w,y+100),fill=blue if j==0 else 'white',outline=ink,width=3);label(d,x+w//2,y+50,v,29);x+=w
label(d,700,651,'Angka yang lebih tinggi berarti hasil lebih baik pada tujuan tersebut.',25)
save(73,im,'Exact fictional scores for P/Q/R/S across three distinct criteria.')
assert set(map(int,cards))=={69,73}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='311',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='311',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,490),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,445));x=i*700;sheet.paste(im,(x+(700-im.width)//2,0));label(ImageDraw.Draw(sheet),x+350,468,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
