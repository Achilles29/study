"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-302';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/06-energi-dan-perubahan-bentuknya'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'sains3-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sains3-energi-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



im,d=base('Keluaran listrik (data rekaan)',630,1280)
rows=[['Cahaya','Panel kecil','Panel besar'],['Redup','2 satuan','4 satuan'],['Terang','5 satuan','6 satuan']]
for j,row in enumerate(rows):
 for i,v in enumerate(row):
  x=48+393*i;y=115+145*j;d.rectangle((x,y,x+393,y+145),fill=blue if j==0 else 'white',outline=ink,width=3);label(d,x+196,y+72,v,29)
save(62,im,'Four hypothetical panel output values, no experiment directions or comparisons solved.')
im,d=base('Penyimpan energi dalam permainan',480,1450)
rr(d,(55,100,1395,203),blue);label(d,725,148,'Kapasitas 10 token • Awal 4 token',32)
for i,(t,number) in enumerate([('Masuk',8),('Terpakai',5),('Masuk',6),('Terpakai',4)]):
 x=65+i*360;rr(d,(x,260,x+285,410),green if t=='Masuk' else warm);label(d,x+142,300,t,29);label(d,x+142,366,str(number),43)
 if i<3:
  d.line((x+295,335,x+345,335),fill=ink,width=5);d.polygon([(x+345,335),(x+331,323),(x+331,347)],fill=ink)
save(64,im,'Given capacity, initial four tokens and four movement records, no storage totals.')
im,d=base('Dua bagan aliran token energi',680,1500)
# Abstract arrow schema, not circuit wiring.
for j,t in enumerate(['P','Q']):
 x=80+710*j;label(d,x+300,100,'Jalur '+t,32)
 rr(d,(x+200,150,x+400,225),blue);label(d,x+300,187,'Masuk 20',28)
 if t=='P':
  d.line((x+300,225,x+300,345),fill=ink,width=5)
  label(d,x+445,280,'Panas 3',25)
  d.line((x+300,280,x+365,280),fill='#a25628',width=5)
 else:d.line((x+300,225,x+300,345),fill=ink,width=5)
 d.line((x+120,345,x+480,345),fill=ink,width=5)
 for i,k in enumerate([x+120,x+480]):
  d.line((k,345,k,490),fill=ink,width=5);d.polygon([(k,490),(k-11,468),(k+11,468)],fill=ink)
  label(d,k+70,420,'Panas '+('1' if t=='P' else '3'),24)
  rr(d,(k-85,494,k+85,610),warm);label(d,k,552,'Lampu',28)
save(86,im,'Abstract branching ledger of energy tokens; labels of losses only, no wire or output amount.')
assert set(map(int,cards))=={62,64,86}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='302',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='302',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1500,290),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((490,265));x=i*500;sheet.paste(im,(x+(500-im.width)//2,0));label(ImageDraw.Draw(sheet),x+250,280,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
