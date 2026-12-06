"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-295';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/informatika-dan-literasi-digital/07-karya-digital-dan-hak-cipta'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'digital3-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-digital3-karya-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)


def table(n,title,rows,desc,width=1400,height=650,widths=None):
 im,d=base(title,height,width)
 widths=widths or [(width-100)//len(rows[0])]*len(rows[0]);rh=(height-150)//len(rows)
 for ri,row in enumerate(rows):
  x=50;y=100+ri*rh
  for ci,v in enumerate(row):
   cw=widths[ci];d.rectangle((x,y,x+cw,y+rh),fill=blue if ri==0 else 'white',outline=ink,width=2);label(d,x+cw//2,y+rh//2,str(v),29);x+=cw
 save(n,im,desc)

im,d=base('Baris kredit yang diperlukan',500,1200)
for i,n in enumerate([2,2,1,1]):
 x=45+i*290;rr(d,(x,100,x+260,430),blue);label(d,x+130,145,'Gambar '+chr(65+i),29)
 for j in range(n):
  y=225+j*75;rr(d,(x+45,y,x+215,y+52),'white');label(d,x+130,y+26,'Kredit',24)
 label(d,x+130,398,f'{n} baris',24)
save(83,im,'Four individual credit block lengths, no packing or assignment.')
im,d=base('Cetakan yang sudah dibuat',500,1400)
for i in range(3):
 x=70+i*450;rr(d,(x,110,x+360,400),blue);label(d,x+180,145,['Buku lengkap','Sampul tambahan 1','Sampul tambahan 2'][i],27)
 if i==0:
  for j,k in enumerate(['Sampul: P','Isi: P','Isi: P']):
   rr(d,(x+35,200+j*57,x+325,248+j*57),'white');label(d,x+180,224+j*57,k,24)
 else:
  rr(d,(x+35,200,x+325,248),'white');label(d,x+180,224,'Sampul: P',24)
  label(d,x+180,320,'Isi belum dicetak',25)
save(85,im,'Existing book with three P uses and two additional P covers without contents, no totals or answer.')
im,d=base('Ketersediaan baris pada dua keluaran',650,1250)
for col,(title,start,end) in enumerate([('Layar',1,5),('Cetak',2,6)]):
 x=95+col*620;label(d,x+240,100,title,34)
 for i in range(1,7):
  y=135+(i-1)*73
  color='#edeef0' if not start<=i<=end else warm if i in [2,3] else 'white'
  rr(d,(x,y,x+470,y+65),color)
  label(d,x+57,y+32,str(i),27)
  label(d,x+277,y+32,'Di luar tampilan' if not start<=i<=end else 'Petunjuk' if i in [2,3] else 'Kosong',26)
save(91,im,'Rows visible and occupied in two outputs; available rows not highlighted as answer.')
assert set(map(int,cards))=={83,85,91}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='295',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='295',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,270),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=i*400;sheet.paste(im,(x+(400-im.width)//2,0));label(ImageDraw.Draw(sheet),x+200,259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
