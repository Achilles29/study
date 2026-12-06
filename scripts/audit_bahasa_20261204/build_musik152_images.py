"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-152';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-musik/08-menanggapi-penampilan-teman';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'musik2-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-musik2-tanggapan-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
  y=152+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d








im,d=table('Tiga sasaran pada dua latihan',['Sasaran','A','B'],[('Tepat waktu masuk','Belum','Tercapai'),('Urutan bunyi','Belum','Tercapai'),('Akhir bersama','Tercapai','Tercapai')],[295,685,990],27,26)
save(52,im,'A no,no,yes; B yes,yes,yes')
im,d=table('Catatan Nara tentang pembuka',['Penampilan','Mulai bersama'],[('A','Tercapai'),('B','Belum tercapai')],[290,865],27,29)
save(62,im,'A starts together B not; one unknown ending success in prompt')
im,d=table('Jumlah keberhasilan dari empat uji',['Cara latihan','Awal bersama','Akhir bersama'],[('Sebelum perubahan',3,3),('P',4,2),('Q',3,4),('R',2,4)],[270,665,1000],26,26)
save(67,im,'baseline 3,3; P4,2 Q3,4 R2,4')
im,d=table('Pilihan dinamika iringan',['Percobaan','Drum','Marakas'],[('Awal','Sedang','Sedang'),('1','Pelan','Sedang'),('2','Sedang','Sedang'),('3','Pelan','Pelan')],[220,600,980],26,29)
save(72,im,'drum soft marakas medium in 1; both other pairs same')
im,d=table('Jumlah keberhasilan dari enam percobaan',['Saran','Awal bersama','Akhir bersama'],[('P',4,2),('Q',3,3),('R',2,4)],[180,600,970],27,30)
save(77,im,'marginal counts only, same pair overlap unknown')
im,d=table('Pola sama, empat bunyi target',['Percobaan','Tempo','Bunyi tepat'],[('P','Sedang',3),('Q','Lambat',2)],[190,575,960],27,30)
save(79,im,'P medium 3, Q slow2, observation fictional')
im,d=base(530,'Catatan B dan pilihan tanggapan')
card(d,(25,88,1135,178),green)
text(d,580,132,'Mulai: belum   •   Urutan: tercapai   •   Diam: tercapai',26)
for i,(lab,t)in enumerate([('P','“Urutan bunyinya sudah tepat.”'),('Q','“Kalian sudah mulai bersama.”'),('R','“Coba latih masuk pada\naba-aba yang sama.”'),('S','“Coba perbaiki diam yang tadi\nbelum sesuai.”')]):
 x=30+(i%2)*565;y=205+(i//2)*145;card(d,(x,y,x+540,y+125),blue);text(d,x+58,y+64,lab,32);text(d,x+306,y+64,t,22)
save(85,im,'actual B begin not, order/rest yes; P success and R next step')
im,d=table('Catatan dua pola berbeda panjang',['Versi','Jumlah ketukan','Ketukan salah'],[('A',4,1),('B',8,2)],[180,600,965],27,30)
save(93,im,'A1/4, B2/8 same observed fraction')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='152',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original musical feedback, observation and comparison cards; no audio claims.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
