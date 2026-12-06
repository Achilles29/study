"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-133';assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/pendidikan-pancasila/05-keragaman-bahasa-dan-kebiasaan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'pancasila2-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pan2-keragaman-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
im,d=base(350,'Bahasa yang dapat diucapkan dan dipahami')
for i,(name,body)in enumerate([('Dito','Jawa'),('Lala','Jawa\nIndonesia'),('Beni','Indonesia\nSunda'),('Nenek','Sunda')]):
 x=20+i*285;card(d,(x,105,x+265,310),blue);text(d,x+132,150,name,30);text(d,x+132,239,body,27)
save(62,im,'Dito J; Lala J/I; Beni I/S; Nenek S')
im,d=base(335,'Waktu membaca bersama')
for i,(lab,t)in enumerate([('Keluarga P','Sore'),('Keluarga Q','Malam'),('Keluarga R','Sore')]):
 x=30+i*380;card(d,(x,100,x+340,295),blue);text(d,x+170,147,lab,30);text(d,x+170,235,t,38)
save(66,im,'two families afternoon one evening')
im,d=base(640,'Label yang sedang dilengkapi')
for i,(word,meaning)in enumerate([('Matur nuwun','Arti: belum diisi'),('Terima kasih','Arti: belum diisi'),('Punten','Arti: permisi')]):
 x=20+i*385;card(d,(x,95,x+365,345),blue);text(d,x+182,145,f'Label {i+1}',29);text(d,x+182,203,word,30);text(d,x+182,260,meaning,25);text(d,x+182,305,'Situasi: belum diisi',24)
card(d,(45,382,1115,605),warm);text(d,580,420,'Informasi dari narasumber',30)
text(d,580,485,'Label 1 dan 2: arti terima kasih, situasi setelah dibantu.',26)
text(d,580,550,'Label 3: arti permisi, situasi meminta jalan lewat.',26)
save(77,im,'labels1/2 lack meaning and situation, label3 has meaning only; source info below')
im,d=base(390,'Catatan waktu membaca')
for i,(name,t)in enumerate([('Nara','Sore'),('Lala','Sore'),('Seno','Malam'),('Rani','Belum disebut')]):
 x=20+i*285;card(d,(x,110,x+265,345),blue);text(d,x+132,165,name,30);text(d,x+132,265,t,27)
save(80,im,'Nara and Lala afternoon, Seno evening, Rani unknown')
im,d=base(550,'Empat catatan ungkapan')
for x,t in [(90,'No.'),(295,'Ungkapan'),(565,'Bahasa'),(805,'Arti'),(1035,'Sumber')]:text(d,x,110,t,24)
for i,row in enumerate([(1,'mangga','Sunda','silakan','Rani'),(2,'mangga','Indonesia','buah','Seno'),(3,'punten','Sunda','permisi','Nara'),(4,'mangga','Sunda','silakan','Lala')]):
 y=155+i*91;card(d,(25,y,1135,y+80),blue)
 for x,t in zip([90,295,565,805,1035],row):text(d,x,y+40,str(t),28)
save(83,im,'1 and4 mangga Sunda silakan Rani/Lala; 2 mangga Indonesian fruit Seno;3 punten Sunda permisi Nara')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='133',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original cards showing task status, time and evidence.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
