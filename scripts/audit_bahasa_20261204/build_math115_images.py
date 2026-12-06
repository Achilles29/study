"""Original SD2 equal groups and arrays."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-115';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/matematika/03-perkalian-sebagai-kelompok-sama-banyak';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'math2-03.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-mat2-kelompok-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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
   cx=x+7+(j%nc+.5)*cw/nc;cy=y+20+(j//nc+.5)*115/max(nr,1)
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
equalgroups(2,'Empat kotak pensil',4,3,'pencil','4 groups3 pencils')
equalgroups(5,'Tiga kelompok bintang',3,3,'s','3 groups3 stars')
im,d=base(1160,360,'Empat sepeda')
for i in range(4):
 x=30+i*280;rect(d,(x,85,x+260,330));cx=x+130;cy=224
 for dx in [-70,70]:d.ellipse((cx+dx-41,cy-41,cx+dx+41,cy+41),outline=ink,width=6)
 line(d,[(cx-70,cy),(cx-10,cy-65),(cx+28,cy),(cx-70,cy)],blue,5);line(d,[(cx+28,cy),(cx+70,cy),(cx+20,cy-70),(cx+28,cy)],blue,5);line(d,[(cx-10,cy-65),(cx-25,cy-75),(cx-4,cy-75)],ink,5);line(d,[(cx+20,cy-70),(cx+47,cy-86)],ink,5)
save(8,im,author[8],'four bicycles two wheels each')
equalgroups(10,'Enam kotak kartu',6,2,'q','6 groups2 cards',3)
im,d=base(1160,450,'Dua kelompok titik');arraypanel(d,30,82,535,340,4,4,'P');arraypanel(d,595,82,535,340,2,8,'Q');save(12,im,author[12],'P 4x4 Q2x8')
im,d=base(1160,610,'Empat susunan titik')
for i,(lab,r,c)in enumerate([('P',2,6),('Q',2,8),('R',4,4),('S',2,5)]):
 x=30+(i%2)*565;y=80+(i//2)*260;arraypanel(d,x,y,535,240,r,c,lab)
save(14,im,author[14],'Q2x8 others2x6,4x4,2x5')
equalgroups(19,'Tiga kelompok batu',3,4,'c','3 groups4 stones')
equalgroups(25,'Lima paket kartu',5,2,'q','5 packs2 cards')
equalgroups(28,'Empat kartu bintang',4,2,'s','4 cards2 stars')
im,d=base(1160,500,'Lima kotak percobaan');rect(d,(20,82,890,470));rect(d,(908,82,1140,470));tx(d,452,120,'Isi awal tiap kotak',28);tx(d,1024,120,'Sisa',28)
for i in range(5):
 x=40+i*168;rect(d,(x,175,x+150,427))
 for j in range(6):
  cx=x+37+(j%2)*73;cy=224+(j//2)*67;shape(d,cx,cy,'c',20)
for j in range(5):shape(d,970+(j%2)*95,210+(j//2)*67,'s',20)
# all counters must be same type, match color/shape of existing circles.
d.rectangle((933,172,1120,418),fill=pale)
for j in range(5):shape(d,970+(j%2)*95,210+(j//2)*67,'c',20)
save(37,im,author[37],'five boxes six each, five remaining')
table(56,'Jumlah buku tiap rak',['Kelompok','Banyak rak','Buku per rak'],[['P','2','9'],['Q','1','6']],author[56],'2x9 plus1x6')
yellowcell='#f5d57b';dark='#d0d8df';bluecell='#a5cde2'
gridimg(62,'Petak tepi papan 4 × 6',4,6,'16 perimeter cells',lambda r,c:yellowcell if r in (0,3)or c in (0,5)else '#ffffff')
gridimg(63,'Dua diagonal papan 5 × 5',5,5,'5+5−1=9 cells',lambda r,c:yellowcell if r==c or r+c==4 else '#ffffff',64)
gridimg(68,'Papan 5 × 6 dan satu contoh posisi',5,6,'2x3 contiguous example',lambda r,c:bluecell if r in (1,2)and c in(1,2,3)else '#ffffff',64)
im,d=base(1160,470,'Dua susunan 24 ubin')
for j,(lab,r,c)in enumerate([('P',3,8),('Q',4,6)]):
 x=20+j*575;rect(d,(x,84,x+550,445));tx(d,x+275,117,lab,30);cell=57;grid(d,x+(550-c*cell)/2,160,r,c,cell,lambda rr,cc:yellowcell if rr in (0,r-1)or cc in (0,c-1)else '#ffffff')
save(72,im,author[72],'P edge18 and Q edge16')
gridimg(74,'Papan 3 × 4',3,4,'adjacent edge-sharing pairs',cell=87)
gridimg(75,'Dua diagonal papan 4 × 4',4,4,'8 colored and8 uncolored',lambda r,c:yellowcell if r==c or r+c==3 else '#ffffff',76)
def centerx(d,x,y,cell):tx(d,x+2.5*cell,y+2.5*cell,'X',37,red)
gridimg(80,'Petak tengah X',5,5,'four other same row plus four same column',cell=66,mark=centerx)
gridimg(84,'Empat sudut tidak ditutup',4,4,'12 white cells six dominoes feasible',lambda r,c:dark if r in (0,3)and c in(0,3)else '#ffffff',76)
gridimg(94,'Baris pertama dan kolom pertama',5,6,'6+5−1 marked',lambda r,c:yellowcell if r==0 or c==0 else '#ffffff',64)
gridimg(96,'Papan 4 × 4',4,4,'unordered pair same row/col',cell=76)
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'math2-03.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'115','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original group models, arrays, grids, and geometric counting diagrams.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
