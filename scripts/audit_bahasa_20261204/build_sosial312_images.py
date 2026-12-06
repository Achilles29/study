"""Original diagrams for social studies grade 3."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-312';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sosial-olimpiade-ips/08-data-sosial-dan-cerita-yang-berimbang'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'sosial3-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sosial3-data-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)








im,d=base('Ringkasan jawaban kenyamanan',600,1400)
rows=[['Kelompok','Nyaman','Tidak nyaman','Belum diketahui'],['P','2','1','3'],['Q','3','1','2']]
widths=[220,300,350,400]
for j,row in enumerate(rows):
 x=65;y=105+j*120
 for i,v in enumerate(row):
  w=widths[i];d.rectangle((x,y,x+w,y+120),fill=blue if j==0 else 'white',outline=ink,width=3);label(d,x+w//2,y+60,v,31);x+=w
label(d,700,535,'Setiap kelompok terdiri dari enam kartu pengguna.',27)
save(68,im,'Group P 2 comfortable/1 no/3 unknown, Q 3/1/2; no identities or solution.')
im,d=base('Hasil latihan menurut tingkat awal',660,1400)
rows=[['Kelompok','Tingkat awal','Jumlah tokoh','Berhasil'],['P','Pemula','6','2'],['P','Berpengalaman','2','2'],['Q','Pemula','2','0'],['Q','Berpengalaman','6','5']]
widths=[220,400,380,270]
for j,row in enumerate(rows):
 x=65;y=100+j*100
 for i,v in enumerate(row):
  w=widths[i];d.rectangle((x,y,x+w,y+100),fill=blue if j==0 else 'white',outline=ink,width=3);label(d,x+w//2,y+50,v,29);x+=w
label(d,700,645,'Data rekaan; kriteria keberhasilan sama untuk semua.',25)
save(95,im,'Four fictional groups with exact denominators and success counts; no calculated aggregate.')
assert set(map(int,cards))=={68,95}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='312',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='312',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,490),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,445));x=i*700;sheet.paste(im,(x+(700-im.width)//2,0));label(ImageDraw.Draw(sheet),x+350,468,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
