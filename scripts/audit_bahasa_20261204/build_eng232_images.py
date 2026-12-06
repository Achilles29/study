"""Original fictional short-message cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-232';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-inggris/08-menulis-pesan-singkat'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'eng3-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-eng3-pesan-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
def note(n,title,t,desc,color='white',h=510):
 im,d=base(title,h);rr(d,(135,105,965,h-65),color,22);label(d,550,(h+40)//2,t,35);save(n,im,desc)
note(2,'A note to Rafi','To: Rafi\n\n__________\nLet’s read together.','Recipient Rafi, blank greeting, let us read together.',warm)
note(4,'Message label','To: Rina\nFrom: __________\n\nPlease bring a pencil.','Recipient Rina, blank sender label; prompt names writer Nino.',blue)
im,d=base('Invitation card',510)
rr(d,(196,105,904,448),warm,20);label(d,550,185,'ART DAY',42);label(d,550,292,'Day: __________',34)
# small pencil corner motif
d.polygon([(730,360),(798,310),(813,330),(745,380)],fill='#e4b656',outline=ink)
d.polygon([(730,360),(745,380),(716,386)],fill='#e7c19a',outline=ink)
save(9,im,'Fictional invitation with blank Day field, Art Day heading; prompt specifies Saturday.')
im,d=base('A birthday card for Mila',560)
rr(d,(135,105,965,497),blue,25)
# birthday cake with candles, no actual person or real date
rr(d,(385,239,715,347),'#e8b277',24);rr(d,(375,232,725,268),'#f7dcaa',14)
for x in [470,550,630]:
 rr(d,(x-8,176,x+8,239),'#79adc3',4);d.ellipse((x-7,156,x+7,176),fill='#e7a648')
label(d,550,429,'________________________',34)
save(12,im,'Birthday cake illustration and blank greeting line; recipient Mila given.')
note(26,'A short note','Hi Bimo,\nPlease call me.\n\n— __________','Greeting Bimo, blank signature. Writer Rina specified in prompt.',green)
im,d=base('Things to bring',530)
for i,c in enumerate(['#6aa8c4','#c98d5b']):
 x=329+i*235;rr(d,(x,146,x+207,382),c,12);d.line((x+27,161,x+27,369),fill=ink,width=3);d.line((x+62,219,x+146,219),fill='white',width=6)
label(d,550,449,'Bring __________ books.',29)
save(27,im,'Two books shown, incomplete bring quantity sentence.')
note(35,'Invitation','Come on Friday\nat three.\n\nSee you!','Invitation gives Friday and three, no place.',warm)
im,d=base('Kartu waktu dua tokoh',575)
x0=245;y1=220;y2=330;w=760
for i,t in enumerate(['3:00','3:30','4:00','4:30']):
 x=x0+i*w/3;d.line((x,140,x,410),fill='#a2bac7',width=3);label(d,x,124,t,27)
label(d,550,84,'Tuesday — p.m.',25)
label(d,132,y1,'Nala',29);label(d,132,y2,'Beni',29)
rr(d,(x0,y1-38,x0+2*w/3,y1+38),'#84bbd2',13)
rr(d,(x0+w/3,y2-38,x0+w,y2+38),'#e6b46e',13)
label(d,550,486,'Nala 3:00–4:00 p.m.   •   Beni 3:30–4:30 p.m.',26)
save(61,im,'Tuesday availability bars aligned on 3/3:30/4/4:30pm; Nala3–4, Beni3:30–4:30.')
im,d=base('Sumber dan draf undangan',620,1280)
for i,(head,day,place,c)in enumerate([('SOURCE','Saturday','School hall',green),('DRAFT','Sunday','School garden',warm)]):
 x=57+i*640;rr(d,(x,111,x+570,550),c,22)
 label(d,x+285,166,head,36)
 for r,(a,b)in enumerate([('Day',day),('Time','10 a.m.'),('Place',place),('Bring','One book')]):
  y=236+r*73;label(d,x+285,y,a+': '+b,27)
save(64,im,'Source Saturday10am school hall one book; draft Sunday10am school garden one book.')
im,d=base('Four parts of a note',640,1260)
parts=[('A','Please bring it to the hall.'),('B','Hi Nala,'),('C','My blue notebook is with you.'),('D','Thank you. —Rafi')]
for i,(l,t) in enumerate(parts):
 x=45+i%2*635;y=112+i//2*246
 rr(d,(x,y,x+570,y+213),[blue,warm,green,blue][i],20);label(d,x+60,y+41,l,34)
 label(d,x+285,y+125,t,26)
save(65,im,'Shuffled note segments A request it, B greeting, C introduces blue notebook, D thanks/signature.')
im,d=base('Four book cards',710,1300)
def star(d,x,y,r):
 pts=[]
 for i in range(10):
  a=math.pi*i/5-math.pi/2;z=r if i%2==0 else r*.44;pts.append((x+z*math.cos(a),y+z*math.sin(a)))
 d.polygon(pts,fill='white',outline='#bfd1db')
for i,(a,c,sz,st,desc)in enumerate([('P','#4284b0','small',True,'blue • white star • small'),('Q','#4284b0','large',True,'blue • white star • large'),('R','#4284b0','large',False,'blue • no star • large'),('S','#b8484f','large',True,'red • white star • large')]):
 x=36+i%2*648;y=100+i//2*295;rr(d,(x,y,x+590,y+267),'#eaf1f4',18);label(d,x+55,y+38,a,35)
 w,h=(108,135)if sz=='small' else (140,174);cx=x+300;cy=y+120
 rr(d,(cx-w//2,cy-h//2,cx+w//2,cy+h//2),c,12);d.line((cx-w//2+16,cy-h//2+9,cx-w//2+16,cy+h//2-9),fill=ink,width=3)
 if st:star(d,cx+5,cy,30 if sz=='small' else 42)
 label(d,x+295,y+242,desc,23)
save(83,im,'P small blue white star, Q large blue white star, R large blue no star, S large red white star.')
im,d=base('Kebutuhan alat per tahap',500)
rows=[('Character','Stage 1','Stage 2'),('Rina','Pencil','Eraser'),('Nala','Eraser','Pencil')]
for r,row in enumerate(rows):
 for c,t in enumerate(row):
  x=74+c*317;y=124+r*105
  d.rectangle((x,y,x+317,y+105),fill=blue if r==0 or c==0 else 'white',outline=ink,width=3);label(d,x+158,y+52,t,29)
save(88,im,'Tool needs table Rina pencil then eraser, Nala eraser then pencil.')
im,d=base('Draf undangan dan dua koreksi',625)
rr(d,(105,111,995,305),blue,20);label(d,550,155,'DRAFT',30);label(d,550,235,'Come to Room 2 on Saturday at two.',30)
rr(d,(105,338,995,557),warm,20);label(d,550,382,'CORRECTIONS',30);label(d,550,475,'1. Change Room 2 to Room 4.\n2. Add “Please reply by Thursday.”',31)
save(97,im,'Draft Room2 Saturday two, corrections Room4 and reply byThursday.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='232',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='232',cards=cards),ensure_ascii=False,indent=2)+'\n')
print(len(files))
