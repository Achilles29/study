"""Original routine vocabulary diagrams and fictional time cards."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-226';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-inggris/02-rutinitas-harian'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';skin='#eeb787';hair='#5b4031';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=25,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(title,h=590,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'eng3-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-eng3-rutin-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def box(d,b,t,c=blue,z=28):
 d.rounded_rectangle(b,radius=21,fill=c,outline='#7295a6',width=3)
 label(d,(b[0]+b[2])//2,(b[1]+b[3])//2,t,z)
def portrait(d,x,y,r=112):
 d.rounded_rectangle((x-38,y+r-25,x+38,y+r+64),radius=15,fill=skin,outline=ink,width=4)
 d.rounded_rectangle((x-120,y+r+47,x+120,y+r+180),radius=35,fill='#79b5c8',outline=ink,width=4)
 d.ellipse((x-r,y-r,x+r,y+r),fill=skin,outline=ink,width=4)
 d.pieslice((x-r-3,y-r-8,x+r+3,y+r-20),180,360,fill=hair,outline=ink,width=3)
 d.ellipse((x-43,y-13,x-28,y+2),fill=ink);d.ellipse((x+28,y-13,x+43,y+2),fill=ink)
def clock(d,x,y,R,h,m):
 d.ellipse((x-R,y-R,x+R,y+R),fill='white',outline=ink,width=4)
 for i in range(12):
  a=math.pi*i/6-math.pi/2;label(d,x+(R-27)*math.cos(a),y+(R-27)*math.sin(a),str(i or 12),18 if R<=150 else 22)
 def hand(a,L,col,th):
  rad=a*2*math.pi-math.pi/2;d.line((x,y,x+L*math.cos(rad),y+L*math.sin(rad)),fill=col,width=th)
 hand((h+m/60)/12,R*.49,ink,11);hand(m/60,R*.72,'#397ca1',7)
 d.ellipse((x-8,y-8,x+8,y+8),fill=ink)
im,d=base('Daily routine',600)
portrait(d,505,250)
d.rounded_rectangle((465,285,550,322),radius=15,fill='white',outline=ink,width=3)
for x in [485,505,525]:d.line((x,287,x,319),fill='#b3bdc4',width=2)
# arm to brush held horizontally, bristles at teeth
d.line((605,440,665,365,665,321),fill=ink,width=37)
d.line((605,440,665,365,665,321),fill='#79b5c8',width=29)
d.ellipse((638,294,688,344),fill=skin,outline=ink,width=3)
d.rounded_rectangle((530,307,709,321),radius=6,fill='#357aa0',outline=ink,width=2)
d.rounded_rectangle((515,298,554,313),radius=5,fill='#357aa0',outline=ink,width=2)
for x in range(518,553,5):d.line((x,298,x,284),fill='#e7f7fa',width=3)
d.ellipse((502,279,520,289),fill='white',outline='#a1cad7',width=2)
d.ellipse((521,272,534,285),fill='white',outline='#a1cad7',width=2)
save(2,im,'Cartoon brushing teeth, blue toothbrush bristles touching mouth, hand holds handle.')
im,d=base('Daily routine',600)
# mirror behind portrait and explicit comb
d.rounded_rectangle((691,108,962,473),radius=38,fill='#d2e6ef',outline='#7295a6',width=5)
d.line((736,177,915,402),fill='#eef8fb',width=12)
portrait(d,414,252)
d.arc((376,290,452,328),0,180,fill=ink,width=4)
d.line((510,431,604,310,604,218),fill=ink,width=37);d.line((510,431,604,310,604,218),fill='#79b5c8',width=29)
d.ellipse((580,186,628,234),fill=skin,outline=ink,width=3)
# comb oriented near hair, flat spine and teeth toward hair
d.rounded_rectangle((529,128,548,262),radius=5,fill='#b76c3d',outline=ink,width=2)
for y in range(136,256,11):d.line((530,y,504,y),fill='#b76c3d',width=5)
d.line((548,216,588,216),fill='#b76c3d',width=12)
save(13,im,'Cartoon with mirror and comb held next to hair, comb teeth visible.')
im,d=base('First, next, finally',400)
for i,(n,t,c)in enumerate([(1,'Get dressed',blue),(2,'Have breakfast',warm),(3,'Leave home',green)]):
 x=52+i*350;box(d,(x,135,x+293,313),f'{n}\n{t}',c,26)
 if i<2:label(d,x+322,225,'→',36)
save(38,im,'Three sequence cards: get dressed, have breakfast, leave home.')
im,d=base('Fictional timetable',600)
clock(d,300,287,175,3,0);clock(d,800,287,175,4,0)
box(d,(150,491,450,556),'Get home',blue,28);box(d,(650,491,950,556),'Start reading',warm,26)
save(53,im,'Two analog clocks 3:00 labelled get home and 4:00 start reading.')
im,d=base('What time is it?',540)
clock(d,550,300,208,6,30)
save(58,im,'Analog clock at 6:30, minute hand at6 and hour halfway6–7.')
im,d=base('Arti kartu sebelum pertukaran',430)
for i,(letter,t,c) in enumerate([('A','read',blue),('B','pack the bag',warm),('C','go to bed',green)]):
 x=52+i*350;box(d,(x,130,x+293,335),f'{letter}\n{t}',c,31)
 if i<2:label(d,x+324,231,'→',37)
save(72,im,'Unchanged sequence A–B–C, original meanings read, pack the bag, go to bed.')
im,d=base('Kartu usulan waktu',540,1200)
for i,(a,h) in enumerate([('A',3),('B',5),('C',7)]):
 x=200+i*400;label(d,x,107,a,34);clock(d,x,305,148,h,0);label(d,x,494,'p.m.',26)
save(89,im,'Three analog clock cards A3pm, B5pm, C7pm.')
im,d=base('Two scenes from a story',615,1260)
def scene(x,y,standing):
 # side-view stylized bed, no private photograph
 d.rounded_rectangle((x-250,y-110,x+250,y+180),radius=18,fill='white',outline='#a3bbc6',width=3)
 d.rounded_rectangle((x-226,y+35,x+204,y+101),radius=12,fill='#9abfce',outline=ink,width=3)
 d.line((x-224,y-35,x-224,y+120),fill=ink,width=11)
 d.line((x+197,y+100,x+197,y+134),fill=ink,width=9)
 d.line((x-208,y+100,x-208,y+134),fill=ink,width=9)
 d.rounded_rectangle((x-205,y+9,x-101,y+70),radius=12,fill=warm,outline=ink,width=2)
 if not standing:
  d.rounded_rectangle((x-110,y+17,x+188,y+70),radius=22,fill='#77b4c8',outline=ink,width=3)
  d.ellipse((x-195,y-26,x-103,y+66),fill=skin,outline=ink,width=3)
  d.pieslice((x-197,y-30,x-101,y+52),180,360,fill=hair,outline=ink,width=2)
  d.ellipse((x-152,y+12,x-144,y+20),fill=ink);d.ellipse((x-131,y+12,x-123,y+20),fill=ink)
  d.arc((x-151,y+20,x-130,y+36),0,180,fill=ink,width=2)
 else:
  # standing figure in front of bed
  xx=x+105;yy=y-30
  d.line((xx-20,yy+121,xx-35,yy+174),fill=ink,width=18);d.line((xx+20,yy+121,xx+35,yy+174),fill=ink,width=18)
  d.rounded_rectangle((xx-43,yy+42,xx+43,yy+126),radius=16,fill='#77b4c8',outline=ink,width=3)
  d.ellipse((xx-42,yy-42,xx+42,yy+42),fill=skin,outline=ink,width=3)
  d.pieslice((xx-43,yy-46,xx+43,yy+32),180,360,fill=hair,outline=ink,width=2)
  d.ellipse((xx-17,yy-2,xx-10,yy+5),fill=ink);d.ellipse((xx+10,yy-2,xx+17,yy+5),fill=ink)
  d.arc((xx-12,yy+7,xx+12,yy+21),0,180,fill=ink,width=2)
scene(320,285,False);scene(940,285,True)
box(d,(95,90,545,152),'6.00 — Awake in bed',blue,24)
box(d,(715,90,1165,152),'6.10 — Out of bed',green,24)
label(d,630,549,'First scene → second scene',26)
save(92,im,'6.00 character awake eyes open still lying in bed, 6.10 standing out of bed; no real person.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='226',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='226',cards=cards),ensure_ascii=False,indent=2)+'\n')
print(len(files))
