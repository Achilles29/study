"""Original nature-inspired dance schematic cards; illustrative, not biological field guides."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-60';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-tari/04-meniru-gerak-alam';out=ROOT/folder/'gambar'
ink='#243950';blue='#3986b4';green='#5b9c67';pink='#d56c9e';gold='#e6b14c';bg='#eff5f8';white='#fffdf8';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(d,p,t,z=25,c=ink):d.text(p,t,font=ImageFont.truetype(font,z),fill=c,anchor='mm')
def ln(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def circ(d,x,y,r,c=white):d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
def arrow(d,p,q,c=blue,w=6):
 ln(d,[p,q],c,w);x,y=q;a=math.atan2(y-p[1],x-p[0]);d.polygon([q,(x-16*math.cos(a-.48),y-16*math.sin(a-.48)),(x-16*math.cos(a+.48),y-16*math.sin(a+.48))],fill=c)
def card(d,x,y,w,h,k):
 d.rounded_rectangle((x,y,x+w,y+h),radius=12,fill=white,outline='#a7bdcc',width=3)
 if k:txt(d,(x+(55 if len(k)>1 else 24),y+24),k,24)
def base(w,h,title):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);txt(d,(w/2,35),title,30);return im,d
def leaf(d,x,y,s=1):
 d.ellipse((x-27*s,y-15*s,x+27*s,y+15*s),fill=green,outline=ink,width=3);ln(d,[(x-24*s,y+7*s),(x+25*s,y-8*s)],ink,2)
def drop(d,x,y):
 d.polygon([(x,y-24),(x-19,y+5),(x+19,y+5)],fill=blue);d.ellipse((x-19,y-6,x+19,y+27),fill=blue)
def wing(d,x,y):
 d.ellipse((x-42,y-25,x-3,y+18),fill='#d9a353',outline=ink,width=3);d.ellipse((x+3,y-25,x+42,y+18),fill='#d9a353',outline=ink,width=3);ln(d,[(x,y-20),(x,y+25)],ink,5)
def flower(d,x,y,mode,scale=1):
 s=scale
 if mode=='open':
  for i in range(5):
   a=i*2*math.pi/5-math.pi/2;cx=x+35*s*math.cos(a);cy=y+35*s*math.sin(a);d.ellipse((cx-27*s,cy-27*s,cx+27*s,cy+27*s),fill=pink,outline=ink,width=2)
  circ(d,x,y,15*s,gold)
 elif mode=='part':
  for dx,dy in [(-22,-12),(22,-12),(0,-31)]:
   d.ellipse((x+(dx-20)*s,y+(dy-32)*s,x+(dx+20)*s,y+(dy+22)*s),fill=pink,outline=ink,width=2)
  d.polygon([(x-35*s,y+12*s),(x+35*s,y+12*s),(x,y+37*s)],fill=green)
 else:
  d.ellipse((x-23*s,y-48*s,x+23*s,y+18*s),fill=pink,outline=ink,width=3);d.polygon([(x-27*s,y-2*s),(x+27*s,y-2*s),(x,y+31*s)],fill=green)
def person(d,x,y,arms):
 circ(d,x,y-62,20,'#f3c995');ln(d,[(x,y-42),(x,y+32)],blue,15);ln(d,[(x,y+30),(x-25,y+80)],ink,7);ln(d,[(x,y+30),(x+25,y+80)],ink,7)
 for k in [-1,1]:
  shoulder=(x+k*5,y-25)
  if arms=='open':pts=[shoulder,(x+k*42,y-25),(x+k*76,y-25)]
  elif arms=='right':pts=[shoulder,(x+30,y-5+k*12),(x+65,y-5+k*12)]
  elif arms=='left':pts=[shoulder,(x-30,y-5+k*12),(x-65,y-5+k*12)]
  else:pts=[shoulder,(x+k*23,y+5),(x+k*12,y+24)]
  ln(d,pts,blue,8)
 ln(d,[(x-100,y+84),(x+100,y+84)],ink,3)
files={};rec={}
def save(n,im,ans,desc):
 name=f'revisi-tari-alam-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();rec[str(n)]=dict(file=name,answer=ans,description=desc)
im,d=base(850,430,'Jejak daun')
for i,k in enumerate('PQ'):
 x=25+i*412;card(d,x,75,397,332,k);cx=x+198
 leaf(d,cx,135,.8)
 if k=='P':arrow(d,(cx,166),(cx,350))
 else:
  ps=[(cx,166),(cx-55,208),(cx+59,251),(cx-38,301),(cx,350)];ln(d,ps,blue,6);arrow(d,ps[-2],ps[-1])
save(4,im,'Q','P jalur lurus turun; Q jalur berkelok turun.')
im,d=base(850,355,'Dua bentuk lengan')
for i,k in enumerate('PQ'):
 x=25+i*412;card(d,x,74,397,257,k);person(d,x+198,208,'open' if k=='P' else 'near')
save(8,im,'P','P kedua lengan jauh ke samping; Q lengan dekat badan.')
def wave(d,x,y,w,a,k):
 ln(d,[(x,y),(x+w,y)],'#a4adad',3)
 pts=[(x+w*i/320,y-a*math.sin(2*math.pi*k*i/320)) for i in range(321)];ln(d,pts,blue,6)
def waves(n,title,groups,ans,desc):
 im,d=base(900,70+len(groups)*177,title)
 for j,(k,a,cycles) in enumerate(groups):
  y=70+j*177;card(d,25,y,850,165,k);wave(d,100,y+83,720,a,cycles)
 save(n,im,ans,desc)
waves(12,'Dua bentuk ombak',[('P',26,2),('Q',62,2)],'P','P amplitudo lebih kecil, Q lebih tinggi, skala sama.')
im,d=base(850,495,'Empat arah')
for i,k in enumerate('PQRS'):
 x=25+i%2*412;y=72+i//2*205;card(d,x,y,397,190,k);cx=x+198;cy=y+96
 u,v={'P':((cx,cy+55),(cx,cy-55)),'Q':((cx-65,cy),(cx+65,cy)),'R':((cx,cy-55),(cx,cy+55)),'S':((cx+65,cy),(cx-65,cy))}[k];arrow(d,u,v)
save(16,im,'R','P atas, Q kanan, R bawah, S kiri.')
im,d=base(900,340,'Tiga bentuk kelopak')
for i,k in enumerate('PQR'):
 x=25+i*285;card(d,x,75,270,240,k);flower(d,x+135,194,['closed','part','open'][i])
save(20,im,'R','P kuncup, Q sebagian terbuka, R terbuka lebar.')
im,d=base(900,420,'Tetes pada rentang waktu yang sama')
for i,(k,c) in enumerate([('P',4),('Q',8)]):
 y=75+i*160;card(d,25,y,850,150,k);ln(d,[(100,y+108),(820,y+108)],ink,3)
 for j in range(c):circ(d,100+720*(j+.5)/c,y+75,13,blue)
save(25,im,'Q','P empat titik, Q delapan titik, panjang garis sama.')
def person_rows(n,title,rows,ans,desc):
 im,d=base(900,75+len(rows)*235,title)
 for j,(k,seq) in enumerate(rows):
  y=75+j*235;card(d,25,y,850,222,k)
  for i,(a,m) in enumerate(seq):
   x=90+(720*(i+.5)/len(seq));person(d,x,y+111,a);txt(d,(x,y+208),m,20)
 save(n,im,ans,desc)
person_rows(29,'Gerak dan tanda lantai',[('P',[('open','Awal: A'),('open','Akhir: A')]),('Q',[('open','Awal: A'),('open','Akhir: B')])],'Q','P tetap A; Q A menuju B; bentuk sama.')
def positions(n,title,rows,ans,desc):
 im,d=base(900,74+len(rows)*130,title)
 for j,(k,seq) in enumerate(rows):
  y=74+j*130;card(d,25,y,850,118,k)
  for i,pos in enumerate(seq):
   x=95+720*(i+.5)/len(seq);ln(d,[(x-72,y+65),(x+72,y+65)],'#a6aeb3',3);circ(d,x,y+65,6,white)
   leaf(d,x+{'L':-43,'C':0,'R':43}[pos],y+50,.72);txt(d,(x,y+97),str(i+1),17)
 save(n,im,ans,desc)
positions(34,'Posisi daun pada tiga tahap',[('P','LRC'),('Q','CLC'),('R','CRL'),('S','CRC')],'S','S tengah-kanan-tengah; P awal kiri, Q ke kiri, R akhir kiri.')
def icon(d,x,y,s):
 if s=='R':arrow(d,(x-46,y),(x+46,y))
 elif s=='L':arrow(d,(x+46,y),(x-46,y))
 elif s=='D':ln(d,[(x-31,y),(x+31,y)],ink,6)
 elif s=='W':wing(d,x,y)
 elif s=='F':flower(d,x,y,'open',.62)
 elif s=='K':flower(d,x,y,'closed',.70)
 elif s=='T':drop(d,x,y)
 elif s=='V':leaf(d,x,y)
 elif s=='.':circ(d,x,y,9,ink)
 elif s=='d':arrow(d,(x,y-21),(x,y+21))
 elif s=='b':arrow(d,(x,y-40),(x,y+40))
 elif s=='u':arrow(d,(x,y+21),(x,y-21))
 else:raise ValueError(s)
def icons(n,title,rows,ans,desc,number=False):
 im,d=base(900,74+len(rows)*130,title)
 for j,(k,seq) in enumerate(rows):
  y=74+j*130;card(d,25,y,850,118,k)
  for i,s in enumerate(seq):
   x=95+720*(i+.5)/len(seq);icon(d,x,y+58,s)
   if number:txt(d,(x,y+102),str(i+1),17)
 save(n,im,ans,desc)
icons(37,'Empat pola arah',[('P','RDL'),('Q','LDR'),('R','RLD'),('S','RLR')],'P','P kanan-jeda-kiri, Q kiri-jeda-kanan, R kanan-kiri-jeda, S tanpa jeda.')
waves(42,'Dua pola ayunan',[('P',47,2),('Q',47,4)],'Q','P dua gelombang, Q empat pada skala dan durasi sama.')
icons(46,'Dua pola burung',[('P','WWWD'),('Q','WWWW')],'P','P tiga kepakan lalu diam, Q empat kepak tanpa akhir diam.')
im,d=base(900,410,'Jejak ombak menuju dan menjauhi pantai')
card(d,25,75,850,307,'');d.rectangle((700,85,853,370),fill='#e5ce94');txt(d,(777,125),'Pantai',22)
for x,y,k in [(135,220,'A'),(585,220,'B'),(360,127,'C'),(360,325,'D')]:circ(d,x,y,23);txt(d,(x,y),k,20)
arrow(d,(160,203),(560,203));txt(d,(360,181),'1',22)
arrow(d,(560,239),(160,239),green);txt(d,(360,264),'2',22)
save(52,im,'A','1 A menuju B di dekat pantai; 2 B kembali A; C/D tidak dilewati.')
icons(57,'Empat hitungan',[('','TDTT')],'2','1 tetes; 2 garis; 3 dan 4 tetes.',True)
person_rows(60,'Tiga tahap posisi tangan',[('P',[('near','1'),('right','2'),('left','3')]),('Q',[('near','1'),('left','2'),('right','3')]),('R',[('near','1'),('right','2'),('near','3')])],'R','R posisi awal dan akhir sama, P dan Q berubah.')
waves(64,'Rancangan bentuk gelombang',[('Acuan',55,2),('P',25,2),('Q',55,4),('R',55,1),('S',25,4)],'S','S empat gelombang pendek; P kecil saja, Q rapat saja, R lebih sedikit.')
icons(71,'Pola acuan dan perubahan',[('Acuan','V.V'),('P','VV..VV'),('Q','V.VV'),('R','VV.VV'),('S','VVVV.')],'R','Acuan daun-titik-daun; R dua daun-titik-dua daun.')
im,d=base(900,570,'Empat pasangan jalur')
for i,k in enumerate('PQRS'):
 x=25+i%2*427;y=76+i//2*243;card(d,x,y,410,225,k)
 coords={'A':(x+68,y+75),'B':(x+340,y+75),'C':(x+68,y+174),'D':(x+340,y+174)}
 if k=='R':coords['B'],coords['D']=coords['D'],coords['B']
 for lab,(cx,cy) in coords.items():circ(d,cx,cy,19);txt(d,(cx,cy),lab,18)
 for a,b,c in [('B','A',blue)if k=='P' else ('A','B',blue),('D','C',green)if k=='S'else('C','D',green)]:
  p,q=coords[a],coords[b];ang=math.atan2(q[1]-p[1],q[0]-p[0]);u=(p[0]+23*math.cos(ang),p[1]+23*math.sin(ang));v=(q[0]-23*math.cos(ang),q[1]-23*math.sin(ang));arrow(d,u,v,c)
save(74,im,'Q','Q A→B dan C→D searah terpisah; P arah pertama terbalik, R silang, S kedua terbalik.')
im,d=base(900,425,'Posisi tangan setiap hitungan')
for j,k in enumerate('PQ'):
 y=75+j*165;card(d,25,y,850,151,k);ln(d,[(110,y+80),(790,y+80)],ink,4)
 txt(d,(110,y+112),'A',20);txt(d,(790,y+112),'B',20)
 points=[110,405,405,790]if k=='P'else[110,315,550,790]
 for x in sorted(set(points)):circ(d,x,y+80,11,blue)
 for x in sorted(set(points)):
  lab=','.join(str(i+1)for i,v in enumerate(points)if v==x);txt(d,(x,y+48),lab,22)
save(78,im,'P','P 2 dan 3 satu titik; Q berbeda; kedua mulai A akhir B.')
icons(82,'Lima tahap tari taman',[('P','FKWWD'),('Q','KFWDD'),('R','KFWWD'),('S','KFWWW')],'R','R kuncup, mekar, dua sayap, diam. P tukar bunga, Q hanya satu kepak; S tanpa diam.')
icons(90,'Dua gerak hujan',[('P','ddd'),('Q','dDb'),('R','dDu'),('S','dDd')],'S','S pendek turun, jeda, pendek turun; P tanpa jeda, Q panjang berbeda, R ujung naik.')
im,d=base(900,74+4*130,'Arah tangan dan tanda lantai')
for j,(k,ss,marks) in enumerate([('P','RR','AA'),('Q','RR','AB'),('R','RL','AB'),('S','RR','BA')]):
 y=74+j*130;card(d,25,y,850,118,k)
 for i,(a,m) in enumerate(zip(ss,marks)):
  x=290+i*320;icon(d,x,y+50,a);txt(d,(x,y+95),'Tanda '+m,20)
save(95,im,'Q','Q kanan di A, kanan di B; P AA, R arah akhir kiri, S awal B.')
assert len(rec)==21
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='60',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original dance-related nature, gesture and sequence diagrams; not a real-space plan or scientific representations',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1500,1440),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((740,690));x=i%2*750;y=i//2*720;sheet.paste(a,(x+(750-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
