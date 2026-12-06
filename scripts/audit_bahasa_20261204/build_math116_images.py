"""Original SD2 equal sharing and remainder models."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-116';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/matematika/04-pembagian-sebagai-berbagi-sama-banyak';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#283d51';blue='#4690b8';yellow='#efc85b';green='#6da781';red='#c9625d';pale='#fffdf6';bg='#eff5f8';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def tx(d,x,y,t,z=24,c=ink):d.multiline_text((x,y),str(t),font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=4)
def rect(d,b,c=pale):d.rounded_rectangle(b,radius=9,fill=c,outline='#a0b7c7',width=3)
def line(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def base(w,h,t):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);tx(d,w/2,36,t,29);return im,d
def shape(d,x,y,k,r=36):
 if k=='c':d.ellipse((x-r,y-r,x+r,y+r),fill=blue,outline=ink,width=2)
 elif k=='q':d.rectangle((x-r,y-r,x+r,y+r),fill=green,outline=ink,width=3)
 elif k=='t':d.polygon([(x,y-r),(x+r,y+r),(x-r,y+r)],fill=red,outline=ink)
 elif k=='s':
  pts=[(x+(r if j%2==0 else .43*r)*math.cos(j*math.pi/5-math.pi/2),y+(r if j%2==0 else .43*r)*math.sin(j*math.pi/5-math.pi/2))for j in range(10)]
  d.polygon(pts,fill=yellow,outline=ink)
 else:tx(d,x,y,k,42)
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'math2-04.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-mat2-bagi-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():assert p.read_bytes()==data,fn
 else:p.write_bytes(data)
 files[fn]=hashlib.sha256(data).hexdigest();cards[str(n)]={'file':fn,'answer':ans,'description':desc}
def table(n,title,heads,rows,ans,desc,w=1170,widths=None):
 h=74+82*(len(rows)+1)+12;im,d=base(w,h,title);rect(d,(20,76,w-20,h-10));weights=widths or [1]*len(heads);edges=[30]
 for z in weights:edges.append(edges[-1]+(w-60)*z/sum(weights))
 def cell(a,b,y,t,z=23):
  t=str(t);f=ImageFont.truetype(font,z)
  while max(f.getlength(x)for x in t.splitlines())>b-a-16 and z>13:z-=1;f=ImageFont.truetype(font,z)
  tx(d,(a+b)/2,y,t,z)
 for j,t in enumerate(heads):cell(edges[j],edges[j+1],116,t,21)
 for i,row in enumerate(rows):
  y=76+82*(i+1);line(d,[(30,y),(w-30,y)],'#a7bcc9',2)
  for j,t in enumerate(row):cell(edges[j],edges[j+1],y+41,t)
 save(n,im,ans,desc)
def compare(n,title,rows,ans,desc):
 cols=max(len(seq)for _,seq in rows);w=1160;h=100+len(rows)*132;im,d=base(w,h,title);gap=(w-215)/cols
 for i in range(cols):tx(d,195+(i+.5)*gap,78,str(i+1),22)
 for j,(lab,seq)in enumerate(rows):
  y=92+j*132;tx(d,94,y+53,lab,23)
  for i,k in enumerate(seq):
   x=195+i*gap;rect(d,(x,y,x+gap-12,y+107));shape(d,x+(gap-12)/2,y+53,k,35)
 save(n,im,ans,desc)

def rod(d,x,y,w=55,h=198):
 d.rectangle((x,y,x+w,y+h),fill='#81b0cc',outline=ink,width=2)
 for i in range(1,10):line(d,[(x,y+h*i/10),(x+w,y+h*i/10)],ink,1)
def rods(n,title,nrod,nunit,desc):
 w=1160;im,d=base(w,440,title);cut=765 if nunit else w-30;rect(d,(20,85,cut,410));tx(d,(20+cut)/2,119,'Batang puluhan (10)',26)
 gap=(cut-65)/max(nrod,1);rw=min(54,gap-17)
 for i in range(nrod):rod(d,43+(i+.5)*gap-rw/2,179,rw,190)
 if nunit:
  rect(d,(785,85,1140,410));tx(d,962,119,'Kotak satuan (1)',24)
  for i in range(nunit):
   x=815+(i%5)*60;y=175+(i//5)*56;d.rectangle((x,y,x+42,y+42),fill=yellow,outline=ink,width=2)
 save(n,im,author[n],desc)
def numline(n,title,labels,desc,highlight=None):
 w=1160;im,d=base(w,275,title);x1=100;x2=1060;y=160;line(d,[(x1-30,y),(x2+25,y)],ink,4);d.polygon([(x2+38,y),(x2+15,y-11),(x2+15,y+11)],fill=ink)
 gap=(x2-x1)/(len(labels)-1)
 for i,lab in enumerate(labels):
  x=x1+i*gap;line(d,[(x,y-17),(x,y+17)],ink,4);tx(d,x,208,lab,35,red if highlight==i else ink)
 save(n,im,author[n],desc)
def cardsrow(n,title,nums,desc):
 w=1160;im,d=base(w,285,title);gap=(w-60)/len(nums)
 for i,num in enumerate(nums):
  x=30+i*gap;rect(d,(x,93,x+gap-17,250));tx(d,x+(gap-17)/2,170,num,54)
 save(n,im,author[n],desc)

def equalgroups(n,title,g,k,kind,desc,cols=None):
 cols=cols or g;rows=(g+cols-1)//cols;w=1160;h=90+rows*216+18;im,d=base(w,h,title);gap=(w-60)/cols
 for i in range(g):
  x=30+(i%cols)*gap;y=78+(i//cols)*216;rect(d,(x,y,x+gap-15,y+198));cw=gap-30
  nc=min(k,4);nr=(k+nc-1)//nc
  for j in range(k):
   cx=x+7+(j%nc+.5)*cw/nc;cy=y+20+(j//nc+.5)*116/max(nr,1)
   rad=min(23,cw/nc*.32)
   if kind=='pencil':
    d.rectangle((cx-8,cy-43,cx+8,cy+30),fill=yellow,outline=ink,width=2);d.polygon([(cx-8,cy+30),(cx+8,cy+30),(cx,cy+42)],fill='#d4b291',outline=ink)
   else:shape(d,cx,cy,kind,rad)
  tx(d,x+(gap-15)/2,y+176,str(i+1),21)
 save(n,im,author[n],desc)
def grid(d,x,y,rows,cols,cell,paint=lambda r,c:'#fffef7',dots=False):
 for r in range(rows):
  for c in range(cols):
   a=x+c*cell;b=y+r*cell;d.rectangle((a,b,a+cell,b+cell),fill=paint(r,c),outline=ink,width=2)
   if dots:d.ellipse((a+cell*.32,b+cell*.32,a+cell*.68,b+cell*.68),fill=blue,outline=ink)
def gridimg(n,title,r,c,desc,paint=lambda r,c:'#fffef7',cell=67,mark=None):
 w=1160;h=max(400,100+r*cell+25);im,d=base(w,h,title);x=(w-c*cell)/2;y=89;grid(d,x,y,r,c,cell,paint)
 if mark:mark(d,x,y,cell)
 save(n,im,author[n],desc)
def arraypanel(d,x,y,w,h,r,c,lab):
 rect(d,(x,y,x+w,y+h));tx(d,x+w/2,y+26,lab,26);cell=min((w-38)/c,(h-70)/r,47);grid(d,x+(w-c*cell)/2,y+59,r,c,cell,dots=True)

def countergrid(d,x,y,count,nc,gx=55,gy=55,color=blue):
 for i in range(count):
  cx=x+(i%nc)*gx;cy=y+(i//nc)*gy;d.ellipse((cx-17,cy-17,cx+17,cy+17),fill=color,outline=ink,width=2)
def initial_empty(n,title,total,g,desc,pencil=False):
 w=1160;im,d=base(w,530,title);rect(d,(25,81,1135,300));tx(d,580,112,'Benda sebelum dibagi',26)
 nc=10
 for i in range(total):
  x=100+(i%nc)*106;y=173+(i//nc)*82
  if pencil:
   d.rectangle((x-7,y-27,x+7,y+19),fill=yellow,outline=ink,width=2);d.polygon([(x-7,y+19),(x+7,y+19),(x,y+30)],fill='#d6aa7b',outline=ink)
  else:shape(d,x,y,'c',22)
 tx(d,580,330,'Wadah kosong yang akan diisi',25);gap=1100/g
 for i in range(g):
  x=30+i*gap;rect(d,(x,367,x+gap-16,500));tx(d,x+(gap-16)/2,465,str(i+1),21)
 save(n,im,author[n],desc)
def groups_remainder(n,title,g,k,rem,desc,groupscols=4,kind='c'):
 w=1160;rows=(g+groupscols-1)//groupscols;h=90+rows*175+20;im,d=base(w,h,title);rect(d,(22,78,880,h-13));rect(d,(900,78,1138,h-13));tx(d,451,108,'Kelompok penuh',25);tx(d,1019,108,'Di luar',25)
 gap=820/groupscols
 for i in range(g):
  x=42+(i%groupscols)*gap;y=130+(i//groupscols)*148;rect(d,(x,y,x+gap-12,y+130));nc=min(k,3)
  for j in range(k):
   cx=x+18+(j%nc+.5)*(gap-48)/nc;cy=y+10+(j//nc+.5)*105/((k+nc-1)//nc);shape(d,cx,cy,kind,17)
 for j in range(rem):
  cx=940+(j%2)*115;cy=159+(j//2)*65;shape(d,cx,cy,kind,19)
 save(n,im,author[n],desc)
initial_empty(2,'Dua puluh pensil dan empat kotak',20,4,'20 pencils and4 empty boxes',True)
im,d=base(1160,415,'Empat baris bibit');rect(d,(80,85,1080,382))
for r in range(4):
 for c in range(4):
  x=260+c*210;y=135+r*68;line(d,[(x,y+19),(x,y-19)],green,5);d.ellipse((x-23,y-13,x,y+6),fill=green,outline=ink);d.ellipse((x,y-20,x+23,y),fill=green,outline=ink)
save(4,im,author[4],'4 rows each4 seedling icons')
im,d=base(1160,390,'Kumpulan manik');rect(d,(45,84,1115,360));countergrid(d,165,145,18,6,166,81);save(8,im,author[8],'18 counters 6 per row times3')
im,d=base(1160,470,'Susunan kursi')
for r in range(4):
 for c in range(5):
  x=150+c*215;y=110+r*88;d.rounded_rectangle((x-27,y-24,x+27,y+12),radius=5,fill=blue,outline=ink,width=2);d.rounded_rectangle((x-27,y+17,x+27,y+32),radius=4,fill=green,outline=ink,width=2)
save(9,im,author[9],'four rows five seat icons')
im,d=base(1160,480,'Enam belas gambar pada papan');grid(d,404,91,4,4,88,lambda r,c:'#ffffff')


for r in range(4):
 for c in range(4):shape(d,448+c*88,135+r*88,['s','c','t','q'][(r+c)%4],24)
save(16,im,author[16],'16 visible drawings')
initial_empty(27,'Sepuluh manik dan lima kantong',10,5,'ten counters for5 containers')
groups_remainder(37,'Percobaan membagi 31 keping',5,6,1,'5 boxes6 and one extra',3)
groups_remainder(40,'Dua puluh sembilan bibit dalam kelompok empat',7,4,1,'seven groups4 and one leftover',4)
im,d=base(1160,570,'Kartu merah dan biru untuk tiga anak');rect(d,(25,85,560,375));rect(d,(600,85,1135,375));tx(d,292,120,'Merah',27);tx(d,867,120,'Biru',27)
for n,x0,col,nc in [(12,85,red,4),(18,630,blue,6)]:
 for i in range(n):
  x=x0+(i%nc)*min(82,480/nc);y=155+(i//nc)*70;rect(d,(x,y,x+55,y+52),col)
tx(d,580,413,'Tiga penerima',27)
for j in range(3):
 x=90+j*335;rect(d,(x,451,x+300,545));tx(d,x+150,500,'Anak '+str(j+1),26)
save(43,im,author[43],'12 red18 blue, three recipients')
groups_remainder(54,'Dua puluh sembilan keping dalam kelompok enam',4,6,5,'four groups6 and five loose',2)
groups_remainder(64,'Kapasitas empat kartu',7,4,1,'seven full groups4 and one leftover needs another',4,'q')
table(80,'Catatan pemindahan manik',['Urutan','Dari','Kepada','Banyak'],[[1,'A','B','2'],[2,'A','C','1'],[3,'D','A','1']],author[80],'A to B2, A to C1, D to A1 from equal6')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'math2-04.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'116','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original sharing models, grouped counters, remainders, and transfer diagrams.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
