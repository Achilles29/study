"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-246';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/ipas/06-keluarga-serta-peran-anggota'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'ipas3-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-ipas3-keluarga-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
def note(n,title,t,desc,color='white',h=510):
 im,d=base(title,h);rr(d,(135,105,965,h-65),color,22);label(d,550,(h+40)//2,t,35);save(n,im,desc)
def table(n,title,rows,desc,w=1250,z=29):
 h=155+len(rows)*85
 im,d=base(title,h,w)
 cell=(w-100)/len(rows[0])
 for r,row in enumerate(rows):
  for c,t in enumerate(row):
   x=50+c*cell;y=100+r*85
   d.rectangle((x,y,x+cell,y+85),fill=blue if r==0 else 'white',outline=ink,width=3)
   label(d,x+cell/2,y+42,t,z)
 save(n,im,desc)
im,d=base('Kartu keadaan pekerjaan',545,1250)
for i,(t,c)in enumerate([('Belum mulai','white'),('Sedang dikerjakan',warm),('Selesai',green)]):
 x=65+i*405;rr(d,(x,130,x+340,315),c,20);label(d,x+170,220,t,27)
rr(d,(225,365,1025,480),blue,18);label(d,625,420,'Riko: separuh buku sudah tertata',31)
save(5,im,'Three status cards and note half the books set.')
im,d=base('Bagan keluarga rekaan',620,1250)
def person(x,y,t,c):
 rr(d,(x-155,y-48,x+155,y+48),c,15);label(d,x,y,t,31)
person(625,145,'Nenek Lira',green)
person(345,345,'Rina',blue);person(905,345,'Sela',blue);person(345,540,'Uta',warm)
d.line((625,193,625,245,345,245,345,297),fill=ink,width=4)
d.line((625,245,905,245,905,297),fill=ink,width=4)
d.line((345,393,345,492),fill=ink,width=4)
save(39,im,'Lira mother of Rina/Sela, Rina mother of Uta. Fictional kinship diagram.')
table(61,'Kemampuan untuk proyek album',[('Anggota','Memastikan izin','Menata foto','Membuat label'),('Orang dewasa','Ya','Ya','Ya'),('Dewi','Tidak','Ya','Ya'),('Bimo','Tidak','Tidak','Ya')],'Adult permission check, Dewi photo/label, Bimo label; each one task.',1450,26)
table(75,'Jadwal sebelum pertukaran',[('Hari','Senin','Selasa','Rabu','Kamis','Jumat','Sabtu'),('Giliran','A','B','C','A','B','C')],'Original cycle Mon-Sat A,B,C,A,B,C.',1450,26)
table(95,'Dua lembar data rekaan',[('Lembar','Bersama kakek/nenek','Terpisah'),('A','2','0'),('B','1','2')],'Distinct sample rows A2/0, B1/2; five total.',1400,26)
table(100,'Tiga rencana pojok cerita',[('Rencana','Izin cerita','Tugas sesuai kemampuan','Durasi'),('P','Belum','Ya','25 menit'),('Q','Sudah','Ya','35 menit'),('R','Sudah','Ya','30 menit')],'P no permission/25; Q permission+roles/35; R permission+roles/30.',1560,24)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'ipas3-06.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='246',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='246',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,2*250),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,228));x=(i%3)*400;y=(i//3)*250;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+239,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
