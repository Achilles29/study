"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-139';assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/pjok/03-melempar-dan-menangkap';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'pjok2-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pjok2-bola-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
  y=147+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d
im,d=base(365,'Dua kartu koordinasi')
for i,(lab,body)in enumerate([('A','Tangan kanan\nKaki kiri'),('B','Tangan kiri\nKaki kiri')]):
 x=45+i*580;card(d,(x,100,x+490,330),blue);text(d,x+245,145,lab,38);text(d,x+245,245,body,32)
save(8,im,'A right hand left foot B left hand left foot')
im,d=base(420,'Tiga tahap contoh gerak bola lunak')
for i,(lab,body)in enumerate([('1','Bola dipegang'),('2','Bola dilepas'),('3','Lengan bergerak lanjut')]):
 x=20+i*385;card(d,(x,100,x+365,382),blue);text(d,x+182,142,lab,35)
 # abstract hand/contact icons, no aim or trajectory
 d.rounded_rectangle((x+65,229,x+235,268),radius=18,fill='#e0bc78',outline=ink,width=3)
 bx=x+240 if i==0 else x+288
 d.ellipse((bx-23,224,bx+23,270),fill='#79a9c1',outline=ink,width=3)
 if i==2:d.line((x+75,284,x+200,284),fill=ink,width=3)
 text(d,x+182,337,body,25)
save(16,im,'held/released/arm follows, abstract soft ball and hand')
im,d=base(410,'Tiga kartu penerimaan bola')
for i,(lab,body)in enumerate([('P','Tangan siap'),('Q','Bola datang'),('R','Bola dikuasai')]):
 x=20+i*385;card(d,(x,100,x+365,365),blue);text(d,x+182,145,lab,35)
 for hx in (x+117,x+247):
  d.rounded_rectangle((hx-23,220,hx+23,280),radius=16,fill='#e0bc78',outline=ink,width=3)
 if lab!='P':
  cy=190 if lab=='Q'else 250
  d.ellipse((x+152,cy-30,x+212,cy+30),fill='#79a9c1',outline=ink,width=3)
 text(d,x+182,334,body,28)
save(24,im,'P ready Q ball approaching R controlled')
im,d=base(355,'Tangan pengirim pada dua giliran')
for i,(lab,body)in enumerate([('Giliran 1','Tangan kanan'),('Giliran 2','Tangan kiri')]):
 x=45+i*580;card(d,(x,100,x+490,315),blue);text(d,x+245,145,lab,30);text(d,x+245,235,body,36)
save(32,im,'first right hand second left hand')
im,d=base(382,'Catatan pantulan sebelum dikuasai')
for i,(lab,num)in enumerate([('A',0),('B',1),('C',2)]):
 x=20+i*385;card(d,(x,100,x+365,342),blue);text(d,x+182,145,lab,35);text(d,x+182,240,f'{num} pantulan',35)
save(35,im,'A0 B1 C2')
im,d=base(355,'Lima giliran kiriman')
for i,lab in enumerate(['A → B','B → A','A → B','B → A','A → B']):
 x=15+i*229;card(d,(x,100,x+212,315),blue);text(d,x+106,147,str(i+1),29);text(d,x+106,238,lab,30)
save(46,im,'AB BA AB BA AB')
im,d=table('Kesiapan sebelum giliran',['Catatan','Penerima','Tempat latihan'],[('A','Siap','Bebas digunakan'),('B','Siap','Sedang digunakan'),('C','Belum siap','Bebas digunakan')],headz=26,z=27)
save(55,im,'A ready free B ready occupied C not ready free')
im,d=base(335,'Empat catatan penerimaan')
for i,lab in enumerate(['✓','○','✓','○']):
 x=20+i*285;card(d,(x,100,x+265,295),blue);text(d,x+132,140,str(i+1),27);text(d,x+132,232,lab,62)
save(58,im,'check circle check circle')
im,d=base(455,'Rancangan empat giliran')
for i,(lab,members)in enumerate([('Tahap 1',['A']),('Tahap 2',['B','C']),('Tahap 3',['D']),('Tahap 4',[])]):
 x=20+i*285;card(d,(x,100,x+265,415),blue);text(d,x+132,139,lab,28)
 if not members:text(d,x+132,270,'Kosong',29)
 for j,m in enumerate(members):
  card(d,(x+40,190+j*97,x+225,273+j*97),'white');text(d,x+132,231+j*97,'Kelompok '+m,24)
save(71,im,'stage1 A stage2 B/C stage3 D stage4 empty')
im,d=table('Catatan delapan kiriman tiap anak',['Penerima','Terjangkau','Dikuasai'],[('A',4,4),('B',6,5)])
save(75,im,'A4 reached4 controlled; B6 reached5 controlled')
im,d=base(410,'Catatan delapan kiriman terjangkau')
card(d,(60,100,1100,365),blue);text(d,580,145,'8 kiriman',30)
for i in range(8):
 x=130+i*125;d.ellipse((x-23,220,x+23,266),fill='#79a9c1',outline=ink,width=3)
text(d,580,305,'6 menyentuh kedua tangan; 5 akhirnya dikuasai',27)
save(85,im,'8 reachable, 6 both hands touched, 5 controlled')
im,d=table('Cuplikan untuk video belajar',['Klip','Bagian yang terlihat','Durasi'],[('P','Pandangan, tangan siap, siku','3 dtk'),('Q','Pandangan, siku','2 dtk'),('R','Tangan siap, bola dikuasai','2 dtk'),('S','Bola dikuasai','3 dtk')],[95,620,1050],25,26)
save(88,im,'P 3 sections3sec Q vision/elbow2 R hand ready/control2 S control3')
im,d=table('Empat kondisi latihan bola lunak',['Kartu','Ukuran bola','Jarak'],[('P','Kecil','Dekat'),('Q','Sedang','Dekat'),('R','Kecil','Lebih jauh'),('S','Sedang','Lebih jauh')])
save(95,im,'P small near Q medium near R small farther S medium farther')
im,d=base(665,'Empat rencana kerja pasangan')
for i,(lab,body)in enumerate([('P','Satu anak selalu mengirim, satu anak selalu menerima.\nTanda siap digunakan.'),('Q','Peran bergantian; tunggu tanda siap tiap kiriman.\nCatat apakah bola terjangkau dan apakah dikuasai.'),('R','Peran bergantian dan catat hasil penerimaan.\nTanda siap tidak diperiksa.'),('S','Peran bergantian dan tunggu tanda siap.\nHanya hitung banyak kiriman, tidak menilai hasil penerimaan.')]):
 y=97+i*135;card(d,(25,y,1135,y+121),blue);text(d,88,y+60,lab,34);text(d,635,y+60,body,25)
save(100,im,'Q alternates roles readiness before each reach/control separate')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='139',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original PJOK soft-ball learning diagrams; role, readiness, catch observations and planning.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
