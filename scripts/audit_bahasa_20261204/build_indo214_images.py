"""Original experience storyboards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-214';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-indonesia/06-menyusun-cerita-pengalaman-runtut';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'indo3-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-indo3-pengalaman-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)












def panel(d,i,title,lines):
 x=210+370*i
 card(d,(x-169,104,x+169,620),'white')
 text(d,x,146,title,26)
 text(d,x,529,lines,20)
 return x
def book(d,x,y,color,label,w=128,h=91):
 d.rounded_rectangle((x-w//2,y-h//2,x+w//2,y+h//2),radius=7,fill=color,outline=ink,width=3)
 d.line((x-w//2+15,y-h//2+4,x-w//2+15,y+h//2-4),fill=ink,width=3)
 text(d,x+6,y,label,15 if len(label)>9 else 18)
def person(d,x,y,c):
 d.ellipse((x-23,y-62,x+23,y-16),fill='#f2c6a8',outline=ink,width=2)
 d.rounded_rectangle((x-35,y-10,x+35,y+70),radius=14,fill=c,outline=ink,width=2)

im,d=base(660,'Tiga peristiwa Rani')
x=panel(d,0,'1.','Rani memilih\nselembar kertas.')
for i,c in enumerate([warm,blue,green]):
 card(d,(x-95+25*i,224+45*i,x+83+18*i,356+45*i),c)
x=panel(d,1,'2.','Rani menuliskan\njudul pada kartu.')
card(d,(x-110,228,x+110,424),warm)
text(d,x,273,'KARTU',23);d.line((x-74,311,x+74,311),fill=ink,width=3)
d.line((x+108,335,x+40,292),fill='#c08a50',width=16)
x=panel(d,2,'3.','Rani menghias\nsisi kartu.')
card(d,(x-113,228,x+113,424),warm);text(d,x,268,'KARTU',23)
for a in [-85,85]:
 for b in [-35,35]:
  d.ellipse((x+a-14,337+b-14,x+a+14,337+b+14),fill='#8ab4d7',outline=ink,width=2)
save(10,im,'Rani chooses a paper, writes the card title, decorates edges.')
im,d=base(660,'Perbaikan poster kelompok Lila')
x=panel(d,0,'1. Uji awal','Judul dan isi\nsulit terbaca.')
card(d,(x-130,223,x+130,432),warm);text(d,x,259,'PAMERAN',14)
for y in range(300,395,17):d.line((x-81,y,x+81,y),fill='#73818d',width=2)
x=panel(d,1,'2. Perbaikan','Ukuran judul\ndiperbesar.')
card(d,(x-130,223,x+130,432),warm);text(d,x,269,'PAMERAN',35)
for y in range(300,395,17):d.line((x-81,y,x+81,y),fill='#73818d',width=2)
x=panel(d,2,'3. Uji ulang','Judul terbaca,\nisi masih kecil.')
card(d,(x-130,223,x+130,432),warm);text(d,x,269,'PAMERAN',35)
for y in range(300,395,17):d.line((x-81,y,x+81,y),fill='#73818d',width=2)
save(74,im,'Both title and small body hard to read; only title enlarged, now title readable but body still small.')
im,d=base(745,'Lima catatan kartu judul')
for i,(title,lines,color) in enumerate([('1. Masalah','Kartu judul\ntidak ada di map.',blue),('2. Sebelumnya','Kartu sempat\ndiletakkan di meja.',warm),('3. Mencari','Kami memeriksa meja\ndan kotak kartu.',green),('4. Ditemukan','Kartu terselip\ndi dalam kotak.',blue),('5. Harapan','Semoga kartu\nbelum terbawa.',warm)]):
 if i<3:x=210+370*i;y=100
 else:x=395+370*(i-3);y=420
 card(d,(x-164,y,x+164,y+287),color);text(d,x,y+42,title,26)
 if i==0:text(d,x,y+122,'?',60)
 elif i==1:card(d,(x-89,y+86,x+89,y+156),'white');text(d,x,y+122,'JUDUL',22)
 elif i==2:d.ellipse((x-55,y+78,x+35,y+168),outline=ink,width=7);d.line((x+16,y+151,x+63,y+190),fill=ink,width=7)
 elif i==3:card(d,(x-95,y+88,x+95,y+172),'white');text(d,x,y+129,'JUDUL',23)
 else:text(d,x,y+127,'...',45)
 text(d,x,y+235,lines,21)
save(83,im,'Problem missing title card; earlier on table; searching table/box; discovered in box; hope not taken. Only 1,3,4 problem-search-result.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='214',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='214',cards=cards),ensure_ascii=False,indent=2)+'\n')
