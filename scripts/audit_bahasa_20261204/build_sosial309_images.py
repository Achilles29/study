"""Original diagrams for social studies grade 3."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-309';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sosial-olimpiade-ips/05-kebutuhan-uang-dan-pilihan-ekonomi'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'sosial3-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sosial3-ekonomi-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)





im,d=base('Paket penanda dan lem',660,1350)
for i,(name,n,l,cost)in enumerate([('P',4,1,'Rp2.000'),('Q',3,2,'Rp3.000'),('R',2,0,'Rp1.000')]):
 x=65+i*410;rr(d,(x,125,x+385,550),blue if i==0 else green if i==1 else warm);label(d,x+192,175,'Paket '+name,36)
 for k in range(n):
  xx=x+52+k*70;d.rounded_rectangle((xx,240,xx+46,325),radius=7,fill='#6a8ca8',outline=ink,width=2)
 label(d,x+192,363,f'{n} penanda',27)
 for k in range(l):
  xx=x+145+k*70;d.rounded_rectangle((xx,390,xx+46,454),radius=6,fill='#e4b56a',outline=ink,width=2);d.rectangle((xx+12,378,xx+34,390),fill=ink)
 label(d,x+192,480,f'{l} lem kecil',24);label(d,x+192,517,cost,30)
label(d,675,615,'Paket utuh; persediaan cukup.',27)
save(66,im,'P4 markers/1 glue/2000; Q3/2/3000; R2/0/1000, no actual currency image.')
im,d=base('Penawaran hasil cetak',680,1510)
rows=[['Toko','Tunggu','Cetak','Kirim','Harga','Ongkos'],['A','15 menit','10 menit','10 menit','Rp2.000','Rp0'],['B','0 menit','10 menit','15 menit','Rp3.000','Rp1.000'],['C','5 menit','10 menit','5 menit','Rp4.000','Rp0'],['D','5 menit','10 menit','5 menit','Rp2.000','Rp3.000']]
widths=[130,250,250,250,265,265]
for j,row in enumerate(rows):
 x=50;y=100+j*100
 for i,v in enumerate(row):
  w=widths[i];d.rectangle((x,y,x+w,y+100),fill=blue if j==0 else 'white',outline=ink,width=3);label(d,x+w//2,y+50,v,29);x+=w
label(d,755,642,'Harga rekaan; jumlahkan harga dengan ongkos.',26)
save(87,im,'Four shops with exact waiting, printing, shipping and cost fields, all hypothetical.')
assert set(map(int,cards))=={66,87}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='309',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='309',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,490),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,445));x=i*700;sheet.paste(im,(x+(700-im.width)//2,0));label(ImageDraw.Draw(sheet),x+350,468,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
