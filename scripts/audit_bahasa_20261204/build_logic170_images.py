"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-170';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/logika-dan-berpikir-kritis/02-kriteria-klasifikasi';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'logika2-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-logika2-klasifikasi-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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

im,d=base(330,'Empat gambar bangun')
for i,k in enumerate('ABCD'):
 x=170+275*i;text(d,x,106,k,29)
 if k=='A':square(d,x,219,55,red)
 elif k=='B':tri(d,x,219,55,yellow)
 elif k=='C':d.line([(x-55,270),(x-55,175),(x+55,175),(x+55,237)],fill=ink,width=7)
 else:circle(d,x,219,55,azure)
save(26,im,'A square, B closed triangle, C three straight segments not closed, D circle.')
im,d=base(400,'Ukuran dan angka pada kartu')
for i,(k,large,num) in enumerate([('P',False,'3'),('Q',True,'7'),('R',False,''),('S',True,'')]):
 x=170+275*i;text(d,x,100,k,30);h=92 if large else 52
 card(d,(x-h,245-h,x+h,245+h),blue)
 if num:text(d,x,245,num,33)
save(35,im,'P small numbered, Q large numbered, R small unnumbered, S large unnumbered.')
im,d=base(410,'Dua gambar bernomor')
text(d,325,110,'P',30);text(d,835,110,'Q',30)
square(d,325,260,115,red);square(d,835,260,55,azure);text(d,325,260,'2',42,'#ffffff');text(d,835,260,'8',36,'#ffffff')
save(47,im,'Large square P number2, small Q number8.')
def venn(title):
 im,d=base(480,title)
 d.ellipse((225,118,655,443),fill=blue,outline='#437b9b',width=5)
 d.ellipse((505,118,935,443),fill=green,outline='#597f4d',width=5)
 # Restore intersection as its own distinct shaded lens and outlines.
 import math
 pts=[]
 for i in range(100):
  y=118+325*i/99;dy=(y-280.5)/162.5
  if abs(dy)<=1:
   r=215*math.sqrt(max(0,1-dy*dy));l=max(440-r,720-r);rr=min(440+r,720+r)
   if l<=rr:pts.append((l,y,rr))
 for l,y,r in pts:d.line((l,y,r,y),fill='#d7d4e9',width=4)
 d.ellipse((225,118,655,443),outline='#437b9b',width=5);d.ellipse((505,118,935,443),outline='#597f4d',width=5)
 return im,d
im,d=venn('Dua daerah kategori')
text(d,410,88,'K: Bintang',27);text(d,750,88,'L: Garis putus-putus',24);text(d,580,280,'X',46)
save(53,im,'X is in the overlap of K and L.')
im,d=base(380,'Stiker dan nomor pada kartu')
for i,(k,st,num)in enumerate([('P',1,1),('Q',1,0),('R',0,1),('S',0,0)]):
 x=40+280*i;card(d,(x,95,x+240,335),blue);text(d,x+120,130,k,30)
 if st:circle(d,x+72,215,34,yellow)
 if num:text(d,x+175,215,'4',37)
 text(d,x+120,292,('Stiker 'if st else 'Tanpa stiker')+'\n'+('Bernomor' if num else 'Tanpa nomor'),18)
save(67,im,'P sticker+number, Q sticker only, R number only, S neither, text labels.')
im,d=venn('Pengelompokan enam kartu')
text(d,380,88,'Daun',28);text(d,770,88,'Bingkai biru',28)
for x,y in [(390,230),(390,320),(580,230),(580,320),(770,270),(1080,340)]:circle(d,x,y,28,azure if x in [580,770] else yellow)
text(d,1070,392,'Luar',22)
save(73,im,'Six card symbols: leaf only2, both2, blue frame only1, outside1.')
im,d=base(475,'Tiga daftar kartu')
for i,(name,seq) in enumerate([('Bentuk','ABC'),('Warna','BCD'),('Bingkai','CDE')]):
 y=153+i*110;text(d,120,y,name,25)
 for j,k in enumerate(seq):
  x=290+j*250;card(d,(x,y-43,x+200,y+43),[blue,green,warm][i]);text(d,x+100,y,k,32)
save(94,im,'Three rows ABC,BCD,CDE; all five unique, C in all three.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='170',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='170',cards=cards),ensure_ascii=False,indent=2)+'\n')
