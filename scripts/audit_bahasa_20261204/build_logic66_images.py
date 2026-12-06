"""Original observation, incomplete-information and evidence comparison diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-66';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/logika-dan-berpikir-kritis/02-mengelompokkan-dengan-satu-aturan';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#273b51';blue='#438fbd';red='#d45e68';green='#67a16d';yellow='#edc653';grey='#a6abb3';bg='#edf5fa';pale='#fffdf7';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
cl={'B':blue,'R':red,'G':green,'Y':yellow}
def txt(d,p,t,z=24,c=ink):d.text(p,t,font=ImageFont.truetype(font,z),fill=c,anchor='mm')
def ln(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def circ(d,x,y,r,c=pale):d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
def rect(d,b,c=pale,r=10):d.rounded_rectangle(b,radius=r,fill=c,outline='#94aebd',width=3)
def shape(d,x,y,k,c,s=1):
 r=31*s
 if k=='C':circ(d,x,y,r,c)
 elif k=='S':d.rectangle((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
 elif k=='T':d.polygon([(x,y-r*1.13),(x-r,y+r*.85),(x+r,y+r*.85)],fill=c,outline=ink)
 elif k=='*':
  pts=[(x+(r if i%2==0 else r*.45)*math.cos(i*math.pi/5-math.pi/2),y+(r if i%2==0 else r*.45)*math.sin(i*math.pi/5-math.pi/2))for i in range(10)]
  d.polygon(pts,fill=c,outline=ink)
 else:raise ValueError(k)
def book(d,x,y,c,s=1):
 d.rounded_rectangle((x-25*s,y-33*s,x+25*s,y+33*s),radius=4,fill=c,outline=ink,width=3)
 ln(d,[(x-16*s,y-31*s),(x-16*s,y+31*s)],ink,3)
 ln(d,[(x-6*s,y-15*s),(x+16*s,y-15*s)],'#fffdf7',3)
def arrow(d,x,y,k):
 dx,dy={'R':(47,0),'L':(-47,0),'U':(0,-47),'D':(0,47)}[k];p=(x-dx,y-dy);q=(x+dx,y+dy)
 ln(d,[p,q],blue,7);x,y=q;a=math.atan2(dy,dx);d.polygon([q,(x-18*math.cos(a-.48),y-18*math.sin(a-.48)),(x-18*math.cos(a+.48),y-18*math.sin(a+.48))],fill=blue)
def base(w,h,title):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);txt(d,(w/2,36),title,29);return im,d
def card(d,x,y,w,h,k):
 rect(d,(x,y,x+w,y+h))
 if k:txt(d,(x+(60 if len(k)>1 else 24),y+24),k,23)
files={};rec={}
def save(n,im,ans,desc):
 name=f'revisi-logika-kelompok-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();rec[str(n)]=dict(file=name,answer=ans,description=desc)
def tile(d,x,y,w,h,l='',c=pale,sh=None,col='B',size=1,dots=None,mark=None,lined=False,status=None,frame='S'):
 if status:d.rounded_rectangle((x-7,y-7,x+w+7,y+h+7),radius=12,fill=status)
 if frame=='C':d.ellipse((x,y,x+w,y+h),fill=c,outline=ink,width=3)
 else:d.rounded_rectangle((x,y,x+w,y+h),radius=8,fill=c,outline=ink,width=3)
 if lined:
  for xx in range(x+10,x+w-5,13):
   ln(d,[(xx,y+3),(xx,y+13)],ink,2);ln(d,[(xx,y+h-13),(xx,y+h-3)],ink,2)
 if l:txt(d,(x+w/2,y+h-20),l,21)
 if sh:shape(d,x+w/2,y+h/2-9,sh,cl[col],size)
 if dots is not None:
  for j in range(dots):circ(d,x+w/2+(j-(dots-1)/2)*24,y+h/2-10,7,ink)
 if mark:shape(d,x+21,y+20,mark,ink,.42)
def choices(n,title,items,ans,desc):
 im,d=base(900,320,title)
 for i,v in enumerate(items):
  tile(d,30+216*i,100,192,190,**v)
 save(n,im,ans,desc)
choices(1,'Kotak P: kartu biru',[dict(l=l,c=cl[c])for l,c in zip('QRST','RBGY')],'R','Only R blue; Q red S green T yellow.')
im,d=base(900,515,'Kelompok dan calon anggota');d.ellipse((140,72,760,280),fill='#d9e5ec',outline=ink,width=3)
for i,c in enumerate('RBG'):tile(d,230+i*155,115,125,115,sh='T',col=c)
for i,(l,k,c) in enumerate(zip('PQRS','TSCC','YRGB')):tile(d,30+i*216,305,192,183,l,sh=k,col=c)
# S rectangle, not duplicate Q/R distractor visually
d.rectangle((736,345,832,389),fill=blue,outline=ink,width=3)
# redraw S cleanly
tile(d,678,305,192,183,'S');d.rectangle((726,357,824,402),fill=blue,outline=ink,width=3)
save(4,im,'P','Three triangles inside, P triangle Q square R circle S rectangle.')
im,d=base(900,505,'Kartu dalam kotak dan kartu baru');card(d,110,75,680,192,'')
for i,c in enumerate(['#e0eaf8','#f8e8c6','#e2f0df']):tile(d,153+i*206,104,180,138,c=c,dots=3)
for i,(l,n) in enumerate(zip('PQRS',[2,3,4,5])):tile(d,30+i*216,295,192,183,l,dots=n)
save(7,im,'Q','Three dots per reference; P2 Q3 R4 S5.')
im,d=base(900,320,'Empat kartu bentuk')
for i,l in enumerate('PQRS'):
 x=30+i*216;tile(d,x,100,192,190,l)
 cx=x+96;cy=180
 if i==0:shape(d,cx,cy,'S',blue,1.25)
 elif i==1:d.rectangle((cx-58,cy-32,cx+58,cy+32),fill=green,outline=ink,width=3)
 elif i==2:d.polygon([(cx,cy-50),(cx+48,cy),(cx,cy+50),(cx-48,cy)],fill=yellow,outline=ink)
 else:shape(d,cx,cy,'C',red,1.25)
save(10,im,'S','P square Q rectangle R rhombus S circle.')
im,d=base(1000,340,'Bandingkan ukuran bingkai')
for i,(l,w,h,c,k) in enumerate([('Acuan',110,145,'R','T'),('P',110,145,'B','C'),('Q',165,190,'G','T'),('R',165,190,'Y','S'),('S',165,190,'R','C')]):
 x=100+i*200;tile(d,x-w//2,190-h//2,w,h,l,sh=k,col=c,size=.82)
save(12,im,'P','Acuan and P same 110x145; all others 165x190.')
im,d=base(900,505,'Isi kartu acuan dan pilihan')
def many(d,x,y,w,h,l,seq):
 tile(d,x,y,w,h,l)
 for j,(k,c) in enumerate(seq):
  shape(d,x+w/2+((j%3)-1)*47,y+37+(j//3)*54,k,cl[c],.55)
many(d,350,75,200,194,'Acuan',list(zip('TSCC','RBGY')))
for i,(l,n) in enumerate(zip('PQRS',[2,3,5,4])):
 many(d,30+i*216,290,192,190,l,list(zip('CSTTC'[:n],'YRGBY'[:n])))
save(15,im,'S','Acuan4 P2 Q3 R5 S4.')
im,d=base(900,320,'Arah panah')
for i,(l,k) in enumerate(zip('PQRS','RUDU')):
 x=30+i*216;tile(d,x,100,192,190,l);arrow(d,x+96,180,k)
save(18,im,'Q dan S','P right Q up R down S up.')
im,d=base(900,320,'Corak latar kartu')
for i,(l,k,c) in enumerate(zip('PQRS','CSTC','RBGY')):
 x=30+i*216;tile(d,x,100,192,190,l)
 if l=='R':
  for y in range(115,247,16):ln(d,[(x+10,y),(x+182,y)],'#91b7cb',3)
 shape(d,x+96,180,k,cl[c],1.3)
save(21,im,'R','R lined background, rest plain.')
def six(n,title,items,ans,desc):
 im,d=base(960,500,title)
 for i,v in enumerate(items):tile(d,35+(i%3)*309,85+(i//3)*205,270,180,**v)
 save(n,im,ans,desc)
six(25,'Tanda kecil di pojok',[dict(sh=k,col=c,mark=m)for k,c,m in zip('CSTTCS','RBGYBR','*CC**C')],'tiga','Three stars at corners, three circles.')
choices(29,'Isi kelompok K',[dict(l=l,sh=k,col=c)for l,k,c in zip('ABCD','TTCT','RBGY')],'C','A B D triangles C circle.')
def sides(n,title,ls,rs,ans,desc,labels=('Kiri','Kanan')):
 im,d=base(1000,400,title)
 for j,items in enumerate([ls,rs]):
  x=22+j*500;card(d,x,75,478,300,'');txt(d,(x+239,110),labels[j],25)
  for i,v in enumerate(items):
   w=v.pop('w',135);h=v.pop('h',170)
   tile(d,x+82+i*151-w//2,233-h//2,w,h,**v)
 save(n,im,ans,desc)
sides(33,'Dua kelompok',[dict(c=cl[c],dots=2)for c in 'RBG'],[dict(c=cl[c],dots=3)for c in 'GBR'],'jumlah titik pada kartu','Same color mix and size; left2 dots each, right3.')
sides(36,'Isi kotak saat ini',[dict(l=l,c=cl[c])for l,c in zip('ABC','BBR')],[dict(l=l,c=cl[c])for l,c in zip('DEF','RRB')],'C dan F','C red in A and F blue in B.',('Kotak A','Kotak B'))
im,d=base(900,320,'Diterima dan ditolak');card(d,25,75,650,230,'')
for i,c in enumerate('RBG'):tile(d,47+i*205,100,186,180,sh='C',col=c)
tile(d,702,100,170,180,sh='S',col='Y')
save(40,im,'bentuk lingkaran','Three circles inside box; yellow square outside.')
im,d=base(900,380,'Isi dua kotak');card(d,25,75,630,280,'');card(d,680,75,190,280,'');txt(d,(340,109),'Kotak L',23);txt(d,(775,109),'Kotak M',23)
for i,(l,k,c) in enumerate(zip('PQRS','TSCC','RBGY')):
 tile(d,42+i*200+(38 if i==3 else 0),140,175,182,l,sh=k,col=c)
save(42,im,'R','L P triangle Q square R circle; M S circle.')
six(45,'Tanda di pojok',[dict(sh=k,col=c,mark=m)for k,c,m in zip('STCCTS','RBGYBR','CC**C*')],'Mira, sebanyak satu kartu lebih banyak','Three small circles vs two large circles.')
six(48,'Enam kartu',[dict(sh=k,col=c)for k,c in zip('TSCCTS','RBGYBR')],'empat','Exactly two triangles.')
six(52,'Kartu yang tersedia',[dict(l=l,sh=k,col=c)for l,k,c in zip('ABCDEF','CSSTSC','RRBGRB')],'kartu B dan E','B E red squares; A red circle C blue square D green triangle F blue circle.')
def bins(n,title,ref,rows,ans,desc):
 im,d=base(1000,780,title)
 card(d,25,74,950,155,'')
 for i,v in enumerate(ref):tile(d,46+i*152,93,140,120,**v)
 for j,(l,a,b) in enumerate(rows):
  y=250+j*125;card(d,25,y,950,112,'');txt(d,(72,y+55),l,28)
  for k,items,xx in [('A',a,125),('B',b,555)]:
   rect(d,(xx,y+10,xx+395,y+102),'#e6eef1');txt(d,(xx+27,y+56),k,24);txt(d,(xx+206,y+56),', '.join(map(str,items)),25)
 save(n,im,ans,desc)
bins(55,'Empat kemungkinan pengelompokan',[dict(l=l,sh=k,col=c)for l,k,c in zip('ABCDEF','TSTCST','RBGYBR')],[('P','ABF','CDE'),('Q','ACF','BDE'),('R','ACD','BEF'),('S','ACE','BDF')],'Q','Reference triangles A C F, only Q correct.')
im,d=base(900,520,'Panjang garis dalam petak')
for j,(l,n) in enumerate(zip('PQRS',[3,2,4,3])):
 y=95+j*100;txt(d,(78,y+32),l,27)
 for i in range(5):d.rectangle((160+110*i,y,160+110*(i+1),y+65),fill=pale,outline='#98b2c1',width=2)
 ln(d,[(160,y+32),(160+110*n,y+32)],blue,8)
save(58,im,'P dan S','P3 Q2 R4 S3 equal grid.')
im,d=base(950,660,'Isi kotak merah: acuan dan pilihan')
for j,(l,seq) in enumerate([('Acuan','ABC'),('P','ABD'),('Q','ABCD'),('R','CAB'),('S','AB')]):
 y=75+j*115;txt(d,(85,y+50),l,25);d.rounded_rectangle((160,y,920,y+104),radius=9,fill='#f7d8d9',outline=red,width=4)
 for i,k in enumerate(seq):tile(d,219+i*165,y+10,138,84,k)
save(60,im,'R','Acuan ABC; P ABD Q ABCD R CAB S AB.')
sides(64,'Diterima dan ditolak',[dict(c=cl[c],dots=2,frame=f,w=w,h=h)for c,f,w,h in [('B','C',130,130),('R','S',110,145),('G','S',135,180)]],[dict(c=cl[c],dots=n,frame=f,w=w,h=h)for c,n,f,w,h in [('B',1,'C',130,130),('R',3,'S',110,145),('G',1,'S',135,180)]],'memiliki tepat dua titik','Left all2; right1,3,1; matched colors, shapes and sizes.',('Diterima','Ditolak'))
im,d=base(900,510,'Dua contoh dan empat kartu percobaan');card(d,220,75,460,200,'')
for i in range(2):tile(d,260+i*190,107,180,145,sh='S',col='Y')
for i,(l,k,c) in enumerate(zip('PQRS','SCSC','YRB G'.replace(' ',''))):tile(d,30+i*216,300,192,183,l,sh=k,col=c)
save(69,im,'R','P yellow square Q red circle R blue square S green circle.')
bins(71,'Enam kartu dan empat pembagian',[dict(l=str(i+1),dots=n)for i,n in enumerate([2,1,3,2,4,2])],[('P',[1,2,4],[3,5,6]),('Q',[2,3,5],[1,4,6]),('R',[1,4,5],[2,3,6]),('S',[1,4,6],[2,3,5])],'S','Numbers1,4,6 two dots each.')
im,d=base(960,500,'Daftar acuan')
for i,c in enumerate([red,blue,green,red,grey,yellow]):
 x=35+(i%3)*309;y=85+(i//3)*205;tile(d,x,y,270,180,str(i+1),c=c)
 if i==4:d.rectangle((x-3,y-3,x+273,y+135),fill=grey,outline=ink,width=3);txt(d,(x+135,y+68),'Tertutup',27)
save(74,im,'A (merah)','Visible red1,4; opaque panel over color5, number visible; others nonred.')
sides(77,'Satu aturan pemisah',[dict(c=cl[c],sh=k,col=col,lined=True)for c,k,col in [('B','C','Y'),('R','S','G'),('G','T','R')]],[dict(c=cl[c],sh=k,col=col)for c,k,col in [('B','C','Y'),('R','S','G'),('G','T','R')]],'memiliki bingkai bergaris','Matched cards, left striped border, right plain.')
bins(82,'Acuan dan empat pembagian',[dict(l=l,sh=k,col=c)for l,k,c in zip('ABCDEF','CSCTCS','BRGYRG')],[('P','AB E'.replace(' ',''),'CDF'),('Q','ACE','BDF'),('R','ACE','BDEF'),('S','AE','BDF')],'Q','A C E circles; Q all once, R E duplicated, S C missing.')
im,d=base(1000,760,'Tanda kecil dan nama kartu')
for j,(l,seq,marks) in enumerate([('Acuan','ABCDE','*C*C*'),('P','ABCDE','C**C*'),('Q','ABCD','*C*C'),('R','EDACB','*C**C'),('S','ABCDE','*C*CC')]):
 y=75+j*135;txt(d,(72,y+65),l,23)
 for i,(k,m) in enumerate(zip(seq,marks)):tile(d,132+i*170,y+5,155,120,k,mark=m)
save(87,im,'R','Reference A C E stars, B D circle. R order E D A C B retains marks; other choices alter or omit.')
six(90,'Enam kartu acuan',[dict(l=l,sh=k,col=c)for l,k,c in zip('ABCDEF','TTSTCT','BYYRYY')],'B dan F','B and F yellow triangles.')
im,d=base(1000,540,'Dua papan hasil pengelompokan')
for j,items in enumerate([[('R','T','*',True),('B','S','C',False),('Y','C','*',True),('G','T','C',False)],[('G','S','*',True),('Y','T','C',False),('B','C','*',True),('R','C','C',False)]]):
 y=80+j*227;txt(d,(72,y+92),f'{j+1}',25)
 for i,(c,k,m,ok) in enumerate(items):tile(d,133+i*215,y,185,190,c=cl[c],sh=k,col='B' if c!='B'else'Y',mark=m,status='#25804e'if ok else'#91959b')
save(95,im,'semua kartu yang mempunyai simbol bintang kecil','Outer green/gray status, only stars accepted on both boards, varying actual color and shapes.')
assert len(rec)==29
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='66',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original sorting and classification diagrams',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1500,1440),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((740,690));x=i%2*750;y=i//2*720;sheet.paste(a,(x+(750-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
