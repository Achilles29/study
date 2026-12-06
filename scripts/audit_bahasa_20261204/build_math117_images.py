"""Original SD2 fractions, equal parts and collections."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-117';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/matematika/05-pecahan-setengah-dan-seperempat';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'math2-05.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-mat2-pecahan-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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
   cx=x+7+(j%nc+.5)*cw/nc;cy=y+20+(j//nc+.5)*117/max(nr,1)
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

gold='#f4cd67';bluecell='#7fb6d6';blank='#ffffff'
def partition(d,x,y,w,h,weights,filled,color=gold):
 pos=x
 for i,ww in enumerate(weights):
  nx=pos+w*ww/sum(weights);d.rectangle((pos,y,nx,y+h),fill=color if i in filled else blank,outline=ink,width=3);pos=nx
def fracpanel(d,x,y,w,h,lab,weights,filled,color=gold):
 rect(d,(x,y,x+w,y+h));tx(d,x+w/2,y+30,lab,29);partition(d,x+42,y+72,w-84,h-110,weights,filled,color)
im,d=base(1160,570,'Empat pembagian persegi panjang')
for i,(lab,weights,filled)in enumerate([('P',[1,1],[0]),('Q',[1,1,1,1],[0]),('R',[1,3,2,2],[0]),('S',[1,1,1,1],[0,1])]):
 x=30+(i%2)*565;y=79+(i//2)*237;fracpanel(d,x,y,535,215,lab,weights,filled)
save(2,im,author[2],'only Q exactly one equal quarter; P half R eighth S half')
im,d=base(1160,340,'Satu persegi panjang');partition(d,170,104,820,198,[1,1,1,1],[0,1]);save(3,im,author[3],'two of four equal cells')
gridimg(5,'Tiga potong telah dipasang',2,2,'one missing quarter',lambda r,c:gold if (r,c)!=(1,1)else blank,108)
im,d=base(1160,365,'Dua pembagian kertas');fracpanel(d,30,82,535,250,'P',[1,1],[0]);fracpanel(d,595,82,535,250,'Q',[1,3],[0]);save(6,im,author[6],'P half, Q one quarter')
im,d=base(1160,460,'Delapan stiker untuk empat kelompok');rect(d,(25,82,1135,237));tx(d,580,112,'Stiker tersedia',25)
for i in range(8):shape(d,120+i*130,179,'s',28)
for i in range(4):x=45+i*280;rect(d,(x,279,x+250,425));tx(d,x+125,391,str(i+1),24)
save(8,im,author[8],'8 stars, 4 empty group boxes')
# Explicit P,Q labels from the prompt.
im,d=base(1160,390,'Dua kelompok bola')
for j,lab in enumerate(['P','Q']):
 x=35+j*565;rect(d,(x,85,x+525,356));tx(d,x+262,125,lab,29)
 for i in range(6):shape(d,x+115+(i%3)*150,196+(i//3)*82,'c',26)
save(11,im,author[11],'P and Q each6')
im,d=base(1160,405,'Empat kotak manik')
for i in range(4):
 x=25+i*285;rect(d,(x,85,x+265,370));tx(d,x+132,119,str(i+1),26)
 if i==2:shape(d,x+224,130,'s',18)
 for j in range(5):
  cx=x+53+(j%3)*75;cy=205+(j//3)*82;shape(d,cx,cy,'c',22)
save(14,im,author[14],'4 groups5; star mark on group3')
im,d=base(1160,430,'Dua bagian lingkaran');bb=(430,90,730,390);d.pieslice(bb,90,270,fill=bluecell,outline=ink,width=3);d.pieslice(bb,270,90,fill=blank,outline=ink,width=3);save(16,im,author[16],'one half blue other white')
im,d=base(1160,330,'Empat bagian pita');partition(d,160,110,840,160,[1,1,1,1],[0],bluecell);save(18,im,author[18],'one of four colored')
im,d=base(1160,440,'Dua pita sama panjang')
for j,(lab,wg,f)in enumerate([('P',[1,1],[0]),('Q',[1,1,1,1],[0,1])]):
 y=105+j*145;tx(d,135,y+48,lab,33);partition(d,215,y,835,95,wg,f)
save(19,im,author[19],'equal colored half of equal lengths')
equalgroups(25,'Empat petak bibit',4,7,'c','4 groups7')
im,d=base(1160,430,'Bagian kanan dibagi dua');x=250;y=98;w=660;h=296;d.rectangle((x,y,x+w/2,y+h),fill=blank,outline=ink,width=3);d.rectangle((x+w/2,y,x+w,y+h/2),fill=gold,outline=ink,width=3);d.rectangle((x+w/2,y+h/2,x+w,y+h),fill=blank,outline=ink,width=3);save(27,im,author[27],'right half split horizontally, two quarter areas')
im,d=base(1160,445,'Setengah dari dua ukuran berbeda')
for lab,x,y,w in [('P',205,99,830),('Q',205,268,440)]:
 tx(d,126,y+60,lab,33);partition(d,x,y,w,120,[1,1],[0])
save(29,im,author[29],'same height P wider; half P larger')
im,d=base(1160,420,'Empat kelompok bunga')
for i,lab in enumerate('PQRS'):
 x=25+i*285;rect(d,(x,85,x+265,390), '#fff1cb'if i<2 else pale);tx(d,x+132,119,lab,28)
 for j in range(3):
  cx=x+53+j*78;cy=216
  for deg in range(0,360,72):
   a=math.radians(deg);xx=cx+17*math.cos(a);yy=cy+17*math.sin(a);d.ellipse((xx-11,yy-11,xx+11,yy+11),fill=red,outline=ink)
  d.ellipse((cx-9,cy-9,cx+9,cy+9),fill=gold,outline=ink)
 tx(d,x+132,337,'Untuk guru' if i<2 else 'Bagian lain',23)
save(32,im,author[32],'groups P Q 3 each, 12 total')
im,d=base(1160,405,'Empat kotak kartu')
for i in range(4):
 x=25+i*285;rect(d,(x,82,x+265,380));tx(d,x+132,121,'Membaca'if i<2 else 'Menggambar',24)
 for j in range(4):
  xx=x+64+(j%2)*114;yy=181+(j//2)*82;d.rectangle((xx-21,yy-21,xx+21,yy+21),fill=bluecell,outline=ink,width=2)
save(35,im,author[35],'two boxes reading with4 each, four boxes total')
im,d=base(1160,460,'Dua bagian rak');rect(d,(30,85,555,418));rect(d,(605,85,1130,418));tx(d,292,130,'P — sudah terisi',28);tx(d,867,130,'Q — akan diisi',28)
for i in range(9):
 x=110+(i%3)*130;y=172+(i//3)*75;rect(d,(x,y,x+70,y+55),[blue,red,green][i%3]);line(d,[(x+10,y+6),(x+10,y+49)],ink,2)
save(39,im,author[39],'P nine book icons, Q empty')
im,d=base(1160,475,'Bagian kiri dibagi dua');x=405;y=98;s=350;d.rectangle((x,y,x+s/2,y+s/2),fill=bluecell,outline=ink,width=3);d.rectangle((x,y+s/2,x+s/2,y+s),fill=blank,outline=ink,width=3);d.rectangle((x+s/2,y,x+s,y+s),fill=blank,outline=ink,width=3);save(40,im,author[40],'blue upper left quarter of square')
im,d=base(1160,330,'Empat potong pita');x=100;y=120;w=235
for i in range(4):
 a=x+i*245;rect(d,(a,y,a+w,y+150),'#dce2e7'if i<2 else gold)
 if i<2:tx(d,a+w/2,y+75,'X',53,red)
save(47,im,author[47],'first two X used; last two remain')
gridimg(55,'Empat petak sudut berwarna',4,4,'corners4 of16',lambda r,c:gold if r in (0,3)and c in(0,3)else blank,79)
im,d=base(1160,445,'Persegi dengan satu diagonal');x=415;y=90;s=330;d.rectangle((x,y,x+s,y+s),fill=blank,outline=ink,width=3);d.polygon([(x,y),(x+s,y),(x+s,y+s)],fill=gold,outline=ink);line(d,[(x,y),(x+s,y+s)],ink,4);save(70,im,author[70],'diagonal from top-left to bottom-right, one equal triangle colored')
im,d=base(1160,375,'Dua persegi panjang sama besar');fracpanel(d,30,84,535,256,'P',[1,1,1,1],[0]);fracpanel(d,595,84,535,256,'Q',[1,1,1,1],[0]);save(74,im,author[74],'one quarter of each two, total2/8=1/4')
im,d=base(1160,420,'Tiga persegi panjang sama besar')
for i,(lab,f)in enumerate([('P',[0,1]),('Q',[0]),('R',[])]):
 fracpanel(d,25+i*375,90,355,290,lab,[1,1,1,1],f)
save(77,im,author[77],'3 wholes,12 equal parts,3 colored')
gridimg(97,'Papan 4 × 4',4,4,'all axis-aligned rectangles areas4 and8',cell=80)
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'math2-05.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'117','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original fraction area diagrams, grouped sets, partitions, and rectangle counts.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
