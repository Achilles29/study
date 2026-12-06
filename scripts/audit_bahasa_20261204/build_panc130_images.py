"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-130';assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/pendidikan-pancasila/02-aturan-bersama-dan-alasannya';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'pancasila2-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pan2-aturan-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
im,d=base(400,'Balok setelah bermain')
card(d,(70,105,690,350),blue);text(d,380,139,'Kotak balok',29)
for r in range(2):
 for c in range(4):
  x=150+c*120;y=185+r*73;d.rectangle((x,y,x+78,y+54),fill='#e4b058',outline=ink,width=3)
for i in range(3):
 x=770+i*108;y=247;d.rectangle((x,y,x+74,y+53),fill='#e4b058',outline=ink,width=3)
text(d,940,205,'Di lantai',26);save(10,im,'some blocks in storage, three on floor')
im,d=base(385,'Kartu pemeriksaan buku')
card(d,(100,105,1060,345),warm);text(d,580,155,'Tempat: rak yang sesuai',31);text(d,580,250,'Keadaan sampul: basah',31)
save(43,im,'correct shelf, wet cover')
im,d=base(420,'Tiga tahap memakai alat bersama')
for i,(lab,t)in enumerate([('Memakai','4 menit'),('Membersihkan','2 menit'),('Mengembalikan','1 menit')]):
 x=30+i*381;card(d,(x,106,x+342,345),[blue,green,warm][i]);text(d,x+171,152,lab,28);text(d,x+171,252,t,40)
text(d,580,384,'Mulai setelah mendapat izin',26);save(63,im,'sequential durations4,2,1 minutes')
im,d=base(420,'Catatan uji penyimpanan balok')
for i,(title,lines,col)in enumerate([('Sebelum','Kotak lebih tinggi\nBelum ada gambar label\n2 balok sering tertinggal',blue),('Sesudah','Kotak lebih rendah\nGambar label ditambahkan\nBalok tertinggal berkurang',green)]):
 x=30+i*580;card(d,(x,106,x+520,385),col);text(d,x+260,151,title,31);text(d,x+260,269,lines,27)
save(67,im,'both height and label changed, fewer left behind')
im,d=base(500,'Pemeriksaan alat bersama')
heads=['Hari','Isi kotak lengkap','Daftar diperbarui'];xs=[170,580,980]
for x,lab in zip(xs,heads):text(d,x,115,lab,27)
for i,(day,a,b) in enumerate([('Senin','Ya','Belum'),('Selasa','Belum','Ya'),('Rabu','Ya','Ya')]):
 y=174+i*100;card(d,(25,y,1135,y+82),blue if i%2==0 else green)
 for x,val in zip(xs,[day,a,b]):text(d,x,y+41,val,29)
save(89,im,'Mon yes no, Tue no yes, Wed yes yes')
im,d=base(430,'Dua kegiatan yang ingin diukur')
for x,lab in [(280,'Mencari alat'),(880,'Memakai alat')]:
 card(d,(x-245,100,x+245,280),blue if x==280 else green);text(d,x,185,lab,32)
d.line([(80,330),(1080,330)],fill=ink,width=4);d.line([(80,316),(80,345)],fill=ink,width=4);d.line([(1080,316),(1080,345)],fill=ink,width=4)
text(d,580,385,'Catatan lama: waktu total saja',27);save(95,im,'two consecutive stages, only combined duration known')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='130',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original cards showing task status, time and evidence.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
