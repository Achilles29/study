"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-135';assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/pendidikan-pancasila/07-musyawarah-dan-keputusan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'pancasila2-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pan2-musyawarah-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
im,d=base(490,'Pilihan kegiatan')
for x,t in [(100,'Kode'),(360,'Jenis'),(650,'Durasi'),(969,'Suasana')]:text(d,x,105,t,26)
for i,row in enumerate([('P','Cerita','4 menit','Tenang'),('R','Cerita','6 menit','Tenang'),('Q','Gambar','5 menit','Tenang'),('S','Gambar','3 menit','Bersuara keras')]):
 y=148+i*79;card(d,(25,y,1135,y+70),blue)
 for x,t in zip([100,360,650,969],row):text(d,x,y+35,t,27)
save(62,im,'P4 quiet story R6 quiet story Q5 quiet drawing S3 noisy drawing')
im,d=base(500,'Hal yang dapat dijelaskan anggota')
for i,(lab,body)in enumerate([('Nara','Tulisan, suara'),('Beni','Ruang, durasi'),('Rani','Suara, ruang, izin bahan'),('Tono','Tulisan, durasi')]):
 y=95+i*95;card(d,(65,y,1095,y+82),blue);text(d,225,y+41,lab,31);text(d,665,y+41,body,30)
save(69,im,'Nara writing/sound; Beni space/time; Rani sound/space/permission; Tono writing/time')
im,d=base(410,'Urutan kegiatan yang disukai')
for x,t in [(145,'Nama'),(425,'Pertama'),(720,'Kedua'),(1000,'Ketiga')]:text(d,x,105,t,27)
for i,row in enumerate([('Ayu','P','Q','R'),('Beni','Q','R','P'),('Cici','R','P','Q')]):
 y=151+i*80;card(d,(25,y,1135,y+72),blue)
 for x,t in zip([145,425,720,1000],row):text(d,x,y+36,t,31)
save(74,im,'Ayu PQR Beni QRP Cici RPQ')
im,d=base(390,'Pilihan perubahan kegiatan')
for i,(lab,c,t)in enumerate([('A','Tambah 2 kupon','Kurangi 3 menit'),('B','Tambah 1 kupon','Kurangi 2 menit'),('C','Tambah 1 kupon','Kurangi 1 menit')]):
 x=20+i*385;card(d,(x,100,x+365,350),blue);text(d,x+182,148,lab,36);text(d,x+182,224,c,26);text(d,x+182,290,t,26)
save(75,im,'A+2/-3 B+1/-2 C+1/-1')
im,d=base(415,'Catatan persetujuan tiga anak')
for x,t in [(190,'Nama'),(580,'Kegiatan'),(970,'Durasi')]:text(d,x,105,t,28)
for i,row in enumerate([('Ayu','P','8 menit'),('Banu','P','6 menit'),('Cici','Q','8 menit')]):
 y=151+i*80;card(d,(25,y,1135,y+72),blue)
 for x,t in zip([190,580,970],row):text(d,x,y+36,t,31)
save(79,im,'Ayu P8 Banu P6 Cici Q8')
im,d=base(410,'Dua versi kegiatan membaca')
for i,(lab,body)in enumerate([('Versi 1','Di dalam\nBuku pribadi\n8 menit'),('Versi 2','Di luar\nBuku bersama\n8 menit')]):
 x=50+i*580;card(d,(x,100,x+480,370),blue);text(d,x+240,146,lab,32);text(d,x+240,263,body,31)
save(97,im,'V1 indoor private8; V2 outdoor shared8')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='135',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original cards showing task status, time and evidence.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
