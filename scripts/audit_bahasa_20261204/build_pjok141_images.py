"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-141';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/pjok/05-gerak-berirama-berpasangan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'pjok2-05.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pjok2-irama-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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


def grid(title,rows,labels,legend='L = langkah   T = tepuk   D = diam',w=1160):
 n=len(rows[0]);dx=min(154,960//n);left=170
 im,d=base(152+len(rows)*115+100,title)
 for j in range(n):text(d,left+dx*j+dx//2,104,str(j+1),25)
 for i,(r,lab) in enumerate(zip(rows,labels)):
  y=140+i*115;text(d,79,y+45,lab,27)
  for j,k in enumerate(r):
   x=left+dx*j;card(d,(x+2,y,x+dx-2,y+90),{'L':blue,'T':green,'D':warm,'–':'#e5e8e9'}.get(k,'white'))
   text(d,x+dx//2,y+44,k,33 if n<10 else 28)
 text(d,580,im.height-45,legend,25)
 return im,d
im,d=grid('Lima ketukan pengiring',['○–○–○'],['Pola'],'○ = tepuk     – = diam')
save(6,im,'T at1,3,5; D2,4')
im,d=grid('Pola guru dan catatan Rudi',['TDLD','TLDD'],['Guru','Rudi'])
save(35,im,'teacher TDLD, Rudi TLDD; positions2/3')
im,d=grid('Delapan ketukan pemimpin',['LLLLMMMM'],['Peran'],'L = Lala     M = Miko')
save(40,im,'Lala1-4, Miko5-8')
im,d=grid('Ketukan saat masing-masing menepuk',['–––T–','––––T'],['A','B'],'T = tepuk   – = tidak menepuk')
save(45,im,'A4, B5')
im,d=base(520,'Dua rencana bidang gerak')
for i,(lab,pairs)in enumerate([('P',[(155,220,285,392),(320,220,450,392)]),('Q',[(720,220,895,392),(830,220,1005,392)])]):
 x=20+580*i;card(d,(x,95,x+550,475),'white');text(d,x+275,140,lab,35)
 for j,(a,b,c,e)in enumerate(pairs):
  d.rounded_rectangle((a,b,c,e),radius=28,fill=None,outline=['#307498','#96631b'][j],width=6)
  text(d,(a+c)//2,303,['A','B'][j],36)
save(52,im,'P plans separated boxes; Q overlapping boxes')
im,d=grid('Tepuk pada lima ketukan',['TTTTT','TDTDT'],['A','B'])
save(54,im,'A all B1/3/5')
im,d=grid('Empat ketukan dalam satu pola',['TDTD'],['Pola'])
save(60,im,'T D T D four beats')
im,d=table('Tiga sasaran dalam rencana',['Kartu','Awal bersama','Ruang cukup','Akhir terkendali'],[('P','Ya','Belum','Ya'),('Q','Belum','Ya','Ya'),('R','Ya','Ya','Ya'),('S','Ya','Ya','Belum')],[92,400,690,1000],22,26)
save(67,im,'only R meets all targets')
im,d=base(665,'Empat penyesuaian untuk pasangan')
for i,(lab,body)in enumerate([('P','B memulai lebih lambat; luas gerak tidak berubah.'),('Q','B memakai gerak kecil pada ketukan yang sama.\nA mempertahankan geraknya.'),('R','Kedua anak memperbesar gerak; ruang tetap.'),('S','B diam pada empat ketukan; A bergerak.')]):
 y=97+i*135;card(d,(25,y,1135,y+121),blue);text(d,88,y+60,lab,34);text(d,645,y+60,body,25)
save(74,im,'Q retains timing and participant with smaller gesture')
im,d=base(400,'Pengiring model, durasi total 12 satuan waktu')
for i in range(8):
 x=32+142*i;card(d,(x,110,x+128,242),blue);text(d,x+64,142,str(i+1),30);text(d,x+64,199,'?',39)
text(d,580,300,'Cepat = 1 satuan; lambat = 2 satuan',30);text(d,580,353,'Urutan jenis ketukan belum diketahui',26)
save(84,im,'8 unknown beats total12, usual units1or2')
im,d=grid('Pola berulang dengan awal berbeda',['LTDLTDLTDLTD','––LTDLTDLTDL'],['A','B'],'L = langkah  T = tepuk  D = diam   – = belum mulai')
save(87,im,'D positions A3,6,9,12 B5,8,11')
im,d=base(465,'Waktu yang tersedia pada model')
for j in range(15):
 x=34+73*j;card(d,(x,90,x+66,182),blue);text(d,x+33,135,str(j+1),25)
card(d,(110,245,540,400),green);text(d,325,285,'Satu putaran',28);text(d,325,348,'4 ketukan',37)
card(d,(620,245,1050,400),warm);text(d,835,285,'Penutup',28);text(d,835,348,'2 ketukan',37)
save(92,im,'15 beats, four-beat cycles and two-beat ending')
im,d=base(640,'Tampak atas: dua arah pandang')
# neutral schematic, arrows describe facing only
for y,lab,c,arrow in [(140,'Q (pengamat)','#ffffff','↓'),(265,'B',warm,'↓'),(390,'A',blue,'↑'),(515,'P (pengamat)','#ffffff','↑')]:
 card(d,(435,y-48,725,y+48),c);text(d,575,y,lab+'  '+arrow,31)
 if lab in 'AB':
  d.line((725,y,812,y),fill=ink,width=8);d.ellipse((800,y-13,827,y+13),fill='#7db0c4',outline=ink,width=3)
text(d,985,328,'Tangan yang\nterangkat',26);text(d,230,328,'Panah = arah\nhadap atau pandang',25)
save(94,im,'P and A face upward, Q and B downward; raised hand same physical side')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='141',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original PJOK rhythm diagrams; timing, turn-taking, space, mirrored viewing and evidence.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
