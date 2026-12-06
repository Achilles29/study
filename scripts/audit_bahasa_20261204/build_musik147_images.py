"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-147';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-musik/03-dinamika-sederhana';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'musik2-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-musik2-dinamika-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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




def cards_two(title,rows):
 im,d=base(420,title)
 for i,(lab,body,c)in enumerate(rows):
  x=40+i*575;card(d,(x,100,x+510,375),c);text(d,x+255,155,lab,34);text(d,x+255,255,body,30)
 return im,d
def row_cards(title,items,legend):
 im,d=base(425,title);dx=1100//len(items)
 for i,(lab,body,c)in enumerate(items):
  x=30+i*dx;card(d,(x,100,x+dx-14,350),c);text(d,x+(dx-14)//2,145,lab,30);text(d,x+(dx-14)//2,255,body,37)
 text(d,580,395,legend,24)
 return im,d
im,d=base(440,'Dua contoh bunyi la')
for i,(lab,r)in enumerate([('P',26),('Q',63)]):
 x=40+i*575;card(d,(x,100,x+510,370),blue);text(d,x+255,145,lab,34);d.ellipse((x+255-r,240-r,x+255+r,240+r),fill='#5f9fb7',outline=ink,width=3);text(d,x+255,332,'la — 1 hitungan',24)
save(4,im,'symbol size differs, pitch duration same')
im,d=base(440,'Kartu dinamika: makin kuat')
for i,(lab,c)in enumerate([('Pelan',blue),('Sedang',green),('Keras',warm)]):
 x=30+i*383;card(d,(x,100,x+332,335),c);text(d,x+166,218,lab,37)
 if i<2:d.line((x+339,218,x+375,218),fill=ink,width=5);d.polygon([(x+375,218),(x+361,207),(x+361,229)],fill=ink)
text(d,580,390,'Panah = perubahan tingkat pada contoh, bukan angka desibel',24)
save(20,im,'P S K arrows')
im,d=row_cards('Pola satu putaran',[('1','Tepuk\npelan',green),('2','Diam',warm),('3','Ketuk\npelan',blue)],'Ketiga kotak mempunyai lama satu hitungan')
save(29,im,'clap soft rest tap soft')
im,d=base(455,'Dua isyarat yang disepakati')
for i,(lab,body)in enumerate([('Lingkaran','Pelan'),('Segitiga','Lebih kuat')]):
 x=40+i*575;card(d,(x,100,x+510,410),blue);text(d,x+255,143,lab,30)
 cx=x+255;cy=254
 if i==0:d.ellipse((cx-60,cy-60,cx+60,cy+60),fill='#80aebf',outline=ink,width=3)
 else:d.polygon([(cx,cy-67),(cx-66,cy+56),(cx+66,cy+56)],fill='#c9aa77',outline=ink)
 text(d,cx,365,body,30)
save(30,im,'circle soft triangle stronger')
im,d=table('Catatan peragaan Reno',['Peragaan','Dinamika','Lama hitungan'],[('Awal','Pelan','2 detik'),('Berikut','Sedang','1 detik')],[175,570,950],25,28)
save(34,im,'desired louder plus unintended quicker')
im,d=base(425,'Empat kartu pada satu pola')
for i,c in enumerate('OOT O'.replace(' ','')):
 x=30+i*285;card(d,(x,100,x+260,340),blue);text(d,x+130,143,str(i+1),26)
 cx=x+130;cy=240
 if c=='O':d.ellipse((cx-45,cy-45,cx+45,cy+45),fill='#78afc4',outline=ink,width=3)
 else:d.polygon([(cx,cy-50),(cx-52,cy+48),(cx+52,cy+48)],fill='#c9aa77',outline=ink)
text(d,580,385,'Lingkaran = pelan; segitiga = sedang',25)
save(50,im,'circle circle triangle circle')
im,d=table('Tiga bagian pada dua kelompok',['Kelompok','Bagian 1','Bagian 2','Bagian 3'],[('P','Pelan','Sedang','Keras'),('Q','Pelan','Keras','Keras')],[130,430,715,990],25,28)
save(55,im,'P PSK Q PKK')
im,d=base(460,'Urutan dari pelan ke lebih kuat')
for i,(lab,s)in enumerate([('Uji I','ABC'),('Uji II','BAC')]):
 y=115+i*150;text(d,115,y+48,lab,30)
 for j,c in enumerate(s):
  x=270+j*270;card(d,(x,y,x+225,y+95),blue);text(d,x+112,y+47,c,39)
  if j<2:d.line((x+229,y+47,x+265,y+47),fill=ink,width=4);d.polygon([(x+265,y+47),(x+251,y+37),(x+251,y+57)],fill=ink)
text(d,580,415,'Posisi menunjukkan urutan tingkat, bukan jarak nilai desibel',24)
save(66,im,'A<B<C vs B<A<C')
im,d=base(490,'Hasil akhir setelah dua aba-aba')
for i,(lab,t)in enumerate([('A','P'),('B','S'),('C','S')]):
 x=30+i*380;card(d,(x,100,x+355,410),blue);text(d,x+177,142,'Pemain '+lab,30);text(d,x+177,225,'Awal: ?',28);card(d,(x+75,270,x+280,376),'white');text(d,x+177,322,'Akhir: '+t,32)
text(d,580,455,'P = pelan    S = sedang    K = keras',25)
save(97,im,'A ends P B/C S, starting unknown')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='147',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original music dynamics diagrams: ordinal levels, labels, cue sequences and evidence; no acoustic targets.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
