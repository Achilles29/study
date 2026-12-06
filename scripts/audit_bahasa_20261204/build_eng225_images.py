"""Original role cards and family diagrams for fictional learning scenarios."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-225';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-inggris/01-identitas-dan-keluarga'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=25,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=9)
def base(title,h=590,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'eng3-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-eng3-keluarga-{n:03}-v{2 if n==24 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def box(d,b,t,c=blue,z=28):
 d.rounded_rectangle(b,radius=22,fill=c,outline='#7295a6',width=3)
 label(d,(b[0]+b[2])//2,(b[1]+b[3])//2,t,z)
def person(d,x,y,hair,shirt,point=False):
 # friendly schematic portrait, joined limbs and neck, no photo or real person
 skin='#f0b98b'
 d.rounded_rectangle((x-21,y+52,x+21,y+113),radius=12,fill=skin,outline=ink,width=3)
 if point:
  d.line((x+53,y+117,x+130,y+78),fill=ink,width=28)
  d.line((x+53,y+117,x+130,y+78),fill=shirt,width=22)
  d.line((x+130,y+78,x+199,y+71),fill=ink,width=20)
  d.line((x+130,y+78,x+199,y+71),fill=skin,width=15)
  d.ellipse((x+193,y+62,x+211,y+80),fill=skin,outline=ink,width=2)
 else:
  d.line((x+54,y+118,x+84,y+194),fill=ink,width=26)
  d.line((x+54,y+118,x+84,y+194),fill=shirt,width=20)
  d.ellipse((x+72,y+183,x+94,y+207),fill=skin,outline=ink,width=2)
 d.line((x-54,y+119,x-84,y+193),fill=ink,width=26)
 d.line((x-54,y+119,x-84,y+193),fill=shirt,width=20)
 d.ellipse((x-96,y+181,x-74,y+205),fill=skin,outline=ink,width=2)
 d.rounded_rectangle((x-66,y+92,x+66,y+230),radius=29,fill=shirt,outline=ink,width=3)
 d.ellipse((x-68,y-68,x+68,y+68),fill=skin,outline=ink,width=3)
 d.pieslice((x-72,y-74,x+72,y+57),180,360,fill=hair,outline=ink,width=2)
 d.ellipse((x-26,y-8,x-18,y),fill=ink);d.ellipse((x+18,y-8,x+26,y),fill=ink)
 d.arc((x-20,y+4,x+20,y+30),0,180,fill=ink,width=3)
im,d=base('Introducing a friend',600)
person(d,280,245,'#64422e','#73b0ca',True)
person(d,788,245,'#513a2e','#edb26c',False)
box(d,(207,489,353,555),'Speaker',warm,23);box(d,(716,489,860,555),'Dito',green,25)
save(24,im,'Girl speaker gestures toward boy labelled Dito; no target phrase displayed.')
im,d=base('Role-play card',480)
box(d,(256,103,844,388),'Name: Seno\n\nAge: 8',blue,39)
save(33,im,'Fictional role card Seno age8.')
im,d=base('Keluarga dalam cerita',560)
box(d,(400,101,700,218),'Nuri\n(Ibu)',warm,30)
# one mother with two children; Tio brother label explicit
d.line((550,218,550,273,313,273,313,338),fill=ink,width=5)
d.line((550,273,787,273,787,338),fill=ink,width=5)
box(d,(138,338,488,470),'Rani\n(Penutur)',blue,30)
box(d,(612,338,962,470),'Tio\n(Saudara laki-laki Rani)',green,24)
save(59,im,'Nuri mother of two fictional children, Rani speaker and Tio her brother.')
im,d=base('Kartu tokoh fiktif',650)
for (name,age,town),(x,y),c in zip([('Nala',9,'Solo'),('Nina',9,'Bogor'),('Nela',8,'Solo'),('Nila',8,'Bogor')],[(85,100),(585,100),(85,350),(585,350)],[blue,warm,green,blue]):
 box(d,(x,y,x+430,y+204),f'Name: {name}\nAge: {age}\nTown: {town}',c,30)
save(61,im,'Four fictional identity cards Nala9 Solo, Nina9 Bogor, Nela8 Solo, Nila8 Bogor.')
im,d=base('Bagan keluarga fiktif',660)
box(d,(385,88,715,185),'Sari (ibu)',warm,30)
d.line((550,185,550,227,285,227,285,290),fill=ink,width=4)
d.line((550,227,815,227,815,290),fill=ink,width=4)
box(d,(115,290,455,410),'Nala\n(Perempuan)',blue,28)
box(d,(645,290,985,410),'Bima\n(Laki-laki)',green,28)
d.line((285,410,285,492),fill=ink,width=4);label(d,389,452,'anak Nala',22)
box(d,(115,492,455,600),'Rafi',blue,31)
save(79,im,'Sari mother of Nala female and Bima male; Rafi is child of Nala.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='225',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='225',cards=cards),ensure_ascii=False,indent=2)+'\n')
print(len(files))
