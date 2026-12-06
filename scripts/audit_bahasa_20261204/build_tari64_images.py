"""Original schematics for classroom dance presentation and appreciation; not real facility maps."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-64';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-tari/08-pertunjukan-dan-apresiasi';out=ROOT/folder/'gambar'
ink='#233b53';blue='#4389b5';green='#60a67d';gold='#ebc161';bg='#edf4f9';pale='#fffdf7';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(d,p,t,z=24,c=ink):d.text(p,t,font=ImageFont.truetype(font,z),fill=c,anchor='mm')
def ln(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def circ(d,x,y,r,c=blue):d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
def rect(d,b,c=pale,r=10):d.rounded_rectangle(b,radius=r,fill=c,outline='#9db2bf',width=3)
def arrow(d,p,q,c=blue):
 ln(d,[p,q],c,6);x,y=q;a=math.atan2(y-p[1],x-p[0]);d.polygon([q,(x-16*math.cos(a-.48),y-16*math.sin(a-.48)),(x-16*math.cos(a+.48),y-16*math.sin(a+.48))],fill=c)
def base(w,h,title):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);txt(d,(w/2,36),title,29);return im,d
def card(d,x,y,w,h,k):
 rect(d,(x,y,x+w,y+h))
 if k:txt(d,(x+(61 if len(k)>1 else 24),y+24),k,23)
def pose(d,x,y,a='O',s=1):
 def p(dx,dy):return(x+dx*s,y+dy*s)
 circ(d,x,y-47*s,16*s,gold);ln(d,[p(0,-31),p(0,22)],blue,max(4,int(12*s)))
 for g in [-1,1]:
  ln(d,[p(0,22),p(g*22,65)],ink,max(4,int(7*s)))
  ars={'O':[(0,-21),(g*36,-21),(g*67,-21)],'H':[(0,-21),(g*25,-21),(g*23,8)],'N':[(0,-21),(g*15,3),(g*8,21)],'U':[(0,-21),(g*27,-42),(g*44,-68)]}[a]
  ln(d,[p(*t)for t in ars],blue,max(4,int(7*s)))
 ln(d,[p(-74,70),p(74,70)],ink,3)
def hand(d,x,y,s=1):
 d.rounded_rectangle((x-19*s,y-5*s,x+19*s,y+26*s),radius=7,fill=gold,outline=ink,width=2)
 for dx,top in [(-15,-20),(-7,-34),(1,-38),(9,-30),(17,-18)]:ln(d,[(x+dx*s,y+3*s),(x+dx*s,y+top*s)],ink,max(3,int(5*s)))
 ln(d,[(x-14*s,y+29*s),(x+14*s,y+29*s)],blue,max(3,int(5*s)))
def star(d,x,y,r=18):
 pts=[(x+(r if i%2==0 else r*.44)*math.cos(i*math.pi/5-math.pi/2),y+(r if i%2==0 else r*.44)*math.sin(i*math.pi/5-math.pi/2))for i in range(10)]
 d.polygon(pts,fill=gold,outline=ink)
files={};rec={}
def save(n,im,ans,desc):
 name=f'revisi-tari-apresiasi-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();rec[str(n)]=dict(file=name,answer=ans,description=desc)
im,d=base(900,340,'Tiga area pada skema')
for i,k in enumerate('PQR'):
 x=25+i*285;card(d,x,75,270,240,k)
 if k=='Q':pose(d,x+135,185,'O',.95)
 elif k=='P':
  for j in range(3):rect(d,(x+47+j*59,158,x+91+j*59,207),'#e4edf1');circ(d,x+69+j*59,182,13,green)
 else:
  for j in range(3):rect(d,(x+46+j*60,160,x+91+j*60,205),'#e7eee0')
save(4,im,'Q','P three occupied seat symbols, Q dancer arms open, R three empty squares.')
def program(n,title,names,ans,desc,stars=(),done=()):
 im,d=base(850,75+len(names)*106,title)
 for i,name in enumerate(names,1):
  y=75+(i-1)*106;card(d,25,y,800,94,'');circ(d,90,y+47,29,green);txt(d,(90,y+47),str(i),25);txt(d,(405,y+47),name,28)
  if i in stars:star(d,740,y+47,27)
  if i in done:ln(d,[(719,y+49),(733,y+63),(763,y+30)],green,8)
 save(n,im,ans,desc)
program(8,'Urutan penampilan',['Ombak','Bunga','Burung'],'Bunga','Ombak 1, Bunga2,Burung3.')
im,d=base(900,450,'Panggung dan empat tempat duduk');rect(d,(80,75,820,207),'#f6e2b8');pose(d,450,138,'O',.72);txt(d,(155,105),'Panggung',21)
for i,k in enumerate('PQRS'):
 x=150+i*200;rect(d,(x-61,265,x+61,385),'#e5edf2');txt(d,(x,415),k,23)
 if k!='R':circ(d,x,325,29,green)
save(12,im,'R','P,Q,S occupied by circles; R empty.')
im,d=base(900,410,'Dua skema peran')
for i,k in enumerate('PQ'):
 x=25+i*428;card(d,x,75,415,310,k)
 if k=='P':
  rect(d,(x+52,115,x+363,238),'#f6e2b8');pose(d,x+207,178,'O',.62);rect(d,(x+52,260,x+363,350),'#e5edf2')
 else:
  rect(d,(x+52,115,x+363,350),'#f6e2b8');pose(d,x+207,178,'O',.62)
 for xx in [x+99,x+207,x+315]:circ(d,xx,305,21,green)
save(15,im,'P','P separate stage and audience field. Q dancer and three circles in same field.')
def eventicon(d,x,y,k,s=1):
 if k=='M':circ(d,x,y,34*s,green)
 elif k=='T':pose(d,x,y,'O',.66*s)
 elif k=='E':d.rectangle((x-32*s,y-32*s,x+32*s,y+32*s),fill=gold,outline=ink,width=4)
 elif k=='A':hand(d,x,y,s)
 else:raise ValueError(k)
im,d=base(900,340,'Empat tahap acara');card(d,25,75,850,240,'')
for i,k in enumerate('MTEA'):
 x=130+i*210;eventicon(d,x,190,k,1);txt(d,(x,282),str(i+1),25)
save(18,im,'4','circle, dancer, square, hand.')
def pose_rows(n,title,rows,ans,desc):
 m=max(len(s)for _,s in rows);w=900;im,d=base(w,75+len(rows)*195,title)
 for j,(k,sq) in enumerate(rows):
  y=75+j*195;card(d,25,y,w-50,182,k)
  for i,(a,l) in enumerate(sq):
   x=80+740*(i+.5)/len(sq);pose(d,x,y+85,a,.84)
   if l:txt(d,(x,y+159),l,20)
 save(n,im,ans,desc)
def seq(s,labels=None):return [(a,labels[i]if labels else str(i+1))for i,a in enumerate(s)]
pose_rows(22,'Tiga pose dalam tari',[('',seq('NON',['Awal','Tengah','Akhir']))],'lengan direntangkan ke samping','Near, open, near.')
im,d=base(900,345,'Tiga tahap pertunjukan')
for i,l in enumerate(['Siap','Tampil','Salam']):
 x=25+i*285;card(d,x,75,270,245,'');cx=x+135
 if l=='Siap':circ(d,cx,173,34,green)
 elif l=='Tampil':pose(d,cx,167,'O',.79)
 else:pose(d,cx,167,'N',.79)
 txt(d,(cx,279),l,27)
save(25,im,'tampil','Siap, Tampil (open arms), Salam (near arms).')
program(29,'Program dan sesi pertanyaan',['Ombak','Bunga','Daun','Burung'],'Daun','Star at Daun.',stars=(3,))
program(34,'Program saat acara berlangsung',['Ombak','Bunga','Daun','Burung'],'Daun','Ombak check, Bunga star, next Daun.',stars=(2,),done=(1,))
def timeline(n,title,groups,ans,desc):
 h0=max(len(seq)for _,seq in groups)*68+65;im,d=base(900,75+len(groups)*(h0+13),title)
 for j,(key,ss) in enumerate(groups):
  y=75+j*(h0+13);card(d,25,y,850,h0,key)
  for i in range(len(ss[0])):
   x=165+640*(i+.5)/len(ss[0]);txt(d,(x,y+25),str(i+1),20)
   for r,st in enumerate(ss):
    yy=y+78+r*68;txt(d,(105,yy),'ABC'[r],20)
    if st[i]=='W':hand(d,x,yy,.75)
    else:ln(d,[(x-24,yy),(x+24,yy)],ink,5)
 save(n,im,ans,desc)
timeline(37,'Catatan penutup tiga penari',[('', ['WWDD','WWWD','WDDD'])],'4','First all D at4; at3 B still W.')
pose_rows(41,'Dua catatan gerak',[('P',seq('ON',['Awal','Akhir'])),('Q',seq('NO',['Awal','Akhir']))],'Q','Q near→open, P reverse.')
pose_rows(45,'Dua rancangan tiga pose',[('P',seq('NHO')),('Q',seq('OHN'))],'P','P near, half, open; Q reverse.')
im,d=base(900,75+4*145,'Empat pola tempo tiga tahap')
for j,(k,sq) in enumerate([('P','SSD'),('Q','DSS'),('R','SDD'),('S','SDS')]):
 y=75+j*145;card(d,25,y,850,132,k)
 for i,z in enumerate(sq):
  x=120+i*245
  rect(d,(x,y+40,x+195,y+104),'#eef4ef')
  for k2 in range(4 if z=='S' else 8):
   xx=x+20+(155*k2/(3 if z=='S'else 7));circ(d,xx,y+72,6,blue)
  txt(d,(x+97,y+120),str(i+1),16)
save(49,im,'S','P slow-slow-fast; Q fast-slow-slow; R slow-fast-fast; S slow-fast-slow at same extent.')
program(52,'Program pementasan',['Tari Daun','Tanya jawab Daun','Tari Ombak','Tanya jawab Ombak'],'tanya jawab Daun','Tanya jawab Daun after Tari Daun before Tari Ombak.')
im,d=base(900,480,'Rencana dan catatan latihan')
for j,(k,ss) in enumerate([('Rencana','NOJ'),('Latihan','NJO')]):
 y=75+j*199;card(d,25,y,850,185,k)
 for i,a in enumerate(ss):
  x=230+i*250
  if a=='J':
   ln(d,[(x-13,y+47),(x-13,y+113)],blue,10);ln(d,[(x+13,y+47),(x+13,y+113)],blue,10)
  else:pose(d,x,y+84,a,.83)
  txt(d,(x,y+159),str(i+1),21)
save(55,im,'pose kedua dan ketiga','Rencana N O J; latihan N J O.')
timeline(60,'Dua catatan tari pasangan',[('P',['WWDD','WWDD']),('Q',['WWDD','WWWD'])],'P','P both WWDD, Q B has W at3.')
def program_grid(n,title,options,ans,desc):
 w=1100;h=75+len(options)*140;im,d=base(w,h,title)
 for j,(k,ss) in enumerate(options):
  y=75+j*140;card(d,25,y,w-50,127,k);ncol=len(ss);cw=(w-130)/ncol
  for i,l in enumerate(ss):
   x=95+cw*(i+.5);rect(d,(x-cw/2+7,y+37,x+cw/2-7,y+115),'#e8f0eb')
   t=l.split('/')
   if len(t)==2:txt(d,(x,y+63),t[0],19);txt(d,(x,y+90),t[1],21)
   else:txt(d,(x,y+76),t[0],19 if len(t[0])>5 else 23)
 save(n,im,ans,desc)
program_grid(64,'Empat program pementasan',[('P',['Tari/Daun','Apresiasi/Daun','Tari/Bunga','Apresiasi/Bunga','Tari/Ombak','Apresiasi/Ombak']),('Q',['Tari/Bunga','Apresiasi/Bunga','Tari/Daun','Apresiasi/Daun','Tari/Ombak','Apresiasi/Ombak']),('R',['Tari/Bunga','Tari/Daun','Apresiasi/Bunga','Apresiasi/Daun','Tari/Ombak','Apresiasi/Ombak']),('S',['Tari/Bunga','Apresiasi/Bunga','Tari/Ombak','Apresiasi/Ombak','Tari/Daun','Apresiasi/Daun'])],'Q','Q correct order and each immediate appreciation.')
im,d=base(900,500,'Rencana dan catatan penampilan');rect(d,(25,75,875,475))
for x,t in [(205,'Bagian'),(535,'Rencana'),(755,'Tampil')]:txt(d,(x,112),t,27)
for j,(s,a,b) in enumerate([('Buka tangan',1,1),('Lambaian',2,1),('Ayunan',2,2),('Pose penutup',1,1)]):
 y=157+j*78;ln(d,[(52,y-11),(850,y-11)],'#b5c2c9',2);txt(d,(205,y+30),s,25);txt(d,(535,y+30),str(a),29);txt(d,(755,y+30),str(b),29)
save(71,im,'motif lambaian','Rencana vs tampil: open1/1; wave2/1; ayun2/2; end1/1.')
pose_rows(74,'Empat catatan pose',[('P',seq('NOU')),('Q',seq('UNO')),('R',seq('OUN')),('S',seq('NUO'))],'S','S near, up, open.')
program_grid(78,'Empat susunan acara',[('P',['P','Q','R','Tanggapan','S','Tanggapan']),('Q',['P','Q','Tanggapan','R','Q','Tanggapan']),('R',['P','Q','Tanggapan','R','S','Tanggapan']),('S',['P','Tanggapan','Q','R','S','Tanggapan'])],'R','R two groups then response, then other two groups then response.')
im,d=base(1100,75+4*185,'Dua pertunjukan dan apresiasi')
for j,(k,sq) in enumerate([('P','MTEAMTEA'),('Q','MTAEMTEA'),('R','MTEAMTAE'),('S','MTEEMTEA')]):
 y=75+j*185;card(d,25,y,1050,172,k)
 for i,a in enumerate(sq):
  x=100+970*(i+.5)/8;eventicon(d,x,y+90,a,.75)
 ln(d,[(585,y+41),(585,y+153)],'#a6bac4',3)
 txt(d,(340,y+25),'Pertunjukan 1',18);txt(d,(825,y+25),'Pertunjukan 2',18)
save(82,im,'P','P each M T E A; Q first applause before end; R second before end; S missing first applause.')
im,d=base(900,75+4*142,'Catatan arah dan pengulangan')
for j,(k,ss,counts) in enumerate([('P','RUL','221'),('Q','RUL','212'),('R','LUR','212'),('S','RLU','221')]):
 y=75+j*142;card(d,25,y,850,130,k)
 for i,(a,ct) in enumerate(zip(ss,counts)):
  x=130+i*275;dx,dy={'R':(44,0),'L':(-44,0),'U':(0,-36)}[a];arrow(d,(x-dx,y+61-dy),(x+dx,y+61+dy));txt(d,(x,y+111),ct+' kali',20)
save(90,im,'Q','Q R2 U1 L2.')
pose_rows(95,'Rencana dan empat hasil pengamatan',[('Rencana',seq('NHN','AAB')),('P',seq('NHO','AAB')),('Q',seq('NON','ABB')),('R',seq('NHN','AAB')),('S',seq('NON','AAB'))],'S','S N,O,N vs reference N,H,N; same A A B.')
assert len(rec)==23
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='64',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original fictional classroom-performance diagrams, observation cards and schedules; not real facility maps',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1500,1440),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((740,690));x=i%2*750;y=i//2*720;sheet.paste(a,(x+(750-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
