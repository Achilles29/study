"""Original dance gesture and fictional classroom-space schematic cards."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,math,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-57';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-tari/01-gerak-tubuh-dan-ruang-aman';out=ROOT/folder/'gambar'
ink='#233a55';gold='#efc756';green='#62a684';blue='#4b8bbb';red='#c45457';pale='#dcecf9';white='#ffffff';bg='#f9f5ed';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(d,xy,t,size=26,c=ink,anchor='mm'):
 d.text(xy,t,font=ImageFont.truetype(font,size),fill=c,anchor=anchor)
def ln(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def box(d,b,c=white,w=3):d.rectangle(b,fill=c,outline=ink,width=w)
def circ(d,x,y,r,c=white,w=3):d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=w)
def arrow(d,p,q,c=blue,w=6,head=15):
 ln(d,[p,q],c,w);x,y=q;a=math.atan2(y-p[1],x-p[0])
 d.polygon([q,(x-head*math.cos(a-.48),y-head*math.sin(a-.48)),(x-head*math.cos(a+.48),y-head*math.sin(a+.48))],fill=c)
def path(d,ps,c=blue,w=6,head=15):
 ln(d,ps,c,w);arrow(d,ps[-2],ps[-1],c,w,head)
def dashcircle(d,x,y,r,c=blue,w=4):
 for ang in range(0,360,20):d.arc((x-r,y-r,x+r,y+r),ang,ang+13,fill=c,width=w)
def person(d,x,y,s=1,arms='down',leg='normal',color=blue):
 # schematic joint positions; same head and feet for comparable poses
 def p(dx,dy):return (x+dx*s,y+dy*s)
 d.ellipse((*p(-20,-96),*p(20,-56)),fill='#f1cb9d',outline=ink,width=max(2,int(3*s)))
 ln(d,[p(0,-56),p(0,13)],color,max(4,int(12*s)))
 legs=[[(0,13),(-23,58),(-31,86)],[(0,13),(23,58),(31,86)]]
 if leg=='bent':legs[1]=[(0,13),(33,33),(12,62)]
 for seg in legs:ln(d,[p(*a) for a in seg],ink,max(4,int(7*s)))
 options={'down':[[(-4,-40),(-29,-8),(-32,27)],[(4,-40),(29,-8),(32,27)]],
          'side':[[(-4,-40),(-48,-40),(-86,-40)],[(4,-40),(48,-40),(86,-40)]],
          'up':[[(-4,-40),(-34,-77),(-61,-112)],[(4,-40),(34,-77),(61,-112)]],
          'near':[[(-4,-40),(-24,-15),(-12,-38)],[(4,-40),(24,-15),(12,-38)]],
          'closed':[[(-4,-40),(-32,-15),(-4,-12)],[(4,-40),(32,-15),(4,-12)]]}
 for seg in options[arms]:ln(d,[p(*a) for a in seg],color,max(4,int(8*s)))
def mark(d,x,y,name,c=green):
 circ(d,x,y,22,'#eff7ec',3);txt(d,(x,y),name,18,ink)
def pose_panel(d,x,y,arms,leg='normal',name=None,s=.9):
 if name:txt(d,(x,y+102*s),name,18)
 person(d,x,y,s,arms,leg)
 d.ellipse((x-65*s,y+89*s,x+65*s,y+113*s),outline=green,width=3)
def frame(im,title):
 d=ImageDraw.Draw(im);txt(d,(28,22),title,32,anchor='lt');return d
def cardbase(w,h):return Image.new('RGB',(w,h),'#edf4f8')
def inner(d,b,k):
 d.rounded_rectangle(b,radius=14,fill=white,outline='#a0b8c7',width=3);txt(d,(b[0]+14,b[1]+8),k,27,anchor='lt')
def basic(n,k):
 im=Image.new('RGB',(380,270),bg);d=ImageDraw.Draw(im)
 if n in (4,8,20):
  arms={4:('down','side'),8:('up','down'),20:('near','side')}[n][0 if k=='P' else 1]
  pose_panel(d,190,134,arms,'bent' if n==8 and k=='Q' else 'normal')
 elif n==25:
  box(d,(40,32,340,238),'#f5f3dc')
  x,y=(190,135) if k=='P' else (306,135)
  dashcircle(d,x,y,66);circ(d,x,y,9,green)
 elif n==29:
  mark(d,100,135,'A');mark(d,282,135,'B')
  if k=='P':
   path(d,[(120,130),(172,70),(259,70),(282,110)],blue,6)
   path(d,[(282,159),(228,206),(154,206),(116,157)],blue,6)
   txt(d,(100,205),'awal/akhir',20)
  else:
   arrow(d,(126,135),(255,135));txt(d,(100,205),'awal',20);txt(d,(282,205),'akhir',20)
 elif n==46:
  box(d,(25,42,355,235),'#edf3e8');box(d,(151,97,229,175),'#b8b9b8');mark(d,61,136,'A');mark(d,319,136,'B')
  pts={'P':[(86,136),(292,136)],'Q':[(86,136),(113,20),(254,20),(294,136)],'R':[(86,136),(119,70),(260,70),(294,136)]}[k]
  path(d,pts)
 elif n==52:
  # two visual steps; P remains in same spot, Q moves from A to B
  for i,x in enumerate([95,285]):
   txt(d,(x,27),str(i+1),20)
   pose_panel(d,x,126,'side' if i==0 or k=='Q' else 'closed',s=.68)
   txt(d,(x,236),'A' if i==0 or k=='P' else 'B',22)
  arrow(d,(156,135),(222,135),green,5)
 elif n==64:
  box(d,(37,35,343,234),'#f5f3dc')
  centers={'P':[(151,135),(225,135)],'Q':[(72,135),(257,135)],'R':[(74,135),(151,135)],'S':[(115,135),(265,135)]}[k]
  for i,(x,y) in enumerate(centers,1):
   dashcircle(d,x,y,58,blue if i==1 else red)
   circ(d,x,y,10,white);txt(d,(x,y),str(i),15)
 elif n==82:
  box(d,(29,30,337,241),'#f3f1dc')
  for x,y,name in [(75,82,'1'),(75,181,'2')]:mark(d,x,y,name)
  if k=='P':
   arrow(d,(100,82),(295,82));arrow(d,(50,181),(32,181),red,5,10)
  elif k=='Q':
   arrow(d,(100,82),(303,181));arrow(d,(100,181),(303,82),red)
  elif k=='R':
   arrow(d,(100,82),(303,82));arrow(d,(100,181),(303,181),red)
  else:
   arrow(d,(100,82),(303,82));arrow(d,(100,181),(361,181),red)
 elif n==96:
  seq={'P':[('side','B'),('left','B → A'),('closed','A')],
       'Q':[('side','A'),('right','A → B'),('closed','B')],
       'R':[('right','A → B'),('side','B'),('closed','B')],
       'S':[('side','A'),('right','A → B'),('side','B')]}[k]
  for i,(pose,lab) in enumerate(seq):
   x=63+i*127;txt(d,(x,32),str(i+1),19)
   if pose in ['left','right']:
    if pose=='right':arrow(d,(x-43,128),(x+43,128),blue,6,15)
    else:arrow(d,(x+43,128),(x-43,128),blue,6,15)
   else:person(d,x,132,.60,pose)
   txt(d,(x,222),lab,18)
  for x in [126,253]:ln(d,[(x,48),(x,242)],'#b8c9d6',2)
 else:raise ValueError(n)
 return im
files={};records={}
def save(n,im,ans,desc):
 name=f'revisi-tari-ruang-{n:03}.png';p=out/name;b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue()
 if p.exists():assert p.read_bytes()==data,name
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();records[str(n)]=dict(file=name,description=desc,answer=ans)
def card(n,title,labels,ans,desc):
 cols=2;rows=math.ceil(len(labels)/cols);top=86
 im=cardbase(1000,top+rows*340);d=frame(im,title)
 for i,k in enumerate(labels):
  cw=467;x=25+i%cols*(cw+15);y=top-5+i//cols*340
  inner(d,(x,y,x+cw,y+323),k)
  pic=basic(n,k);pic.thumbnail((cw-16,266),Image.LANCZOS);im.paste(pic,(x+(cw-pic.width)//2,y+48))
 save(n,im,ans,desc)
def single(n,title,ans,desc):
 im=cardbase(780,430);d=frame(im,title);d.rounded_rectangle((25,82,755,405),radius=16,fill=bg,outline='#adc0cd',width=3)
 if n==12:
  for x,k,dx,dy in [(155,'P',-90,0),(390,'Q',90,0),(625,'R',0,-90)]:
   txt(d,(x,120),k,28);circ(d,x,277,16,green);circ(d,x+dx,277+dy,16,white)
   if dx:arrow(d,(x+math.copysign(20,dx),277),(x+dx-math.copysign(20,dx),277),blue,6,12)
   else:arrow(d,(x,255),(x,207),blue,6,12)
 elif n==34:
  for i,(x,arms) in enumerate([(158,'down'),(390,'side'),(622,'up')],1):
   txt(d,(x,122),str(i),28);pose_panel(d,x,246,arms,s=.91)
 elif n==43:
  for x,y,k in [(126,235,'A'),(390,235,'B'),(654,235,'C'),(390,347,'D')]:mark(d,x,y,k)
  arrow(d,(154,235),(361,235));arrow(d,(419,235),(625,235))
 elif n==60:
  mark(d,110,236,'A');mark(d,670,236,'B');arrow(d,(139,236),(642,236))
  # a bag visibly on arrow: not a real facility plan
  d.rounded_rectangle((335,195,445,275),radius=10,fill='#d6ab78',outline=ink,width=4)
  d.arc((360,170,420,220),180,360,fill=ink,width=5);txt(d,(390,235),'Tas',26)
  txt(d,(110,310),'Awal',22);txt(d,(670,310),'Akhir',22)
 else:raise ValueError(n)
 save(n,im,ans,desc)
card(4,'Dua pose pada tanda yang sama','PQ','kedua lengan','P lengan ke bawah, Q merentang ke samping; kaki dan kepala sama.')
card(8,'Dua pose tari','PQ','Q','P mengangkat kedua lengan; Q satu lutut menekuk dan kaki terangkat.')
single(12,'Arah dari tanda awal','P','P panah kiri, Q panah kanan, R panah ke atas.')
card(20,'Dua jangkauan lengan','PQ','Q','P siku dekat badan; Q kedua lengan merentang.')
card(25,'Batas ruang dan jangkauan','PQ','P','P lingkaran putus-putus berada di dalam batas; Q melewati batas kanan.')
card(29,'Jejak awal dan akhir','PQ','Q','P A menuju B lalu kembali A; Q A menuju B tanpa kembali.')
single(34,'Tiga pose berurutan','pose 2','1 lengan bawah, 2 lengan samping, 3 lengan atas.')
single(43,'Urutan tanda','B','A → B → C; D tanda tidak dilewati.')
card(46,'Tiga pilihan lintasan','PQR','R','P melintasi bidang abu-abu; Q keluar batas; R melalui sisi atas bidang dan tetap di dalam.')
card(52,'Gerak tangan dan perpindahan','PQ','Q','P dua pose di A; Q pose lengan pada A lalu berpindah ke B di kanan.')
single(60,'Lintasan sebelum bergerak','Ada tas di lintasan, sehingga penari perlu menunggu pemeriksaan guru.','Tas menghalangi panah A menuju B.')
card(64,'Dua ruang pribadi','PQRS','S','P lingkaran tumpang tindih; Q keluar batas; R tumpang tindih dan keluar batas; S terpisah di dalam batas.')
card(82,'Dua penari dan dua lintasan','PQRS','R','P satu arah kiri; Q panah berpotongan; R sama-sama ke kanan terpisah di dalam; S keluar batas.')
card(96,'Tiga tahap gerak','PQRS','Q','Q buka lengan di A, bergerak A→B, tutup di B; P terbalik, R berpindah sebelum membuka, S tidak menutup.')
assert len(records)==14
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='57',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original movement and dance-space schematic visuals; not actual floor plans or physical performance instructions',cards=records),ensure_ascii=False,indent=2)+'\n')
for j,ns in enumerate([[4,8,12,20],[25,29,34,43],[46,52,60,64],[82,96]]):
 sheet=Image.new('RGB',(1200,1120),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns):
  a=Image.open(out/records[str(n)]['file']);a.thumbnail((590,535));x=i%2*600;y=i//2*560;sheet.paste(a,(x+(600-a.width)//2,y+19));sd.text((x+10,y+3),str(n),fill='black')
 sheet.save(S/f'kontak-{j+1}.png')
print(len(records))
