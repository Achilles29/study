"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-209';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-indonesia/01-menemukan-ide-pokok-teks-narasi';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'indo3-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-indo3-narasi-{n:03}-v2'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
im,d=base(660,'Kunjungan ke perpustakaan')
x=panel(d,0,'1. Kunjungan','Kelas Nita tiba di\nperpustakaan.')
d.rounded_rectangle((x-117,205,x+117,417),radius=7,fill=blue,outline=ink,width=3)
text(d,x,231,'Perpustakaan',22)
for a,c in [(x-68,green),(x,warm),(x+68,'#e9ddf1')]:person(d,a,334,c)
x=panel(d,1,'2. Penjelasan','Pustakawan\nmenjelaskan jenis buku.')
person(d,x-73,304,green);book(d,x+55,244,blue,'Cerita',126,77);book(d,x+55,355,warm,'Pengetahuan',145,78)
x=panel(d,2,'3. Pemilihan','Nita dan teman-teman\nmemilih bacaan.')
book(d,x-70,260,blue,'Hewan',125,91);book(d,x+70,260,green,'Cerita',125,91)
person(d,x-55,385,warm);person(d,x+60,385,'#e9ddf1')
save(22,im,'Class visit, librarian describes book types, pupils choose reading.')
im,d=base(660,'Cerita bergambar Naya')
x=panel(d,0,'1. Rancangan awal','Naya menggambar\nbagian tengah saja.')
card(d,(x-106,227,x+106,413),blue);text(d,x,268,'TENGAH',26);book(d,x,345,warm,'Kisah',105,75)
x=panel(d,1,'2. Masukan','Teman belum tahu\nawal dan akhir cerita.')
for k,(t,c) in enumerate([('?',warm),('Tengah',blue),('?',warm)]):
 cx=x-103+k*103;card(d,(cx-45,273,cx+45,370),c);text(d,cx,321,t,19)
x=panel(d,2,'3. Perbaikan','Naya melengkapi gambar.\nTeman memahami alur.')
for k,(t,c) in enumerate([('Awal',green),('Tengah',blue),('Akhir',warm)]):
 cx=x-103+k*103;card(d,(cx-45,273,cx+45,370),c);text(d,cx,321,t,19)
text(d,x,420,'Kini cerita lengkap',22)
save(90,im,'Middle-only, feedback about missing start/end, then complete three panel narrative.')
im,d=base(660,'Catatan buku kelas Salsa')
x=panel(d,0,'1. Dua catatan','Salsa dan temannya\nmenulis jumlah berbeda.')
for j,(lab,n) in enumerate([('Salsa',6),('Teman',7)]):
 y=260+115*j;card(d,(x-124,y-47,x+124,y+47),blue if j==0 else warm);text(d,x,y,f'{lab}: {n}',27)
x=panel(d,1,'2. Pemeriksaan','Mereka memeriksa buku.\nAda hitungan ganda.')
for j in range(6):
 xx=x-90+(j%3)*90;yy=252+(j//3)*105;book(d,xx,yy,[blue,green,warm][j%3],str(j+1),65,80)
text(d,x,425,'Buku 6 dicatat dua kali.',21)
x=panel(d,2,'3. Pembetulan','Keduanya mencatat\njumlah yang benar.')
card(d,(x-125,247,x+125,401),green);text(d,x,294,'6 buku',34);text(d,x,361,'Catatan cocok',24)
save(92,im,'First notes 6 and 7, count six books with book6 counted twice, corrected both six.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='209',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='209',cards=cards),ensure_ascii=False,indent=2)+'\n')
