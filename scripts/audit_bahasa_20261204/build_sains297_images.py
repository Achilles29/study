"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-297';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/01-pertanyaan-ilmiah-dan-pengukuran'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'sains3-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sains3-ukur-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)


im,d=base('Empat keping sepanjang buku',470,1200)
rr(d,(120,105,1080,200),warm);label(d,600,150,'Buku',32)
for i in range(4):
 x=120+i*240;d.rectangle((x,230,x+240,345),fill=blue if i%2==0 else green,outline=ink,width=3);label(d,x+120,285,'3 cm',32)
for i in range(5):
 x=120+240*i;d.line((x,352,x,395),fill=ink,width=5)
save(34,im,'Four equal blocks, labeled 3 cm each, and five boundaries.')
im,d=base('Catatan dua jam model',560,1280)
for i,(title,a,b) in enumerate([('Saat pemeriksaan','Acuan: 10','P: 13     Q: 8'),('Saat kejadian','Mulai: P = 14','Selesai: Q = 25')]):
 x=70+i*635;rr(d,(x,110,x+540,475),blue);label(d,x+270,165,title,29);rr(d,(x+45,220,x+495,310),'white');rr(d,(x+45,340,x+495,430),'white');label(d,x+270,265,a,35);label(d,x+270,385,b,32)
save(68,im,'Calibration readings and event endpoints, no corrected times.')
im,d=base('Tambahan waktu menurut posisi uji',400,1200)
for i in range(4):
 x=55+i*285;rr(d,(x,120,x+245,330),green);label(d,x+122,170,'Posisi '+str(i+1),28);label(d,x+122,258,'+'+str(i)+' detik',36)
save(86,im,'Four trial slots and their offsets, no assigned order.')
im,d=base('Tiga kemungkinan isi kotak',530,1320)
for i,ws in enumerate([[5,5,2],[5,2,2],[2,2,2]]):
 x=55+i*425;rr(d,(x,100,x+380,450),blue);label(d,x+190,150,chr(80+i),38)
 for j,w in enumerate(ws):
  xx=x+30+j*115;rr(d,(xx,235,xx+95,340),warm if w==5 else green);label(d,xx+47,287,str(w)+' g',28)
 label(d,x+190,405,'Kotak kosong: 1 g',24)
save(93,im,'Three possible sets of three masses and common box mass, no total.')
assert set(map(int,cards))=={34,68,86,93}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='297',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='297',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,650),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,290));x=(i%2)*700;y=(i//2)*325;sheet.paste(im,(x+(700-im.width)//2,y));label(ImageDraw.Draw(sheet),x+350,y+310,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
