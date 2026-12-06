"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-138';assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/pjok/02-keseimbangan-serta-kelincahan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'pjok2-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pjok2-seimbang-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
im,d=base(410,'Kontak kaki pada posisi Nia')
for i,(lab,subtitle)in enumerate([('Kiri','Menapak'),('Kanan','Terangkat')]):
 x=45+i*580;card(d,(x,100,x+490,375),blue);text(d,x+245,147,'Kaki '+lab,32)
 foot(d,x+245,247,'K'if i==0 else 'N','#e0bc78')
 line=302 if i==0 else 326
 d.line((x+95,line,x+395,line),fill=ink,width=4);text(d,x+245,350,subtitle,24)
save(8,im,'left foot touches ground, right lifted')
im,d=base(410,'Dua kontak kaki dengan lantai')
for i,(lab,l)in enumerate([('Kaki kiri','Menapak penuh'),('Kaki kanan','Tumit terangkat; depan menapak')]):
 x=45+i*580;card(d,(x,100,x+490,374),blue);text(d,x+245,144,lab,31);d.line((x+50,285,x+440,285),fill=ink,width=4)
 if i==0:d.rounded_rectangle((x+120,229,x+370,285),radius=17,fill='#e0bc78',outline=ink,width=3)
 else:d.polygon([(x+120,195),(x+365,249),(x+385,285),(x+290,285),(x+100,230)],fill='#e0bc78',outline=ink,width=3)
 text(d,x+245,335,l,24)
save(12,im,'left full sole; right heel elevated front contact')
im,d=base(425,'Empat kartu kontak matras')
for i,(lab,syms)in enumerate([('A',['K','K','T','T']),('B',['K','K','T']),('C',['K','K']),('D',['K','T'])]):
 x=20+i*285;card(d,(x,100,x+265,350),blue);text(d,x+132,143,lab,34)
 for j,v in enumerate(syms):
  px=x+74+(j%2)*116;py=215+(j//2)*89
  d.ellipse((px-36,py-36,px+36,py+36),fill='#e0bc78'if v=='K'else '#b7a6d7',outline=ink,width=3);text(d,px,py,v,28)
text(d,580,390,'K = kaki; T = tangan. Tiap simbol = satu kontak.',25)
save(27,im,'A2K2T B2K1T C2K D1K1T')
im,d=base(365,'Tiga bagian video')
for i,(lab,t)in enumerate([('Diam','3 detik'),('Berpindah','2 detik'),('Diam','3 detik')]):
 x=20+i*385;card(d,(x,100,x+365,325),blue);text(d,x+182,150,lab,30);text(d,x+182,251,t,38)
save(52,im,'3 still 2 moving 3 still')
im,d=table('Jumlah hasil stabil dari empat percobaan',['Tumpuan','Badan tinggi','Badan lebih rendah'],[('Kaki rapat',1,3),('Kaki terbuka',2,4)])
save(61,im,'rapat high1 low3; terbuka high2 low4')
im,d=table('Empat hasil setelah berhenti',['Catatan','Letak berhenti','Posisi badan'],[('A','Di dalam','Stabil'),('B','Di dalam','Oleng'),('C','Di luar','Stabil'),('D','Di luar','Oleng')])
save(63,im,'A in stable B in oleng C out stable D out oleng')
im,d=table('Dua seri pengamatan belokan',['Seri','Cara dicoba awal','Berhasil','Cara sesudahnya','Berhasil'],[('1','A',3,'B',4),('2','B',2,'A',4)],[90,355,600,855,1070],23,27)
save(67,im,'series1 A3 thenB4; series2 B2 thenA4')
im,d=base(500,'Tiga pasangan tumpuan pada model')
for i,(a,b,t)in enumerate([(1,3,'Stabil'),(2,4,'Stabil'),(3,5,'Tidak stabil')]):
 y=140+i*140;card(d,(30,y-42,1130,y+74),blue)
 for n in range(1,6):
  x=110+n*125;d.ellipse((x-18,y-18,x+18,y+18),outline=ink,fill='#e0bc78'if n in (a,b)else 'white',width=2);text(d,x,y+44,str(n),23)
 text(d,935,y+17,t,30)
save(70,im,'1/3 stable 2/4 stable 3/5 not')
im,d=table('Empat percobaan tiap jenis',['Tokoh','Stabil saat diam','Stabil saat berpindah'],[('A',4,2),('B',3,3),('C',2,4)])
save(72,im,'A4/2 B3/3 C2/4')
im,d=base(350,'Enam potongan rekaman')
for i,v in enumerate([True,True,False,True,False,True]):
 x=12+i*190;card(d,(x,100,x+178,305),blue);text(d,x+89,150,str(i+1),33);text(d,x+89,244,'Stabil'if v else 'Oleng',25)
save(75,im,'S S O S O S')
im,d=table('Jumlah berhasil menjaga posisi',['Tumpuan','Lengan dekat badan','Lengan terbuka'],[('Kaki rapat',2,2),('Kaki terbuka',2,4)],headz=24)
save(78,im,'close legs/arms2, open legs only2, open arms only2, both4')
im,d=table('Catatan timer aba-aba dan gerakan',['Anak dan uji','Aba-aba','Mulai gerak'],[('A — 1',3,2),('A — 2',6,8),('B — 1',3,4),('B — 2',8,9)])
save(79,im,'A1 cue3 move2 A2 6/8 B1 3/4 B2 8/9')
im,d=base(480,'Tempat yang sesuai untuk latihan')
for i,(lab,t)in enumerate([('S','Muat 2'),('T','Muat 1'),('U','Muat 1')]):
 x=20+i*385;card(d,(x,100,x+365,260),blue);text(d,x+182,139,lab,35);text(d,x+182,211,t,30)
card(d,(30,293,1130,445),warm);text(d,580,331,'Pilihan sesuai kebutuhan dan kesiapan',27)
text(d,580,391,'A: S    B: T atau U    C: U    D: S atau T',31)
save(82,im,'S cap2 T/U cap1, A S B T/U C U D S/T')
im,d=table('Durasi dan tahap cuplikan',['Cuplikan','Bergerak','Berhenti','Stabil','Total'],[('P','4 dtk','1 dtk','1 dtk','6 dtk'),('Q','4 dtk','1 dtk','2 dtk','7 dtk'),('R','4 dtk','Tak terlihat','2 dtk','6 dtk'),('S','6 dtk','1 dtk','2 dtk','9 dtk')],[95,320,575,825,1050],24,27)
save(84,im,'P6 one stable Q7 two stable R6 no observed stop S9')
im,d=table('Empat pengamatan posisi',['Model','Jarak kaki','Lengan','Lantai'],[('P','Rapat','Terbuka','A'),('Q','Terbuka','Dekat badan','A'),('R','Terbuka','Terbuka','B'),('S','Terbuka','Terbuka','A')],[100,380,720,1020],27,28)
save(85,im,'P close/open/A Q open/close/A R open/open/B S open/open/A')
im,d=table('Empat catatan keseimbangan',['Catatan','Perpindahan','Pengendalian'],[('A','Tidak berpindah','Stabil'),('B','Tidak berpindah','Oleng'),('C','Berpindah','Stabil'),('D','Berpindah','Oleng')])
save(90,im,'A still stable B still oleng C moving stable D moving oleng')
im,d=table('Empat percobaan tiap anak',['Anak','Tepat garis','Berhenti stabil'],[('A',4,2),('B',3,3)])
save(93,im,'A path4 stable2 B path3 stable3')
im,d=base(665,'Empat rencana pengamatan')
for i,(lab,body)in enumerate([('P','Posisi diam stabil dan jeda sesuai kebutuhan.\nTidak ada pengamatan saat berpindah.'),('Q','Diam stabil, berpindah terkendali, merespons perubahan arah.\nJeda atau penyesuaian sesuai kesiapan bersama guru.'),('R','Diam stabil dan berjalan terkendali, dengan jeda.\nTidak ada pengamatan perubahan arah.'),('S','Catat waktu tercepat saja, tanpa memeriksa kontrol.\nTidak ada penyesuaian kesiapan yang direncanakan.')]):
 y=97+i*135;card(d,(25,y,1135,y+121),blue);text(d,88,y+60,lab,34);text(d,635,y+60,body,24)
save(100,im,'Q includes still dynamic direction control and adaptation')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='138',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original PJOK learning diagrams; abstract contact, phase, observations and planning.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
