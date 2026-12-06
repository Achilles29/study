"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-129';assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/pendidikan-pancasila/01-makna-sederhana-sila-pancasila';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'pancasila2-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pan2-makna-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
im,d=base(450,'Percakapan memilih film')
for i,(lab,words,col) in enumerate([('Kakak','Aku ingin film A.\nApa pilihanmu?',blue),('Adik','Film B, karena ...',green),('Kakak','Sudah, kita tonton\nfilm A saja.',blue)]):
 x=30+i*380;card(d,(x,108,x+340,400),col);text(d,x+170,145,lab,29);text(d,x+170,264,words,28)
save(31,im,'Kakak asks, adik starts explaining, kakak chooses A without hearing reason')
im,d=base(440,'Kartu permainan tiga anak')
for i,(lab,stat,col) in enumerate([('A','Layak',green),('B','Rusak',warm),('C','Layak',green),('Cadangan','Layak',blue)]):
 x=25+i*290;card(d,(x,99,x+255,405),col);text(d,x+127,132,lab,28);d.rounded_rectangle((x+75,178,x+181,310),radius=7,fill='#fffdf7',outline=ink,width=3)
 if stat=='Rusak':d.line([(x+75,243),(x+111,226),(x+140,267),(x+181,245)],fill='#b94f46',width=6)
 else:d.ellipse((x+114,227,x+143,256),fill='#3c819d')
 text(d,x+128,357,stat,28)
save(58,im,'A,C usable; B broken; reserve usable')
im,d=base(390,'Empat anak, tiga alat bersama')
for i,lab in enumerate(['A','B','C','D']):
 x=135+i*296
 d.ellipse((x-24,101,x+24,149),fill='#d49e72',outline=ink,width=2);d.rounded_rectangle((x-32,155,x+32,208),radius=7,fill='#6c9cb3',outline=ink,width=2);text(d,x,239,lab,25)
for i in range(3):
 x=320+i*260
 d.rectangle((x-95,297,x+85,325),fill='#e7b85a',outline=ink,width=2);d.polygon([(x+85,297),(x+101,311),(x+85,325)],fill='#bf9c71',outline=ink)
text(d,580,363,'Alat gambar bersama',24)
save(70,im,'four children A–D and three pencils')
im,d=base(405,'Dua permainan yang tersedia')
for i,(lab,k,col) in enumerate([('A',2,blue),('B',3,green)]):
 x=40+i*580;card(d,(x,100,x+500,373),col);text(d,x+250,139,'Permainan '+lab,30)
 for j in range(k):
  a=x+250+(j-(k-1)/2)*95;d.ellipse((a-23,187,a+23,233),fill='#dbb18a',outline=ink,width=2);d.rounded_rectangle((a-29,240,a+29,292),radius=6,fill='#759cb2',outline=ink,width=2)
 text(d,x+250,335,f'{k} pemain per putaran',26)
save(74,im,'A accommodates2 B accommodates3 per round')
im,d=base(412,'Pilihan kegiatan keluarga')
for i,(lab,words,col) in enumerate([('A','Aku lebih suka\nmenggambar, tetapi\nmau berkebun hari ini.',blue),('B','Aku setuju\nberkebun.',green),('C','Aku ingin mendengar\nalasan kalian.',warm)]):
 x=28+i*381;card(d,(x,98,x+342,383),col);text(d,x+171,133,lab,31);text(d,x+171,250,words,24)
save(79,im,'A accepts garden despite likes drawing; B accepts; C asks reasons')
im,d=base(425,'Pilihan buku untuk dibaca bersama')
for i,(lab,words,col) in enumerate([('A','Tulisan besar\n25 menit\nBuku bersama',blue),('B','Tulisan kecil\n15 menit\nBuku bersama',green),('C','Tulisan besar\n15 menit\nMilik nenek',warm)]):
 x=28+i*381;card(d,(x,102,x+342,397),col);text(d,x+171,135,'Buku '+lab,31);text(d,x+171,272,words,27)
save(81,im,'A large text25 min shared; B small15 shared; C large15 owned grandma')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='129',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original pedagogic dialogue panels, card and resource models.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
