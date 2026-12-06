"""Original hobby equipment drawings and survey/kit cards, preserve original poster."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-228';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-inggris/04-hobi-dan-kesukaan'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=25,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'eng3-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-eng3-hobi-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=12):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
im,d=base('Free time',570)
x,y=435,226;skin='#efba92'
rr(d,(x-23,y+65,x+23,y+124),skin,12)
rr(d,(x-97,y+110,x+97,y+285),'#79adca',26)
d.ellipse((x-82,y-82,x+82,y+82),fill=skin,outline=ink,width=4)
d.pieslice((x-85,y-90,x+85,y+62),180,360,fill='#60422f',outline=ink,width=3)
d.arc((x-48,y-18,x-23,y+9),180,360,fill=ink,width=4);d.arc((x+23,y-18,x+48,y+9),180,360,fill=ink,width=4)
d.ellipse((x-28,y+25,x+28,y+65),fill='#963f44',outline=ink,width=3)
d.line((x+75,y+155,x+153,y+105),fill=ink,width=35);d.line((x+75,y+155,x+153,y+105),fill='#79adca',width=27)
d.ellipse((x+129,y+80,x+176,y+125),fill=skin,outline=ink,width=3)
# simple handheld microphone, head positioned near singing face
d.line((x+151,y+105,x+79,y+45),fill='#486576',width=21);d.ellipse((x+43,y+13,x+89,y+59),fill='#b7c6ce',outline=ink,width=3)
for k in range(3):
 n_x=760+70*k;n_y=130+45*(k%2)
 d.ellipse((n_x-21,n_y,n_x+12,n_y+20),fill='#5288a4')
 d.line((n_x+11,n_y+10,n_x+11,n_y-63,n_x+39,n_y-52),fill='#5288a4',width=7)
save(1,im,'Fictional character singing into microphone with music notes.')
im,d=base('Which game?',650)
# recognizable chess diagram; no strategic instruction or actual game position required
s=49;left=95;top=149
for r in range(8):
 for c in range(8):
  d.rectangle((left+c*s,top+r*s,left+(c+1)*s,top+(r+1)*s),fill='#ead8b3' if (r+c)%2==0 else '#8fa6b3',outline='#82919a',width=1)
d.rectangle((left,top,left+8*s,top+8*s),outline=ink,width=5)
# large pawn, rook and king as symbols beside empty board
def pawn(d,x,y):
 d.ellipse((x-35,y-115,x+35,y-45),fill=blue,outline=ink,width=3)
 d.polygon([(x-18,y-48),(x+18,y-48),(x+36,y+30),(x-36,y+30)],fill=blue,outline=ink);rr(d,(x-55,y+27,x+55,y+61),blue,7)
def rook(d,x,y):
 d.polygon([(x-43,y-110),(x-22,y-110),(x-22,y-86),(x-9,y-86),(x-9,y-110),(x+9,y-110),(x+9,y-86),(x+22,y-86),(x+22,y-110),(x+43,y-110),(x+43,y-65),(x+23,y-53),(x+31,y+28),(x-31,y+28),(x-23,y-53),(x-43,y-65)],fill=warm,outline=ink);rr(d,(x-55,y+28,x+55,y+61),warm,7)
def king(d,x,y):
 d.line((x,y-156,x,y-91),fill=ink,width=14);d.line((x-30,y-132,x+30,y-132),fill=ink,width=14)
 d.polygon([(x-40,y-91),(x+40,y-91),(x+26,y-36),(x+35,y+29),(x-35,y+29),(x-26,y-36)],fill=green,outline=ink);rr(d,(x-57,y+27,x+57,y+61),green,7)
pawn(d,635,386);rook(d,805,386);king(d,969,386)
save(7,im,'8×8 checkerboard plus distinctive chess pawn, rook, king.')
im,d=base('Free-time activity',580)
# bicycle schematic side view: wheels, triangle frame, handle and seat
p=(280,382);q=(810,382);rad=142
for x,y in [p,q]:
 d.ellipse((x-rad,y-rad,x+rad,y+rad),outline=ink,width=12)
 d.ellipse((x-rad+10,y-rad+10,x+rad-10,y+rad-10),outline='#9cbdcc',width=4)
 for i in range(12):
  a=2*math.pi*i/12;d.line((x,y,x+(rad-13)*math.cos(a),y+(rad-13)*math.sin(a)),fill='#a8bbc5',width=2)
pedal=(530,382);seat=(480,218);front=(718,217)
for a,b in [(p,seat),(seat,pedal),(pedal,p),(pedal,front),(front,seat),(front,q)]:
 d.line((*a,*b),fill=ink,width=18);d.line((*a,*b),fill='#4995b2',width=12)
d.line((480,218,480,190),fill=ink,width=10);rr(d,(431,176,531,196),ink,8)
d.line((718,217,694,154,747,145),fill=ink,width=10)
d.line((530,382,568,411),fill=ink,width=12);rr(d,(551,405,592,418),ink,5)
for x,y in [p,q,pedal]:d.ellipse((x-12,y-12,x+12,y+12),fill=ink)
save(16,im,'Side-view bicycle with two wheels, frame, pedals, seat and handlebar.')
im,d=base('Sport equipment',610)
# racquet face and strings, shuttlecock with cork and fletching
cx,cy,rx,ry=330,204,120,145
d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill='white',outline=ink,width=11)
for x in range(cx-rx+18,cx+rx,18):
 v=ry*math.sqrt(max(0,1-((x-cx)/rx)**2));d.line((x,cy-v+7,x,cy+v-7),fill='#83a6b8',width=2)
for y in range(cy-ry+18,cy+ry,18):
 v=rx*math.sqrt(max(0,1-((y-cy)/ry)**2));d.line((cx-v+7,y,cx+v-7,y),fill='#83a6b8',width=2)
d.line((330,349,330,501),fill=ink,width=16);rr(d,(307,464,353,568),'#d4a45c',10)
d.polygon([(700,180),(850,180),(819,349),(731,349)],fill='white',outline=ink)
for x in range(716,850,22):
 d.line((x,183,775+(x-775)*.56,345),fill='#8caab9',width=3)
rr(d,(731,339,819,371),'#bca88a',6);d.ellipse((731,355,819,414),fill='#ddc9a8',outline=ink,width=3)
save(27,im,'Badminton racket and feathered shuttlecock, clear sports equipment.')
im,d=base('Tiga paket alat',480)
def paper(d,x,y):
 d.polygon([(x,y),(x+108,y),(x+139,y+31),(x+139,y+170),(x,y+170)],fill='white',outline=ink)
 d.line((x+108,y,x+108,y+31,x+139,y+31),fill=ink,width=2)
def pencil(d,x,y):
 rr(d,(x,y+12,x+24,y+160),'#eabb61',3)
 d.polygon([(x,y+12),(x+24,y+12),(x+12,y-15)],fill='#e6b68b',outline=ink);d.ellipse((x+9,y-15,x+15,y-8),fill=ink)
 rr(d,(x,y+160,x+24,y+184),'#ef9e9b',4)
def brush(d,x,y):
 rr(d,(x+7,y+58,x+22,y+185),'#bd8d53',4)
 rr(d,(x+2,y+35,x+28,y+67),'#c1cfd5',3)
 d.polygon([(x+2,y+35),(x+28,y+35),(x+22,y+6),(x+15,y-12),(x+6,y+9)],fill='#5b4937',outline=ink)
for i,k in enumerate('ABC'):
 x=40+i*355;rr(d,(x,104,x+310,420),[blue,warm,green][i],20);label(d,x+155,145,k,32);paper(d,x+35,196)
 if k in 'AC':pencil(d,x+190,210)
 if k in 'BC':brush(d,x+240 if k=='C' else x+210,210)
save(83,im,'A paper+pencil; B paper+brush; C paper+pencil+brush. Each one paper; C two tools.')
im,d=base('Jawaban awal survei',510)
for r,(a,b) in enumerate([('Response','Number'),('Like','3'),('Do not like','1'),('No answer','2')]):
 for c,t in enumerate((a,b)):
  x=113+(0 if c==0 else 600);w=600 if c==0 else 274;y=115+r*83
  d.rectangle((x,y,x+w,y+83),fill=blue if r==0 else 'white',outline=ink,width=3);label(d,x+w/2,y+41,t,30)
save(95,im,'Initial survey table response Like3, Do not like1, No answer2.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='228',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='228',cards=cards),ensure_ascii=False,indent=2)+'\n')
print(len(files))
