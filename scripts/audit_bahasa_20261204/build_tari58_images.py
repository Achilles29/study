"""Original diagram cards for ordered gesture cues, timing and coordination."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-58';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-tari/02-gerak-mengikuti-ketukan';out=ROOT/folder/'gambar'
ink='#253a55';blue='#427cba';green='#367d68';gold='#efcc78';red='#b35c62';pale='#e7f0f7';white='#ffffff';bg='#f9f5ed';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(d,xy,t,size=25,c=ink,anchor='mm'):d.text(xy,t,font=ImageFont.truetype(font,size),fill=c,anchor=anchor)
def box(d,b,c=white,w=3):d.rectangle(b,fill=c,outline=ink,width=w)
def ln(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def circ(d,x,y,r,c=blue,w=2):d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=w)
def glyph(d,x,y,k,s=1):
 r=15*s
 if k=='B':circ(d,x,y,r,blue)
 elif k=='O':circ(d,x,y,r,white,3)
 elif k=='T':d.polygon([(x,y-r*1.1),(x-r,y+r),(x+r,y+r)],fill=green,outline=ink,width=2)
 elif k=='-':ln(d,[(x-r,y),(x+r,y)],ink,max(3,int(5*s)))
 elif k=='S':box(d,(x-r,y-r,x+r,y+r),ink,2)
 elif k=='H':
  # palm and five discrete lobes, representative hand icon
  d.rounded_rectangle((x-13*s,y-2*s,x+13*s,y+20*s),radius=5*s,fill=gold,outline=ink,width=2)
  for i,h in enumerate([10,17,22,18]):
   xx=x+(-12+i*7)*s;d.rounded_rectangle((xx-2*s,y-h*s,xx+3*s,y+5*s),radius=2*s,fill=gold,outline=ink,width=1)
  ln(d,[(x-12*s,y+6*s),(x-21*s,y-4*s)],ink,max(3,int(6*s)))
 elif k=='F':
  d.ellipse((x-10*s,y-9*s,x+8*s,y+19*s),fill=green,outline=ink,width=2)
  for i,(dx,dy,r0) in enumerate([(-7,-17,5),(2,-19,4),(10,-15,3),(14,-10,2.5)]):circ(d,x+dx*s,y+dy*s,r0*s,green,1)
 else:raise ValueError(k)
def row(d,x,y,seq,cw=62,ch=52,numbered=False):
 for i,k in enumerate(seq):
  xx=x+i*cw
  if numbered:txt(d,(xx+cw/2,y-15),str(i+1),19)
  box(d,(xx+3,y,xx+cw-3,y+ch),white,2);glyph(d,xx+cw/2,y+ch/2,k,s=min(cw,ch)/50)
def bgim(title,w=1000,h=400):
 im=Image.new('RGB',(w,h),pale);d=ImageDraw.Draw(im);txt(d,(25,19),title,32,anchor='lt')
 return im,d
def surface(d,b):d.rounded_rectangle(b,radius=14,fill=bg,outline='#a4b8ca',width=3)
def timing(d,x,y,positions,c=blue,total=280):
 ln(d,[(x,y),(x+total,y)],'#b8c3d2',2)
 for p in positions:
  ln(d,[(x+p,y-23),(x+p,y+23)],c,4);circ(d,x+p,y,8,c)
def choices_rows(title,patterns,n=4):
 # rows are larger than mobile panels, labels distinct
 h=100+len(patterns)*112
 im,d=bgim(title,h=h)
 for i,(k,seq) in enumerate(patterns.items()):
  y=88+i*112;surface(d,(25,y,975,y+94));txt(d,(66,y+48),k,29)
  cw=min(124,850//len(seq));xx=120+(825-cw*len(seq))//2
  row(d,xx,y+20,seq,cw=cw,ch=54,numbered=False)
 return im
def group_choices(title,patterns,n):
 h=110+len(patterns)*160
 im,d=bgim(title,h=h)
 for i,(key,(a,b)) in enumerate(patterns.items()):
  y=92+i*160;surface(d,(25,y,975,y+144));txt(d,(63,y+72),key,28)
  cw=min(91,805//n);x=147+(815-cw*n)//2
  for j in range(n):txt(d,(x+j*cw+cw/2,y+16),str(j+1),17)
  txt(d,(117,y+54),'A',20);txt(d,(117,y+111),'B',20)
  row(d,x,y+31,a,cw,44);row(d,x,y+88,b,cw,44)
 return im
files={};records={}
def save(n,im,ans,desc):
 name=f'revisi-tari-ketukan-{n:03}.png';p=out/name;b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue()
 if p.exists():assert p.read_bytes()==data,name
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();records[str(n)]=dict(file=name,description=desc,answer=ans)
for n in [15,26]:
 im,d=bgim('Dua pola ketukan',h=390);surface(d,(25,85,975,365))
 for i,(k,pos) in enumerate([('P',[20,190,360,530]),('Q',[20,120,220,320])] if n==15 else [('P',[20,120,320,420]),('Q',[20,160,300,440])]):
  y=145+i*138;txt(d,(85,y),k,31);timing(d,175,y,pos,total=700)
 save(n,im,'P' if n==15 else 'Q','P 4 titik berjarak 170, Q 4 titik berjarak 100.' if n==15 else 'P selang 100,200,100; Q tiga selang sama 140.')
im,d=bgim('Empat kartu gerak',h=300);surface(d,(25,85,975,275));row(d,175,153,'H-HF',cw=160,ch=88,numbered=True)
save(22,im,'langkah','Empat kartu: tangan, garis, tangan, jejak kaki.')
im,d=bgim('Enam hitungan',h=285);surface(d,(25,85,975,260));row(d,110,147,'BB-B-B',cw=128,ch=80,numbered=True)
save(35,im,'empat kali','Bulatan pada 1,2,4,6; garis pada 3,5.')
im,d=bgim('Aba-aba dan catatan gerak',h=365);surface(d,(25,85,975,340))
for i in range(4):txt(d,(345+i*133,119),str(i+1),24)
for y,name,seq in [(151,'Guru','BTB-'),(240,'Siswa','BTBB')]:
 txt(d,(155,y+35),name,26);row(d,278,y,seq,cw=133,ch=68)
save(41,im,'hitungan 4','Guru ● ▲ ● —; siswa ● ▲ ● ●; hanya hitungan 4 berbeda.')
save(45,choices_rows('Empat rancangan urutan',{'P':'BT-S','Q':'-BTS','R':'B-TS','S':'B-ST'}),'R','R ● — ▲ ■; pilihan lain berbeda urutan.')
im,d=bgim('Waktu gerak dua kelompok',h=352);surface(d,(25,85,975,325))
for i in range(8):txt(d,(173+i*97,117),str(i+1),23)
for y,name,seq in [(148,'A','B-B-BB--'),(228,'B','-B---BB-')]:
 # Adjust B to be active at every other slot that A rests except 4 and 8.
 if name=='B':seq='-BB---B-'
 txt(d,(76,y+33),name,26);row(d,125,y,seq,cw=97,ch=65)
save(52,im,'hitungan 4 dan 8','A bergerak pada 1,3,5,6; B pada 2,3,7; keduanya diam hanya 4 dan 8.')
im,d=bgim('Persiapan, gerak, dan akhir',h=285);surface(d,(25,85,975,260));row(d,110,147,'OOBBBS',cw=128,ch=80,numbered=True)
save(60,im,'gerak pada 3, berhenti pada 6','Kartu ○ ○ ● ● ● ■; gerak pertama pada 3, berhenti 6.')
a='B-B-B-B-';b='-B-B-B-B'
pats={'P':(a,'BB-B-B-B'),'Q':(a,'---B-B-B'),'R':('B-BBB-B-',b),'S':(a,b)}
save(66,group_choices('Gerak bergantian pada delapan hitungan',pats,8),'S','S kedua baris saling melengkapi; P sama-sama bergerak 1; Q sama-sama diam 2; R sama-sama bergerak 4.')
im,d=bgim('Empat garis waktu ketukan',h=638)
for i,(k,(a,b)) in enumerate({'P':([20,66,112,158],[20,112,204,296]),'Q':([20,92,164,236],[20,92,164,236]),'R':([20,112,204,296],[20,66,112,158]),'S':([20,112,204,296],[20,66,160,200])}.items()):
 y=96+i*130;surface(d,(25,y,975,y+116));txt(d,(65,y+55),k,28)
 for x,ps,label in [(120,a,'Bunyi 1–4'),(565,b,'Bunyi 5–8')]:
  txt(d,(x+150,y+23),label,18);timing(d,x,y+74,ps,total=355)
 ln(d,[(510,y+15),(510,y+103)],'#a4b8ca',3)
save(75,im,'R','P rapat→renggang; Q selang sama; R renggang→rapat; S akhir tidak teratur. Skala sama dan pemisah tak dinilai.')
im,d=bgim('Target, catatan awal, dan pilihan koreksi',h=748)
seqs=[('Target','BTB-B'),('Awal','BTBBB'),('P','BTBB-'),('Q','BTB-B'),('R','B-B-B'),('S','BTBBT')]
for i,(k,seq) in enumerate(seqs):
 y=89+i*107;surface(d,(25,y,975,y+94));txt(d,(124,y+48),k,24)
 row(d,245,y+20,seq,cw=125,ch=54)
save(82,im,'Q','Target ● ▲ ● — ●; awal ● ▲ ● ● ●; Q hanya mengubah hitungan keempat menjadi diam.')
pats={'P':('B-B-BS','-B-B-S'),'Q':('B-B--S','-BB--S'),'R':('B-B--S','-B-B-S'),'S':('B-B-S-','-B-BS-')}
save(91,group_choices('Rancangan gerak dan penutup',pats,6),'R','R A bergerak 1,3; B bergerak 2,4; keduanya diam pada 5 dan selesai 6.')
save(98,choices_rows('Enam kartu urutan tari',{'P':'BOB-TS','Q':'OBB-TS','R':'OB-BTS','S':'OBB-ST'}),'Q','Q ○ ● ● — ▲ ■; alternatif mengubah kesiapan, jeda atau penutup.')
assert len(records)==13
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='58',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original beat/gesture diagram cards',cards=records),ensure_ascii=False,indent=2)+'\n')
for j,ns in enumerate([[15,22,26,35],[41,45,52,60],[66,75,82,91],[98]]):
 sheet=Image.new('RGB',(1200,1200),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns):
  a=Image.open(out/records[str(n)]['file']);a.thumbnail((590,575));x=i%2*600;y=i//2*600;sheet.paste(a,(x+(600-a.width)//2,y+19));txt(sd,(x+5,y+4),str(n),16,anchor='lt')
 sheet.save(S/f'kontak-{j+1}.png')
print(len(records))
