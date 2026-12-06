"""Original diagrams for social studies grade 3."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-315';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/03-kondisi-dan-logika-pilihan'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'koding3-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-koding3-kondisi-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)









im,d=base('Delapan kartu dengan tiga ciri',780,1440)
from itertools import product
palette={'M':'#cd4942','B':'#3176c7','K':'#d7ac35'}
for j,(c,t,s) in enumerate(product('MB','OK','kB')):
 x=65+(j%4)*350;y=105+(j//4)*310
 rr(d,(x,y,x+290,y+245),'white')
 q=44 if s=='k' else 65;cx=x+145;cy=y+89;box=(cx-q,cy-q,cx+q,cy+q)
 if t=='O':d.ellipse(box,fill=palette[c],outline=ink,width=3)
 else:d.rectangle(box,fill=palette[c],outline=ink,width=3)
 label(d,cx,y+190,('Merah' if c=='M' else 'Biru')+' / '+('bulat'if t=='O'else 'kotak')+'\n'+('kecil'if s=='k'else 'besar'),21)
save(62,im,'All 8 cards: two colours, two shapes, two sizes, not selected or marked.')
im,d=base('Empat jenis kartu uji',450,1240)
for j,(g,b)in enumerate([(True,True),(True,False),(False,True),(False,False)]):
 x=37+j*307;y=105;rr(d,(x,y,x+270,y+270),'white')
 if g:
  for off in [50,72,94]:d.line((x+27,y+off,x+105,y+off),fill=ink,width=5)
 if b:
  cx=x+185;cy=y+73;pts=[(cx+(42 if i%2==0 else 18)*math.sin(i*math.pi/5),cy-(42 if i%2==0 else 18)*math.cos(i*math.pi/5))for i in range(10)];d.polygon(pts,fill='#eacb68',outline=ink)
 label(d,x+135,y+181,('Bergaris' if g else 'Tanpa garis')+'\n'+('Berbintang'if b else 'Tanpa bintang'),25)
save(82,im,'Exactly four possible feature pairs (yes/yes,yes/no,no/yes,no/no); no rule outputs shown.')
im,d=base('Enam label: warna dan bentuk',530,1360)
for i,(c,t)in enumerate(product('MBK','OK')):
 x=30+i*220;y=115;rr(d,(x,y,x+200,y+305),'white')
 cx=x+100;cy=y+100;q=55;box=(cx-q,cy-q,cx+q,cy+q)
 if t=='O':d.ellipse(box,fill=palette[c],outline=ink,width=3)
 else:d.rectangle(box,fill=palette[c],outline=ink,width=3)
 label(d,cx,y+233,{'M':'Merah','B':'Biru','K':'Kuning'}[c]+'\n'+('bulat'if t=='O'else 'kotak'),24)
label(d,680,480,'Pilih menurut aturan, bukan menurut urutan kartu.',25)
save(94,im,'All six colour-shape combinations, no selection indicated.')
assert set(map(int,cards))=={62,82,94}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='315',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='315',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1440,1040),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((710,490));x=i%2*720;y=i//2*520;sheet.paste(im,(x+(720-im.width)//2,y))
sheet.save(S/'contact.jpg')
