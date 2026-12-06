"""Original diagrams for social studies grade 3."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-308';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sosial-olimpiade-ips/04-bentang-alam-dan-kehidupan-masyarakat'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'sosial3-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sosial3-bentang-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)




im,d=base('Waktu tempuh pada dua musim',700,1400)
rows=[['Calon','P: kering','Q: kering','P: hujan','Q: hujan'],['A','2','8','4','9'],['B','4','5','6','6'],['C','3','6','7','5'],['D','1','4','10','4']]
widths=[210,270,270,270,270]
for j,row in enumerate(rows):
 x=55;y=105+j*100
 for i,v in enumerate(row):
  w=widths[i];d.rectangle((x,y,x+w,y+100),fill=blue if j==0 else 'white',outline=ink,width=3);label(d,x+w//2,y+50,v,29);x+=w
label(d,700,652,'Seluruh angka dalam menit; data rekaan.',27)
save(64,im,'Exact four location comparison, four times per row, all minutes.')
im,d=base('Petak tema dan paket kartu',760,1400)
for i in range(4):
 x=90+i*310;rr(d,(x,100,x+250,215),blue);label(d,x+125,157,'Dataran',27)
for i in range(2):
 x=400+i*310;rr(d,(x,240,x+250,355),green);label(d,x+125,297,'Lereng',27)
label(d,700,409,'Paket yang tersedia',30)
data=[('K','1 dataran + 1 lereng','3 poin'),('B','2 dataran','4 poin'),('T','1 lereng','1 poin')]
for i,(k,cond,score)in enumerate(data):
 x=70+i*445;rr(d,(x,460,x+400,685),warm);label(d,x+200,505,k,34);label(d,x+200,572,cond,25);label(d,x+200,644,score,29)
label(d,700,725,'Sedikitnya satu paket T harus dipakai.',25)
save(76,im,'Four dataran and two lereng slots, exact symbolic packages K/B/T.')
assert set(map(int,cards))=={64,76}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='308',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='308',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,490),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,445));x=i*700;sheet.paste(im,(x+(700-im.width)//2,0));label(ImageDraw.Draw(sheet),x+350,468,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
