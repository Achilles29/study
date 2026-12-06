"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-164';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-tari/04-motif-tari-daerah';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'tari2-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-tari2-daerah-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def foot(d,x,y,t,c):
 d.rounded_rectangle((x-28,y-55,x+28,y+55),radius=22,fill=c,outline=ink,width=3);text(d,x,y,t,27)
def table(title,heads,rows,xs=None,headz=26,z=29):
 if xs is None:xs=[int(1160*(i+.5)/len(heads))for i in range(len(heads))]
 im,d=base(180+len(rows)*91,title)
 for x,t in zip(xs,heads):text(d,x,105,t,headz)
 for i,row in enumerate(rows):
  y=164+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d














import math,itertools as it
red='#c85151';yellow='#eac763';orange='#ed9e57';bcolor='#367ca6';leaf='#77ac71';greenline='#477348';pink='#d99ab3'
def leaficon(d,x,y,r=36):
 pts=[(x,y-r),(x+r*.65,y-r*.25),(x+r*.6,y+r*.25),(x,y+r*.85),(x-r*.6,y+r*.25),(x-r*.65,y-r*.25)]
 d.polygon(pts,fill=leaf,outline=greenline,width=3)
 d.line((x,y-r*.8,x,y+r*1.1),fill=greenline,width=3)
 for k in [-.25,.15]:d.line((x-r*.48,y+r*k,x,y+r*(k+.23),x+r*.48,y+r*k),fill=greenline,width=2)
def flower(d,x,y,r=35,c=orange):
 for dx,dy in [(0,-1),(1,0),(0,1),(-1,0)]:
  cx=x+dx*r*.55;cy=y+dy*r*.55
  d.ellipse((cx-r*.45,cy-r*.45,cx+r*.45,cy+r*.45),fill=c,outline=ink,width=2)
 d.ellipse((x-r*.25,y-r*.25,x+r*.25,y+r*.25),fill=yellow,outline=ink,width=2)
def symbol(d,x,y,s,r=36):
 if s=='D':leaficon(d,x,y,r)
 elif s=='F':flower(d,x,y,r)
 elif s=='T':d.ellipse((x-r*.33,y-r*.33,x+r*.33,y+r*.33),fill=bcolor,outline=ink,width=2)
 elif s=='C':
  d.ellipse((x-r,y-r,x+r,y+r),fill='#efd7a8',outline=ink,width=2)
  pts=[]
  for k in range(100):
   a=.15*k;t=r*.80*k/100;pts.append((x+t*math.cos(a),y+t*math.sin(a)))
  d.line(pts,fill='#826448',width=3)
 elif s=='W':
  pts=[(x-r+2*r*i/80,y+r*.38*math.sin(4*math.pi*i/80))for i in range(81)]
  d.line(pts,fill=bcolor,width=5)
 elif s=='?':text(d,x,y,'?',35)
def bands(title,rows,cols,rs=None):
 im,d=base(125+len(rows)*110,title)
 w=890/cols
 for i,(lab,seq)in enumerate(rows):
  y=90+i*110;card(d,(25,y,1135,y+100),blue);text(d,95,y+50,lab,28)
  for k,s in enumerate(seq):
   x=210+w*(k+.5)
   symbol(d,x,y+52,s,min(35,w*.34) if rs is None else rs)
 return im,d
def single(title,seq):
 im,d=base(350,title);w=1085/len(seq)
 for i,s in enumerate(seq):
  x=35+i*w;cx=x+w/2;card(d,(x,110,x+w-12,310),blue);text(d,cx,147,str(i+1),27);symbol(d,cx,237,s,min(44,w*.34))
 return im,d

def pose(d,x,y,kind,r=44):
 d.ellipse((x-10,y-r*.9-10,x+10,y-r*.9+10),fill='#f2dbb9',outline=ink,width=2)
 d.line((x,y-r*.9+10,x,y+r*.28),fill=ink,width=4)
 d.line((x-r*.55,y+r*.95,x,y+r*.28,x+r*.55,y+r*.95),fill=ink,width=4)
 if kind=='Buka':d.line((x-r*.95,y-r*.35,x,y-r*.24,x+r*.95,y-r*.35),fill=bcolor,width=5)
 elif kind=='Ayun':d.line((x-r*.9,y+r*.05,x,y-r*.24,x+r*.9,y-r*.7),fill=bcolor,width=5)
 else:
  d.line((x-r*.68,y+r*.22,x,y-r*.22,x+r*.68,y+r*.22),fill=bcolor,width=5)
  d.arc((x-30,y-r*.9-27,x+30,y-r*.9+27),185,355,fill=orange,width=4)
def pose_strip(title,rows,cols):
 im,d=base(125+len(rows)*175,title);w=900/cols
 for row,(lab,seq)in enumerate(rows):
  y=90+row*175;text(d,90,y+70,lab,23)
  for i,k in enumerate(seq):
   x=195+i*w;cx=x+w/2;card(d,(x+3,y,x+w-6,y+152),'white')
   if k:
    pose(d,cx,y+64,k,min(42,w*.35));text(d,cx,y+128,k,18 if w<140 else 25)
   else:text(d,cx,y+76,'?',31)
 return im,d
im,d=pose_strip('Motif kelas dan tempat ulangannya',[('Awal',['Buka','Ayun','Menoleh']),('Ulang',['','',''])],3)
save(9,im,'Original class motif Buka Ayun Menoleh, repeat blank; not named choreography.')
im,d=pose_strip('Empat kemunculan gerak rekaan',[('Motif',['Buka','Buka','Ayun','Ayun'])],4)
save(23,im,'Two Buka, two Ayun.')
im,d=pose_strip('Motif tiga kotak untuk diulang',[('Awal',['Ayun','Ayun','Menoleh']),('Ulang 2',['','','']),('Ulang 3',['','',''])],3)
save(33,im,'Three groups of3, first Ayun Ayun Menoleh; later blank.')
im,d=table('Draf label yang perlu diperiksa',['Nama tari','Daerah pada draf'],[['Piring','Jawa Barat'],['Merak','Sumatera Barat'],['Gantar','Kalimantan Timur']],xs=[245,805],headz=27,z=30)
save(44,im,'Draft error intentional: first two region labels swapped, third correct.')
im,d=base(390,'Delapan kotak motif latihan')
for i,k in enumerate(['A','A','B','B','?','?','D','D']):
 x=35+i*137;card(d,(x,135,x+122,310),blue if k!='?'else 'white');text(d,x+61,172,str(i+1),23);text(d,x+61,243,k,46)
save(57,im,'A A B B ? ? D D.')
im,d=base(575,'Empat garis notasi pada acuan yang sama')
w=111;x0=216
for k in range(8):text(d,x0+w*(k+.5),90,str(k+1),24)
for i,(lab,a,b,col)in enumerate([('A',1,4,orange),('B',3,6,bcolor),('C',5,8,leaf),('D',4,5,pink)]):
 y=122+i*104;text(d,100,y+40,lab,28)
 for j in range(8):
  x=x0+j*w;card(d,(x+4,y,x+w-5,y+80),col if a<=j+1<=b else 'white')
  if a<=j+1<=b:text(d,x+w/2,y+40,lab,26,'white'if lab=='B'else ink)
save(68,im,'A1–4 B3–6 C5–8 D4–5; max3 overlapping notational bars.')
im,d=table('Poster awal sebelum pertukaran',['Judul tari','Asal daerah'],[['Piring','Sumatera Barat'],['Merak','Jawa Barat'],['Gantar','Kalimantan Timur']],xs=[250,795],headz=28,z=31)
save(74,im,'Correct original title/region pairs before swap instructions.')
im,d=table('Pilihan durasi contoh rekaan',['Nama tari','Pilihan pertama','Pilihan kedua'],[['Piring','P1: 3 hitungan','P2: 4 hitungan'],['Merak','M1: 2 hitungan','M2: 4 hitungan'],['Gantar','G1: 3 hitungan','G2: 5 hitungan']],xs=[180,555,935],headz=25,z=26)
save(94,im,'P1=3 P2=4 M1=2 M2=4 G1=3 G2=5; fictional durations.')
im,d=table('Catatan sementara sebelum diperiksa',['Cuplikan','Judul sementara','Catatan asal'],[['X','Gantar','Jawa Barat'],['Y','Merak','Sumatera Barat'],['Z','Piring','Kalimantan Timur']],xs=[125,470,890],headz=26,z=29)
save(100,im,'Temporary title assignments XG,YM,ZP with regions X West Java,Y West Sumatra,Z East Kalimantan.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='164',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original symbolic motif and culture information cards. No traditional choreography, costumes, or real performers copied.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
