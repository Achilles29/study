"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-148';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-musik/04-lagu-daerah-anak';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'musik2-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-musik2-lagu-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
  y=148+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d





def choices_art(title,items):
 im,d=base(520,title)
 for i,(lab,t,kind) in enumerate(items):
  x=25+i*284;card(d,(x,100,x+265,465),blue);text(d,x+132,140,lab,34)
  if kind=='banana':
   d.rectangle((x+38,255,x+227,306),fill='#b49a69',outline=ink,width=3)
   for j in range(4):
    cx=x+69+j*43;d.ellipse((cx-16,215,cx+16,268),fill='#edc75e',outline='#9c7d2f',width=2)
   d.ellipse((x+178,166,x+224,212),fill='#efc850',outline=ink)
  elif kind=='book':
   d.rounded_rectangle((x+55,192,x+205,310),radius=8,fill='#7fa9bd',outline=ink,width=3);d.line((x+130,192,x+130,310),fill=ink,width=2)
  elif kind=='boat':
   d.polygon([(x+48,267),(x+215,267),(x+180,310),(x+83,310)],fill='#b3925f',outline=ink);d.line((x+131,173,x+131,267),fill=ink,width=6)
   d.polygon([(x+137,179),(x+137,250),(x+205,250)],fill='#f2ede0',outline=ink)
   for j in range(3):d.line((x+45,331+j*9,x+219,331+j*9),fill='#76afc5',width=3)
  elif kind=='goat':
   d.ellipse((x+52,224,x+180,295),fill='#f0eadc',outline=ink,width=3);d.ellipse((x+163,202,x+218,260),fill='#f0eadc',outline=ink,width=3)
   for cx in (x+77,x+150):d.line((cx,285,cx,332),fill=ink,width=8)
   d.polygon([(x+180,207),(x+171,179),(x+201,202)],fill='#c4af88',outline=ink);d.polygon([(x+195,208),(x+224,195),(x+213,224)],fill='#c4af88',outline=ink)
   d.ellipse((x+200,219,x+207,226),fill=ink);d.line((x+55,247,x+36,221),fill=ink,width=5)
  else:
   d.line((x+130,235,x+130,332),fill='#397f6b',width=7)
   for dx,dy in [(0,-30),(30,0),(0,30),(-30,0)]:
    d.ellipse((x+130+dx-24,235+dy-24,x+130+dx+24,235+dy+24),fill='#d894a2',outline=ink,width=2)
   d.ellipse((x+116,221,x+144,249),fill='#edc661',outline=ink)
  text(d,x+132,420,t,23)
 return im,d
im,d=choices_art('Empat ilustrasi pengantar',[('A','Buku di rak','book'),('B','Pisang dijemur','banana'),('C','Perahu','boat'),('D','Anak kambing','goat')])
save(5,im,'B illustrative sun-dried bananas')
im,d=table('Dua kartu dari daftar lagu sekolah',['Judul','Daerah tercantum'],[('Bungong Jeumpa','Aceh'),('Tokecang','Jawa Barat')],[310,880],26,28)
save(17,im,'official table matches Aceh Bungong Jeumpa; Tokecang West Java')
im,d=table('Tiga keterangan tentang lagu',['Nomor','Keterangan'],[('1','Tokecang'),('2','Jawa Barat'),('3','Mulai bersama guru')],[140,690],26,29)
save(19,im,'2 region')
im,d=choices_art('Empat pilihan gambar sampul',[('A','Pisang','banana'),('B','Bunga','flower'),('C','Anak kambing','goat'),('D','Perahu','boat')])
save(21,im,'C goat matches title only')
im,d=table('Tiga lagu dalam daftar sekolah',['Judul','Daerah tercantum'],[('Ayam Den Lapeh','Sumatra Barat'),('Soleram','Riau'),('Bungong Jeumpa','Aceh')],[310,880],26,28)
save(31,im,'Sumbar Ayam Den Lapeh Riau Soleram Aceh Bungong Jeumpa')
im,d=table('Identitas lagu dan penyajinya',['Jenis informasi','Isi catatan'],[('Judul lagu','Bungong Jeumpa'),('Daerah pada daftar','Aceh'),('Penyaji','Nara'),('Tempat tinggal penyaji','Maluku')],[310,880],25,27)
save(37,im,'Aceh song, Nara Maluku')
im,d=table('Keterangan yang sudah diperiksa',['Jenis','Informasi'],[('Judul','Anak Kambing Saya'),('Daerah','Nusa Tenggara Timur (NTT)'),('Penyaji latihan','Dika')],[250,800],26,27)
save(41,im,'correct three fields')
im,d=table('Tiga catatan yang berbeda sumber',['Sumber','Keterangan'],[('Buku daftar lagu','Burung Kakatua — Maluku'),('Kartu penyaji','Tinggal di Nusa Tenggara Timur'),('Catatan rekaman','Latihan di Riau')],[285,840],25,25)
save(63,im,'three distinct fields Maluku song NTT home Riau location')
im,d=base(430,'Dua pilihan kegiatan')
for i,(lab,body)in enumerate([('P','Tokecang\nAmpar-Ampar Pisang'),('Q','Ampar-Ampar Pisang\nAnak Kambing Saya')]):
 x=40+i*575;card(d,(x,100,x+510,380),blue);text(d,x+255,145,'Pilihan '+lab,33);text(d,x+255,268,body,29)
save(66,im,'P T/A, Q A/N')
im,d=table('Kebutuhan belajar kelompok',['Lagu','Sudah tersedia','Masih diperlukan'],[('Tokecang','Judul dan daerah','Contoh nyanyian'),('Soleram','Contoh nyanyian','Arti satu kata')],[180,565,965],25,23)
save(75,im,'Tokecang sound Soleram meaning')
im,d=table('Empat kartu pengantar',['Judul','Keterangan sumber'],[('Cublak-cublak Suweng','Nyanyian dalam dolanan menebak'),('Tokecang','Nyanyian permainan anak Sunda'),('Ampar-Ampar Pisang','Konteks menjemur pisang pada buku'),('Anak Kambing Saya','Daftar lagu Nusa Tenggara Timur')],[260,835],25,23)
save(80,im,'Cublak game and Ampar drying context; alternatives clearly differ')
im,d=table('Tiga kartu pada catatan kelompok',['Nomor','Judul','Daerah'],[('1','Tokecang','Jawa Barat'),('2','Ampar-Ampar Pisang','Kalimantan Selatan'),('3','Anak Kambing Saya','NTT')],[105,570,960],25,24)
save(95,im,'labels original three cards, Q reverse T,N,A')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='148',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original song context illustrations and metadata cards, no lyrics/notational excerpts.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
