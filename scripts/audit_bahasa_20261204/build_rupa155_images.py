"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-155';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-rupa/03-menggambar-ruang-sederhana';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'rupa2-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-rupa2-ruang-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def foot(d,x,y,t,c):
 d.rounded_rectangle((x-28,y-55,x+28,y+55),radius=22,fill=c,outline=ink,width=3);text(d,x,y,t,27)
def table(title,heads,rows,xs=None,headz=26,z=29):
 if xs is None:xs=[int(1160*(i+.5)/len(heads))for i in range(len(heads))]
 im,d=base(180+len(rows)*91,title)
 for x,t in zip(xs,heads):text(d,x,105,t,headz)
 for i,row in enumerate(rows):
  y=155+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d











red='#c85151';yellow='#ebc35c';bcolor='#367ca6';wood='#c6a17e'
def chair(d,cx,cy,scale=1,color=wood):
 def box(a,b,c,e):return (cx+a*scale,cy+b*scale,cx+c*scale,cy+e*scale)
 d.rounded_rectangle(box(-36,-85,36,-15),radius=5,fill=color,outline=ink,width=4)
 d.rectangle(box(-45,-15,45,3),fill=color,outline=ink,width=4)
 for dx in [-37,37]:d.line((cx+dx*scale,cy+4*scale,cx+dx*scale,cy+75*scale),fill=ink,width=max(3,int(6*scale)))
def tableicon(d,cx,cy,scale=1,color=red):
 d.rounded_rectangle((cx-65*scale,cy-30*scale,cx+65*scale,cy-8*scale),radius=5,fill=color,outline=ink,width=3)
 for dx in [-48,48]:d.line((cx+dx*scale,cy-8*scale,cx+dx*scale,cy+55*scale),fill=ink,width=max(3,int(7*scale)))
im,d=base(360,'Sketsa lima tempat kursi')
for i in range(5):
 x=30+i*225;card(d,(x,105,x+205,321),blue)
 if i<3:chair(d,x+102,218,.85)
 else:
  # dashed placeholder rectangle
  for xx in range(x+28,x+180,23):
   d.line((xx,130,min(xx+12,x+180),130),fill='#657d8d',width=3);d.line((xx,295,min(xx+12,x+180),295),fill='#657d8d',width=3)
  for yy in range(130,295,24):
   d.line((x+28,yy,x+28,min(yy+13,295)),fill='#657d8d',width=3);d.line((x+180,yy,x+180,min(yy+13,295)),fill='#657d8d',width=3)
  text(d,x+104,215,'?',42)
save(12,im,'three chair drawings, two empty dashed places')
im,d=base(440,'Tiga bentuk kertas bertumpuk')
d.rounded_rectangle((150,130,650,290),radius=10,fill='#92bccc',outline=ink,width=4)
d.rounded_rectangle((500,210,985,380),radius=10,fill='#e4b36b',outline=ink,width=4)
d.rounded_rectangle((400,165,755,330),radius=10,fill='#d78f93',outline=ink,width=4)
text(d,235,170,'1',32);text(d,920,340,'2',32);text(d,575,247,'3',32)
save(39,im,'three distinct numbered overlapping paper pieces')
im,d=base(450,'Susunan awal dan dua salinan')
for i,(lab,order,leftoff)in enumerate([('Awal','TC',0),('P','CT',0),('Q','TC',-30)]):
 x=25+i*380;card(d,(x,95,x+350,410),blue);text(d,x+175,137,lab,32)
 positions=[x+99+leftoff,x+245+leftoff]
 for pos,item in zip(positions,order):
  if item=='T':tableicon(d,pos,285,.8)
  else:chair(d,pos,285,.82)
save(64,im,'original table left/right chair, P mirrors, Q translates left')
im,d=base(570,'Bidang gambar dan tiga bingkai')
# dimension ten cells wide, 3 high
unit=65;ox=255;oy=105
for j in range(3):
 for i in range(10):
  x=ox+i*unit;y=oy+j*unit;d.rectangle((x,y,x+unit,y+unit),fill='#f5f8f8',outline='#91a5b1',width=2)
text(d,580,330,'Bidang: 10 satuan × 3 satuan',28)
for i in range(3):
 x=180+i*300;y=382
 for j in range(2):
  for k in range(3):d.rectangle((x+k*55,y+j*55,x+(k+1)*55,y+(j+1)*55),fill='#e1c295',outline=ink,width=2)
 text(d,x+82,y+140,'3 × 2',23)
save(67,im,'field10x3; three frames3x2; inter-frame gap rule in stem')
im,d=base(425,'Dua bagian jendela yang tampak')
# wall, two blue fragments visible with center occluder
d.rounded_rectangle((80,98,1080,315),radius=8,fill='#e5e7e8',outline=ink,width=3)
d.rectangle((220,130,940,285),fill='#9bc8df',outline=ink,width=4)
d.rectangle((455,105,705,310),fill='#be9774',outline=ink,width=4);text(d,580,208,'Lemari',26)
d.line((220,330,940,330),fill=ink,width=3)
for x in [220,940]:d.line((x,314,x,347),fill=ink,width=3)
text(d,580,377,'Jarak ujung luar = 6 satuan gambar',26)
save(75,im,'one continuous-looking visible blue region interrupted by opaque center, total extremal width6; does not reveal hidden divisions')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='155',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original room drawing, overlap, paper compositions and frame dimensions; no real room layout or route.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
