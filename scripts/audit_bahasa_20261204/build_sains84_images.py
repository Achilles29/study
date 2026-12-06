"""Original macro plant part illustrations and fictional observations, grade1."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-84';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sains-olimpiade-ipa/04-tumbuhan-dan-bagian-yang-terlihat';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e37';green='#5b9b63';darkgreen='#3f7648';yellow='#ebc65e';red='#c85460';brown='#a77853';blue='#4a80bd';pale='#fffdf6';bg='#eef6eb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def tx(d,x,y,t,z=25,c=ink):d.multiline_text((x,y),str(t),font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=4)
def rect(d,b,c=pale):d.rounded_rectangle(b,radius=8,fill=c,outline='#99b29e',width=3)
def line(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def ell(d,b,c):d.ellipse(b,fill=c,outline=ink,width=2)
def base(w,h,title):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);tx(d,w/2,37,title,28);return im,d
def leaf(d,x,y,k='oval',s=1,flip=False):
 def p(v):return[(x+a*s*(-1 if flip else 1),y+b*s)for a,b in v]
 if k=='long':pts=[(-52,5),(-32,-18),(10,-16),(55,0),(12,14),(-32,20)]
 elif k=='point':pts=[(-50,0),(-24,-28),(6,-25),(48,0),(5,26),(-24,28)]
 elif k=='round':pts=[(-35,0),(-23,-26),(0,-35),(25,-25),(35,0),(25,25),(0,35),(-25,25)]
 elif k=='heart':pts=[(-44,0),(-41,-20),(-21,-29),(0,-16),(21,-29),(41,-20),(44,0),(0,37)]
 elif k=='narrow':pts=[(-55,0),(-22,-10),(18,-9),(55,0),(18,9),(-22,10)]
 else:
  ell(d,(x-48*s,y-24*s,x+48*s,y+24*s),green);pts=None
 if pts:d.polygon(p(pts),fill=green,outline=ink)
 line(d,p([(-35,0),(33,0)]),darkgreen,max(2,int(3*s)))
 for q in (-20,0,18):
  line(d,p([(q,0),(q+10,-11)]),darkgreen,2);line(d,p([(q,0),(q+10,11)]),darkgreen,2)
def flower(d,x,y,s=1,col=red,bud=False):
 if bud:
  d.ellipse((x-18*s,y-30*s,x+18*s,y+22*s),fill=col,outline=ink,width=2);d.polygon([(x-23*s,y+4*s),(x,y+29*s),(x+23*s,y+4*s)],fill=green,outline=ink);return
 for a in range(0,360,72):
  t=math.radians(a);cx=x+24*s*math.cos(t);cy=y+24*s*math.sin(t);ell(d,(cx-18*s,cy-18*s,cx+18*s,cy+18*s),col)
 ell(d,(x-13*s,y-13*s,x+13*s,y+13*s),yellow)
def fruit(d,x,y,k='round',s=1):
 line(d,[(x,y-35*s),(x,y-57*s)],darkgreen,4)
 if k=='pepper':
  d.polygon([(x-18*s,y-30*s),(x+18*s,y-32*s),(x+18*s,y+17*s),(x+10*s,y+43*s),(x-8*s,y+58*s),(x-18*s,y+12*s)],fill=red,outline=ink)
 elif k=='tomato':
  ell(d,(x-37*s,y-29*s,x+37*s,y+33*s),green);d.polygon([(x-28*s,y-21*s),(x,y-39*s),(x+28*s,y-21*s),(x+7*s,y-23*s),(x,y-10*s),(x-7*s,y-23*s)],fill=darkgreen,outline=ink)
 else:ell(d,(x-35*s,y-35*s,x+35*s,y+35*s),red)
def roots(d,x,y,s=1,kind='main'):
 def l(v,w=4):line(d,[(x+a*s,y+b*s)for a,b in v],brown,max(2,int(w*s)))
 if kind=='main':
  l([(0,0),(4,35),(0,70),(-5,100)],11)
  for j,(xx,yy) in enumerate([(-35,30),(35,38),(-42,63),(38,69),(-25,95),(20,96)]):
   start=max(7,yy-24);l([(0,start),(xx*.6,yy-10),(xx,yy)],4)
 elif kind=='fiber':
  for xx in [-50,-32,-16,0,18,36,51]:l([(0,0),(xx*.46,28),(xx,79)],5)
 elif kind=='single':l([(0,0),(4,40),(0,90)],7)
 else:raise ValueError(kind)
def plant(d,x,y,leaves=3,flowers=0,fruits=0,kind='oval',root=True,stemh=105,s=1,stemcolor=darkgreen):
 # y is soil surface; exact leaf count, separate flower/fruit stalks
 if root:
  line(d,[(x-92*s,y),(x+92*s,y)],brown,4)
  roots(d,x,y+2*s,s*.75)
 else:
  d.polygon([(x-56*s,y),(x+56*s,y),(x+43*s,y+61*s),(x-43*s,y+61*s)],fill='#b67f56',outline=ink);line(d,[(x-56*s,y),(x+56*s,y)],ink,3)
 line(d,[(x,y),(x,y-stemh*s)],stemcolor,max(4,int(8*s)))
 for j in range(leaves):
  yy=y-(20+(stemh-31)*(j+1)/(leaves+1))*s;sgn=-1 if j%2==0 else 1;xx=x+36*s*sgn
  line(d,[(x,yy+8*s),(xx,yy)],stemcolor,3)
  leaf(d,xx,yy,kind,.61*s,sgn<0)
 top=y-stemh*s
 if flowers:
  for j in range(flowers):
   xx=x+(j-(flowers-1)/2)*73*s;yy=top-39*s
   line(d,[(x,top+5*s),(xx,yy+10*s)],stemcolor,4);flower(d,xx,yy,.58*s,col=yellow if flowers>1 else red)
 if fruits:
  for j in range(fruits):
   xx=x+(j-(fruits-1)/2)*68*s+(65*s if flowers else 0);yy=top-13*s
   line(d,[(x,top+9*s),(xx,yy-16*s)],stemcolor,4);fruit(d,xx,yy,'pepper'if fruits==1 else'round',.54*s)
def seed(d,x,y,s=1):ell(d,(x-36*s,y-20*s,x+36*s,y+20*s),brown)
def part(d,x,y,k,s=1):
 if k=='root':roots(d,x,y-43*s,s)
 elif k=='leaf':leaf(d,x,y,'point',s)
 elif k=='longleaf':leaf(d,x,y,'long',s)
 elif k=='roundleaf':leaf(d,x,y,'round',s)
 elif k=='heartleaf':leaf(d,x,y,'heart',s)
 elif k=='ovalleaf':leaf(d,x,y,'oval',s)
 elif k=='flower':flower(d,x,y,s,red)
 elif k=='tomatoflower':
  pts=[]
  for j in range(10):
   a=math.radians(-90+j*36);r=(46 if j%2==0 else 20)*s;pts.append((x+r*math.cos(a),y+r*math.sin(a)))
  d.polygon(pts,fill=yellow,outline=ink);ell(d,(x-11*s,y-11*s,x+11*s,y+11*s),'#d99e48')
 elif k=='bud':flower(d,x,y,s,yellow,bud=True)
 elif k=='fruit':fruit(d,x,y,'round',s)
 elif k=='tomato':fruit(d,x,y,'tomato',s)
 elif k=='pepper':fruit(d,x,y,'pepper',s)
 elif k=='pepperbud':flower(d,x,y,s,col=pale,bud=True)
 elif k=='pepperflower':flower(d,x,y,s,col='#fffdf4')
 elif k=='pepperyoung':
  line(d,[(x,y-35*s),(x,y-57*s)],darkgreen,4);d.polygon([(x-18*s,y-30*s),(x+18*s,y-32*s),(x+18*s,y+17*s),(x+10*s,y+43*s),(x-8*s,y+58*s),(x-18*s,y+12*s)],fill=green,outline=ink)
 elif k=='seed':seed(d,x,y,s)
 elif k=='stem' or k=='greenstem' or k=='brownstem':
  col=darkgreen if k!='brownstem' else brown
  line(d,[(x,y+53*s),(x,y-55*s)],col,max(6,int(14*s)))
  line(d,[(x,y-7*s),(x+42*s,y-38*s)],col,max(4,int(7*s)))
 elif k=='stemleaf':
  line(d,[(x,y+45*s),(x,y-49*s)],darkgreen,9)
  for i,sgn in enumerate([-1,1]):
   yy=y+15*s-i*40*s;line(d,[(x,yy+6*s),(x+28*s*sgn,yy)],darkgreen,3);leaf(d,x+40*s*sgn,yy,'oval',.6*s)
 elif k=='papaya':
  ell(d,(x-49*s,y-73*s,x+49*s,y+73*s),'#ef9738')
  ell(d,(x-25*s,y-48*s,x+25*s,y+48*s),'#f5bd50')
  for j in range(9):
   xx=x+((j%3)-1)*13*s;yy=y+(j//3-1)*24*s
   ell(d,(xx-5*s,yy-5*s,xx+5*s,yy+5*s),'#27262f')
 elif k=='carrot':
  d.polygon([(x-23*s,y-36*s),(x+23*s,y-36*s),(x+10*s,y+43*s),(x,y+64*s)],fill='#ea8b3e',outline=ink)
  for a in [-25,0,25]:line(d,[(x,y-37*s),(x+a*s,y-65*s)],green,5)
 else:raise ValueError(k)
names={'root':'Akar','leaf':'Daun','longleaf':'Daun panjang','roundleaf':'Daun bundar','heartleaf':'Daun berbentuk hati','ovalleaf':'Daun oval','flower':'Bunga','tomatoflower':'Bunga tomat','bud':'Kuncup','fruit':'Buah','tomato':'Buah tomat muda','pepper':'Buah cabai','seed':'Biji','stem':'Batang','greenstem':'Batang hijau','brownstem':'Batang cokelat','stemleaf':'Batang dan daun','papaya':'Pepaya terbelah','carrot':'Wortel'}
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'sa1-04.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-sains-tumbuhan-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():assert p.read_bytes()==data,fn
 else:p.write_bytes(data)
 files[fn]=hashlib.sha256(data).hexdigest();cards[str(n)]={'file':fn,'answer':ans,'description':desc}
def icons(n,title,ks,ans,desc,caption=False,labels='PQRS'):
 w=1140;im,d=base(w,345,title);cw=(w-44)/len(ks)
 for i,k in enumerate(ks):
  x=20+i*cw;rect(d,(x,76,x+cw-10,320));part(d,x+(cw-10)/2,185,k,1.06)
  if caption:tx(d,x+(cw-10)/2,270,names[k],18)
  tx(d,x+(cw-10)/2,298,labels[i],23)
 save(n,im,ans,desc)
def table(n,title,heads,rows,ans,desc,w=1200,widths=None):
 h=74+82*(len(rows)+1)+12;im,d=base(w,h,title);rect(d,(20,76,w-20,h-10));weights=widths or [1]*len(heads);edges=[30]
 for z in weights:edges.append(edges[-1]+(w-60)*z/sum(weights))
 def cell(a,b,y,t,z=24):
  t=str(t);f=ImageFont.truetype(font,z)
  while max(f.getlength(x)for x in t.splitlines())>b-a-16 and z>13:z-=1;f=ImageFont.truetype(font,z)
  tx(d,(a+b)/2,y,t,z)
 for j,t in enumerate(heads):cell(edges[j],edges[j+1],116,t,21)
 for i,row in enumerate(rows):
  y=76+82*(i+1);line(d,[(30,y),(w-30,y)],'#a6b5a5',2)
  for j,t in enumerate(row):cell(edges[j],edges[j+1],y+41,t)
 save(n,im,ans,desc)
def plantgrid(n,title,configs,ans,desc,h=820):
 w=1160;im,d=base(w,h,title);m=len(configs);cols=2 if m==4 else m;rows=2 if m==4 else 1;cw=(w-43)/cols;rh=(h-90)/rows
 for i,cfg in enumerate(configs):
  x=20+i%cols*cw;y=76+i//cols*rh;rect(d,(x,y,x+cw-10,y+rh-10))
  plant(d,x+(cw-10)/2,y+rh*.68,**cfg)
  tx(d,x+26,y+23,'PQRS'[i],23)
 save(n,im,ans,desc)
def lead(d,p0,p1,label,wrongword=None):
 # callout line with dot on organ, label at opposite end
 line(d,[p0,p1],blue,4);ell(d,(p1[0]-5,p1[1]-5,p1[0]+5,p1[1]+5),blue)
 tx(d,p0[0]-45 if p0[0]<500 else p0[0]+48,p0[1],label if wrongword is None else label+' '+wrongword,22)
def diagram(n,title,labels,ans,desc,show_route=False,wrong=False):
 im,d=base(1050,650,title);rect(d,(20,76,1030,624));x=525;y=442
 line(d,[(x-135,y),(x+135,y)],brown,4);roots(d,x,y+3,1.25)
 line(d,[(x,y),(x,184)],darkgreen,12)
 leaf(d,x-84,294,'oval',1.13);line(d,[(x,310),(x-55,294)],darkgreen,5)
 leaf(d,x+85,239,'oval',1.13);line(d,[(x,260),(x+52,239)],darkgreen,5)
 flower(d,x,174,1.1)
 # positions left/right of stem clearly away from other labels
 pairs={'root':((260,535),(x-21,510)),'stem':((786,366),(x,366)),'leaf':((280,294),(x-84,294)),'flower':((786,153),(x+20,153))}
 if wrong:
  for k,(lab,word)in labels.items():
   p0,p1=pairs[k];line(d,[p0,p1],blue,4);ell(d,(p1[0]-5,p1[1]-5,p1[0]+5,p1[1]+5),blue)
   tx(d,p0[0]-93 if p0[0]<500 else p0[0]+92,p0[1],lab+' '+word,22)
 else:
  for k,l in labels.items():lead(d,*pairs[k],l)
 if show_route:
  # Simple blue dotted route (not physiology diagram); arrow starts at root area, follows stem to leaf.
  pts=[(x+4,509),(x+4,435),(x+4,320),(x-42,307),(x-83,294)]
  for a,b in zip(pts,pts[1:]):
   line(d,[a,b],'#258bc5',6)
  d.polygon([(x-87,294),(x-60,288),(x-67,308)],fill='#258bc5')
  tx(d,780,512,'Panah: jalan air',20,blue)
 save(n,im,ans,desc)
diagram(2,'Bagian tanaman',{'leaf':'P','stem':'Q','flower':'R','root':'S'},'Q','Q stem pointer.')
im,d=base(920,560,'Tanaman kacang dan batas tanah');rect(d,(20,76,900,535));plant(d,460,350,3,root=True,stemh=130,s=1.65);tx(d,160,350,'Tanah',25,brown);save(5,im,'akar','Roots below line.')
icons(8,'Empat bagian tumbuhan',['root','leaf','flower','fruit'],'R','R open flower.')
icons(11,'Empat bentuk bagian tumbuhan',['leaf','root','flower','seed'],'P','P leaf blade veins.')
plantgrid(14,'Empat tanaman',[dict(leaves=2,root=False,stemh=111),dict(leaves=3,flowers=1,root=False),dict(leaves=4,root=False),dict(leaves=3,fruits=1,root=False)],'S','S visible pepper fruit.')
diagram(17,'Empat penunjuk',{'root':'1','stem':'2','flower':'3','leaf':'4'},'3','3 points flower.')
icons(20,'Empat bagian dari tumbuhan',['carrot','papaya','leaf','flower'],'Q','Q cut papaya with seeds.')
icons(23,'Empat bagian tumbuhan',['leaf','stem','flower','root'],'S','S branching roots.')
icons(26,'Empat bagian tumbuhan pada kartu',['leaf','flower','fruit','root'],'R','R round fruit attached to stalk.')
def ringplant(d,x,y,kind):
 plant(d,x,y,3,flowers=1,root=True,stemh=115,s=1.18)
 if kind=='roots':b=(x-65,y+5,x+65,y+103)
 elif kind=='stem':b=(x-20,y-102,x+20,y-18)
 elif kind=='leaf':b=(x-85,y-71,x-5,y-26)
 else:b=(x-42,y-221,x+42,y-142)
 d.ellipse(b,outline=blue,width=6)
im,d=base(1140,820,'Bagian yang diberi lingkaran')
for i,(l,k)in enumerate(zip('PQRS',['flower','roots','stem','leaf'])):
 x=20+i%2*550;y=76+i//2*367;rect(d,(x,y,x+535,y+352));ringplant(d,x+268,y+246,k);tx(d,x+28,y+25,l,22)
save(29,im,'Q','Q root ring; other rings above soil.')
plantgrid(31,'Dua tanaman berbeda',[dict(leaves=3,kind='oval',root=False,s=1.4),dict(leaves=3,kind='narrow',root=False,s=1.4)],'daun','P broad and Q narrow leaves; pots identical.',h=420)
icons(34,'Empat bagian tanaman tomat',['leaf','tomatoflower','root','tomato'],'Q dan S','Q tomato flower and S young fruit.')
icons(37,'Empat bentuk daun',['longleaf','roundleaf','heartleaf','ovalleaf'],'P','P pointed elongated leaf, others round/heart/oval.')
diagram(40,'Bagian tanaman',{'leaf':'A','stem':'B','root':'C','flower':'D'},'B dan C','B stem, C roots.')
plantgrid(43,'Dua tanaman berbunga',[dict(leaves=3,flowers=2,root=False,s=1.35,stemh=120),dict(leaves=5,flowers=1,root=False,s=1.35,stemh=120)],'Q','P3 leaves2 flowers, Q5 leaves1flower.',h=520)
plantgrid(46,'Dua tanaman',[dict(leaves=3,flowers=1,root=False,s=1.3),dict(leaves=4,fruits=1,root=False,s=1.3)],'daun','Both leaves visible; P flower Q fruit.',h=450)
im,d=base(1100,340,'Tiga catatan tanaman berbunga')
for i,(l,day,k)in enumerate([('P',2,'tomatoflower'),('Q',3,'tomato'),('R',1,'bud')]):
 x=20+i*360;rect(d,(x,76,x+346,319));tx(d,x+173,106,f'Catatan {day}',23);part(d,x+173,197,k,1.2);tx(d,x+173,295,l,23)
save(49,im,'R, P, Q','Chronology R1 bud, P2 flower, Q3 fruit.')
table(52,'Bagian yang tercatat terlihat',['Kartu','Daun','Bunga','Buah'],[['P','Terlihat','Belum terlihat','Belum tercatat'],['Q','Terlihat','Terlihat','Terlihat'],['R','Terlihat','Terlihat','Belum tercatat'],['S','Belum tercatat','Terlihat','Belum tercatat']],'R','R seen leaves/flower, fruit unrecorded.')
icons(55,'Empat gambar bagian tumbuhan',['stemleaf','fruit','root','flower'],'P','P stem with two leaves opposing sides.')
im,d=base(1040,380,'Cabang yang sama pada dua waktu')
for i,(l,count)in enumerate([('P',4),('Q',2)]):
 x=20+i*510;rect(d,(x,78,x+495,354));line(d,[(x+55,227),(x+440,227)],brown,13)
 for j in range(count):
  xx=x+120+j*(260/max(1,count-1));yy=185 if j%2==0 else 267;line(d,[(xx,227),(xx,yy)],darkgreen,4);leaf(d,xx,yy,'oval',.72)
 tx(d,x+247,328,l,23)
save(58,im,'jumlah daun yang terlihat berkurang dua','P4 leaves Q2.')
plantgrid(61,'Empat tanaman',[dict(leaves=3,flowers=1,s=1.10),dict(leaves=2,s=1.10),dict(leaves=3,s=1.10),dict(leaves=3,fruits=1,s=1.10)],'R','R roots/stem/leaves3 no visible flower/fruit.')
table(63,'Catatan bagian tumbuhan',['Kartu','Akar','Batang','Daun','Bunga'],[['P','Terlihat','Terlihat','Terlihat','Tidak tampak'],['Q','Terlihat','Terlihat','Terlihat','Belum diketahui'],['R','Belum diketahui','Terlihat','Terlihat','Belum diketahui'],['S','Terlihat','Terlihat','Terlihat','Terlihat']],'Q','Q only known root/stem/leaf and exact unknown flower.')
diagram(65,'Model sederhana jalur air',{'root':'A','stem':'B','leaf':'C','flower':'D'},'A, B, C','Root to stem to leaf path.',show_route=True)
icons(67,'Empat bagian tumbuhan',['longleaf','roundleaf','greenstem','brownstem'],'P dan R','P nonround leaf and R green stem.',True)
im,d=base(1160,400,'Empat catatan tanaman kacang')
for i,(l,num,k)in enumerate([('P',3,'seedling'),('Q',1,'seed'),('R',2,'seedroot'),('S',4,'later')]):
 x=20+i*285;rect(d,(x,76,x+271,375));tx(d,x+135,109,f'Catatan {num}',20)
 if k=='seed':seed(d,x+135,210,1.18)
 elif k=='seedroot':seed(d,x+135,195,1.02);line(d,[(x+135,211),(x+139,242),(x+135,278)],brown,9)
 elif k=='seedling':plant(d,x+135,257,2,stemh=73,s=.96)
 else:plant(d,x+135,270,4,stemh=112,s=.94)
 tx(d,x+25,104,l,23)
save(69,im,'Q, R, P','Q1 seed, R2 root, P3 stem with leaves, S4 larger.')
table(71,'Jumlah bagian yang terlihat',['Tanaman','Daun awal','Daun akhir','Bunga awal','Bunga akhir'],[['P',2,4,1,2],['Q',2,2,1,1],['R',2,4,2,1],['S',2,4,1,1]],'S','S leaves up, flower count1 both.')
# Two small potted plants and four potential conclusions.
im,d=base(1250,900,'Dua tanaman dalam pot')
for i,(l,c)in enumerate([('P',2),('Q',1)]):
 x=20+i*610;rect(d,(x,76,x+595,437));plant(d,x+297,345,3,flowers=c,root=False,stemh=105,s=1.3);tx(d,x+30,105,l,25)
for i,(l,t)in enumerate([('P','P lebih banyak daun; akar keduanya sama'),('Q','Q punya empat daun dan satu bunga; akar terlihat'),('R','Keduanya 3 daun; P 2 bunga, Q 1; akar tak terlihat'),('S','Keduanya 3 daun dan 2 bunga; akar pasti pendek')]):
 y=460+i*103;rect(d,(20,y,1230,y+92));tx(d,65,y+46,l,24);tx(d,640,y+46,t,22)
save(73,im,'R','Count leaves3 each, flowers2/1, roots hidden.')
im,d=base(1120,385,'Empat gambar bagian tumbuhan')
for i,l in enumerate('PQRS'):
 x=20+i*275;rect(d,(x,76,x+260,357))
 if l=='S':part(d,x+130,200,'stemleaf',1.15)
 else:
  line(d,[(x+25,139),(x+235,139)],brown,4);roots(d,x+130,140,1.65,{'P':'main','Q':'fiber','R':'single'}[l])
 tx(d,x+130,333,l,23)
save(75,im,'P','P thick main root and lateral branches.')
table(77,'Jumlah daun dua cabang',['Tanaman','Kiri awal','Kiri akhir','Kanan awal','Kanan akhir'],[['P',2,3,3,3],['Q',2,3,3,2],['R',2,2,3,3],['S',3,2,2,3]],'Q','Q total5 both, left rises.')
table(79,'Pasangan bagian dan fungsi',['Kartu','Batang','Daun'],[['P','Mengambil air dari tanah','Menopang akar'],['Q','Membentuk biji','Menahan tanah'],['R','Menopang bagian atas','Membantu membuat makanan dengan cahaya'],['S','Membentuk mahkota','Mengambil air langsung dari tanah']],'R','Both correct functions.',widths=[1,3,5])
table(81,'Identitas dan jumlah daun',['Pasangan','Tanaman awal','Daun awal','Tanaman akhir','Daun akhir'],[['P','A',2,'B',4],['Q','B',3,'C',5],['R','C',2,'C',2],['S','D',2,'D',4]],'S','Same individual D, leaves up.')
table(83,'Jumlah daun dan bunga',['Tanaman','Daun awal','Daun akhir','Bunga awal','Bunga akhir'],[['P',2,5,2,1],['Q',2,3,2,1],['R',2,4,1,1],['S',3,2,2,1]],'P','P total4→6, flowers2→1.')
diagram(85,'Empat usulan label',{'root':('P','Akar'),'stem':('Q','Daun'),'leaf':('R','Daun'),'flower':('S','Bunga')},'Q','Q points stem but labeled leaf.',wrong=True)
table(87,'Batang dan bentuk daun dua tanaman',['Kartu','Tanaman pertama','Tanaman kedua'],[['P','Batang hijau; daun bulat','Batang hijau; daun bulat'],['Q','Batang hijau; daun bulat','Batang cokelat; daun sempit'],['R','Batang hijau; daun bulat','Batang hijau; daun sempit'],['S','Batang cokelat; daun bulat','Batang hijau; daun bulat']],'R','Same stem color, different leaf shape.',widths=[1,3,3])
im,d=base(1140,765,'Empat urutan catatan cabai')
for i,(l,seq)in enumerate([('P',['pepperbud','pepperyoung','pepperflower']),('Q',['pepperbud','pepperflower','pepperyoung']),('R',['pepperyoung','pepperbud','pepperflower']),('S',['pepperbud','pepperflower','pepperflower'])]):
 y=78+i*169;tx(d,49,y+75,l,24)
 for j,k in enumerate(seq):
  x=90+j*342;rect(d,(x,y,x+325,y+149));part(d,x+163,y+66,k,.78)
save(89,im,'Q','Bud flower fruit order only Q.')
table(91,'Jumlah bagian pada kartu',['Kartu','Daun','Bunga','Buah'],[['P',3,2,1],['Q',2,3,2],['R',4,2,2],['S',3,2,2]],'S','S leaves>flowers, fruit2, leaf+flower5.')
table(93,'Catatan bagian tumbuhan',['Kartu','Akar','Batang','Daun','Bunga'],[['P','Tertutup tanah','Terlihat','Terlihat','Belum diperiksa'],['Q','Tidak ada','Terlihat','Terlihat','Belum diperiksa'],['R','Tertutup tanah','Terlihat','Terlihat','Sudah terlihat'],['S','Tertutup tanah','Tidak terlihat','Terlihat','Belum diperiksa']],'P','All requested states.')
im,d=base(1140,355,'Empat gambar daun dan kode skala')
for i,(l,k,scale)in enumerate([('P','roundleaf','B'),('Q','roundleaf','A'),('R','longleaf','C'),('S','longleaf','A')]):
 x=20+i*278;rect(d,(x,76,x+263,330));part(d,x+132,190,k,1.45 if l=='P'else .89 if l=='R'else 1.1);tx(d,x+132,266,'Skala '+scale,20);tx(d,x+132,303,l,22)
save(95,im,'Q dan S','Same scale A and different leaf shape.')
im,d=base(1140,610,'Empat paket bagian tumbuhan')
for i,(l,ks)in enumerate([('P',['leaf','stem','flower']),('Q',['root','leaf','fruit']),('R',['root','stem','leaf']),('S',['root','stem','fruit'])]):
 x=20+i%2*550;y=76+i//2*258;rect(d,(x,y,x+535,y+242));tx(d,x+25,y+26,l,22)
 for j,k in enumerate(ks):
  xx=x+94+j*173;part(d,xx,y+111,k,.83);tx(d,xx,y+200,names[k],19)
save(97,im,'R','R root stem leaf only.')
plantgrid(100,'Empat gambar tanaman',[dict(leaves=3,root=True,s=1.10),dict(leaves=3,flowers=1,root=True,s=1.10),dict(leaves=3,flowers=1,fruits=1,root=True,s=1.10),dict(leaves=3,flowers=1,root=False,s=1.10)],'Q','Q root stem leaves one open flower no fruit.')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'sa1-04.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'84','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original schematic plant parts and hypothetical observations; no cultivation protocols.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
