"""Original classroom dance formation schematics and timing cards, not real room plans."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,math,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-62';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-tari/06-gerak-bersama-teman';out=ROOT/folder/'gambar'
ink='#233951';blue='#4c8fbb';green='#70ac83';gold='#edbd63';bg='#edf4f8';pale='#fffdf7';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(d,p,t,z=24,c=ink):d.text(p,t,font=ImageFont.truetype(font,z),fill=c,anchor='mm')
def ln(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def circ(d,x,y,r,c=blue):d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
def arrow(d,p,q,c=blue):
 ln(d,[p,q],c,6);x,y=q;a=math.atan2(y-p[1],x-p[0]);d.polygon([q,(x-16*math.cos(a-.48),y-16*math.sin(a-.48)),(x-16*math.cos(a+.48),y-16*math.sin(a+.48))],fill=c)
def base(w,h,title):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);txt(d,(w/2,36),title,30);return im,d
def card(d,x,y,w,h,k):
 d.rounded_rectangle((x,y,x+w,y+h),radius=13,fill=pale,outline='#a4bacb',width=3)
 if k:txt(d,(x+(58 if len(k)>1 else 24),y+24),k,24)
def direct(d,x,y,k,s=1):
 dx,dy={'R':(45,0),'L':(-45,0),'U':(0,-45),'D':(0,45)}[k]
 arrow(d,(x-dx*s,y-dy*s),(x+dx*s,y+dy*s))
def dotmap(n,title,items,ans,desc,divider=False,strip=False,front=False):
 im,d=base(900,630,title)
 for i,(k,pts) in enumerate(items):
  x=25+i%2*428;y=75+i//2*271;card(d,x,y,415,257,k)
  if strip:d.rectangle((x+191,y+44,x+224,y+234),fill='#b9bfc4')
  elif divider:ln(d,[(x+207,y+44),(x+207,y+234)],'#a0aab3',3)
  if front:
   txt(d,(x+345,y+67),'Depan',16);txt(d,(x+345,y+215),'Belakang',16)
  for px,py in pts:circ(d,x+px,y+py,15,green)
 save(n,im,ans,desc)
files={};rec={}
def save(n,im,ans,desc):
 name=f'revisi-tari-bersama-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();rec[str(n)]=dict(file=name,answer=ans,description=desc)
dotmap(4,'Empat susunan penari',[('P',[(205,54),(205,110),(205,166),(205,222)]),('Q',[(82,140),(165,140),(248,140),(331,140)]),('R',[(145,85),(270,85),(145,190),(270,190)]),('S',[(90,90),(195,190),(270,75),(335,160)])],'Q','Q four points horizontal, P vertical, R 2x2, S irregular.')
im,d=base(900,570,'Pasangan arah')
for i,(k,ss) in enumerate([('P','RR'),('Q','LL'),('R','RL'),('S','RU')]):
 x=25+i%2*428;y=75+i//2*243;card(d,x,y,415,225,k)
 for j,a in enumerate(ss):direct(d,x+118+j*175,y+125,a,.85)
save(8,im,'P','P kanan bersama; Q kiri; R opposite; S satu up.')
im,d=base(900,360,'Empat tanda lantai');card(d,25,75,850,260,'')
for i,k in enumerate('PQRS'):
 x=130+i*210;d.rounded_rectangle((x-65,135,x+65,262),radius=10,fill='#e9efe5',outline=green,width=3);txt(d,(x,288),k)
 if k!='R':circ(d,x,198,35,blue);txt(d,(x,198),'1',23)
save(12,im,'R','Three marks P,Q,S with person symbol, R empty.')
dotmap(18,'Empat pola formasi',[('P',[(83,140),(166,140),(249,140),(332,140)]),('Q',[(200,66),(122,190),(278,190),(200,145)]),('R',[(145,90),(270,90),(145,190),(270,190)]),('S',[(207+100*math.cos(i*2*math.pi/6),145+83*math.sin(i*2*math.pi/6))for i in range(6)])],'S','S six points ring around open center. P line, Q triangle with center, R rows.')
def positions(n,title,labels,coords,before,after,ans,desc):
 im,d=base(900,650,title)
 for j,(stage,data) in enumerate([('Awal',before),('Akhir',after)]):
  y=75+j*280;card(d,25,y,850,267,stage)
  for k,(x,yy) in zip(labels,coords):
   cy=y+yy
   d.rounded_rectangle((x-64,cy-38,x+64,cy+38),radius=8,fill='#e8efe4',outline=green,width=3)
   txt(d,(x,cy+51),k,20)
   if k in data:circ(d,x,cy,29,gold);txt(d,(x,cy),data[k],18)
 save(n,im,ans,desc)
positions(22,'Posisi Ani dan Beni','ABC',[(200,128),(450,128),(700,128)],{'A':'Ani','B':'Beni'},{'A':'Ani','C':'Beni'},'Beni','Ani A both; Beni B→C.')
im,d=base(900,360,'Urutan pemimpin')
for i,name in enumerate(['Rani','Dito','Sita']):
 x=25+i*285;card(d,x,80,270,250,'');circ(d,x+135,165,41,green);txt(d,(x+135,165),str(i+1),34);txt(d,(x+135,258),name,30)
save(25,im,'Dito','1 Rani, 2 Dito, 3 Sita.')
dotmap(29,'Empat penari dan garis tengah',[('P',[(105,90),(105,200),(310,90),(310,200)]),('Q',[(105,90),(207,90),(105,200),(310,200)]),('R',[(75,85),(105,145),(130,205),(310,145)]),('S',[(105,145),(275,85),(310,145),(340,205)])],'P','P two left two right; Q on middle, R/S uneven.',divider=True)
# Six fixed rectangular marks, start four along top; two remain in their marks.
positions(34,'Formasi awal dan akhir','123456',[(120,80),(340,80),(560,80),(780,80),(120,197),(340,197)],{'1':'Ani','2':'Bela','3':'Cici','4':'Dodi'},{'1':'Ani','2':'Bela','5':'Cici','6':'Dodi'},'dua','Ani/Bela tetap 1,2; Cici/Dodi 3,4→5,6.')
def hand(d,x,y,s=1):
 # stylized waving hand (palm, five separated fingers), not face/body
 d.rounded_rectangle((x-18*s,y-5*s,x+18*s,y+26*s),radius=7,fill=gold,outline=ink,width=2)
 for dx,top in [(-14,-20),(-6,-34),(2,-38),(10,-30),(18,-18)]:
  ln(d,[(x+dx*s,y+3*s),(x+dx*s,y+top*s)],ink,max(3,int(5*s)))
 ln(d,[(x-14*s,y+28*s),(x+14*s,y+28*s)],blue,max(3,int(5*s)))
def timed(n,title,groups,ans,desc,typ='hand'):
 height=195;im,d=base(900,75+len(groups)*height,title)
 for j,(key,aa,bb) in enumerate(groups):
  y=75+j*height;card(d,25,y,850,height-9,key)
  m=len(aa)
  txt(d,(101,y+81),'A',23);txt(d,(101,y+146),'B',23)
  for i,(a,b) in enumerate(zip(aa,bb)):
   x=165+640*(i+.5)/m;txt(d,(x,y+27),str(i+1),20)
   for q,sy in [(a,y+81),(b,y+146)]:
    if typ=='arrow':direct(d,x,sy,q,.58)
    elif q=='W':hand(d,x,sy,.75)
    else:ln(d,[(x-25,sy),(x+25,sy)],ink,5)
 save(n,im,ans,desc)
timed(37,'Gerak A dan B',[('','DWWD','WWDD')],'2','A D W W D; B W W D D; both W at2.')
dotmap(42,'Lima tanda dan garis tengah',[('P',[(88,85),(207,84),(105,200),(170,200),(280,200)]),('Q',[(95,85),(155,85),(265,85),(115,200),(270,200)]),('R',[(100,85),(280,85),(75,200),(145,200),(280,200)]),('S',[(100,85),(280,85),(100,200),(207,200),(280,200)])],'R','R two front, three back outside center; P and S on middle; Q three front two back.',divider=True,front=True)
im,d=base(900,350,'Empat tanda aba-aba');card(d,25,75,850,245,'')
for i,k in enumerate('CPPS'):
 x=125+i*215;y=190
 if k=='C':circ(d,x,y,41,green)
 elif k=='P':
  ln(d,[(x-15,y-41),(x-15,y+41)],blue,12);ln(d,[(x+15,y-41),(x+15,y+41)],blue,12)
 else:d.rectangle((x-39,y-39,x+39,y+39),fill=gold,outline=ink,width=4)
 txt(d,(x,280),str(i+1),25)
save(46,im,'2','Circle, pause, pause, square; first pause 2.')
timed(52,'Dua arah tangan pada dua tahap',[('P','RL','RR'),('Q','LL','LL'),('R','RU','LL'),('S','LR','RL')],'S','S left/right then right/left; P same at1, Q same, R up at2.',typ='arrow')
positions(55,'Posisi awal dan akhir','ABCD',[(120,128),(340,128),(560,128),(780,128)],{'A':'Ani','B':'Beni','C':'Cici'},{'A':'Ani','B':'Beni','D':'Cici'},'Cici','Cici C→D, Ani and Beni stay.')
dotmap(60,'Enam penari',[('P',[(72+i*54,141)for i in range(6)]),('Q',[(110,82),(69,168),(151,168),(305,82),(264,168),(346,168)]),('R',[(105,80),(160,80),(105,170),(160,170),(310,80),(310,170)]),('S',[(207,48+i*35)for i in range(6)])],'Q','Q two separate triangles, three each; S vertical line, P horizontal line, R groups of four and two.')
timed(64,'Empat rancangan gerak',[('P','WDWD','WDWD'),('Q','WDWD','DWWD'),('R','WDDW','DWDD'),('S','WDWW','DWWD')],'Q','Q A only, B only, both, neither.')
def quadmap(n,title,items,ans,desc,reference=None):
 groups=([('Awal',reference)]if reference else [])+items
 im,d=base(900,75+math.ceil(len(groups)/2)*220,title)
 for i,(k,ls) in enumerate(groups):
  x=25+i%2*428;y=75+i//2*220;card(d,x,y,415,205,k)
  for j,name in enumerate(ls):
   cx=x+140+(j%2)*140;cy=y+71+(j//2)*85
   d.rounded_rectangle((cx-36,cy-28,cx+36,cy+28),radius=8,fill='#e8efe5',outline=green,width=2)
   circ(d,cx,cy,22,gold);txt(d,(cx,cy),name,22)
 save(n,im,ans,desc)
quadmap(71,'Posisi awal dan pilihan akhir',[('P','BACD'),('Q','ABDC'),('R','ACBD'),('S','ABCD')],'R','R A top left, D bottom right unchanged, B/C swapped.',reference='ABCD')
dotmap(74,'Enam tanda dan strip tengah',[('P',[(95,85),(145,85),(280,85),(100,200),(207,200),(280,200)]),('Q',[(80,85),(125,85),(265,85),(315,85),(115,200),(280,200)]),('R',[(100,85),(207,85),(280,85),(100,200),(145,200),(280,200)]),('S',[(80,85),(145,85),(280,85),(80,200),(145,200),(280,200)])],'S','S three each; no dot on strip; P/R strip, Q 4 and2.',strip=True)
timed(78,'Arah pada tiga hitungan',[('P','RRL','RLL'),('Q','RRL','RRL'),('R','RRL','LLL'),('S','RRL','RLR')],'P','P same R, opposite R/L, same L.',typ='arrow')
def poseicon(d,x,y,pose):
 circ(d,x,y-21,12,gold);ln(d,[(x,y-9),(x,y+23)],blue,10);ln(d,[(x,y+23),(x-13,y+45)],ink,5);ln(d,[(x,y+23),(x+13,y+45)],ink,5)
 if pose=='O':ln(d,[(x-34,y),(x+34,y)],blue,6)
 else:
  ln(d,[(x,y),(x-15,y+12),(x-8,y+22)],blue,5);ln(d,[(x,y),(x+15,y+12),(x+8,y+22)],blue,5)
im,d=base(960,75+4*202,'Bentuk tangan dan tanda lantai')
for j,(k,ps,marks) in enumerate([('P','ONOO','1221'),('Q','ONON','1212'),('R','ONOO','1212'),('S','NNOO','1212')]):
 y=75+j*202;card(d,25,y,910,190,k)
 for i,(p,m) in enumerate(zip(ps,marks)):
  x=175+210*i;txt(d,(x,y+22),('A'if i%2==0 else 'B'),20);poseicon(d,x,y+87,p);txt(d,(x,y+162),'Tanda '+m,19)
 ln(d,[(480,y+44),(480,y+175)],'#a7b8c3',2)
 txt(d,(280,y+48),'Tahap 1',16);txt(d,(700,y+48),'Tahap 2',16)
save(82,im,'R','R A open B near then both open, marks A1 B2 both. P marks change; Q final B near; S initial A near.')
im,d=base(900,75+5*144,'Pasangan awal dan pilihan baru')
for j,(k,ps) in enumerate([('Acuan',[('Ana','Beni'),('Cici','Dodi')]),('P',[('Ana','Beni'),('Cici','Dodi')]),('Q',[('Ana','Cici'),('Beni','Dodi')]),('R',[('Ana','Dodi'),('Beni','Cici')]),('S',[('Ana','Cici'),('Ana','Dodi')])]):
 y=75+j*144;card(d,25,y,850,133,k)
 for i,(a,b) in enumerate(ps):
  x=210+i*420;d.rounded_rectangle((x-114,y+37,x+114,y+111),radius=10,fill='#e4efed',outline=green,width=3);txt(d,(x,y+74),a+' – '+b,23)
save(90,im,'Q','Q correct two pairs; S Ana twice, Beni absent.')
quadmap(95,'Baris depan di atas, dilihat penonton',[('P','BACD'),('Q','ABDC'),('R','CADB'),('S','ABCD')],'S','Top row front A B, below C D. Other options different.')
# Add note to #95 diagram that upper is front, within title.
assert len(rec)==21
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='62',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original fictional dance formation and timing cards; not floor plans or safety certification',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1500,1440),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((740,690));x=i%2*750;y=i//2*720;sheet.paste(a,(x+(750-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
