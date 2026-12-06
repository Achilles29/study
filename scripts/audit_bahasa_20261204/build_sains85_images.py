"""Original illustrations and fictional records of ordinary materials, no real-world safety certification."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-85';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sains-olimpiade-ipa/05-bahan-dan-sifat-benda';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#283d51';blue='#4690b8';yellow='#efc85b';green='#6da781';red='#c9625d';grey='#a0aab0';brown='#b18459';pale='#fffdf6';bg='#eff5f8';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def tx(d,x,y,t,z=24,c=ink):d.multiline_text((x,y),str(t),font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=4)
def rect(d,b,c=pale):d.rounded_rectangle(b,radius=9,fill=c,outline='#a0b7c7',width=3)
def line(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def ellipse(d,b,c):d.ellipse(b,fill=c,outline=ink,width=2)
def base(w,h,t):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);tx(d,w/2,36,t,29);return im,d
def drop(d,x,y,s=1):
 d.polygon([(x,y-31*s),(x-18*s,y-2*s),(x-18*s,y+12*s),(x,y+25*s),(x+18*s,y+12*s),(x+18*s,y-2*s)],fill=blue,outline=ink);d.ellipse((x-18*s,y-8*s,x+18*s,y+28*s),fill=blue,outline=ink,width=2)
def state(d,x,y,k,s=1):
 if k=='round':ellipse(d,(x-43*s,y-43*s,x+43*s,y+43*s),green)
 elif k=='flat':d.rounded_rectangle((x-60*s,y-20*s,x+60*s,y+20*s),radius=int(15*s),fill=green,outline=ink,width=3)
 elif k=='square':rect(d,(x-40*s,y-40*s,x+40*s,y+40*s),green)
 elif k=='oval':ellipse(d,(x-52*s,y-31*s,x+52*s,y+31*s),green)
 elif k=='unknown':tx(d,x,y,'?',38)
 else:raise ValueError(k)
def star(d,x,y,r=50,c=yellow):
 pts=[(x+(r if j%2==0 else r*.45)*math.cos(j*math.pi/5-math.pi/2),y+(r if j%2==0 else r*.45)*math.sin(j*math.pi/5-math.pi/2))for j in range(10)]
 d.polygon(pts,fill=c,outline=ink)
def item(d,x,y,k,s=1):
 def pt(a,b):return(x+a*s,y+b*s)
 def p(v,c):d.polygon([pt(*a)for a in v],fill=c,outline=ink)
 def r(a,b,c,e,fill):d.rectangle((*pt(a,b),*pt(c,e)),fill=fill,outline=ink,width=2)
 def l(v,col=ink,w=3):line(d,[pt(*a)for a in v],col,w)
 if k=='wood':
  p([(-55,-35),(45,-35),(65,-56),(-35,-56)],'#c69d73');r(-55,-35,45,40,brown);p([(45,-35),(65,-56),(65,16),(45,40)],'#966744')
  l([(-42,-13),(26,-13)],'#8c613b',2);l([(-42,3),(26,3)],'#8c613b',2)
 elif k=='sponge':
  rect(d,(*pt(-65,-35),*pt(65,35)),yellow)
  for a,b,radius in [(-40,-17,5),(-14,-20,7),(28,-16,6),(43,10,6),(-45,15,8),(-9,15,5),(17,6,7)]:ellipse(d,(*pt(a-radius,b-radius),*pt(a+radius,b+radius)),'#d69e31')
 elif k=='stone':ellipse(d,(*pt(-56,-32),*pt(56,35)),grey);l([(-30,-15),(-10,-20),(10,-16)],'#d5dadf',4)
 elif k=='ruler':
  r(-85,-17,85,17,blue)
  for i in range(11):l([(-75+15*i,-15),(-75+15*i,4 if i%5==0 else -5)],pale,2)
 elif k=='spoon':
  ellipse(d,(*pt(-35,-54),*pt(35,9)),grey);rect(d,(*pt(-10,0),*pt(10,67)),grey)
 elif k in ('boxplastic','boxcard'):
  c=blue if k=='boxplastic'else brown
  p([(-64,-15),(-30,-42),(64,-42),(30,-15)],'#b6cdd9' if k=='boxplastic' else '#d7b28e')
  p([(-64,-15),(30,-15),(30,45),(-64,45)],c);p([(30,-15),(64,-42),(64,17),(30,45)],'#669eb6' if k=='boxplastic'else '#946b49')
 elif k=='sheet':
  p([(-62,-42),(60,-42),(78,29),(-46,44)],'#d9bc91')
 elif k=='fold':
  p([(-67,-36),(1,-36),(1,44),(-67,44)],'#e8c68b');p([(1,-36),(60,-56),(60,23),(1,44)],'#b38351');l([(1,-36),(1,44)],ink,4)
 elif k=='ball':ellipse(d,(*pt(-46,-46),*pt(46,46)),green)
 elif k=='flat':rect(d,(*pt(-65,-16),*pt(65,16)),yellow)
 else:raise ValueError(k)
names={'wood':'Balok kayu','sponge':'Spons','stone':'Batu','ruler':'Penggaris plastik','spoon':'Sendok logam','boxplastic':'Kotak plastik','boxcard':'Kotak karton','sheet':'Lembar karton','fold':'Kertas terlipat','ball':'Bola','flat':'Busa pipih'}
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'sa1-05.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-sains-bahan-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():assert p.read_bytes()==data,fn
 else:p.write_bytes(data)
 files[fn]=hashlib.sha256(data).hexdigest();cards[str(n)]={'file':fn,'answer':ans,'description':desc}
def table(n,title,heads,rows,ans,desc,w=1170,widths=None):
 h=74+82*(len(rows)+1)+12;im,d=base(w,h,title);rect(d,(20,76,w-20,h-10));weights=widths or [1]*len(heads);edges=[30]
 for z in weights:edges.append(edges[-1]+(w-60)*z/sum(weights))
 def cell(a,b,y,t,z=23):
  t=str(t);f=ImageFont.truetype(font,z)
  while max(f.getlength(x)for x in t.splitlines())>b-a-16 and z>13:z-=1;f=ImageFont.truetype(font,z)
  tx(d,(a+b)/2,y,t,z)
 for j,t in enumerate(heads):cell(edges[j],edges[j+1],116,t,21)
 for i,row in enumerate(rows):
  y=76+82*(i+1);line(d,[(30,y),(w-30,y)],'#a7bcc9',2)
  for j,t in enumerate(row):cell(edges[j],edges[j+1],y+41,t)
 save(n,im,ans,desc)
def icons(n,title,ks,ans,desc,labels=True):
 w=1140;im,d=base(w,340,title);cw=(w-43)/len(ks)
 for i,k in enumerate(ks):
  x=20+i*cw;rect(d,(x,76,x+cw-10,317));item(d,x+(cw-10)/2,185,k,.96)
  if labels:tx(d,x+(cw-10)/2,268,names[k],18)
  tx(d,x+(cw-10)/2,296,'PQRS'[i],22)
 save(n,im,ans,desc)
def waterpanel(d,x,y,w,h,mode,label):
 rect(d,(x,y,x+w,y+h))
 # schematic side-view: thick layer is shown in section, blue inside indicates observed wet part.
 yy=y+95;d.rectangle((x+35,yy,x+w-35,yy+43),fill='#e1cfb1',outline=ink,width=3)
 if mode in ['absorbed','leak']:
  d.rectangle((x+w*.36,yy+2,x+w*.67,yy+41),fill='#8bc4df',outline=blue,width=2)
  for i in range(3):line(d,[(x+w*.42+i*20,yy+7),(x+w*.38+i*20,yy+35)],blue,2)
 if mode=='surface':drop(d,x+w*.5,yy-22,.80)
 if mode=='leak':drop(d,x+w*.5,yy+86,.70)
 tx(d,x+w/2,y+24,label,20)
 if mode=='absorbed':tx(d,x+w/2,y+h-26,'Bahan basah di dalam',18)
 elif mode=='surface':tx(d,x+w/2,y+h-26,'Air di permukaan',18)
 elif mode=='leak':tx(d,x+w/2,y+h-21,'Tetes terlihat di bawah',18)
def shapegrid(n,title,rows,ans,desc):
 w=1120;h=85+145*len(rows);im,d=base(w,h,title)
 for i,(lab,seq)in enumerate(rows):
  y=78+i*145;tx(d,52,y+61,lab,23);gap=(w-115)/len(seq)
  for j,k in enumerate(seq):
   x=90+j*gap;rect(d,(x,y,x+gap-12,y+132));tx(d,x+(gap-12)/2,y+18,['Awal','Saat ditekan','Setelah dilepas','Catatan berikutnya'][j],17);state(d,x+(gap-12)/2,y+78,k,.91)
 save(n,im,ans,desc)
icons(2,'Empat benda peraga',['wood','sponge','stone','ruler'],'Q','Q sponge.')
im,d=base(970,350,'Dua catatan air dan bahan')
for i,mode in enumerate(['absorbed','surface']):waterpanel(d,20+i*475,76,460,250,mode,'PQ'[i])
save(5,im,'P','P water inside, Q bead on top.')
shapegrid(8,'Dua bahan pada tiga waktu',[('P',['round','flat','flat']),('Q',['round','flat','round'])],'Q','Q returns to initial round shape.')
im,d=base(1150,590,'Bintang di balik empat lembar')
for i,l in enumerate('PQRS'):
 x=20+i%2*555;y=76+i//2*250;rect(d,(x,y,x+540,y+238));d.rectangle((x+150,y+35,x+390,y+190),fill='#d8e5ec',outline=ink,width=3)
 if l=='P':d.rectangle((x+150,y+35,x+390,y+190),fill='#a0876a',outline=ink,width=3)
 elif l=='Q':
  star(d,x+270,y+110,47,'#b6c3c5');d.rectangle((x+150,y+35,x+390,y+190),outline=ink,width=3)
  # visible diffuse star behind cloudy texture, deliberately masked
  for j in range(11):line(d,[(x+162,y+46+j*13),(x+378,y+46+j*13)],'#d1dce0',10)
 elif l=='R':star(d,x+270,y+110,52)
 else:
  star(d,x+270,y+110,52);d.rectangle((x+150,y+35,x+295,y+190),fill='#a0876a',outline=ink,width=2)
 tx(d,x+270,y+216,l,22)
save(11,im,'R','R entire star clearly visible; P no, Q diffuse, S partial.')
im,d=base(1140,390,'Empat catatan posisi benda')
for i,l in enumerate('PQRS'):
 x=20+i*278;rect(d,(x,76,x+263,370));d.rectangle((x+38,130,x+225,300),outline=ink,width=3,fill=pale);d.rectangle((x+41,185,x+222,296),fill='#bae0ef',outline=blue,width=2)
 pos={'P':(x+132,184),'Q':(x+132,277),'R':(x+132,236),'S':(x+132,111)}[l];xx,yy=pos;d.rectangle((xx-33,yy-16,xx+33,yy+16),fill=brown,outline=ink,width=2)
 tx(d,x+132,345,l,22)
save(14,im,'P','P partly above water, Q bottom, R underwater middle, S outside.')
icons(17,'Benda dan bahan',['ruler','spoon','wood','boxplastic'],'P dan S','P/S plastic.')
icons(20,'Bentuk setelah peragaan',['sheet','ball','flat','fold'],'S','S folded sheet.')
table(23,'Catatan tiga bahan',['Kartu','Apa yang terlihat'],[['P','Air tertahan di permukaan'],['Q','Air masuk; bagian dalam basah'],['R','Tidak tercatat air masuk']],'Q','Q absorption.',widths=[1,4])
table(26,'Empat kata sifat',['Kartu','Sifat'],[['P','Keras'],['Q','Tembus pandang'],['R','Lentur'],['S','Kasar']],'R','Flexible.')
table(29,'Empat kartu kata',['Kartu','Nama'],[['P','Kain'],['Q','Tas'],['R','Gelas'],['S','Meja']],'P','Material vs objects.')
table(31,'Dua sifat yang tercatat',['Bahan','Dapat ditekuk','Air meresap'],[['P','Ya','Ya'],['Q','Tidak','Tidak terlihat'],['R','Ya','Tidak terlihat'],['S','Tidak','Ya']],'R','R flexible, no absorption observed.')
im,d=base(970,350,'Dua model jendela')
for i,l in enumerate('PQ'):
 x=20+i*475;rect(d,(x,76,x+460,324));d.rectangle((x+90,114,x+370,255),fill='#cadbe2',outline=ink,width=5)
 tx(d,x+230,184,'BUKU',53,ink if l=='Q' else '#a3b9c2')
 if l=='P':d.rectangle((x+100,144,x+360,232),fill='#b7c9d1',outline='#bfd1d8');tx(d,x+230,184,'B U',32,'#c7d4d9')
 tx(d,x+230,297,l,22)
save(34,im,'Q','Only Q full BUKU clear.')
im,d=base(1170,352,'Air pada tiga lembar')
for i,mode in enumerate(['surface','absorbed','leak']):waterpanel(d,20+i*380,76,366,250,mode,'PQR'[i])
save(37,im,'R','R drops beneath sheet.')
table(40,'Perubahan bentuk yang dilaporkan',['Bahan','Saat ditekan','Setelah dilepas'],[['P','Berubah','Tetap bentuk baru'],['Q','Tidak berubah','Sama sejak awal'],['R','Berubah sebagian','Tidak kembali'],['S','Berubah','Kembali ke awal']],'S','S changed then recovered.')
table(42,'Catatan dua pemakaian',['Kartu','Menyerap air','Pemakaian 1','Pemakaian 2'],[['P','Ya','Utuh','Robek'],['Q','Ya','Utuh','Utuh'],['R','Tidak','Utuh','Utuh'],['S','Ya','Utuh','Belum diketahui']],'Q','Q absorbs and both intact.')
icons(45,'Benda dan bahan',['boxcard','sheet','wood','boxplastic'],'P dan Q','Cardboard both with different form.')
table(48,'Catatan benda di air',['Kartu','Sifat bahan','Posisi benda'],[['P','Keras','Di dasar'],['Q','Keras','Mengapung'],['R','Lunak','Mengapung'],['S','Lunak','Di dasar']],'Q','Hard and afloat.')
table(51,'Dua ciri bahan',['Kartu','Tembus pandang','Lentur'],[['P','Ya','Belum diketahui'],['Q','Ya','Tidak (kaku)'],['R','Belum diketahui','Ya'],['S','Ya','Ya']],'P','Clear, flexibility unknown.')
im,d=base(1010,560,'Bagian air yang tertahan pada catatan')
for i,(l,v)in enumerate([('P',4),('Q',2),('R',3),('S',0)]):
 y=78+i*112;rect(d,(20,y,990,y+102));tx(d,70,y+50,l,23)
 if v:
  for j in range(v):drop(d,220+j*155,y+44,.74)
 else:tx(d,285,y+51,'0 bagian tertahan',23)
save(54,im,'S','Retained units P4 Q2 R3 S0.')
table(57,'Dua sifat bahan',['Kartu','Keras atau empuk','Tembus pandang'],[['P','Keras','Ya'],['Q','Empuk','Tidak'],['R','Keras','Tidak'],['S','Empuk','Ya']],'R','Hard opaque.')
table(61,'Catatan bahan untuk sampul model',['Kartu','Lentur','Air menembus','Tepi diperiksa guru'],[['P','Ya','Ya','Aman'],['Q','Tidak','Tidak','Aman'],['R','Ya','Tidak','Belum diperiksa'],['S','Ya','Tidak','Aman']],'S','3 criteria.')
table(63,'Bagian air tertahan pada dua pemakaian',['Kartu','Pertama','Kedua','Keadaan akhir'],[['P',3,1,'Utuh'],['Q',1,1,'Utuh'],['R',3,3,'Utuh'],['S',2,2,'Robek']],'R','Equal absorption >=2 and intact.')
shapegrid(65,'Empat catatan bentuk',[('P',['round','flat','flat']),('Q',['round','flat','round']),('R',['round','round','round']),('S',['round','flat','square'])],'Q','Round-flat-round only.')
table(67,'Ukuran sampel dan bagian air tertahan',['Lembar','Ukuran sampel','Air tertahan'],[['P','4 satuan','2 bagian'],['Q','2 satuan','2 bagian'],['R','3 satuan','3 bagian'],['S','4 satuan','4 bagian']],'P dan S','Same size different retention.')
table(69,'Tiga catatan keadaan air',['Kartu','Tetes di atas','Tetes di bawah','Bagian dalam'],[['P','Ada','Tidak terlihat','Sudah diperiksa'],['Q','Ada','Tidak terlihat','Belum diperiksa'],['R','Ada','Ada','Belum diperiksa'],['S','Tidak terlihat','Tidak terlihat','Belum diperiksa']],'Q','Top yes bottom not seen inside unknown.')
table(71,'Dua sifat lembar',['Kartu','Bentuk','Pandangan'],[['P','Lentur','Buram'],['Q','Kaku','Jernih'],['R','Kaku','Buram'],['S','Lentur','Jernih']],'R dan Q','Rigid opaque then rigid clear.')
shapegrid(73,'Bentuk pada tiga waktu',[('P',['square','flat','flat']),('Q',['square','square','square']),('R',['square','flat','square']),('S',['square','flat','oval'])],'Q dan R','Q unchanged R changed and recovered.')
table(75,'Air pada tiap sampel (bagian)',['Sampel','Tertahan di bahan','Sisa di luar'],[['P',3,2],['Q',4,1],['R',2,3],['S',1,4]],'P','At least3 retained and outside2.')
table(77,'Sifat dan bentuk setelah tekanan',['Kartu','Sifat yang tercatat','Setelah tekanan dilepas'],[['P','Lunak','Tidak kembali'],['Q','Lunak','Kembali ke awal'],['R','Kaku','Tidak berubah sejak awal'],['S','Lunak','Kembali ke awal']],'Q dan S','Two soft + recovery.')
table(79,'Tiga sifat lembar',['Kartu','Bentuk','Pandangan','Air menembus'],[['P','Lentur','Jernih','Tidak'],['Q','Lentur','Buram','Ya'],['R','Lentur','Buram','Tidak'],['S','Kaku','Buram','Tidak']],'R','Only flexible opaque no leak.')
table(81,'Keadaan setelah terkena air',['Kartu','Air di dalam bahan','Tetes keluar dari bawah'],[['P','Terlihat','Terlihat'],['Q','Tidak terlihat','Tidak terlihat'],['R','Belum diperiksa','Tidak terlihat'],['S','Terlihat','Tidak terlihat']],'S','Inside wet, no bottom drop.')
table(83,'Data penggunaan model',['Kartu','Bentuk saat memuat dua kartu','Jumlah pemakaian utuh'],[['P','Berubah','3'],['Q','Tetap','3'],['R','Tetap','2'],['S','Belum diketahui','3']],'Q','Shape fixed, 3 intact.')
table(85,'Catatan pandangan sebelum dan sesudah',['Kartu','Awal','Akhir','Lembar dasar'],[['P','Terbaca','Terbaca','Sama'],['Q','Terbaca','Tidak terlihat','Berbeda'],['R','Terbaca','Tidak terlihat','Sama'],['S','Tidak terlihat','Tidak terlihat','Sama']],'R','Clear then hidden base same.')
table(87,'Lima benda dan sifat',['Kartu','Bahan','Sifat'],[['P','Plastik','Lentur'],['Q','Plastik','Kaku'],['R','Kain','Lentur'],['S','Kayu','Kaku'],['T','Plastik','Lentur']],'dua','P/T plastic flexible.')
table(89,'Pilihan dua lapisan model',['Paket','Lapisan luar','Lapisan dalam'],[['P','Menahan tetesan','Menyerap air'],['Q','Menyerap air','Menahan tetesan'],['R','Menahan tetesan','Menahan tetesan'],['S','Menyerap air','Menyerap air']],'P','Functions correct.')
table(91,'Data bahan model penanda',['Kartu','Bentuk','Pandangan','Massa (satuan)'],[['P','Kaku','Buram',4],['Q','Kaku','Buram',3],['R','Kaku','Jernih',3],['S','Lentur','Buram',2]],'Q','Rigid opaque mass<=3.')
table(93,'Catatan sebelum dan sesudah',['Kartu','Awal','Akhir'],[['P','Kotak kecil karton','Kotak kecil karton'],['Q','Kotak kecil karton','Lembar plastik'],['R','Kotak kecil karton','Kotak kecil kayu'],['S','Kotak kecil karton','Kotak kecil plastik']],'S','Same form, cardboard to plastic.')
table(95,'Catatan tiga sifat',['Kartu','Kelenturan','Menyerap air','Bentuk kembali'],[['P','Lentur','Ya','Belum diketahui'],['Q','Kaku','Belum diketahui','Belum diketahui'],['R','Lentur','Belum diketahui','Belum diketahui'],['S','Lentur','Belum diketahui','Ya']],'R','Lentur, others unknown.')
shapegrid(97,'Catatan bentuk yang lengkap dan belum lengkap',[('P',['round','flat','round']),('Q',['round','round','round']),('R',['round','flat','flat']),('S',['round','unknown','round'])],'S','S unknown pressure-state; endpoints same.')
table(100,'Sifat tiga bagian model',['Paket','Bagian 1','Bagian 2','Bagian 3'],[['P','Kaku','Buram','Empuk'],['Q','Buram','Kaku','Empuk'],['R','Jernih','Kaku','Empuk'],['S','Buram','Kaku','Keras']],'Q','Opaque, rigid, soft sequence.')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'sa1-05.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'85','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original property diagrams and hypothetical ordinary-material model records; no hazardous material or structural testing.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
