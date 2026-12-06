"""Original diagrams for social studies grade 3."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-316';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/04-variabel-dan-keadaan-program'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'koding3-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-koding3-variabel-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)









im,d=base('Tumpukan kartu dari kiri ke kanan',470,1440)
for j,c in enumerate('AABA AABA'.replace(' ','')):
 x=56+j*168;y=125;rr(d,(x,y,x+138,y+190),blue if c=='A'else warm);label(d,x+69,y+83,c,48);label(d,x+69,y+218,str(j+1),25)
label(d,720,414,'A: tambah skor sesuai aturan. B: kurangi kesempatan.',28)
save(62,im,'Eight cards A,A,B,A,A,A,B,A numbered, no stop point or computed results shown.')
im,d=base('Tiga putaran dengan aturan yang sama',430,1400)
for i in range(4):
 x=100+i*355;rr(d,(x-65,150,x+65,280),green if i==3 else 'white')
 label(d,x,215,'31'if i==3 else '?',40)
 if i<3:
  arrow(d,x+75,215,x+273,215);label(d,x+175,125,'×2 lalu +1',22)
label(d,700,369,'Cari nilai awal dan nilai setelah dua putaran.',27)
save(74,im,'Four state boxes with three arrows labelled ×2 then +1, only final value 31 visible. No intermediate values.')
im,d=base('Kotak fisik dan catatan mula-mula',620,1350)
for j,(name,n) in enumerate(zip('ABC',[3,4,5])):
 x=80+j*430;y=105;rr(d,(x,y,x+330,y+300),'white');label(d,x+165,y+45,'Kotak '+name,32)
 for k in range(n):
  px=x+55+(k%3)*86;py=y+95+(k//3)*88
  rr(d,(px,py,px+66,py+70),blue,7)
 rr(d,(x+45,439,x+285,525),warm);label(d,x+165,482,f'{name.lower()} = {n}',31)
label(d,675,578,'Kotak berisi kartu nyata; catatan hanya menyimpan angka.',27)
save(94,im,'Physical boxes A/B/C with 3/4/5 cards and separate lowercase records a=3,b=4,c=5; initial state only.')
assert set(map(int,cards))=={62,74,94}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='316',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='316',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,980),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,465));x=i%2*700;y=i//2*490;sheet.paste(im,(x+(700-im.width)//2,y))
sheet.save(S/'contact.jpg')
