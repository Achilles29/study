"""Original object pictures and demonstrative-distance model, retain original diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-227';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-inggris/03-benda-serta-tempat-sekolah'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=25,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(title,h=550,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'eng3-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-eng3-sekolah-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
def ruler(d,x,y,w,h,c):
 rr(d,(x,y,x+w,y+h),c,11)
 # 0 through10, evenly spaced; additional half division marks
 x0=x+35;L=w-70
 for k in range(21):
  xx=x0+L*k/20;l=h*.34 if k%2==0 else h*.18
  d.line((xx,y+5,xx,y+5+l),fill=ink,width=3)
  if k%2==0:label(d,xx,y+h*.72,str(k//2),18)
im,d=base('School object',420)
ruler(d,130,157,840,116,'#f4d68c')
save(2,im,'Single ruler with evenly spaced graduations 0 through10; no English answer in drawing.')
im,d=base('School object',440)
# pointed wooden yellow pencil with distinct lead, eraser and metal band
rr(d,(170,193,821,256),'#f2c45d',4)
d.line((180,212,797,212),fill='#b8873b',width=2);d.line((180,237,797,237),fill='#b8873b',width=2)
d.polygon([(170,193),(170,256),(75,224)],fill='#edbf91',outline=ink)
d.polygon([(75,224),(105,214),(105,234)],fill=ink,outline=ink)
rr(d,(800,193,858,256),'#c9d3d8',4);rr(d,(858,193,934,256),'#e99d9c',13)
save(5,im,'Single sharpened wooden pencil with lead, ferrule and eraser.')
def desk(d,x,y,w=250):
 d.polygon([(x,y),(x+w,y),(x+w-30,y-40),(x+30,y-40)],fill='#e3b47f',outline=ink)
 rr(d,(x,y,x+w,y+28),'#c79a71',4)
 for xx in [x+18,x+w-32]:rr(d,(xx,y+26,xx+15,y+146),'#91a9b6',3)
im,d=base('Near the speaker',490)
for x in [105,425,745]:desk(d,x,215)
label(d,550,412,'Near',30)
save(14,im,'Three distinct model desks near speaker, no chairs; no object label.')
def book(d,x,y,c):
 rr(d,(x,y,x+112,y+148),c)
 d.line((x+18,y+10,x+18,y+138),fill=ink,width=3)
 d.line((x+38,y+39,x+86,y+39),fill='white',width=5)
def bag(d,x,y):
 d.arc((x-28,y-35,x+28,y+30),180,360,fill=ink,width=9)
 rr(d,(x-67,y,x+67,y+157),'#a9cddb',24);rr(d,(x-48,y+86,x+48,y+139),'#d8eaf0')
im,d=base('Near and far',570)
# Schematic tabletop model: badges mark relative regions, not real geography
rr(d,(60,119,1040,453),'white',24)
d.line((550,136,550,434),fill='#91abb9',width=3)
label(d,308,157,'Near',29);label(d,790,157,'Far',29)
book(d,204,216,'#81b1ca');book(d,352,216,'#e8b66f');bag(d,796,217)
rr(d,(128,475,482,535),warm,25);label(d,305,505,'Speaker',27)
save(32,im,'Two books in near zone adjacent to speaker label, one bag in far zone.')
im,d=base('Near the speaker',490)
ruler(d,170,130,760,105,'#f4d68c');ruler(d,170,263,760,105,'#a6d0df')
label(d,550,433,'Near',27)
save(58,im,'Exactly two distinct rulers near speaker, yellow and blue, graduation marks.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='227',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='227',cards=cards),ensure_ascii=False,indent=2)+'\n')
print(len(files))
