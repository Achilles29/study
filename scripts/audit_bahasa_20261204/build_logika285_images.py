"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-285';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/logika-dan-berpikir-kritis/05-membaca-data-sederhana'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'logika3-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-logika3-data-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
im,d=base('Piktogram keranjang',460,1200)
for x in [200,600,1000]:
 d.arc((x-90,110,x+90,258),180,360,fill=ink,width=12)
 d.polygon([(x-135,190),(x+135,190),(x+100,345),(x-100,345)],fill='#d8b786',outline=ink,width=4)
 for i in [-65,0,65]:d.line((x+i,211,x+i,326),fill='#9d7b4b',width=5)
label(d,600,405,'Legenda: satu gambar berarti 2 keranjang',30)
save(1,im,'Three basket icons; legend written in text without extra basket.')
def axis(title,maxval,step,bars,filename,n,desc):
 im,d=base(title,660,1100)
 top=120;bottom=560;xleft=155;xright=990
 for v in range(0,maxval+1,step):
  y=bottom-(bottom-top)*v/maxval;d.line((xleft,y,xright,y),fill='#bbc9cf',width=2);label(d,109,int(y),str(v),28)
 d.line((xleft,top,xleft,bottom),fill=ink,width=4);d.line((xleft,bottom,xright,bottom),fill=ink,width=4)
 for x,w,v,lab in bars:
  y=bottom-(bottom-top)*v/maxval
  d.rectangle((x-w//2,y,x+w//2,bottom),fill='#77aabd',outline=ink,width=4);label(d,x,610,lab,31)
 save(n,im,desc)
axis('Jumlah keping menurut tinggi batang',6,1,[(375,330,4,'P'),(775,160,6,'Q')],None,11,'Scale 0–6, P wide reaches4, Q narrow reaches6.')
im,d=base('Dua piktogram kupon',520,1280)
label(d,110,167,'A',40)
for i in range(5):
 x=315+i*175;d.polygon([(x,115),(x-48,206),(x+48,206)],fill='#d8ba5f',outline=ink,width=3)
label(d,650,255,'Satu segitiga = 2 kupon',27)
label(d,110,360,'B',40)
for x in [435,785]:
 d.ellipse((x-78,294,x+78,450),fill='#7fb0cd',outline=ink,width=3)
label(d,650,488,'Satu lingkaran = 5 kupon',27)
save(39,im,'Five small triangles value2 each; two large circles value5 each.')
axis('Catatan jumlah kartu utuh',20,5,[(575,290,12.5,'Kartu')],None,43,'Axis 0/5/10/15/20, bar ends precisely halfway between10 and15, no numerical answer label.')
assert set(map(int,cards))=={1,11,39,43}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='285',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='285',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,540),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,248));x=(i%3)*400;y=(i//3)*270;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+259,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
