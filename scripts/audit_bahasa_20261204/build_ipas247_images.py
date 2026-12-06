"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-247';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/ipas/07-peta-sederhana-lingkungan-sekolah'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'ipas3-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-ipas3-peta-{n:03}-v{2 if n in {64,74} else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
 d.polygon([b,(b[0]-20*math.cos(ang-.48),b[1]-20*math.sin(ang-.48)),(b[0]-20*math.cos(ang+.48),b[1]-20*math.sin(ang+.48))],fill=c)
def shape(d,x,y,t,s=65,c=blue):
 if t=='circle':d.ellipse((x-s,y-s,x+s,y+s),fill=c,outline=ink,width=3)
 elif t=='square':d.rectangle((x-s,y-s,x+s,y+s),fill=c,outline=ink,width=3)
 elif t=='tri':d.polygon([(x,y-s),(x-s,y+s),(x+s,y+s)],fill=c,outline=ink,width=3)
 elif t=='tree':
  d.rectangle((x-s*.13,y+s*.2,x+s*.13,y+s),fill='#a38662',outline=ink,width=2)
  d.ellipse((x-s,y-s,x+s,y+s*.45),fill='#82b676',outline=ink,width=3)
 elif t=='cloud':
  for dx,dy in [(-.5,0),(0,-.35),(.5,0)]:d.ellipse((x+dx*s-s*.5,y+dy*s-s*.46,x+dx*s+s*.5,y+dy*s+s*.46),fill='#e2eaf0',outline=ink,width=2)
 elif t=='sun':
  d.ellipse((x-s*.72,y-s*.72,x+s*.72,y+s*.72),fill='#f0c65d',outline=ink,width=3)
  for k in range(8):
   a=k*math.pi/4;d.line((x+s*.79*math.cos(a),y+s*.79*math.sin(a),x+s*math.cos(a),y+s*math.sin(a)),fill='#d7a641',width=6)
 elif t=='flower':
  for k in range(5):
   a=k*2*math.pi/5;xx=x+s*.6*math.cos(a);yy=y+s*.6*math.sin(a);d.ellipse((xx-s*.38,yy-s*.38,xx+s*.38,yy+s*.38),fill='#e7a0a6',outline=ink,width=2)
  d.ellipse((x-s*.34,y-s*.34,x+s*.34,y+s*.34),fill='#ecc66d',outline=ink,width=2)
def compass(d,x,y,dir='up',size=75,full=True):
 # clockwise U,T,S,B; direction of north is explicit
 vectors={'up':(0,-1),'right':(1,0),'down':(0,1),'left':(-1,0)}
 ux,uy=vectors[dir];dirs=[(ux,uy),(-uy,ux),(-ux,-uy),(uy,-ux)]
 for t,(dx,dy)in zip('UTSB',dirs):
  if full or t=='U':
   arrow(d,(x,y),(x+dx*size,y+dy*size),'#426d86',4)
   label(d,x+dx*(size+30),y+dy*(size+30),t,25)
def grid(n,title,cols,rows,marks,desc,extra=None):
 w=1100;h=max(460,170+rows*78)
 im,d=base(title,h,w);sz=78;x=(w-cols*sz)//2;y=126
 for c in range(cols):label(d,x+c*sz+sz/2,y-24,chr(65+c),25)
 for r in range(rows):label(d,x-30,y+r*sz+sz/2,str(r+1),25)
 for r in range(rows):
  for c in range(cols):
   a=x+c*sz;b=y+r*sz
   d.rectangle((a,b,a+sz,b+sz),fill='white',outline=ink,width=2)
   if (c,r) in marks:
    t,color=marks[(c,r)];d.rectangle((a+3,b+3,a+sz-3,b+sz-3),fill=color)
    if t:label(d,a+sz/2,b+sz/2,t,28)
 if extra:extra(im,d,x,y,sz)
 compass(d,125,233,'up',64,False)
 save(n,im,desc)
def numberline(n,title,vals,marks,desc):
 im,d=base(title,435,1380);x0=125;end=1255;y=239
 lo=min(vals);hi=max(vals);xf=lambda v:x0+(v-lo)/(hi-lo)*(end-x0)
 d.line((x0,y,end,y),fill=ink,width=4)
 for v in vals:
  x=xf(v);d.line((x,y-14,x,y+14),fill=ink,width=4);label(d,x,y+55,str(v),25)
 for v,t in marks.items():
  x=xf(v);d.ellipse((x-11,y-11,x+11,y+11),fill='#4389a4',outline=ink,width=2);label(d,x,y-58,t,29)
 save(n,im,desc)
im,d=base('Contoh keterangan simbol',460)
shape(d,320,234,'tri',93,warm);rr(d,(515,152,965,315),blue,18);label(d,740,234,'Segitiga = bukit',35)
save(2,im,'Triangle symbol means hill in this fictional map legend.')
im,d=base('Simbol dan keterangan',550,1320)
d.line((130,160,240,201,330,172,425,240,520,210),fill='#439bbe',width=14)
shape(d,845,245,'square',87,'#7bb575')
label(d,330,334,'Garis biru',30);label(d,845,365,'Kotak hijau',30)
rr(d,(145,420,1175,508),'white',14);label(d,660,465,'Garis biru = sungai   •   Kotak hijau = kebun',27)
save(8,im,'Blue line=sungai, green square=kebun.')
im,d=base('Dua simbol pada satu kolom',570)
shape(d,550,176,'sun',64);shape(d,550,392,'flower',64)
compass(d,210,257,'up',73,False)
save(18,im,'Sun above flower; north up.')
im,d=base('Tiga simbol segaris',510)
for x,t in [(250,'circle'),(550,'square'),(850,'tri')]:shape(d,x,268,t,72,blue)
compass(d,130,148,'up',47,False)
save(31,im,'Circle left, square center, triangle right; U up.')
numberline(34,'Lima selang pada garis model',list(range(6)),{0:'P',5:'Q'},'Five equal intervals P0→Q5; one interval represents4m stated.')
im,d=base('Kartu dengan arah utara ke kanan',510)
shape(d,350,285,'cloud',71);shape(d,780,285,'tree',74)
compass(d,150,155,'right',70,False)
save(40,im,'U points right; tree to right of cloud.')
im,d=base('Tiga tanda pada peta rekaan',515)
for x,t in [(230,'circle'),(550,'tri'),(870,'circle')]:shape(d,x,225,t,71,blue if t=='circle' else warm)
rr(d,(100,390,1000,475),'white',15);label(d,550,433,'Lingkaran = danau   •   Segitiga = bukit',27)
save(42,im,'Two circles danau, one triangle bukit.')
im,d=base('Tiga simbol pada satu kolom',630)
for y,t in [(160,'cloud'),(320,'tri'),(480,'circle')]:shape(d,565,y,t,58,blue if t!='tri'else warm)
compass(d,210,281,'up',74,False)
save(52,im,'Cloud at top, hill center, lake bottom, U up.')
im,d=base('Orientasi lembar diputar',630)
compass(d,250,315,'left',92,False)
for x,y,t in [(720,240,'P'),(720,430,'Q')]:
 rr(d,(x-64,y-49,x+64,y+49),blue,12);label(d,x,y,t,36)
save(61,im,'North left; P above Q; Q is west. U only, does not give answer.')
grid(62,'Dua kelompok petak',4,4,{(c,r):('', '#afce91' if (c,r)==(1,1) else '#85b9e3' if r==1 else '#efcb67')for c in range(4)for r in range(4)if r==1 or c==1},'Blue row2, yellow colB, shared B2 green; distinguish one overlap.',lambda im,d,x,y,sz:label(d,im.width//2,im.height-25,'Biru dan kuning bertumpuk menjadi hijau.',23))
grid(64,'Dua token awal',5,5,{(1,3):('B','#85b9e3'),(4,0):('K','#f0d075')},'Blue B at B4 and yellow K at E1; no final positions.',lambda im,d,x,y,sz:label(d,820,465,'B = biru\nK = kuning',25))
numberline(66,'Garis bilangan model',[0,5,10,15,20],{0:'P',20:'Q',10:'R'},'P0,Q20,R10.')
im,d=base('Komponen dan fungsi peta',570,1380)
for i,(a,b)in enumerate([('Judul','Cakupan'),('Legenda','Arti tanda'),('Skala','Jarak')]):
 y=147+i*155;rr(d,(120,y-46,545,y+46),blue,18);rr(d,(835,y-46,1260,y+46),green,18);label(d,332,y,a,32);label(d,1047,y,b,32);arrow(d,(545,y),(835,y))
save(69,im,'Concept map correct pairs title/cakupan, legend/arti tanda, scale/jarak.')
im,d=base('Panah awal dan kartu putaran',560,1280)
compass(d,300,280,'up',90,True);arrow(d,(300,280),(220,280),'#d0a745',9)
for i in range(2):
 x=680+i*310;rr(d,(x,166,x+275,385),warm,20);label(d,x+137,231,'¼ putaran',28);label(d,x+137,308,'berlawanan\njarum jam',24)
save(74,im,'Initial pointer B west, two ccw quarter turns; conventional compass displayed.')
im,d=base('Bingkai persegi',560)
x,y,sz=350,109,360
d.rectangle((x,y,x+sz,y+sz),outline=ink,width=3)
d.line((x,y,x+sz,y,x+sz,y+sz,x,y+sz),fill='#4089a6',width=13)
label(d,860,250,'Tiap sisi\n10 satuan',32)
save(76,im,'Four equal sides10 units; top/right/bottom colored, left uncolored.')
table(80,'Dua skala untuk garis 30 meter',[('Model','Nilai satu selang'),('P','5 meter'),('Q','10 meter')],'P5 m per interval, Q10 m; represented length30m.')
im,d=base('Label pada tiga petak',500,1300)
for i,(a,b)in enumerate([('Barat','Danau'),('Tengah','Kebun'),('Timur','Bukit')]):
 x=70+i*415;rr(d,(x,145,x+365,352),blue,20);label(d,x+182,188,a,31);label(d,x+182,284,b,35)
label(d,650,433,'Urutan label yang benar: Bukit, Danau, Kebun',31)
save(83,im,'Current labels danau,kebun,bukit; target bukit,danau,kebun.')
numberline(85,'Dua penanda pada garis bilangan',[0,20,35,50,75,100],{35:'A',75:'B'},'A35 and B75; midpoint not marked.')
grid(88,'Dua acuan pada kisi',5,5,{(1,2):('B3',blue),(3,2):('D3',blue)},'B3 and D3 shown; X/Y not drawn, U up.')
table(99,'Kode pada tiga kartu',[('Kartu','Urutan kode'),('P','U – T – T – S'),('Q','T – U – T – S'),('R','T – T – U')],'P U,T,T,S; Q T,U,T,S; R T,T,U.')
numberline(100,'Tiga titik pada garis bilangan',[0,10,20,30,40,50],{0:'A',20:'B',50:'C'},'A0 B20 C50; X not marked.')
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'ipas3-07.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='247',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='247',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,7*225),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,204));x=(i%3)*400;y=(i//3)*225;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+215,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
