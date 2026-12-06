"""Original SD2 place-value models and number lines."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-113';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/matematika/01-nilai-tempat-sampai-100';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'math2-01.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-mat2-nilai-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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
rods(5,'Nilai batang puluhan',9,0,'nine rods value ten each')
im,d=base(1160,430,'Papan nilai tempat')
for j,(lab,num)in enumerate([('Puluhan',3),('Satuan',0)]):
 x=45+j*565;rect(d,(x,85,x+505,395));tx(d,x+252,125,lab,32)
 for i in range(num):d.ellipse((x+65+i*140,200,x+165+i*140,300),fill=blue,outline=ink,width=3)
save(7,im,author[7],'3 tens counters, zero ones')
numline(14,'Garis bilangan',['35','36','?','38','39'],'37 missing between36 38',2)
cardsrow(16,'Empat kartu bilangan',[41,14,40,24],'maximum41')
numline(18,'Garis bilangan bertambah ke kanan',[10,20,30,40,50],'27 between20 30')
rods(20,'Model batang dan satuan',8,1,'8 rods one unit')
numline(25,'Garis bilangan dekat 90',[87,88,89,90,91],'89 next90',2)
im,d=base(1160,420,'Dua ikat dan manik lepas');rect(d,(30,85,600,390));rect(d,(620,85,1130,390));tx(d,315,126,'Ikat (10 manik)',27);tx(d,875,126,'Manik lepas',27)
for j in range(2):
 x=90+j*250;rect(d,(x,166,x+210,358),'#e1ecf3')
 for i in range(10):
  cx=x+35+(i%5)*34;cy=228+(i//5)*63;d.ellipse((cx-12,cy-12,cx+12,cy+12),fill=blue,outline=ink)
for i in range(9):
 cx=695+(i%5)*77;cy=228+(i//5)*77;d.ellipse((cx-25,cy-25,cx+25,cy+25),fill=yellow,outline=ink,width=2)
save(26,im,author[26],'two groups ten, nine loose')
numline(34,'Jarak satu satuan',[53,54,'?',56,57],'same middle location55',2)
cardsrow(40,'Pilihan bilangan',[39,41,40,42],'smallest even above39 is40')
rods(46,'Model awal',7,9,'7 tens and9 ones before adding')
cardsrow(47,'Empat kartu acak',[29,32,28,31],'two pairs 28/29,31/32')
im,d=base(1160,510,'Ikat sepuluh kartu dan kartu lepas');rect(d,(22,85,560,480));rect(d,(580,85,1138,480));tx(d,291,124,'Ikat (10 kartu)',26);tx(d,859,124,'Kartu lepas',26)
for i in range(6):
 x=65+(i%3)*165;y=180+(i//3)*125;rect(d,(x,y,x+136,y+95),'#bfdbea');tx(d,x+68,y+48,'10',31)
for i in range(20):
 x=622+(i%5)*100;y=178+(i//5)*70;rect(d,(x,y,x+75,y+50),'#fffef7')
save(56,im,author[56],'six packs10 and20 loose rectangles')
numline(60,'Dua jarak sama',[48,49,50,'P',52],'P right of50 at51',3)
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'math2-01.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'113','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original place-value rods, number lines, counters and cards.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
