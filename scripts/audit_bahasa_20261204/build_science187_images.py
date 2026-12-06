"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-187';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sains-olimpiade-ipa/03-bahan-campuran-dan-pemilihan-alat';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'science2-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sains2-bahan-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)


red='#c75757'; azure='#468bad'; yellow='#eaba5d';leaf='#74a76f'
def circle(d,x,y,r=46,c=azure):d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
def square(d,x,y,r=46,c=red):d.rectangle((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
def tri(d,x,y,r=46,c=yellow):d.polygon([(x,y-r),(x-r,y+r),(x+r,y+r)],fill=c,outline=ink,width=3)
def flower(d,x,y,r=45):
 for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
  a=x+dx*r*.55;b=y+dy*r*.55;circle(d,a,b,int(r*.45),yellow)
 circle(d,x,y,int(r*.29),red);d.line((x,y+r,x,y+r*2),fill=leaf,width=8)
 d.ellipse((x-45,y+r*1.4,x,y+r*1.7),fill=leaf,outline=ink,width=2)


import math
def star(d,x,y,r=42,c=yellow):
 pts=[(x+math.cos(-math.pi/2+k*math.pi/5)*(r if k%2==0 else r*.43),y+math.sin(-math.pi/2+k*math.pi/5)*(r if k%2==0 else r*.43))for k in range(10)]
 d.polygon(pts,fill=c,outline=ink,width=3)
def icon(d,x,y,k,r=38):
 if k=='L':
  d.ellipse((x-r,y-r*.55,x+r,y+r*.55),fill=leaf,outline=ink,width=3);d.line((x-r,y+r*.7,x+r,y-r*.7),fill=ink,width=3)
 elif k=='B':d.rounded_rectangle((x-r,y-r*.65,x+r,y+r*.65),radius=18,fill='#a6aeb9',outline=ink,width=3)
 elif k=='*':star(d,x,y,r)
 elif k=='O':circle(d,x,y,r,azure)
 elif k=='T':tri(d,x,y,r,red)
 else:text(d,x,y,k,30)
def strip(title,seq):
 im,d=base(335,title);w=1060/len(seq);r=int(min(39,w*.30))
 for i,k in enumerate(seq):
  cx=int(50+(i+.5)*w);text(d,cx,105,str(i+1),23)
  card(d,(int(cx-w/2+6),140,int(cx+w/2-6),270),'#d4d8db' if k=='_' else '#ffffff')
  if k!='_':icon(d,cx,204,k,r)
 return im

def table(title,headers,data):
 im,d=base(187+len(data)*95,title);xs=[int(1160*(i+.5)/len(headers))for i in range(len(headers))]
 for x,h in zip(xs,headers):text(d,x,108,h,24)
 for i,row in enumerate(data):
  y=155+i*95;card(d,(25,y,1135,y+80),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),27)
 return im








def material(d,x,y,k):
 if k=='kertas':
  d.rounded_rectangle((x-55,y-65,x+55,y+65),radius=4,fill='#fffdf0',outline=ink,width=3)
  for j in range(4):d.line((x-35,y-38+j*20,x+35,y-38+j*20),fill='#a3acb3',width=3)
 elif k=='kayu':
  d.rounded_rectangle((x-70,y-23,x+70,y+23),radius=5,fill='#c69a68',outline='#886041',width=3)
  for j in range(8):d.line((x-55+j*15,y-20,x-55+j*15,y-7),fill='#886041',width=2)
 elif k=='kain':
  d.rectangle((x-65,y-53,x+65,y+53),fill='#e3c3d1',outline=ink,width=3)
  for i in range(5):
   d.line((x-54+i*27,y-49,x-54+i*27,y+49),fill='#c68ca6',width=2)
  for i in range(4):d.line((x-61,y-39+i*25,x+61,y-39+i*25),fill='#c68ca6',width=2)
 else:
  d.rounded_rectangle((x-58,y-50,x+58,y+50),radius=8,fill='#c7e7ee',outline='#629fad',width=3)
  d.line((x-36,y+25,x+30,y-30),fill='#ffffff',width=7)
def examples(title,items):
 im,d=base(430,title);w=1060/len(items)
 for i,(lab,k,desc)in enumerate(items):
  x=int(50+(i+.5)*w);card(d,(int(x-w/2+5),92,int(x+w/2-5),390),'#ffffff');text(d,x,135,lab,29);material(d,x,233,k);text(d,x,345,desc,25)
 return im
save(9,table('Tiga kartu sifat',['Kartu','Keterangan'],[['P','Lentur'],['Q','Kaku'],['R','Bening dan kaku']]),'P only labeled flexible.')
save(13,examples('Tiga benda dan bahannya',[('A','kertas','Lembar kertas'),('B','kayu','Penggaris kayu'),('C','kain','Kain lap')]),'B wooden ruler.')
save(18,table('Dua sifat pada kartu',['Kartu','Tampilan','Kelenturan'],[['P','Bening','Lentur'],['Q','Buram','Lentur'],['R','Buram','Kaku']]),'Q opaque and flexible.')
save(32,examples('Dua kartu benda',[('A','kayu','Penggaris kayu'),('B','kain','Kain lap')]),'Two different materials.')
save(40,table('Deskripsi bahan',['Kartu','Keterangan'],[['P','Buram dan kaku'],['Q','Buram dan menyerap air'],['R','Bening dan kaku']]),'Q absorbent, R transparent.')
save(46,table('Ciri tiga contoh',['Kartu','Tampilan','Kelenturan'],[['P','Bening','Lentur'],['Q','Bening','Kaku'],['R','Buram','Lentur']]),'P/Q both clear, differ flexible.')
save(61,table('Petunjuk tiga bahan',['Kartu','Petunjuk'],[['P','Bukan kain'],['Q','Lembar plastik'],['R','Bukan kertas']]),'Each of paper plastic cloth once; P paper, Q plastic, R cloth.')
save(62,table('Empat contoh bahan',['Kartu','Tampilan','Kelenturan'],[['A','Bening','Lentur'],['B','Bening','Kaku'],['C','Buram','Lentur'],['D','Buram','Kaku']]),'Four distinct combinations.')
im,d=base(530,'Kumpulan kartu bahan')
for i,(k,n,lab)in enumerate([('kayu',4,'Kayu'),('kain',3,'Kain'),('plastik',2,'Plastik')]):
 y=120+i*132;text(d,140,y+43,lab,28)
 for j in range(n):
  x=320+j*195
  card(d,(x-83,y,x+83,y+95),blue)
  # icon badge, counts not scale
  text(d,x,y+47,lab,23)
save(73,im,'Four wood cards, three cloth, two plastic, no process.')
save(74,table('Kelompok pada tabel',['Kelompok','Kartu yang tercatat'],[['Kayu','Lembar plastik'],['Kain','Kain lap'],['Plastik','Penggaris kayu']]),'Swap misfiled cards wood/plastic.')
save(76,table('Catatan jumlah kartu',['Bahan','Jumlah'],[['Kayu','3'],['Kain','?'],['Plastik','4']]),'Total nine, cloth two.')
save(100,table('Empat kartu bahan',['Kartu','Nama jenis','Sifat'],[['P','Ada','Ada'],['Q','Ada','Belum ada'],['R','Belum ada','Ada'],['S','Ada','Ada']]),'Q missing property, R missing name.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='187',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='187',cards=cards),ensure_ascii=False,indent=2)+'\n')
