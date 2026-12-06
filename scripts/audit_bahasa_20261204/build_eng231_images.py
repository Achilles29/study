"""Original short-reading labels, notes, cover, timetable and simple visual records."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-231';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-inggris/07-membaca-teks-pendek-bergambar'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=12)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'eng3-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-eng3-baca-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
def heart(d,x,y,c='#c46b74'):
 d.ellipse((x-43,y-32,x+3,y+14),fill=c)
 d.ellipse((x-3,y-32,x+43,y+14),fill=c)
 d.polygon([(x-42,y-4),(x+42,y-4),(x,y+47)],fill=c)
def envelope(d,x,y):
 rr(d,(x-120,y-60,x+120,y+60),'#f0cb91',10)
 d.line((x-118,y-58,x,y+12,x+118,y-58),fill='#86603d',width=3)
 d.line((x-117,y+58,x-35,y-6),fill='#86603d',width=3);d.line((x+117,y+58,x+35,y-6),fill='#86603d',width=3)
def note(n,title,t,desc,color='white',h=510,icon=None):
 im,d=base(title,h)
 rr(d,(135,100,965,h-65),color,22)
 if icon=='heart':heart(d,550,155);label(d,550,(h+120)//2+21,t,35)
 else:label(d,550,(h+35)//2,t,34)
 save(n,im,desc)
im,d=base('Toy box',490)
rr(d,(230,145,870,414),'#9abbc9',22);rr(d,(210,128,890,193),'#75a4bb',16)
rr(d,(281,238,819,352),'white',11);label(d,550,295,'Please put the\nblocks here.',35)
save(1,im,'Toy box label text Please put the blocks here.')
note(2,'A short note',"Hi Rina,\nYour red pencil is on my desk.\n— Beni",'Message addressed Rina, signed Beni; red pencil on writer desk.',warm,510)
im,d=base('Book cover',630)
rr(d,(326,95,774,584),'#377c9e',17)
d.line((358,106,358,570),fill='#b9d8e6',width=6)
label(d,550,185,'Stories\nabout the sea',43,'white')
# wave lines and simple paper sailboat
for y in [410,454,498,542]:
 for x in range(365,730,73):d.arc((x,y-20,x+73,y+18),0,180,fill='#a8d4de',width=6)
d.polygon([(449,396),(648,396),(618,423),(480,423)],fill=warm,outline=ink)
d.line((550,396,550,278),fill='white',width=7);d.polygon([(550,281),(550,380),(626,380)],fill='white')
save(4,im,'Illustrated cover with exact title Stories about the sea.')
note(10,'A card','Thank you\nfor helping me.','Thank-you card wording, no new request.',green,510,'heart')
im,d=base('Activity timetable',550)
rows=[('Activity','Time'),('Reading','08.00–09.00'),('Art','09.00–10.00'),('Music','10.00–11.00')]
for r,row in enumerate(rows):
 for c,t in enumerate(row):
  x=118+c*432;y=120+r*82
  d.rectangle((x,y,x+432,y+82),fill=blue if r==0 else 'white',outline=ink,width=3);label(d,x+216,y+41,t,30)
save(12,im,'Fictional timetable Art 09.00–10.00; other activity rows distinct.')
im,d=base('Things for our picnic',515)
for i,t in enumerate(['Water','Bread','A mat']):
 x=49+i*350;rr(d,(x,125,x+300,446),[blue,warm,green][i],20)
 if i==0:
  rr(d,(x+116,190,x+184,333),'#a6d1e0',15);rr(d,(x+125,164,x+175,201),'#5988a5',5);d.line((x+121,240,x+179,240),fill='white',width=5)
 elif i==1:
  d.rounded_rectangle((x+83,200,x+217,334),radius=28,fill='#d69d62',outline=ink,width=3)
  d.rounded_rectangle((x+97,214,x+203,320),radius=23,fill='#f6ddb0',outline='#a87642',width=2)
 else:
  rr(d,(x+79,204,x+221,326),'#e0b678',10)
  for k in range(x+91,x+220,23):d.line((k,208,k,322),fill='#9a784d',width=3)
 label(d,x+150,390,t,34)
save(19,im,'Picnic checklist water, bread, a mat, each simple object icon; heading exact.')
note(27,'A greeting card','Dear Grandma,\nI miss you.\nLove, Nino','Recipient Grandma, writer Nino.',warm,520,'heart')
im,d=base('Two notes',460)
for i,t in enumerate(['Tuesday\nBring a pencil.','Wednesday\nBring a book.']):
 x=70+i*505;rr(d,(x,126,x+455,374),[blue,warm][i],20);label(d,x+228,250,t,34)
save(31,im,'Tuesday bring pencil; Wednesday bring book.')
im,d=base('A ball in the story',560)
d.ellipse((360,113,740,493),fill='#487eae',outline=ink,width=5)
# star clearly white, centred
import math
pts=[]
for i in range(10):
 a=math.pi*i/5-math.pi/2;r=99 if i%2==0 else 43;pts.append((550+r*math.cos(a),300+r*math.sin(a)))
d.polygon(pts,fill='white',outline='#c8e0ee')
d.arc((405,150,675,441),200,300,fill='#b3d5ea',width=11)
save(61,im,'Blue ball with single white star; comparison only fictional object.')
im,d=base('Block box — starting record',590)
rr(d,(125,110,975,332),'#e3eef2',20)
for i in range(3):
 x=258+i*228;rr(d,(x,178,x+105,282),'#c74d4d',10)
rr(d,(125,366,975,532),warm,18);label(d,550,447,'1. Add two blue blocks.\n2. Then remove one red block.',34)
save(81,im,'Three initial red blocks shown, exact two English instructions add2 blue then remove1 red.')
im,d=base('Labels on three containers',550)
for i,(a,t,c)in enumerate([('P','clean paper\nonly',blue),('Q','clean cloth\nonly',green),('R','used paper',warm)]):
 x=48+i*350;rr(d,(x,165,x+300,470),c,18);rr(d,(x-9,135,x+309,185),c,11);label(d,x+150,243,a,41)
 rr(d,(x+30,300,x+270,425),'white',13);label(d,x+150,362,t,28)
save(95,im,'P clean paper only, Q clean cloth only, R used paper, distinct labelled containers.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='231',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='231',cards=cards),ensure_ascii=False,indent=2)+'\n')
print(len(files))
