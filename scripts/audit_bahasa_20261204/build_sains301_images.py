"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-301';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/05-bahan-dan-perubahan-wujud'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'sains3-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sains3-wujud-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



im,d=base('Model pembagian massa pada satu batas',640,1360)
rr(d,(55,112,820,570),'white',24);label(d,437,154,'Bagian isi yang tercatat',31)
for i,(t,m,c) in enumerate([('Es','19 g',blue),('Air di dasar','17 g',green),('Tetes penutup','3 g',warm),('Uap','?', '#e4e6e8')]):
 x=100+350*(i%2);y=210+165*(i//2);rr(d,(x,y,x+315,y+140),c);label(d,x+157,y+42,t,26);label(d,x+157,y+101,m,38)
rr(d,(865,112,1300,570),blue);label(d,1082,175,'Bacaan massa',31)
label(d,1082,262,'Kotak + isi',28);label(d,1082,316,'47 g',42)
label(d,1082,435,'Kotak kosong',28);label(d,1082,492,'7 g',42)
save(61,im,'Data box and components; unknown gas represented by question mark, no physical vessel or apparatus.')
im,d=base('Kehilangan massa air (data model)',650,1400)
rows=[['Permukaan','Tanpa aliran udara','Dengan aliran udara'],['Sempit','2 g','5 g'],['Lebar','4 g','7 g']]
for j,row in enumerate(rows):
 for i,v in enumerate(row):
  x=50+433*i;y=115+150*j;d.rectangle((x,y,x+433,y+150),fill=blue if j==0 else 'white',outline=ink,width=3);label(d,x+216,y+75,v,28)
save(64,im,'Four hypothetical recorded values, no apparatus or procedures.')
assert set(map(int,cards))=={61,64}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='301',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='301',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,490),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,445));x=i*700;sheet.paste(im,(x+(700-im.width)//2,0));label(ImageDraw.Draw(sheet),x+350,468,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
