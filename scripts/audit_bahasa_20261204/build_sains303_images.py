"""Original visual-art diagrams for class 3 three dimensional art exercises."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-303';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/07-gaya-gerak-dan-pancaindra'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'sains3-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sains3-gaya-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink,w=7):
 d.line((x,y,xx,yy),fill=c,width=w)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)
im,d=base('Dua gaya pada satu kotak model',480,1200)
rr(d,(485,175,715,340),blue);label(d,600,255,'Kotak',36)
arrow(d,185,257,475,257);arrow(d,1015,257,725,257)
label(d,328,205,'Gaya 1',30);label(d,870,205,'Gaya 2',30)
label(d,600,408,'Keduanya sama besar; kotak awalnya diam.',27)
save(13,im,'Symmetric arrows on one model box with stated equal magnitude; no action on a person or actual setup.')
im,d=base('Dua benda dan dua gaya interaksi',580,1300)
rr(d,(230,200,640,390),blue);rr(d,(660,200,1070,390),green);label(d,435,282,'A',45);label(d,865,282,'B',45)
# Arrow for force on A points left and ends on A; force on B points right and ends on B.
arrow(d,650,368,390,368,'#b66a2b');arrow(d,650,340,910,340,'#2a679a')
label(d,330,447,'Gaya B pada A',26);label(d,970,447,'Gaya A pada B',26)
d.line((230,200,200,200,200,405,230,405),fill=ink,width=7);label(d,115,300,'Dukungan\npada A',24)
label(d,650,523,'Dua panah interaksi sama besar, pada benda berbeda.',27)
save(72,im,'Separate opposite arrows on labeled bodies A and B plus symbolic support of A.')
im,d=base('Gerak relatif terhadap permukaan',640,1450)
for i,(title,box_move,surf_move) in enumerate([('P: lantai diam',True,False),('Q: kotak diam',False,True)]):
 x=55+i*710;rr(d,(x,95,x+660,570),'white');label(d,x+330,144,title,29)
 rr(d,(x+220,235,x+440,370),blue);label(d,x+330,300,'Kotak',33)
 d.rectangle((x+65,375,x+595,435),fill='#c8ccd0',outline=ink,width=3)
 if box_move:arrow(d,x+230,197,x+470,197,'#2a679a');label(d,x+330,179,'Gerak kotak',23)
 else:label(d,x+330,197,'Kotak tetap di ruang',25)
 if surf_move:arrow(d,x+190,485,x+470,485,'#2a679a');label(d,x+330,525,'Gerak permukaan',24)
 else:label(d,x+330,493,'Permukaan tidak bergerak',24)
save(93,im,'Motion arrows only for box P and surface Q; friction direction not depicted.')
assert set(map(int,cards))=={13,72,93}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='303',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='303',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1500,330),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((490,300));x=i*500;sheet.paste(im,(x+(500-im.width)//2,0));label(ImageDraw.Draw(sheet),x+250,318,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
