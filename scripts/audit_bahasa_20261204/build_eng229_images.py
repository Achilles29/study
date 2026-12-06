"""Original fictional animal toys and portrait cards. No real people or animal photographs."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-229';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-inggris/05-deskripsi-orang-atau-hewan'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=25,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=5)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'eng3-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-eng3-deskripsi-{n:03}-v{2 if n in {5,81} else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
def bunny(d,x,y,k=1,fur='#ffffff',long_ears=True,long_tail=False):
 def B(a,b,c,d0):return(x+a*k,y+b*k,x+c*k,y+d0*k)
 # side-view toy bunny, ears and tail clearly separated
 d.ellipse(B(-20,-10,158,105),fill=fur,outline=ink,width=max(2,int(3*k)))
 if long_tail:d.rounded_rectangle(B(135,20,250,52),radius=int(16*k),fill=fur,outline=ink,width=max(2,int(3*k)))
 else:d.ellipse(B(141,10,181,50),fill=fur,outline=ink,width=max(2,int(3*k)))
 d.ellipse(B(-82,-43,20,59),fill=fur,outline=ink,width=max(2,int(3*k)))
 h=-148 if long_ears else -73
 for a in [-65,-22]:
  d.ellipse(B(a,h,a+33,-27),fill=fur,outline=ink,width=max(2,int(3*k)))
  d.ellipse(B(a+8,h+12,a+25,-40),fill='#e7b6b6')
 for a in [10,88]:d.ellipse(B(a,81,a+55,110),fill=fur,outline=ink,width=max(2,int(3*k)))
 d.ellipse(B(-60,-8,-49,3),fill=ink);d.ellipse(B(-86,12,-70,25),fill='#cb8e92',outline=ink)
im,d=base('Toy rabbit',610)
bunny(d,455,326,1.8)
save(1,im,'White toy rabbit with visibly long ears, short paws and round body.')
def head(d,x,y,k=1,long_hair=False,curly=False,glasses=False,hat=None,shirt='#88bbd0'):
 skin='#eeb98e';hair='#68432f'
 def B(a,b,c,d0):return(x+a*k,y+b*k,x+c*k,y+d0*k)
 w=max(2,int(3*k))
 if long_hair:
  d.rounded_rectangle(B(-77,-78,77,145),radius=int(25*k),fill=hair,outline=ink,width=w)
 d.rounded_rectangle(B(-19,48,19,97),radius=int(10*k),fill=skin,outline=ink,width=w)
 d.rounded_rectangle(B(-76,85,76,171),radius=int(24*k),fill=shirt,outline=ink,width=w)
 d.ellipse(B(-63,-63,63,63),fill=skin,outline=ink,width=w)
 if curly:
  for a,b in [(-57,-43),(-48,-69),(-23,-76),(3,-80),(30,-72),(55,-58),(60,-31),(-60,-13),(60,-8),(-60,13),(60,16)]:
   d.ellipse(B(a-19,b-19,a+19,b+19),fill=hair,outline=ink,width=w)
 else:d.pieslice(B(-67,-70,67,56),180,360,fill=hair,outline=ink,width=w)
 d.ellipse(B(-28,-6,-18,4),fill=ink);d.ellipse(B(18,-6,28,4),fill=ink)
 d.arc(B(-17,12,17,35),0,180,fill=ink,width=w)
 if glasses:
  for a in [-24,24]:d.ellipse(B(a-21,-24,a+21,18),outline='#31516a',width=max(3,int(4*k)))
  d.line((x-3*k,y-4*k,x+3*k,y-4*k),fill='#31516a',width=max(3,int(4*k)))
 if hat:
  d.pieslice(B(-78,-108,78,-4),180,360,fill=hat,outline=ink,width=w)
  d.ellipse(B(-81,-63,81,-45),fill=hat,outline=ink,width=w)
im,d=base('A character in a story',620)
head(d,550,270,2.0,curly=True)
save(2,im,'Cartoon face with prominent repeated curls around head, no other hair descriptor implied.')
def bird(d,x,y,k=1,beak='#e3b44b',wing='#6f97bb',body='#c8d9e1'):
 def B(a,b,c,d0):return(x+a*k,y+b*k,x+c*k,y+d0*k)
 w=max(2,int(3*k))
 d.polygon([(x+91*k,y+8*k),(x+176*k,y-27*k),(x+145*k,y+55*k)],fill=body,outline=ink)
 d.ellipse(B(-53,-19,129,105),fill=body,outline=ink,width=w)
 d.ellipse(B(-96,-72,-3,22),fill=body,outline=ink,width=w)
 d.polygon([(x-96*k,y-31*k),(x-153*k,y-11*k),(x-96*k,y+3*k)],fill=beak,outline=ink)
 d.ellipse(B(-70,-41,-58,-29),fill=ink)
 d.ellipse(B(-4,8,87,74),fill=wing,outline=ink,width=w)
 for a in [14,52]:
  d.line((x+a*k,y+103*k,x+a*k,y+128*k),fill='#8a6840',width=w+1)
  d.line((x+(a-13)*k,y+128*k,x+(a+15)*k,y+128*k),fill='#8a6840',width=w+1)
im,d=base('Toy bird',580)
bird(d,540,255,2,beak='#f4c539',wing='#4986b6',body='#a9c8d5')
save(3,im,'Toy bird yellow beak, blue wing, pale blue body, brown feet.')
im,d=base('Rafi — story character',560)
head(d,550,247,1.75,hat='#347db8',shirt='#e6b36e')
save(5,im,'Cartoon Rafi wearing blue cap; shirt orange, no blue scarf or jacket.')
im,d=base('Clothes',570)
# polygon shirt outline, clipped colored horizontal stripes inside mask
poly=[(380,130),(470,103),(512,145),(588,145),(630,103),(720,130),(800,257),(719,307),(674,248),(674,510),(426,510),(426,248),(381,307),(300,257)]
mask=Image.new('L',im.size,0);md=ImageDraw.Draw(mask);md.polygon(poly,fill=255)
cloth=Image.new('RGB',im.size,'#f1cf86');cd=ImageDraw.Draw(cloth)
for y in range(155,520,90):cd.rectangle((0,y,1100,y+41),fill='#6ba8c5')
im.paste(cloth,(0,0),mask);d=ImageDraw.Draw(im);d.line(poly+[poly[0]],fill=ink,width=5)
save(23,im,'Shirt with clearly visible alternating yellow and blue horizontal stripes.')
im,d=base('Rino’s cap',500)
d.pieslice((305,115,700,445),180,360,fill='#b83e4b',outline=ink,width=5)
d.ellipse((277,263,835,320),fill='#b83e4b',outline=ink,width=5)
pts=[]
for i in range(10):
 a=math.pi*i/5-math.pi/2;r=56 if i%2==0 else 24;pts.append((507+r*math.cos(a),211+r*math.sin(a)))
d.polygon(pts,fill='white',outline='#8c3441')
save(56,im,'Red cap with single white star on front, no other color confusing star.')
im,d=base('Empat kelinci mainan rekaan',740,1300)
for i,(a,fur,le,lt,t) in enumerate([('A','#ffffff',True,False,'long ears • white fur • short tail'),('B','#a7b2b8',True,False,'long ears • grey fur • short tail'),('C','#ffffff',False,False,'short ears • white fur • short tail'),('D','#ffffff',True,True,'long ears • white fur • long tail')]):
 x=38+(i%2)*642;y=100+(i//2)*312
 rr(d,(x,y,x+584,y+283),'#e7eef1',18);label(d,x+50,y+35,a,33)
 bunny(d,x+235,y+147,.82,fur,le,lt)
 label(d,x+292,y+259,t,18)
save(61,im,'A white long ears short tail; B grey long ears short tail; C white short ears short tail; D white long ears long tail, toy models.')
im,d=base('Empat potret boneka',750,1300)
for i,(a,long,g,h,desc)in enumerate([('A',False,False,'#b9474e','short hair • no glasses • red hat'),('B',True,False,'#377bab','long hair • no glasses • blue hat'),('C',False,True,'#377bab','short hair • glasses • blue hat'),('D',True,True,'#b9474e','long hair • glasses • red hat')]):
 x=36+(i%2)*644;y=100+(i//2)*312
 rr(d,(x,y,x+586,y+283),'#eaf1f4',18);label(d,x+49,y+38,a,33)
 head(d,x+293,y+119,.73,long_hair=long,glasses=g,hat=h)
 label(d,x+293,y+259,desc,18)
save(81,im,'A short no glasses red hat; B long no glasses blue hat; C short glasses blue hat; D long glasses red hat. Fictional doll cards.')
im,d=base('Empat burung rekaan',740,1300)
for i,(a,beak,wing,desc)in enumerate([('P','#c8434a','#3a86ba','red beak • blue wings'),('Q','#c8434a','#f3c640','red beak • yellow wings'),('R','#28343c','#3a86ba','black beak • blue wings'),('S','#28343c','#f3c640','black beak • yellow wings')]):
 x=38+(i%2)*642;y=100+(i//2)*312
 rr(d,(x,y,x+584,y+283),'#eef3f4',18);label(d,x+48,y+35,a,33)
 bird(d,x+293,y+115,.85,beak,wing)
 label(d,x+292,y+258,desc,23)
save(92,im,'P red beak blue wings; Q red yellow; R black blue; S black yellow, labels and colors match.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='229',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='229',cards=cards),ensure_ascii=False,indent=2)+'\n')
print(len(files))
