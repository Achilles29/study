"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-186';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sains-olimpiade-ipa/02-hubungan-sederhana-dalam-habitat';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'science2-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sains2-habitat-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
 im,d=base(186+len(data)*95,title);xs=[int(1160*(i+.5)/len(headers))for i in range(len(headers))]
 for x,h in zip(xs,headers):text(d,x,108,h,24)
 for i,row in enumerate(data):
  y=155+i*95;card(d,(25,y,1135,y+80),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),27)
 return im







def seed(d,x,y,r=34):
 d.ellipse((x-r,y-r*.68,x+r,y+r*.68),fill='#d8ac70',outline='#765a3c',width=3);d.arc((x-r*.4,y-r*.5,x+r*.25,y+r*.45),40,240,fill='#765a3c',width=3)
def plant(d,x,y,k,scale=1):
 # stylized printed plant stages, not horticultural instructions
 c='#52894c'
 if k=='biji':seed(d,x,y,45);return
 if k=='kecambah':
  seed(d,x,y,28);d.line((x,y+19,x+4,y+62,x-14,y+84),fill='#886a44',width=5);d.line((x,y-8,x,y-54),fill=c,width=7);d.ellipse((x-35,y-65,x,y-40),fill='#90bc70',outline=c,width=2);return
 d.line((x,y+66,x,y-65),fill=c,width=8)
 for dx,dy in [(-1,0),(1,-30),(-1,-55)]:
  a=x+dx*52; b=y+dy;d.ellipse((min(x,a)-8,b-16,max(x,a)+8,b+16),fill='#8db66c',outline=c,width=2)
 d.line((x,y+66,x-25,y+90),fill='#876749',width=3);d.line((x,y+66,x+20,y+90),fill='#876749',width=3)
 if k=='berbunga':
  for dx,dy in [(-1,0),(1,0),(0,-1),(0,1)]:circle(d,x+dx*24,y-80+dy*24,15,yellow)
  circle(d,x,y-80,14,red)

def bird(d,x,y,r=45):
 d.ellipse((x-r,y-r*.37,x+r*.8,y+r*.64),fill='#79a4bf',outline=ink,width=3)
 circle(d,x+r*.52,y-r*.35,int(r*.45),'#79a4bf');d.polygon([(x+r*.85,y-r*.35),(x+r*1.3,y-r*.2),(x+r*.85,y-r*.05)],fill=yellow,outline=ink)
 d.ellipse((x-r*.5,y-r*.12,x+r*.3,y+r*.42),fill='#c3dce8',outline=ink,width=2)
 d.polygon([(x-r*.85,y),(x-r*1.45,y-r*.4),(x-r*1.3,y+r*.18)],fill='#79a4bf',outline=ink)
 d.ellipse((x+r*.59,y-r*.47,x+r*.72,y-r*.34),fill=ink)
def grasshopper(d,x,y,r=42):
 d.ellipse((x-r,y-r*.35,x+r*.6,y+r*.3),fill='#8eb76e',outline=ink,width=3)
 circle(d,x+r*.6,y-r*.2,int(r*.33),'#91bd71')
 d.line((x-r*.2,y+5,x-r*.6,y+r*.7,x+r*.24,y+r*.72),fill='#4f754a',width=5)
 d.line((x+r*.6,y-r*.42,x+r*.9,y-r*.95),fill=ink,width=3)
 d.line((x+r*.73,y-r*.4,x+r*1.05,y-r*.8),fill=ink,width=3)
 d.ellipse((x+r*.62,y-r*.32,x+r*.76,y-r*.18),fill=ink)
im,d=base(400,'Empat unsur habitat')
for i,k in enumerate(['Matahari','Tumbuhan','Burung','Batu']):
 x=155+i*280;card(d,(x-130,95,x+130,370),'#ffffff');text(d,x,330,k,25)
 if i==0:
  circle(d,x,200,48,yellow)
  for j in range(8):
   a=j*math.pi/4;d.line((x+math.cos(a)*62,200+math.sin(a)*62,x+math.cos(a)*80,200+math.sin(a)*80),fill='#eaba5d',width=6)
 elif i==1:plant(d,x,220,'berdaun')
 elif i==2:bird(d,x,210,54)
 else:d.polygon([(x-70,245),(x-58,190),(x-15,170),(x+40,185),(x+67,241)],fill='#aaaeb6',outline=ink,width=3)
save(13,im,'Sun, plant, bird, stone; sun light source.')
im,d=base(340,'Kartu gambar hewan')
for i,k in enumerate(['burung','burung','belalang','belalang','belalang']):
 x=132+i*224;card(d,(x-95,100,x+95,285),'#ffffff')
 if k=='burung':bird(d,x,184,40)
 else:grasshopper(d,x,184,43)
save(26,im,'Two bird cards, three grasshopper cards, total five.')
save(63,table('Isi kartu habitat',['Kartu','Isi'],[['A','Tumbuhan dan burung'],['B','Air dan batu'],['C','Daun sebagai makanan ulat']]),'A living, B nonliving, C relationship.')
save(89,table('Catatan isi habitat',['Kartu','Air','Perlindungan'],[['P','Ada','Tidak ada'],['Q','Belum diketahui','Ada'],['R','Ada','Ada']]),'R both, P no, Q unknown water.')
save(90,table('Ciri tiga ilustrasi',['Kartu','Ciri pada gambar'],[['X','Bulu dan sayap'],['Y','Sisik dan sirip'],['Z','Kulit licin dan kaki']]),'Bird/fish/frog examples.')
save(94,table('Gambar dan label',['Jenis','Jumlah gambar','Label tersedia'],[['Hewan','5','4'],['Tumbuhan','2','3']]),'Need one animal label.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='186',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='186',cards=cards),ensure_ascii=False,indent=2)+'\n')
