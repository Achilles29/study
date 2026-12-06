"""Original diagrams for social studies grade 3."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from itertools import product
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-320';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/08-penggunaan-ai-yang-aman-dan-jujur'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#265e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'koding3-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-koding3-etika-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)



def arrow(d,x,y,xx,yy,c=ink):
 d.line((x,y,xx,yy),fill=c,width=6)
 theta=math.atan2(yy-y,xx-x);size=20
 d.polygon([(xx,yy),(xx-size*math.cos(theta-.5),yy-size*math.sin(theta-.5)),(xx-size*math.cos(theta+.5),yy-size*math.sin(theta+.5))],fill=c)









im,d=base('Dukungan sumber atas tiga klaim',630,1240)
for j,k in enumerate('ABC'):label(d,520+j*235,112,'Klaim '+k,32)
for i,(name,vs) in enumerate([('Buku P','AB'),('Lembar Q','BC'),('Halaman R','AC'),('Teks S (salinan P)','AB')]):
 y=155+i*104;label(d,208,y+37,name,25)
 for j,k in enumerate('ABC'):
  x=520+j*235;rr(d,(x-80,y,x+80,y+74),green if k in vs else 'white');label(d,x,y+37,'✓' if k in vs else '—',36)
label(d,620,594,'Teks S menyalin P; bukan dukungan yang terpisah.',26)
save(66,im,'Rows P supports A/B, Q B/C, R A/C, S copy P supports A/B, copy status explicit.')
im,d=base('Tahap persiapan setiap gambar',660,1430)
rows=[('P','Gambar bentuk','Persetujuan tersedia\nmenit 3','Periksa 1 menit'),('Q','Gambar bentuk','Sudah disetujui','Periksa 4 menit'),('R','Gambar tumbuhan','Siapkan ulang 1 menit','Periksa 2 menit')]
for j,(name,typ,pre,review)in enumerate(rows):
 y=115+j*147;label(d,75,y+45,name,36);label(d,260,y+45,typ,25)
 rr(d,(450,y,840,y+100),warm);label(d,645,y+50,pre,24)
 arrow(d,850,y+50,955,y+50)
 rr(d,(975,y,1360,y+100),blue);label(d,1168,y+50,review,26)
label(d,715,610,'Hanya satu pemeriksaan guru dapat berlangsung pada satu waktu.',27)
save(67,im,'P shape approval released minute3 then check1, Q shape ready check4, R plant prepare1 check2. No chosen order.')
im,d=base('Status empat bahan sebelum dua pemeriksaan baru',650,1180)
for j,t in enumerate(['Kesesuaian isi','Izin']):label(d,530+j*385,113,t,29)
for i,(name,vs) in enumerate([('P',(1,0)),('Q',(0,1)),('R',(0,0)),('S',(1,1))]):
 y=155+i*100;label(d,140,y+37,'Bahan '+name,27)
 for j,b in enumerate(vs):
  x=530+j*385;rr(d,(x-155,y,x+155,y+75),green if b else warm);label(d,x,y+37,'Lolos' if b else 'Belum',26)
label(d,590,590,'Pemeriksaan baru: izin P dan kesesuaian isi R selesai.',26)
save(95,im,'Initial P content only, Q permission only, R neither, S both; newly completed P permission and R content.')
assert set(map(int,cards))=={66,67,95}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='320',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='320',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1400,980),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((690,465));x=i%2*700;y=i//2*490;sheet.paste(im,(x+(700-im.width)//2,y))
sheet.save(S/'contact.jpg')
