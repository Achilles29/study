"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-134';assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/pendidikan-pancasila/06-gotong-royong-di-lingkungan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'pancasila2-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pan2-gotong-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
im,d=base(385,'Pot yang perlu diperiksa')
for i in range(4):
 x=50+i*280;d.polygon([(x+4,165),(x+204,165),(x+176,305),(x+32,305)],fill='#d9ac76',outline=ink,width=3);d.ellipse((x+4,137,x+204,190),fill='#916846',outline=ink,width=3);text(d,x+104,340,f'P{i+1}',32)
save(64,im,'four pots P1–P4')
im,d=base(455,'Pilihan perbaikan petunjuk')
for i,(lab,body)in enumerate([('A','Petunjuk terbaca\nMeja tidak dapat\ndigunakan'),('B','Petunjuk terbaca\nMeja siap digunakan\nPerlu pendamping; ia\ntersedia sebelum akhir'),('C','Hapus catatan\nPetunjuk tetap\nsulit dibaca')]):
 x=20+i*385;card(d,(x,100,x+365,420),blue);text(d,x+182,141,lab,36);text(d,x+182,280,body,23)
save(76,im,'A readable but unusable table; B readable usable adult available before end; C deletes record only')
im,d=base(465,'Dua percobaan petunjuk')
for i,(lab,body)in enumerate([('Percobaan 1','Tempat tinggi\nHuruf kecil\nSulit dibaca'),('Percobaan 2','Tempat rendah\nHuruf besar\nLebih mudah dibaca')]):
 x=45+i*580;card(d,(x,100,x+490,420),blue);text(d,x+245,145,lab,30);text(d,x+245,287,body,31)
save(87,im,'height and print size changed together')
im,d=base(528,'Pilihan bidang pada papan pameran')
for i,(lab,body)in enumerate([('P','1 atau 2'),('Q','2 saja'),('R','1 atau 4'),('S','3 atau 4')]):
 y=101+i*96;card(d,(85,y,1075,y+82),blue);text(d,220,y+41,lab,31);text(d,650,y+41,body,30)
save(92,im,'P1/2 Q2 R1/4 S3/4')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='134',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original cards showing task status, time and evidence.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
