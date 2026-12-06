"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-241';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/ipas/01-keterampilan-mengamati-dan-bertanya'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'ipas3-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-ipas3-amati-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
def note(n,title,t,desc,color='white',h=510):
 im,d=base(title,h);rr(d,(135,105,965,h-65),color,22);label(d,550,(h+40)//2,t,35);save(n,im,desc)
def table(n,title,rows,desc,w=1250,z=29):
 h=155+len(rows)*85
 im,d=base(title,h,w)
 cell=(w-100)/len(rows[0])
 for r,row in enumerate(rows):
  for c,t in enumerate(row):
   x=50+c*cell;y=100+r*85
   d.rectangle((x,y,x+cell,y+85),fill=blue if r==0 else 'white',outline=ink,width=3)
   label(d,x+cell/2,y+42,t,z)
 save(n,im,desc)
im,d=base('Dua daun',460)
for x,c,t in [(320,'#569b5b','P'),(780,'#e0b644','Q')]:
 d.ellipse((x-122,108,x+122,326),fill=c,outline=ink,width=4)
 d.line((x-102,285,x+100,145),fill=ink,width=4);label(d,x,382,t,36)
save(1,im,'Two distinct green and yellow leaves labelled P and Q.')
im,d=base('Dua kancing',460)
for x,c,n in [(330,'#d0d8eb',2),(770,'#eac6a0',4)]:
 d.ellipse((x-125,115,x+125,365),fill=c,outline=ink,width=4)
 for dx,dy in ([(-31,0),(31,0)]if n==2 else [(-31,-31),(31,-31),(-31,31),(31,31)]):
  d.ellipse((x+dx-11,240+dy-11,x+dx+11,240+dy+11),fill=ink)
save(6,im,'Two buttons with 2 and 4 holes.')
im,d=base('Tiga tanaman rekaan',560)
for x,n,t in [(220,3,'A'),(550,5,'B'),(880,4,'C')]:
 d.polygon([(x-72,390),(x+72,390),(x+50,476),(x-50,476)],fill=warm,outline=ink,width=3)
 d.line((x,390,x,145),fill='#47814d',width=9)
 for j in range(n):
  y=175+j*43;dx=1 if j%2 else -1
  a=x+dx*70
  d.ellipse((min(x,a),y-20,max(x,a),y+20),fill='#68af72',outline=ink,width=2)
 label(d,x,518,t,30)
save(8,im,'A3, B5, C4 distinct model leaves.')
im,d=base('Dua balok mainan',460)
for x,c,t in [(320,blue,'A'),(780,warm,'B')]:
 d.polygon([(x-110,175),(x+90,175),(x+145,120),(x-55,120)],fill=c,outline=ink,width=4)
 d.rectangle((x-110,175,x+90,355),fill=c,outline=ink,width=4)
 d.polygon([(x+90,175),(x+145,120),(x+145,300),(x+90,355)],fill='#c4cdd1',outline=ink,width=3)
 label(d,x,403,t,32)
save(14,im,'Two similarly sized model blocks; mass not indicated.')
im,d=base('Perubahan es',470)
for x,t,k in [(320,'Awal',1),(780,'Berikutnya',.58)]:
 if k<1:d.ellipse((x-175,287,x+175,361),fill='#9fd9ed',outline=ink,width=3)
 b=105*k;d.rectangle((x-b,310-2*b,x+b,310),fill='#d2f0ff',outline=ink,width=4)
 d.polygon([(x-b,310-2*b),(x+b,310-2*b),(x+b+33*k,310-2*b-28*k),(x-b+33*k,310-2*b-28*k)],fill='white',outline=ink,width=3)
 label(d,x,414,t,30)
save(22,im,'Initial ice cube; later smaller ice with water puddle.')
table(24,'Catatan pengamatan',[('Kode','Satuan cm'),('A','8'),('B','12'),('C','10')],'Codes and cm values; no specific title revealing answer.')
def ruler(d,x,y,start,end,step=50):
 d.rectangle((x-14,y,x+(end-start)*step+14,y+108),fill=warm,outline=ink,width=3)
 for i in range(start,end+1):
  xx=x+(i-start)*step;d.line((xx,y,xx,y+38),fill=ink,width=3);label(d,xx,y+76,str(i),23)
def lineitem(n,title,start,end,a,b,kind='pen',step=55):
 w=max(1100,(end-start)*step+150);im,d=base(title,415,w);x=(w-(end-start)*step)//2;y=235
 ruler(d,x,y,start,end,step)
 xx=x+(a-start)*step;yy=x+(b-start)*step
 d.line((xx,173,yy,173),fill='#23778a',width=18)
 for pos in [xx,yy]:d.line((pos,159,pos,235),fill='#495966',width=3)
 label(d,w//2,119,{'pen':'Pensil (model)','cord':'Tali lurus','marker':'Penanda'}[kind],27)
 save(n,im,f'Ruler {start} to {end} cm; {kind} ends at {a}, {b}.')
lineitem(28,'Penggaris dan pensil',0,15,0,10)
lineitem(32,'Pengukuran tali',0,14,3,11,'cord')
im,d=base('Tiga kartu',460)
for x,t,c in [(110,'P','#e88e89'),(455,'Q','#79aed8'),(800,'R','#e88e89')]:
 d.rectangle((x,140,x+190,325),fill=c,outline=ink,width=4)
 if t=='R':d.rectangle((x+95,140,x+190,325),fill='#79aed8',outline=ink,width=3)
 label(d,x+95,376,t,32)
save(37,im,'Red P, blue Q, red and blue R.')
table(49,'Catatan dua foto',[('Foto','Kuncup','Bunga terbuka'),('1','5','2'),('2','3','4')],'5 buds and2 open; 3 buds and4 open.')
lineitem(55,'Skala yang terlihat',2,20,2,13,step=52)
lineitem(80,'Pengukuran penanda (cm)',0,17,3,15,'marker',step=51)
table(83,'Catatan benda model',[('Warna','Kasar','Halus'),('Merah','3','2'),('Biru','1','2')],'Red rough3, smooth2; blue rough1, smooth2.')
im,d=base('Tiga penanda (cm)',750,1200)
for i,(t,a,b)in enumerate([('A',1,5),('B',3,9),('C',0,8)]):
 y=172+i*190;x=220;step=88;label(d,106,y+53,t,32)
 ruler(d,x,y,0,10,step)
 d.line((x+a*step,y-38,x+b*step,y-38),fill='#23778a',width=17)
 for v in [a,b]:d.line((x+v*step,y-53,x+v*step,y),fill=ink,width=3)
save(91,im,'A ruler1–5, B3–9, C0–8 cm.')
table(98,'Waktu (detik)',[('Bahan','Uji 1','Uji 2','Uji 3'),('A','4','5','4'),('B','3','12','4'),('C','6','6','6')],'A4,5,4 B3,12,4 C6,6,6.')
assert set(map(int,cards))=={n for n in ans if '[GAMBAR:1]' in next(l for l in (H/'ipas3-01.txt').read_text().splitlines()if int(l.split('|')[0])==n)}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='241',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='241',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,5*225),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,204));x=(i%3)*400;y=(i//3)*225;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+215,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
