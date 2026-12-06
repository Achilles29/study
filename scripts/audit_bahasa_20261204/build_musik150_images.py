"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-150';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-musik/06-bermain-musik-berkelompok';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'musik2-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-musik2-kelompok-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
  y=150+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d







im,d=table('Dua percobaan iringan',['Latihan','Pola waktu','Lama hitungan','Dinamika iringan'],[('P','● — ● —','Sama','Sedang'),('Q','● — ● —','Sama','Pelan')],[115,390,685,990],24,26)
save(49,im,'same sound/rest and beat lengths; P medium Q soft')
im,d=table('Empat catatan latihan',['Percobaan','Masuk B','Akhir C'],[('1','Tepat','Tepat'),('2','Tidak tepat','Tepat'),('3','Tepat','Tidak tepat'),('4','Tidak tepat','Tidak tepat')],[170,565,960],26,26)
save(65,im,'2 and 3 differing predictions')
im,d=base(420,'Kartu iringan enam hitungan')
for k in range(6):text(d,315+k*138,105,str(k+1),29)
for i,(lab,active)in enumerate([('A',{1,3,5}),('B',{2,4,5})]):
 y=160+i*120;card(d,(25,y,1135,y+100),blue);text(d,135,y+50,lab,31)
 for k in range(6):
  x=315+k*138
  if k+1 in active:d.ellipse((x-23,y+27,x+23,y+73),fill='#397f6b',outline=ink,width=2)
  else:text(d,x,y+50,'—',32)
text(d,580,397,'● = bunyi; — = diam',22)
save(70,im,'A1,3,5; B2,4,5')
im,d=base(420,'Tanda khusus pada latihan kelas')
for i,(lab,left,right)in enumerate([('Bersiap',True,False),('Mulai',False,True),('Berhenti',True,True)]):
 x=25+i*380;cx=x+180;card(d,(x,95,x+350,383),blue)
 text(d,cx,137,lab,31)
 # viewed from behind so labelled left/right correspond
 d.ellipse((cx-25,175,cx+25,225),fill='#dfbe94',outline=ink,width=3)
 d.rounded_rectangle((cx-32,225,cx+32,318),radius=12,fill='#90a9b9',outline=ink,width=3)
 for sign,up in [(-1,left),(1,right)]:
  end=(cx+sign*92,178 if up else 300)
  d.line((cx+sign*30,239,*end),fill=ink,width=9)
  d.ellipse((end[0]-10,end[1]-10,end[0]+10,end[1]+10),fill='#dfbe94',outline=ink)
 text(d,cx,352,('Kiri naik' if left else 'Kiri turun')+'; '+('kanan naik' if right else 'kanan turun'),21)
save(83,im,'three local signals: left up right down ready; inverse start; both up stop')
im,d=table('Jumlah bunyi tepat dari empat target',['Percobaan','A','B','C'],[('P',4,2,3),('Q',3,3,3),('R',2,4,4),('S',4,4,1)],[180,520,780,1030],25,30)
save(87,im,'minima P2 Q3 R2 S1; Q best minimum')
im,d=table('Jumlah bunyi tepat pada dua percobaan',['Pemain','Sebelum','Sesudah'],[('Nia',2,3),('Oki',3,2),('Raka',1,3)],[200,600,980],27,30)
save(92,im,'before 2,3,1; after 3,2,3')
im,d=base(435,'Dua kode latihan')
for i,(lab,a,b)in enumerate([('P','Bersiap','Mulai'),('Q','Mulai','Bersiap')]):
 x=30+i*565;card(d,(x,98,x+535,400),blue);text(d,x+267,143,'Kelas '+lab,31)
 d.ellipse((x+45,190,x+115,260),fill=green,outline=ink,width=4)
 d.polygon([(x+80,285),(x+42,350),(x+118,350)],fill=warm,outline=ink,width=3)
 text(d,x+315,225,a,27);text(d,x+315,320,b,27)
save(94,im,'P circle ready triangle start; Q reversed')
im,d=base(350,'Jumlah bunyi seluruh pemain')
for i,n in enumerate([1,0,2,1,0,1,2,1]):
 x=42+i*138;card(d,(x,105,x+116,290),blue);text(d,x+58,137,str(i+1),27)
 text(d,x+58,220,str(n),45)
text(d,580,322,'Baris atas: hitungan; bawah: jumlah bunyi',23)
save(98,im,'1,0,2,1,0,1,2,1')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='150',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original ensemble timing, cues and observation diagrams; no audio claims.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
