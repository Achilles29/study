"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-185';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sains-olimpiade-ipa/01-kebutuhan-dan-daur-hidup';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'science2-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sains2-daur-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
 im,d=base(185+len(data)*95,title);xs=[int(1160*(i+.5)/len(headers))for i in range(len(headers))]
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
im,d=base(480,'Dua rangkaian gambar')
for i,(lab,kinds)in enumerate([('K',['biji','berdaun']),('L',['biji','berbunga'])]):
 y=115+i*180;text(d,100,y+55,lab,34)
 for j,k in enumerate(kinds):
  xx=400+j*380;card(d,(xx-150,y-30,xx+150,y+132),blue)
  if k=='biji':seed(d,xx,y+50,36)
  else:text(d,xx,y+50,'Tumbuhan\n'+k,28)
save(15,im,'K and L separate illustrated sequences, identifier only.')
im,d=base(440,'Empat ilustrasi tumbuhan')
for i,k in enumerate(['berbunga','biji','berdaun','kecambah']):
 x=155+i*280;card(d,(x-130,100,x+130,390),'#ffffff');plant(d,x,233,k);text(d,x,355,('Tanaman '+k) if k in ['berbunga','berdaun'] else k.capitalize(),22)
save(34,im,'Scrambled static stages flowering, seed, leafy, seedling.')
save(68,table('Jumlah gambar daun',['Halaman','Versi awal','Versi baru'],[['A','2','?'],['B','4','8'],['C','1','6']]),'Total new20, A6, changes4/4/5.')
save(78,table('Ciri pada kartu tumbuhan',['Ciri terlihat','Jumlah kartu'],[['Akar','5'],['Daun','4'],['Akar dan daun','3']]),'Eight total, union six.')
save(87,table('Tiga daftar daur',['Daftar','Ciri khas'],[['A','Memiliki tahap pupa'],['B','Memiliki tahap berudu'],['C','Anak mirip bentuk dewasa']]),'A butterfly, B frog, C chicken; three distinct given.')
save(94,table('Dua rangkaian daur',['Hewan','Urutan tahap'],[['Kupu-kupu','Telur — X — Pupa\n— Dewasa'],['Katak','Telur — Y — Katak muda\n— Dewasa']]),'X ulat; Y berudu. Simplified stages.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='185',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='185',cards=cards),ensure_ascii=False,indent=2)+'\n')
