"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-137';assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/pjok/01-variasi-berjalan-berlari-dan-melompat';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'pjok2-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pjok2-lokomotor-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
im,d=base(435,'Empat catatan telapak kaki')
def foot(d,x,y,t,c):
 d.rounded_rectangle((x-28,y-55,x+28,y+55),radius=22,fill=c,outline=ink,width=3);text(d,x,y,t,27)
for i,lab in enumerate('PQRS'):
 x=20+i*285;card(d,(x,100,x+265,395),blue);text(d,x+132,143,'Panel '+lab,29)
 if lab=='P':
  foot(d,x+94,255,'K','#e0bc78');foot(d,x+170,255,'N','#e0bc78');text(d,x+132,362,'Satu kejadian',25)
 elif lab=='Q':
  foot(d,x+132,255,'K','#e0bc78');text(d,x+132,362,'Satu kejadian',25)
 elif lab=='R':
  foot(d,x+132,255,'N','#e0bc78');text(d,x+132,362,'Satu kejadian',25)
 else:
  foot(d,x+68,255,'K','#e0bc78');foot(d,x+196,255,'N','#e0bc78');d.line((x+132,187,x+132,326),fill=ink,width=3);text(d,x+68,358,'Ke-1',24);text(d,x+196,358,'Ke-2',24)
save(18,im,'P both K N one event Q K R N S separate K then N')
im,d=base(485,'Catatan kontak kaki berturut-turut')
for i,(lab,states)in enumerate([('A',['K','K + N','N','K + N','K']),('B',['K','Tidak ada','N','Tidak ada','K'])]):
 y=110+i*147;card(d,(25,y,1135,y+128),blue);text(d,82,y+64,lab,34)
 for j,t in enumerate(states):
  x=155+j*193;card(d,(x,y+19,x+172,y+107),'white');text(d,x+86,y+63,t,25)
text(d,580,443,'K = kiri menapak; N = kanan menapak',26)
save(31,im,'A continuous support; B no contact alternating')
im,d=base(330,'Rangkaian kartu latihan')
for i,lab in enumerate(['Jalan','Lari','Jalan','Lompat\ndua kaki']):
 x=20+i*285;card(d,(x,100,x+265,295),blue);text(d,x+132,200,lab,30)
save(36,im,'walk run walk two-leg jump')
im,d=base(390,'Tiga tahap pertama lompatan rendah')
for i,(lab,body)in enumerate([('1','Tolakan\ndua kaki'),('2','Tubuh\nterangkat'),('3','Kedua kaki\nmenapak')]):
 x=20+i*385;card(d,(x,100,x+365,350),blue);text(d,x+182,147,lab,36)
 if i==1:
  foot(d,x+145,236,'K','#e0bc78');foot(d,x+220,236,'N','#e0bc78');d.line((x+80,313,x+285,313),fill=ink,width=3)
 else:
  foot(d,x+145,236,'K','#e0bc78');foot(d,x+220,236,'N','#e0bc78');d.line((x+80,292,x+285,292),fill=ink,width=3)
 text(d,x+182,326,body.replace('\n',' '),24)
save(46,im,'two feet push, elevated, land; next stable')
im,d=base(410,'Dua rekaman gerak — model petak')
for i,(lab,body,dist)in enumerate([('A','Kaki bergantian; kontak terus-menerus','1 + 1 + 2 + 2 petak'),('B','Kaki bergantian; ada fase melayang','2 + 2 + 2 petak')]):
 y=100+i*135;card(d,(25,y,1135,y+120),blue);text(d,90,y+60,lab,34);text(d,450,y+48,body,27);text(d,975,y+60,dist,25)
save(63,im,'A continuous 1+1+2+2, B flight 2+2+2')
im,d=base(410,'Jumlah percobaan tepat sasaran')
for x,t in [(230,'Pola jalur'),(620,'Langkah pendek'),(965,'Langkah panjang')]:text(d,x,105,t,25)
for i,row in enumerate([('Lurus','4 dari 4','3 dari 4'),('Zig-zag','3 dari 4','1 dari 4')]):
 y=155+i*104;card(d,(25,y,1135,y+92),blue)
 for x,t in zip([230,620,965],row):text(d,x,y+46,t,30)
save(64,im,'straight4/3 zigzag3/1')
im,d=base(400,'Jumlah kaki menapak saat mendarat')
for i,v in enumerate([2,1,2,2]):
 x=20+i*285;card(d,(x,100,x+265,365),blue);text(d,x+132,140,f'Percobaan {i+1}',27)
 if v==2:
  foot(d,x+94,250,'','#e0bc78');foot(d,x+170,250,'','#e0bc78')
 else:foot(d,x+132,250,'','#e0bc78')
 text(d,x+132,340,str(v),30)
save(74,im,'initial counts2,1,2,2')
im,d=base(465,'Tiga catatan pengamatan')
for i,(lab,body,col)in enumerate([('Merah','Satu foto:\nsatu kaki menapak,\nsatu terangkat','#f6dede'),('Biru','Rekaman lengkap:\nkaki bergantian;\nkontak lantai\nterus-menerus','#dceef5'),('Hijau','Rekaman lengkap:\nkaki bergantian;\nada fase melayang','#e5f1df')]):
 x=20+i*385;card(d,(x,100,x+365,420),col);text(d,x+182,145,lab,31);text(d,x+182,285,body,27)
save(75,im,'red one contact photo blue continuous alternating green alternating flight')
im,d=base(410,'Hasil empat percobaan pendaratan')
for x,t in [(190,'Anak'),(580,'Dua kaki'),(970,'Di dalam lingkaran')]:text(d,x,105,t,27)
for i,row in enumerate([('A','4 kali','2 kali'),('B','2 kali','4 kali')]):
 y=155+i*104;card(d,(25,y,1135,y+90),blue)
 for x,t in zip([190,580,970],row):text(d,x,y+45,t,32)
save(79,im,'A both4 inside2; B both2 inside4')
im,d=base(410,'Catatan awal dua rekaman')
for x,t in [(190,'Rekaman'),(580,'Tepat sasaran'),(970,'Pendaratan stabil')]:text(d,x,105,t,26)
for i,row in enumerate([('P','3 kali','3 kali'),('Q','4 kali','2 kali')]):
 y=155+i*104;card(d,(25,y,1135,y+90),blue)
 for x,t in zip([190,580,970],row):text(d,x,y+45,t,32)
save(84,im,'P target3 stable3 Q target4 stable2')
im,d=base(335,'Label yang tertukar')
for i,(lab,body)in enumerate([('A','Lari'),('B','Jalan'),('C','Jalan'),('D','Lompat')]):
 x=20+i*285;card(d,(x,100,x+265,295),blue);text(d,x+132,145,lab,35);text(d,x+132,235,body,29)
save(86,im,'A run B walk C walk D jump')
im,d=base(590,'Model tanda dan bekas tumit')
xs={n:125+n*100 for n in range(10)}
for row,(lab,start,heels,end)in enumerate([('A',2,[6,7],9),('B',1,[5,6],9)]):
 y=186+row*227;text(d,48,y,lab,33)
 d.line((125,y,1025,y),fill=ink,width=3)
 for n,x in xs.items():
  d.line((x,y-10,x,y+10),fill=ink,width=3);text(d,x,y+36,str(n),24)
 text(d,xs[start],y-65,'Mulai',25);d.line((xs[start],y-42,xs[start],y-15),fill='#246a8f',width=4)
 for n in heels:d.ellipse((xs[n]-13,y-13,xs[n]+13,y+13),fill='#cf862d',outline=ink,width=2)
 text(d,sum(xs[n]for n in heels)//2,y-50,'Tumit',24)
 text(d,xs[end],y-65,'Akhir jalan',23);d.line((xs[end],y-42,xs[end],y-15),fill='#366654',width=4)
text(d,580,554,'Titik jingga = bekas tumit pada pendaratan',25)
save(93,im,'A start2 heels6/7 end9; B start1 heels5/6 end9')
im,d=base(565,'Empat cuplikan yang tersedia')
for i,(lab,body)in enumerate([('P','Langkah berjalan dengan kontak terus-menerus, lalu lari dengan fase melayang.'),('Q','Satu foto: satu kaki menapak, satu kaki terangkat.'),('R','Tolakan dua kaki, pendaratan dua kaki, lalu tubuh stabil.'),('S','Tubuh terangkat saat lompat; akhir rekaman sebelum pendaratan.')]):
 y=95+i*111;card(d,(25,y,1135,y+99),blue);text(d,95,y+50,lab,34)
 import textwrap
 text(d,635,y+50,'\n'.join(textwrap.wrap(body,width=64)),25)
save(97,im,'P complete walk/run; Q photo; R complete two-feet stable; S landing absent')
im,d=base(645,'Rencana demonstrasi gerak')
for i,(lab,body)in enumerate([('P','Jalan → lari ringan → jalan pelan.\nAba-aba tiap perubahan.'),('Q','Jalan → lari ringan → lompatan rendah → stabil → jalan pelan.\nAba-aba tiap perubahan.'),('R','Jalan → lari ringan → lompatan rendah → jalan pelan.\nAba-aba tiap perubahan; tahap stabil tidak ditampilkan.'),('S','Jalan → lari ringan → lompatan rendah → stabil → lari.\nAba-aba tiap perubahan.')]):
 y=95+i*129;card(d,(25,y,1135,y+115),blue);text(d,74,y+58,lab,31);text(d,620,y+58,body,24)
save(100,im,'Q includes walk run low jump stable slow walk with cues; P lacks jump R lacks stabilization S wrong ending')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='137',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original PJOK learning diagrams; abstract contact, phase, observations and planning.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
