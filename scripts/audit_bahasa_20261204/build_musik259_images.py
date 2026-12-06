"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-259';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-musik/03-lagu-daerah-dan-maknanya'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'musik3-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-musik3-daerah-{n:03}-v{2 if n==88 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
def arrow(d,a,b,c=ink,width=5):
 d.line((*a,*b),fill=c,width=width);ang=math.atan2(b[1]-a[1],b[0]-a[0])
 d.polygon([b,(b[0]-47*math.cos(ang-.60),b[1]-47*math.sin(ang-.60)),(b[0]-47*math.cos(ang+.60),b[1]-47*math.sin(ang+.60))],fill=c)
im,d=base('Empat simbol pameran',540,1440)
for i,t in enumerate(['Cempaka','Perahu','Burung','Alat musik']):
 x=30+i*356;rr(d,(x,105,x+325,470),'white',19);cx=x+162
 if i==0:
  for k in range(6):
   angle=k*math.pi/3
   xx=cx+64*math.cos(angle);yy=244+64*math.sin(angle)
   d.ellipse((xx-34,yy-38,xx+34,yy+38),fill='#f3dea2',outline='#cfb46b',width=3)
  d.ellipse((cx-30,214,cx+30,274),fill='#f2bc5d',outline=ink,width=3)
 elif i==1:
  d.polygon([(cx-102,262),(cx+102,262),(cx+65,325),(cx-65,325)],fill=blue,outline=ink)
  d.line((cx,175,cx,262),fill=ink,width=6);d.polygon([(cx,176),(cx+78,247),(cx,247)],fill=warm,outline=ink)
 elif i==2:
  d.ellipse((cx-93,228,cx+63,301),fill=blue,outline=ink,width=3);d.ellipse((cx+28,202,cx+85,261),fill=blue,outline=ink,width=3)
  d.polygon([(cx+84,221),(cx+112,235),(cx+84,249)],fill=warm,outline=ink)
  d.polygon([(cx-20,249),(cx-57,170),(cx+34,232)],fill=green,outline=ink);d.ellipse((cx+63,219,cx+73,229),fill=ink)
 else:
  rr(d,(cx-70,187,cx+70,320),warm,14);d.ellipse((cx-70,173,cx+70,215),fill=blue,outline=ink,width=3);d.ellipse((cx-70,286,cx+70,328),outline=ink,width=3)
 label(d,cx,407,t,28)
save(2,im,'Four original symbolic icons labelled cempaka, boat, bird, musical instrument; flower icon not botanical identification.')
table(11,'Contoh kartu pengantar',[('Bagian','Isi'),('Judul','Lagu P (rekaan)'),('Daerah','Konteks contoh'),('Ringkasan','Tokoh berpamitan kepada keluarga'),('Sumber','Buku contoh')],'Fictional sample clearly separates title, area, summary, source.',1500,26)
table(44,'Dua judul lagu',[('Judul','Daerah'),('Soleram','?'),('Apuse','?')],'Fill Riau and Papua in corresponding order.',1300,32)
table(49,'Dua kartu pameran',[('Judul','Konteks budaya','Tema'),('Bungong Jeumpa','Aceh','Keindahan cempaka'),('Anging Mammiri','Makassar','Kerinduan')],'Verified regional song facts, no lyrics.',1500,26)
table(61,'Label daerah dan tema',[('Kode','Konteks budaya','Tema'),('P','Aceh','Bunga cempaka'),('Q','Makassar','Rindu'),('R','Papua','Perpisahan')],'P Bungong Jeumpa, Q Anging Mammiri, R Apuse. Labels only, question names titles.',1500,28)
table(75,'Catatan dua versi',[('Versi','Tempo','Dinamika'),('P','Lambat','Lembut'),('Q','Cepat','Kuat')],'Fictional two versions differing in tempo and dynamics; question supplies same words/story.',1300,30)
table(80,'Daftar penampilan',[('Judul','Lama lagu'),('Bungong Jeumpa','2 menit'),('Apuse','3 menit'),('Anging Mammiri','2 menit')],'Hypothetical performance durations, not fixed original song durations.',1450,29)
table(91,'Empat kartu rekaan',[('Kode','Wilayah pada kartu','Tema'),('A','Aceh','Bunga'),('B','Papua','Perpisahan'),('C','Aceh','Rindu'),('D','Papua','Bunga')],'Fictional set of cards, not assertions about actual named songs. Three valid pairs AB,BC,CD.',1400,28)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'musik3-03.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='259',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='259',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,3*250),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,228));x=(i%3)*400;y=(i//3)*250;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+239,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
