"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-140';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/pjok/04-permainan-kerja-sama';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'pjok2-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pjok2-regu-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def foot(d,x,y,t,c):
 d.rounded_rectangle((x-28,y-55,x+28,y+55),radius=22,fill=c,outline=ink,width=3);text(d,x,y,t,27)
def table(title,heads,rows,xs=None,headz=26,z=29):
 if xs is None:xs=[int(1160*(i+.5)/len(heads))for i in range(len(heads))]
 im,d=base(180+len(rows)*91,title)
 for x,t in zip(xs,heads):text(d,x,105,t,headz)
 for i,row in enumerate(rows):
  y=147+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d

im,d=table('Kegiatan para anggota',['Nama','Catatan kegiatan'],[('Nia','Memindahkan penanda'),('Beni','Mengendalikan bola'),('Cici','Hadir dan mengamati'),('Dodo','Mengoper simpai ringan')],[180,700],26,27)
save(31,im,'Cici only observes')
im,d=table('Persiapan permainan',['Regu','Alat tersedia','Aturan dipahami'],[('P','Ya','Belum dipastikan'),('Q','Ya','Ya')],[150,490,900],26,27)
save(38,im,'Q both conditions')
im,d=table('Tiga kesempatan setiap anak',['Anak','Mengirim','Menerima'],[('Uli',3,0),('Vino',2,1),('Wati',1,2)])
save(50,im,'Uli no receiving')
im,d=table('Urutan tanda pada tiga percobaan',['Percobaan','Kejadian pertama','Kejadian kedua'],[('1','Semua siap','Gerak mulai'),('2','Gerak mulai','Semua siap'),('3','Semua siap','Gerak mulai')],[160,570,960],25,26)
save(57,im,'2 starts before all ready')
im,d=table('Empat rencana persiapan',['Rencana','Urutan tahap'],[('P','Batas + alat; penjelasan; pemeriksaan bersama'),('Q','Batas + alat; pemeriksaan bersama; penjelasan'),('R','Batas; pemeriksaan bersama; penjelasan'),('S','Alat; penjelasan; batas; pemeriksaan bersama')],[108,650],25,23)
save(63,im,'Q both checks then joint review, explanation')
im,d=table('Pilihan kegiatan',['Kartu','Pengalaman utama','Akses semua'],[('P','Mengatur aba-aba','Belum'),('Q','Mengatur aba-aba','Ya'),('R','Kerja berpasangan','Ya'),('S','Kerja berpasangan','Belum')],[120,575,980],26,27)
save(67,im,'Q then R')
im,d=table('Tiga giliran operan bola lunak',['Giliran','Pengirim','Penerima'],[('1','Ayu','Beni'),('2','Cici','Ayu'),('3','Beni','?')])
save(71,im,'Cici missing receiver')
im,d=table('Durasi tugas pada bagan',['Rangkaian','Tugas pertama','Tugas kedua'],[('P','Contoh: 4','Periksa alat: 1'),('Q','Tanda: 2','Tinjau ruang: 2')],[165,550,955],26,26)
save(75,im,'P duration 4+1 Q2+2')
im,d=base(665,'Rencana dua percobaan')
for i,(lab,body)in enumerate([('P','Semua mencoba operan bergantian.\nHanya satu anak memberi tanda siap pada dua percobaan.'),('Q','Semua mencoba tanda siap.\nSatu anak hanya mengamati operan.'),('R','Semua mencoba operan dan memberi tanda siap secara bergantian.\nAlat sesuai kebutuhan; tunggu pasangan siap.'),('S','Semua mendapat dua pengalaman.\nOperan dimulai sebelum pasangan siap.')]):
 y=97+i*135;card(d,(25,y,1135,y+121),blue);text(d,88,y+60,lab,34);text(d,635,y+60,body,24)
save(82,im,'R all two experiences adjusted tools readiness')
im,d=base(410,'Pemakaian kartu menurut tahap')
for y,lab,start,end,num in [(160,'P',0,4,3),(290,'Q',2,5,4)]:
 text(d,65,y,lab,35)
 x=lambda k:180+k*176
 card(d,(x(start),y-40,x(end),y+40),blue);text(d,(x(start)+x(end))//2,y,f'{num} kartu',28)
for t in range(6):text(d,180+t*176,99,str(t),25)
save(87,im,'P stage0-4 3 cards Q2-5 4 cards')
im,d=table('Cuplikan video belajar',['Klip','Bukti yang terlihat','Durasi'],[('P','Kesiapan bersama','3'),('Q','Kesiapan, pergantian','2'),('R','Pengembalian alat','2'),('S','Pergantian, pengembalian','3')],[100,610,1050],26,25)
save(92,im,'Q plus R covers three at total4')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='140',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original PJOK cooperation diagrams; role, readiness, access, equipment, and evidence.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
