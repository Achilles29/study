"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-191';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sains-olimpiade-ipa/07-gaya-dan-gerak-benda';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'science2-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sains2-gaya-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)



def icon(d,x,y,k):
 if k=='ball':
  d.ellipse((x-43,y-43,x+43,y+43),fill='#8cc3df',outline=ink,width=3)
  d.line((x-35,y+17,x+35,y-17),fill='#427c9d',width=4)
 elif k=='round':
  d.ellipse((x-44,y-38,x+44,y+38),fill='#b1a0d9',outline='#635490',width=3)
 elif k=='flat':
  d.ellipse((x-66,y-19,x+66,y+19),fill='#b1a0d9',outline='#635490',width=3)
 elif k=='dough':
  d.ellipse((x-46,y-37,x+46,y+37),fill='#e3b780',outline='#a77a43',width=3)
 elif k=='doughflat':
  d.ellipse((x-66,y-17,x+66,y+17),fill='#e3b780',outline='#a77a43',width=3)
 elif k in ['sponge','spflat']:
  h=39 if k=='sponge' else 17
  d.rounded_rectangle((x-66,y-h,x+66,y+h),radius=12,fill='#f0c45c',outline='#a68533',width=3)
  for i in range(5):
   for j in range(2 if k=='sponge' else 1):
    a=x-44+i*22;b=y-12+j*25 if k=='sponge' else y
    d.ellipse((a-4,b-4,a+4,b+4),fill='#bd9947')
 elif k=='paper':
  d.rectangle((x-55,y-63,x+55,y+63),fill='#f8f9ff',outline='#7c8d9f',width=3)
  for j in range(4):d.line((x-34,y-31+j*18,x+34,y-31+j*18),fill='#b2bdc9',width=2)
 elif k=='fold':
  d.polygon([(x-48,y-48),(x+48,y-48),(x+48,y+48),(x-48,y+48)],fill='#f7f8fa',outline='#7c8d9f',width=3)
  d.polygon([(x-48,y-48),(x,y-48),(x+48,y+48),(x-48,y+48)],fill='#d4e3ec',outline='#7c8d9f',width=3)
  d.line((x,y-47,x+48,y+47),fill='#698296',width=3)
 elif k=='ice':
  d.polygon([(x,y-46),(x+45,y-20),(x,y+5),(x-45,y-20)],fill='#d9f4fb',outline=ink,width=3)
  d.polygon([(x-45,y-20),(x,y+5),(x,y+47),(x-45,y+20)],fill='#a9d5e5',outline=ink,width=3)
  d.polygon([(x+45,y-20),(x,y+5),(x,y+47),(x+45,y+20)],fill='#7eb6d1',outline=ink,width=3)
 elif k=='water':
  d.ellipse((x-65,y-21,x+65,y+21),fill='#79bfdc',outline='#488aa6',width=3)
 elif k=='plate':
  d.ellipse((x-54,y-46,x+54,y+46),fill='#e7f4f4',outline='#7ba4b0',width=3);d.ellipse((x-35,y-28,x+35,y+28),outline='#9bbdc6',width=3)
 elif k=='book':
  d.rounded_rectangle((x-42,y-51,x+42,y+51),radius=5,fill='#89aada',outline=ink,width=3)
  d.line((x-31,y-42,x-31,y+42),fill='#4e6e9a',width=5)
 elif k=='box':
  d.rounded_rectangle((x-49,y-42,x+49,y+42),radius=4,fill='#cca477',outline='#947146',width=3)
 elif k=='cart':
  d.rounded_rectangle((x-55,y-26,x+55,y+22),radius=6,fill='#a6c9a1',outline='#507b50',width=3)
  for a in [-32,32]:d.ellipse((x+a-13,y+19,x+a+13,y+45),fill='#596a78')
def story(title,groups):
 im,d=base(125+len(groups)*220,title)
 for i,(lab,before,after,caption) in enumerate(groups):
  y=90+i*220;card(d,(30,y,1130,y+202),'white')
  text(d,120,y+92,lab,29)
  icon(d,350,y+87,before);icon(d,680,y+87,after)
  text(d,515,y+87,'→',36)
  text(d,350,y+166,'Awal',21);text(d,680,y+166,'Akhir',21)
  text(d,945,y+93,caption,23)
 return im
def cards3(title,items):
 im,d=base(450,title);w=1060/len(items)
 for i,(lab,k,cap) in enumerate(items):
  x=int(50+(i+.5)*w);card(d,(int(x-w/2+5),91,int(x+w/2-5),405),'white')
  text(d,x,133,lab,26);icon(d,x,231,k);text(d,x,355,cap,23)
 return im
im,d=base(430,'Dua kegiatan dengan benda mainan')
for x,lab,k,cap in [(310,'A','box','Kotak dijauhkan\ndengan telapak tangan'),(850,'B','cart','Gerobak didekatkan\ndengan tali')]:
 card(d,(x-245,90,x+245,390),'white');text(d,x,135,lab,30);icon(d,x,222,k);text(d,x,343,cap,23)
save(6,im,'A pushes toy box away; B pulls toy cart toward person; descriptive labels only.')
save(11,story('Empat perubahan dan keadaan',[('P','round','flat','Plastisin\nmenjadi pipih'),('Q','plate','plate','Piring\ntetap bundar'),('R','book','book','Buku\ntetap tertutup'),('S','ball','ball','Bola\ntetap diam')]),'Only first item changes shape.')
save(17,story('Dua contoh perubahan',[('A','paper','fold','Kertas\nterlipat'),('B','ice','water','Es\nmencair')]),'Paper changes shape, ice changes state.')
save(23,cards3('Tiga keadaan spons',[('Awal','sponge','Tebal'),('Tengah','spflat','Pipih'),('Akhir','sponge','Pulih')]),'Sponge thick-flat-thick (recovered).')
save(30,cards3('Keadaan akhir tiga contoh',[('A','fold','Kertas terlipat'),('B','sponge','Spons kembali'),('C','ball','Bola tetap bundar')]),'Paper remains folded; sponge recovered; ball unchanged.')
save(32,cards3('Plastisin sebelum dan sesudah',[('Awal','round','Plastisin bulat'),('Akhir','flat','Plastisin pipih')]),'Both plasticine, round then flattened.')
save(37,story('Tiga contoh perubahan',[('P','round','flat','Plastisin\npipih'),('Q','paper','fold','Kertas\nterlipat'),('R','ball','ball','Bola\ntetap bundar')]),'P/Q change shape, R unchanged.')
save(44,cards3('Hasil dua perubahan bentuk',[('A','fold','Kertas masih terlipat'),('B','sponge','Spons kembali tebal')]),'Paper remains folded and sponge recovered.')
save(50,cards3('Dua keadaan adonan',[('Awal','dough','Adonan bulat'),('Akhir','doughflat','Adonan pipih')]),'Dough shape differs; mass not stated.')
save(61,cards3('Tiga peristiwa gaya',[('P','ball','Bola mulai\nmenggelinding'),('Q','fold','Kertas masih\nterlipat'),('R','sponge','Spons kembali\nseperti awal')]),'P motion changes, Q shape remains, R shape restored.')
save(76,story('Perubahan bentuk tanpa ukuran massa',[('P','round','flat','Plastisin'),('Q','paper','fold','Kertas')]),'Both shapes change, no mass or force amount.')
im,d=base(630,'Periksa label tiga ilustrasi')
for i,(lab,k,desc,printed) in enumerate([('P','ball','Bola mulai menggelinding','Perubahan gerak'),('Q','sponge','Spons kembali tebal','Bentuk bertahan'),('R','fold','Kertas masih terlipat','Bentuk bertahan')]):
 y=94+i*166;card(d,(30,y,1130,y+146),'white');text(d,90,y+73,lab,30);icon(d,245,y+70,k);text(d,545,y+70,desc,23);text(d,940,y+70,printed,23)
save(95,im,'P motion label correct, Q sponge restored mislabeled persistent, R folded paper correct.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='191',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='191',cards=cards),ensure_ascii=False,indent=2)+'\n')
