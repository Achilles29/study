"""Original diagrams for social studies grade 3."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-319';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/07-ai-prediksi-bukan-kepastian'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'koding3-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-koding3-prediksi-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)









im,d=base('Empat kemungkinan isi tiga kotak',600,1200)
for j,k in enumerate('PQR'):label(d,410+j*300,105,'Kotak '+k,29)
for i,(name,vals) in enumerate([('A',(2,3,4)),('B',(2,4,3)),('C',(3,2,4)),('D',(4,3,2))]):
 y=145+i*100;label(d,110,y+38,'Susunan '+name,26)
 for j,n in enumerate(vals):
  x=410+j*300;rr(d,(x-113,y,x+113,y+75),blue);label(d,x,y+37,str(n),32)
label(d,600,563,'Total tiap susunan: 9 kartu.',27)
save(64,im,'Rows A234 B243 C324 D432, columns P/Q/R, total each9.')
im,d=base('Empat kartu sebagai bukti',510,1400)
palette={'M':'#c64440','B':'#3379be','K':'#d9b135'}
for i,(name,c,has)in enumerate([('A','M',False),('B','B',True),('C','K',False),('D','M',True)]):
 x=60+i*335;y=110;rr(d,(x,y,x+275,y+300),'white');label(d,x+137,y+36,'Kartu '+name,31)
 cx=x+137;cy=y+137
 d.rounded_rectangle((cx-90,cy-70,cx+90,cy+70),radius=10,fill=palette[c],outline=ink,width=3)
 if has:
  p=[(cx+(53 if j%2==0 else 22)*math.sin(j*math.pi/5),cy-(53 if j%2==0 else 22)*math.cos(j*math.pi/5))for j in range(10)];d.polygon(p,fill='white',outline=ink)
 label(d,cx,y+246,{'M':'Merah','B':'Biru','K':'Kuning'}[c]+'\n'+('Berbintang'if has else'Tanpa bintang'),23)
save(65,im,'A red without star, B blue with star, C yellow without, D red with star. No claims marked.')
im,d=base('Status sepuluh kartu untuk tiap model',600,1450)
kinds=[('P','BBBBB?TTTT'),('Q','BBBBBBSS TT'.replace(' ','')),('R','BBBBBBS TTT'.replace(' ',''))]
palette={'B':('#dcefdc','B'),'S':('#ffd4cf','S'),'?':('#fff0bf','?'),'T':('#e4e8ee','T')}
for j,(name,seq) in enumerate(kinds):
 assert len(seq)==10
 y=115+j*125;label(d,100,y+40,'Model '+name,28)
 for i,k in enumerate(seq):
  x=235+i*115;rr(d,(x,y,x+92,y+82),palette[k][0]);label(d,x+46,y+40,palette[k][1],32)
label(d,725,528,'B = benar terverifikasi     S = salah     ? = jawaban belum diperiksa     T = tertunda',24)
save(82,im,'P5 correct1 unknown4 deferred; Q6 correct2 wrong2 deferred; R6 correct1 wrong3 deferred.')
assert set(map(int,cards))=={64,65,82}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='319',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='319',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,980),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,465));x=i%2*700;y=i//2*490;sheet.paste(im,(x+(700-im.width)//2,y))
sheet.save(S/'contact.jpg')
