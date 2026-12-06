"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-149';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-musik/05-alat-musik-sederhana';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'musik2-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-musik2-alat-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
  y=149+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d






im,d=base(460,'Empat kartu teknik bermain')
for i,(lab,caption) in enumerate([('P','Tiup'),('Q','Petik'),('R','Goyang'),('S','Pukul')]):
 x=25+i*284;card(d,(x,100,x+265,420),blue);text(d,x+132,140,lab,33)
 cx=x+132
 if lab=='P':
  d.rounded_rectangle((cx-24,205,cx+86,235),radius=10,fill='#d3b583',outline=ink,width=3)
  for off in [15,40,65]:d.ellipse((cx+off,215,cx+off+6,221),fill=ink)
  d.line((cx-100,220,cx-36,220),fill='#397f6b',width=7);d.polygon([(cx-36,220),(cx-56,205),(cx-56,235)],fill='#397f6b')
 elif lab=='Q':
  d.rectangle((cx-75,192,cx+75,292),fill='#e7cfa2',outline=ink,width=3)
  for y in [209,228,247,266]:d.line((cx-65,y,cx+65,y),fill=ink,width=3)
  d.line((cx+3,230,cx+26,245,cx+52,230),fill='#397f6b',width=5)
 elif lab=='R':
  d.ellipse((cx-45,184,cx+45,277),fill='#edc67e',outline=ink,width=3);d.rounded_rectangle((cx-10,270,cx+10,330),radius=5,fill='#ad8256',outline=ink,width=3)
  for xx in [cx-95,cx+95]:d.arc((xx-22,188,xx+22,277),-90,90 if xx<cx else 125,fill='#397f6b',width=5)
 else:
  d.ellipse((cx-77,245,cx+77,320),fill='#d0a377',outline=ink,width=3);d.ellipse((cx-77,224,cx+77,298),fill=warm,outline=ink,width=3)
  d.line((cx+24,185,cx-4,254),fill='#397f6b',width=8)
 text(d,cx,381,caption,28)
save(23,im,'P tiup; Q petik; R goyang; S pukul')
def timeline(title,rows,n=4):
 im,d=base(440,title)
 for k in range(n):text(d,425+k*180,108,str(k+1),31)
 for i,(label,active) in enumerate(rows):
  y=170+i*120;card(d,(25,y,1135,y+100),blue);text(d,205,y+50,label,28)
  for k in range(n):
   cx=425+k*180
   if k+1 in active:d.ellipse((cx-22,y+28,cx+22,y+72),fill='#397f6b',outline=ink,width=2)
   else:text(d,cx,y+50,'—',29)
 return im,d
im,d=timeline('Catatan latihan pianika Nara',[('Tiupan',{1,2}),('Tuts ditekan',{2})])
save(37,im,'tiupan 1,2; tuts 2')
im,d=table('Kartu teknik bermain',['Kartu','Cara menghasilkan bunyi'],[('R','Digoyang'),('S','Selaput dipukul'),('T','Ditiup')],[180,780],27,30)
save(41,im,'R goyang S selaput pukul T tiup')
im,d=table('Empat catatan hasil peragaan',['Catatan','Teknik bermain','Hasil contoh'],[('P','Tiup','Tiga nada berbeda'),('Q','Goyang','Pola bunyi butiran'),('R','Pukul','Tiga nada berbeda'),('S','Pukul','Satu bunyi ketukan')],[150,520,925],25,25)
save(62,im,'R pukul and three notes')
im,d=base(480,'Dua kelompok teknik pada delapan kartu')
d.ellipse((100,135,710,420),fill='#dceef5',outline=ink,width=3);d.ellipse((450,135,1060,420),fill='#e5f1df',outline=ink,width=3)
d.ellipse((100,135,710,420),outline=ink,width=3)
text(d,310,190,'Pukulan',28);text(d,850,190,'Goyangan',28)
text(d,320,275,'3 kartu',30);text(d,580,275,'2 kartu',30);text(d,840,275,'2 kartu',30)
text(d,1000,445,'Di luar: 1 kartu',24)
save(66,im,'Venn 3 only hit,2 both,2 only shake,1 outside')
im,d=table('Catatan pengamatan iringan',['Latihan','Nyanyian','Rebana','Marakas'],[('P','Tertutup','Jelas','Jelas'),('Q','Jelas','Jelas','Jelas'),('R','Jelas','Jelas','Tidak dimainkan')],[115,380,660,975],25,23)
save(74,im,'Q all clear, P voice masked, R no marakas')
im,d=timeline('Latihan pianika: satu pemain',[('Tiupan',{1,3}),('Tuts ditekan',{2,4})])
save(95,im,'tiupan 1 3, tuts 2 4')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='149',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original instrument technique diagrams, observation and timing cards; no audio claims.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
