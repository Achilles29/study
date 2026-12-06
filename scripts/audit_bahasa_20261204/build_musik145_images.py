"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-145';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-musik/01-pola-irama-pendek';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'musik2-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-musik2-irama-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
  y=147+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d


def grid(title,rows,labels,legend='T = tepuk    K = ketuk meja    D = diam    ? = belum diketahui'):
 n=len(rows[0]);dx=min(154,960//n);left=170
 im,d=base(152+len(rows)*115+100,title)
 for j in range(n):text(d,left+dx*j+dx//2,104,str(j+1),25)
 for i,(r,lab) in enumerate(zip(rows,labels)):
  y=140+i*115;text(d,80,y+45,lab,27)
  for j,k in enumerate(r):
   x=left+dx*j;card(d,(x+2,y,x+dx-2,y+90),{'K':blue,'T':green,'D':warm,'?':'#e5e8e9'}.get(k,'white'))
   text(d,x+dx//2,y+44,k,34)
 text(d,580,im.height-45,legend,24)
 return im,d
def duration(title,rows,labels,legend):
 n=3;im,d=base(510,title);x=230;dx=270
 for j in range(n):text(d,x+dx*j+dx//2,100,str(j+1),25)
 for i,(r,lab)in enumerate(zip(rows,labels)):
  y=147+i*138;text(d,105,y+51,lab,34);j=0
  for symbol,num in r:
   a=x+j*dx;z=a+num*dx-10;card(d,(a,y,z,y+100),green if symbol=='Tepuk'else blue)
   for k in range(1,num):d.line((a+k*dx,y+9,a+k*dx,y+91),fill='#91a7b2',width=2)
   text(d,(a+z)//2,y+48,symbol,28)
   if num>1:d.line((a+32,y+78,z-32,y+78),fill=ink,width=4)
   j+=num
 text(d,580,460,legend,24)
 return im,d
im,d=duration('Dua kartu bunyi',[[('A',1)],[('B',2)]],['A','B'],'Garis menyambung menunjukkan satu bunyi yang ditahan')
save(22,im,'A one beat B two connected')
im,d=grid('Empat hitungan',['TDKT'],['Pola'])
save(29,im,'D at hit2')
im,d=grid('Dua pola pendek',['TKDD','TDDK'],['P','Q'])
# correct Q intended D2 &4 and K3: TDKD
# reset to intended before save
im,d=grid('Dua pola pendek',['TKDD','TDKD'],['P','Q'])
save(30,im,'P adjacent D3/4, Q D2/4')
im,d=base(425,'Dua kartu irama')
for lab,x,s in [('A',40,'TDK'),('B',715,'KT')]:
 text(d,x+len(s)*125//2,112,'Kartu '+lab,30)
 for i,c in enumerate(s):
  a=x+i*125;card(d,(a,170,a+115,295),{'T':green,'D':warm,'K':blue}[c]);text(d,a+57,233,c,37)
text(d,580,365,'T = tepuk    K = ketuk meja    D = diam',26)
save(46,im,'A TDK B KT')
im,d=grid('Catatan enam hitungan',['TDKT?K'],['Pola'])
save(50,im,'missing second position repeated')
im,d=duration('Satu bunyi panjang atau dua bunyi pendek',[[('Dengung',2)],[('Dengung',1),('Dengung',1)]],['P','Q'],'Kotak terpisah = awal bunyi baru; garis = diteruskan')
save(55,im,'P long 2 vs Q two separate1')
im,d=base(400,'Dua putaran pendek')
for i,lab in enumerate(['Putaran 1','Putaran 2']):
 x=35+i*590;text(d,x+250,112,lab,31)
 for j,c in enumerate('TKT'):
  a=x+j*165;card(d,(a,165,a+155,290),green if c=='T'else blue);text(d,a+77,228,c,38)
text(d,580,355,'T = tepuk   K = ketuk meja',25)
save(64,im,'TKT then TKT')
im,d=base(445,'Dua catatan dari pola yang sama')
card(d,(40,100,1120,242),blue);text(d,190,145,'P: bunyi saja',26)
for j,c in enumerate('TKT'):
 a=410+190*j;card(d,(a,135,a+150,214),'white');text(d,a+75,174,c,31)
card(d,(40,257,1120,390),warm);text(d,220,320,'Q: letak diam',26);text(d,745,320,'Hitungan 2',36)
save(76,im,'P T K T Q rest2')
im,d=duration('Dua contoh satu putaran',[[('Dengung',2),('Tepuk',1)],[('Dengung',1),('Dengung',1),('Tepuk',1)]],['A','B'],'Kotak terpisah = awal bunyi baru; garis = diteruskan')
save(83,im,'A long2+clap B two separate1+clap')
im,d=base(440,'Rangkaian enam hitungan: dua dengung dan satu diam')
for i,(lab,t,c) in enumerate([('Dengung 1','2 atau 3 hitungan',blue),('Diam','1 hitungan',warm),('Dengung 2','2 atau 3 hitungan',blue)]):
 x=28+i*379;card(d,(x,106,x+355,350),c);text(d,x+177,160,lab,31);text(d,x+177,260,t,27)
text(d,580,400,'Kotak menunjukkan bagian, bukan skala durasi',24)
save(91,im,'unknown 2 or3 per hum, pause1 total6')
im,d=base(450,'Tiga potongan dua hitungan')
for i,(lab,s) in enumerate([('P','KT'),('Q','TD'),('R','DK')]):
 x=28+i*379;card(d,(x,100,x+355,365),blue);text(d,x+177,145,lab,33)
 for j,c in enumerate(s):
  a=x+38+j*143;card(d,(a,200,a+126,307),{'T':green,'D':warm,'K':'white'}[c]);text(d,a+63,253,c,40)
text(d,580,410,'T = tepuk   K = ketuk meja   D = diam',25)
save(100,im,'shuffled fragments KT TD DK')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='145',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original music rhythm diagrams; symbolic beat, duration, rest, repetition and fragment reconstruction. No audio implied.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
