"""Original diagrams for social studies grade 3."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-318';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/06-belajar-pola-dari-data'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'koding3-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-koding3-data-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)









im,d=base('Lima benda dan foto yang tersedia',670,1400)
for i,(name,n) in enumerate(zip('PQRST',[2,2,2,3,2])):
 x=65+i*265;rr(d,(x,115,x+215,550),warm if i<2 else blue)
 label(d,x+107,155,'Benda '+name,29)
 for j in range(n):
  y=195+j*105;rr(d,(x+25,y,x+190,y+79),'white');label(d,x+107,y+39,name+str(j+1),26)
 if i<2:label(d,x+107,505,'Pernah dilatih',22)
 else:label(d,x+107,505,'Belum dilatih',22)
label(d,700,614,'Pisahkan semua foto yang berasal dari benda pernah dilatih.',25)
save(70,im,'P,Q,R,S,T counts 2,2,2,3,2, P/Q appeared in training; R/S/T no. No choices shown.')
im,d=base('Banyak tebakan yang benar per label',610,1300)
label(d,530,105,'Label A: 8 kartu',31);label(d,1040,105,'Label B: 4 kartu',31)
for j,(name,a,b)in enumerate([('P',7,1),('Q',5,3),('R',6,2)]):
 y=178+j*135;label(d,125,y+30,'Model '+name,31)
 for i in range(8):
  x=300+i*58;rr(d,(x,y,x+48,y+55),green if i<a else 'white',7)
 for i in range(4):
  x=930+i*58;rr(d,(x,y,x+48,y+55),green if i<b else 'white',7)
 label(d,530,y+83,f'{a} dari 8',26);label(d,1040,y+83,f'{b} dari 4',26)
label(d,650,573,'Hijau = benar, putih = salah.',26)
save(84,im,'A denominators 8, B 4, P7/1 Q5/3 R6/2 green counts and total squares.')
im,d=base('Label acuan delapan kartu',670,1380)
palette={'M':'#c94b48','B':'#3776be'}
data=[('M','O',['YA','YA']),('M','K',['TIDAK','TIDAK']),('B','O',['YA','TIDAK']),('B','K',['YA','TIDAK'])]
for j,(c,t,labs)in enumerate(data):
 x=55+j*333;y=110;rr(d,(x,y,x+290,y+480),'white')
 label(d,x+145,y+32,('Merah' if c=='M'else'Biru')+'-'+('bulat'if t=='O'else'persegi'),24)
 for i,lab in enumerate(labs):
  yy=y+80+i*190;cx=x+145;cy=yy+60;q=45;box=(cx-q,cy-q,cx+q,cy+q)
  if t=='O':d.ellipse(box,fill=palette[c],outline=ink,width=3)
  else:d.rectangle(box,fill=palette[c],outline=ink,width=3)
  label(d,cx,yy+135,lab,26)
label(d,690,630,'Tiap gambar ditampilkan sesuai ciri dan label yang sudah diperiksa.',25)
save(96,im,'Two cards each combination: red-circle YY, red-square NN, blue-circle YN, blue-square YN. No model labels.')
assert set(map(int,cards))=={70,84,96}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='318',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='318',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,980),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,465));x=i%2*700;y=i//2*490;sheet.paste(im,(x+(700-im.width)//2,y))
sheet.save(S/'contact.jpg')
