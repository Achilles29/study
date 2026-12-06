"""Original diagrams for social studies grade 3."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-321';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-04-sd/bank-soal/bahasa-indonesia/01-membaca-teks-informasi-dan-menemukan-gagasan-utama'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'indonesia4-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-indonesia4-informasi-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)









im,d=base('Hasil pengujian tiga letak papan',680,1450)
cols=['Terlihat dari\nmeja masuk','Terlihat dari\nlorong samping','Jalur kursi roda\ntidak terhalang','Tulisan terbaca\ndari meja masuk']
for i,t in enumerate(cols):label(d,410+i*300,108,t,25)
data=[('A',['Ya','Tidak','Belum dicatat','Ya']),('B',['Ya','Ya','Tidak','Belum dicatat']),('C',['Ya','Ya','Ya','Tidak'])]
for j,(name,vals) in enumerate(data):
 y=175+j*145;label(d,120,y+48,'Tempat '+name,30)
 for i,val in enumerate(vals):
  x=410+i*300;rr(d,(x-133,y,x+133,y+96),green if val=='Ya'else warm if val=='Tidak'else blue)
  label(d,x,y+48,val,25)
label(d,725,625,'Tujuan: papan terbaca dari dua arah dan jalur tetap lapang.',26)
save(77,im,'Table repeats text evidence; unknown where source omits A pathway/B readability, no extrapolated result.')
im,d=base('Pola pita selipan pada empat jalur dasar',620,1280)
for i in range(4):
 x=300+i*240;label(d,x,110,'Jalur '+str(i+1),27)
 d.rounded_rectangle((x-53,152,x+53,493),radius=8,fill='#a8c7e5',outline=ink,width=3)
# a diagram for row one only (orange horizontal intersect passes alternately)
d.rectangle((170,213,1150,273),fill='#edc477',outline=ink,width=3)
# restore blue in front for below crossings 2,4
for i in [1,3]:
 x=300+i*240;d.rectangle((x-53,193,x+53,293),fill='#a8c7e5',outline=ink,width=3)
label(d,85,243,'Baris\n1',25)
for i,v in enumerate(['Atas','Bawah','Atas','Bawah']):
 x=300+i*240;label(d,x,329,v,23)
label(d,85,421,'Baris\n2',25)
for i in range(4):
 x=300+i*240;rr(d,(x-91,378,x+91,464),'white');label(d,x,421,'?',34)
label(d,640,567,'Pita selipan berwarna jingga; pita dasar berwarna biru.',27)
save(95,im,'Four vertical base strips and first orange row crosses over1/3, under2/4; second row blank.')
assert set(map(int,cards))=={77,95}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='321',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='321',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,550),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,525));sheet.paste(im,(i*700+(700-im.width)//2,0))
sheet.save(S/'contact.jpg')
