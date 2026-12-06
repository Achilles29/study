"""Original SD2 pattern and equality diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-118';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/matematika/06-pola-kesetaraan-dan-kalimat-matematika';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'math2-06.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-mat2-pola-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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
   cx=x+7+(j%nc+.5)*cw/nc;cy=y+20+(j//nc+.5)*118/max(nr,1)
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

colors={'merah':red,'biru':blue,'hijau':green,'kuning':yellow,'putih':'#ffffff'}
def heart(d,x,y,r):
 d.ellipse((x-r,y-r,x,y),fill=red,outline=red);d.ellipse((x,y-r,x+r,y),fill=red,outline=red);d.polygon([(x-r,y-r/3),(x+r,y-r/3),(x,y+r)],fill=red)
def strip(n,title,seq,desc,kind='shape'):
 w=1160;h=315;im,d=base(w,h,title);gap=1100/len(seq)
 for i,k in enumerate(seq):
  x=30+i*gap;cx=x+(gap-10)/2;rect(d,(x,87,x+gap-10,247));tx(d,cx,274,i+1,23)
  if k=='?':tx(d,cx,168,'?',42,red)
  elif kind=='color':d.ellipse((cx-27,142,cx+27,196),fill=colors[k],outline=ink,width=2)
  elif k=='heart':heart(d,cx,168,min(36,gap*.25))
  elif k in ('small','large'):shape(d,cx,168,'c',21 if k=='small'else 46)
  else:shape(d,cx,168,k,min(40,gap*.31))
 save(n,im,author[n],desc)
strip(3,'Pola tiga bentuk',['c','t','q','?','t','q'],'position4 circle')
strip(4,'Satu warna salah',['merah','merah','biru','kuning','merah','biru','biru','kuning'],'position6 should be red','color')
strip(5,'Pola tiga warna',['hijau','kuning','merah','hijau','kuning','?'],'red completes second cycle','color')
strip(7,'Dua bentuk bergantian',['s','heart','s','heart','?','?'],'star heart at5,6')
def counters(d,x,y,count,nc=6,col=blue,gx=65,gy=65,cross=None):
 for i in range(count):
  cx=x+(i%nc)*gx;cy=y+(i//nc)*gy;d.ellipse((cx-19,cy-19,cx+19,cy+19),fill=col,outline=ink,width=2)
  if cross and i in cross:line(d,[(cx-23,cy-23),(cx+23,cy+23)],red,4);line(d,[(cx+23,cy-23),(cx-23,cy+23)],red,4)
im,d=base(1160,380,'Jumlah kiri dan kanan harus sama');rect(d,(35,82,545,350));rect(d,(615,82,1125,350));tx(d,290,116,'Kiri',27);tx(d,870,116,'Kanan',27);counters(d,95,185,12,cross={10,11});tx(d,580,214,'=',40);tx(d,870,224,'?',65,red);save(11,im,author[11],'12 minus2 equals10')
im,d=base(1160,380,'Dua kotak keping');rect(d,(30,82,555,351));rect(d,(605,82,1130,351));tx(d,292,116,'P',27);tx(d,867,116,'Q',27);counters(d,100,183,5,5,red,95);counters(d,100,269,2,5,'#ffffff',95);counters(d,685,183,3,5,red,95);tx(d,867,269,'? keping putih',27);save(13,im,author[13],'P5 red2white, Q3red missing4 white')
im,d=base(1160,425,'Tiga piring keping')
for j,lab in enumerate('PQR'):
 x=25+j*375;rect(d,(x,86,x+355,395));tx(d,x+177,123,lab,31);n=7 if j<2 else 4;counters(d,x+65,190,n,4,blue,77,86)
save(20,im,author[20],'P7 Q7 R4 need10')
strip(23,'Pola ukuran',['small','small','large','small','small','?'],'large position6')
strip(28,'Dua putaran kartu warna',['biru','biru','merah','biru','biru','merah'],'another full cycle adds third red','color')
im,d=base(1160,400,'Papan setara');rect(d,(30,85,550,372));rect(d,(610,85,1130,372));tx(d,290,121,'Kiri',27);tx(d,870,121,'Kanan',27)
rect(d,(55,164,190,310),'#fff2cc');tx(d,122,237,'?',52,red);tx(d,210,237,'+',32);counters(d,259,185,7,4,blue,65,72)
counters(d,670,167,5,5,blue,85,65);counters(d,670,245,9,5,green,85,65);tx(d,580,235,'=',42);save(31,im,author[31],'left unknown plus7, right5+9')
strip(42,'Pola tiga warna',['hijau','kuning','biru']*3+['?','?'],'positions10 green11 yellow','color')
strip(44,'Delapan bentuk berurutan',['c','t','q','c','t','q','c','t'],'square twice other shapes thrice')
strip(53,'Sepuluh bentuk berurutan',['c','c','t','q','c','c','t','q','c','c'],'six circles')
def balance(n,title,left,right,desc):
 im,d=base(1160,440,title)
 rect(d,(30,83,550,340));rect(d,(610,83,1130,340))
 tx(d,290,116,'Kiri',27);tx(d,870,116,'Kanan',27)
 for j,seq in enumerate([left,right]):
  x0=55+j*580;gap=470/len(seq)
  for i,(kind,val)in enumerate(seq):
   x=x0+i*gap;cx=x+gap/2
   if kind=='bag':
    d.polygon([(cx-53,285),(cx-60,207),(cx-25,160),(cx+25,160),(cx+60,207),(cx+53,285)],fill='#cdb995',outline=ink);tx(d,cx,233,str(val),28)
   else:tx(d,cx,225,str(val)+(' kancing' if n==56 else ' keping'),26)
 tx(d,580,210,'=',40);line(d,[(70,360),(1090,360)],ink,5);d.polygon([(580,361),(528,420),(632,420)],fill='#b5c9d6',outline=ink);save(n,im,author[n],desc)
balance(56,'Model timbangan seimbang',[('bag','3'),('bag','6')],[('loose',2),('bag','?')],'3+6=2+unknown')
im,d=base(1160,395,'Dua kalimat matematika bentuk')
for j,(seq,total)in enumerate([(['c','c','q'],20),(['c','q'],13)]):
 y=120+j*140;rect(d,(90,y-38,1070,y+92));x=180
 for i,k in enumerate(seq):
  shape(d,x+165*i,y+27,k,34)
  if i<len(seq)-1:tx(d,x+165*i+82,y+27,'+',32)
 tx(d,800,y+27,'=',36);tx(d,940,y+27,total,45)
save(72,im,author[72],'2 circles+square20, circle+square13')
balance(80,'Model seimbang dua kantong lawan satu',[('bag','?'),('bag','?'),('loose',4)],[('bag','?'),('loose',11)],'2 equal bags+4=one bag+11')
im,d=base(1160,430,'Papan dua baris dan dua kolom')
grid(d,240,102,2,2,115);tx(d,620,158,'Setiap baris = 5',29);tx(d,620,243,'Setiap kolom = 5',29)
for i,num in enumerate([1,2,3,4]):
 x=600+i*115;rect(d,(x,312,x+93,398));tx(d,x+47,355,num,35)
save(83,im,author[83],'2x2 empty rows/cols target5; distinct cards1..4')
im,d=base(1160,400,'Dua penanda pada garis bilangan')
x0=65;gap=57;y=244;line(d,[(x0,y),(x0+18*gap,y)],ink,4)
for i in range(19):
 x=x0+i*gap;line(d,[(x,y-12),(x,y+12)],ink,3)
 if i%3==0:tx(d,x,285,i,27)
 else:tx(d,x,282,i,20)
for x,l,col,dx in [(x0,'P',blue,1),(x0+18*gap,'Q',red,-1)]:
 d.ellipse((x-25,137,x+25,187),fill=col,outline=ink,width=2);tx(d,x,162,l,23,'#ffffff');end=x+dx*(3 if l=='P'else 1)*gap;line(d,[(x+dx*33,162),(end,162)],col,4);d.polygon([(end,162),(end-dx*13,152),(end-dx*13,172)],fill=col)
tx(d,280,95,'P: +3 setiap giliran',25);tx(d,875,95,'Q: −1, −2 bergantian',25);save(86,im,author[86],'P starts0 +3, Q starts18 alternates−1,−2')
im,d=base(1160,355,'Dua pola warna sejajar');gap=82;x0=154
for i in range(12):tx(d,x0+(i+.5)*gap,76,i+1,22)
for j,(lab,seq)in enumerate([('P',['merah','biru']*6),('Q',['merah','merah','hijau']*4)]):
 y=124+j*108;tx(d,77,y+30,lab,32)
 for i,k in enumerate(seq):
  cx=x0+(i+.5)*gap;d.ellipse((cx-27,y+3,cx+27,y+57),fill=colors[k],outline=ink,width=2)
save(89,im,author[89],'first12 shows recurring pairs within each six; question extends to49')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'math2-06.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'118','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original pattern strips, counters, comparison diagrams, and equality models.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
