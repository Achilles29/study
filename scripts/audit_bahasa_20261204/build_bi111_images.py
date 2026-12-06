"""Original SD2 observation, report and evidence cards."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-111';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/07-membedakan-fakta-sederhana-dan-pendapat';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#283d51';blue='#4690b8';yellow='#efc85b';green='#6da781';red='#c9625d';pale='#fffdf6';bg='#eff5f8';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def tx(d,x,y,t,z=24,c=ink):d.multiline_text((x,y),str(t),font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=4)
def rect(d,b,c=pale):d.rounded_rectangle(b,radius=9,fill=c,outline='#a0b7c7',width=3)
def line(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def base(w,h,t):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);tx(d,w/2,36,t,29);return im,d
def shape(d,x,y,k,r=36):
 if k=='c':d.ellipse((x-r,y-r,x+r,y+r),fill=blue,outline=ink,width=2)
 elif k=='q':d.rectangle((x-r,y-r,x+r,y+r),fill=green,outline=ink,width=3)
 elif k=='t':d.polygon([(x,y-r),(x+r,y+r),(x-r,y+r)],fill=red,outline=ink)
 elif k=='s':
  pts=[(x+(r if j%2==0 else .43*r)*math.cos(j*math.pi/5-math.pi/2),y+(r if j%2==0 else .43*r)*math.sin(j*math.pi/5-math.pi/2))for j in range(10)]
  d.polygon(pts,fill=yellow,outline=ink)
 else:tx(d,x,y,k,42)
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'bi2-07.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-bindo-fakta-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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
def compare(n,title,rows,ans,desc):
 cols=max(len(seq)for _,seq in rows);w=1160;h=100+len(rows)*132;im,d=base(w,h,title);gap=(w-215)/cols
 for i in range(cols):tx(d,195+(i+.5)*gap,78,str(i+1),22)
 for j,(lab,seq)in enumerate(rows):
  y=92+j*132;tx(d,94,y+53,lab,23)
  for i,k in enumerate(seq):
   x=195+i*gap;rect(d,(x,y,x+gap-12,y+107));shape(d,x+(gap-12)/2,y+53,k,35)
 save(n,im,ans,desc)

def board(n,title,shapes,desc):
 w=1160;h=360 if len(shapes)<=4 else 480;im,d=base(w,h,title);rect(d,(35,78,w-35,h-25), '#e5dbc7');cols=min(4,len(shapes));gap=(w-100)/cols
 for i,k in enumerate(shapes):
  x=50+(i%cols)*gap;y=105+(i//cols)*162;rect(d,(x,y,x+gap-16,y+140),'#ffffff');shape(d,x+(gap-16)/2,y+70,k,45)
 save(n,im,author[n],desc)
def twopanels(n,title,labels,seqs,desc):
 w=1160;im,d=base(w,440,title)
 for j,(lab,seq)in enumerate(zip(labels,seqs)):
  x=35+j*565;rect(d,(x,88,x+525,410));tx(d,x+262,125,lab,27)
  gap=480/max(len(seq),1)
  for i,k in enumerate(seq):shape(d,x+22+(i+.5)*gap,255,k,45)
 save(n,im,author[n],desc)
im,d=base(1160,410,'Benda di atas meja');d.rounded_rectangle((130,270,1030,310),radius=9,fill='#cfaf8c',outline=ink,width=3);line(d,[(200,310),(200,370)],ink,9);line(d,[(960,310),(960,370)],ink,9)
for i,col in enumerate([blue,red,green]):
 x=300+200*i;rect(d,(x,128,x+130,270),col);line(d,[(x+16,137),(x+16,261)],ink,3)
save(1,im,author[1],'three distinct books on table')
im,d=base(1160,400,'Rak pot');d.rounded_rectangle((70,290,1090,325),radius=6,fill='#c6ad96',outline=ink,width=3)
for i in range(4):
 x=190+260*i;d.polygon([(x-56,220),(x+56,220),(x+40,288),(x-40,288)],fill='#cf886d',outline=ink);line(d,[(x,220),(x,147)],green,6);d.ellipse((x-38,155,x,196),fill=green,outline=ink);d.ellipse((x,169,x+38,209),fill=green,outline=ink)
save(3,im,author[3],'four pots on rack')
table(8,'Dua catatan ruang baca',['Catatan','Isi'],[['P','Papan: membaca bersama pukul 08.00.'],['Q','Menurut Dita, ruang baca ini nyaman.']],author[8],'Q opinion P schedule',widths=[1,4])
im,d=base(1160,370,'Ilustrasi akuarium');rect(d,(80,90,1080,330),'#dceff5')
for i,col in enumerate([red,'#ffffff',red]):
 x=325+i*245;y=195+(i%2)*45;d.ellipse((x-65,y-36,x+65,y+36),fill=col,outline=ink,width=3);d.polygon([(x-60,y),(x-120,y-42),(x-120,y+42)],fill=col,outline=ink);d.ellipse((x+30,y-14,x+43,y-1),fill=ink)
save(10,im,author[10],'two red and one white fish')
im,d=base(1120,350,'Pengumuman kegiatan');rect(d,(60,80,1060,320));tx(d,560,145,'Lomba gambar',40);tx(d,560,241,'Hari: Sabtu',36);save(12,im,author[12],'announcement Saturday schedule')
table(16,'Daftar peminjaman rekaan',['Nama','Hari','Buku'],[['Lani','Senin','2'],['Bimo','Selasa','1'],['Sari','Rabu','3']],author[16],'Lani Monday 2')
im,d=base(1160,380,'Kartu hasil pengukuran');rect(d,(50,85,1110,350));d.rounded_rectangle((240,125,920,178),radius=8,fill=green,outline=ink,width=3);tx(d,580,222,'Panjang pita: 20 sentimeter',30);tx(d,580,300,'Wina: “Pita ini sangat cantik.”',28);save(20,im,author[20],'20 cm and opinion Wina')
twopanels(38,'Dua kelompok bentuk',['Bintang','Lingkaran'],[['s','s','s'],['c','c']],'three stars two circles')
im,d=base(1160,430,'Kartu keterangan panjang')
for j,(lab,L,col,width)in enumerate([('P',12,blue,600),('Q',10,green,500)]):
 y=105+j*143;tx(d,115,y+53,lab,30);rect(d,(205,y+15,205+width,y+82),col);tx(d,960,y+51,f'{L} cm',32)
save(39,im,author[39],'P 12 Q 10, proportionate drawn lengths')
board(45,'Papan empat karya',['c','q','s','t'],'four works star circle square triangle')
table(54,'Catatan perpindahan kartu',['Kartu','Kelompok awal','Kelompok akhir'],[['Bintang','P','Q'],['Kotak','Q','Q']],author[54],'star P to Q, square remains Q')
twopanels(61,'Dua kartu gambar',['P','Q'],[['s','c','q','t'],['s','c','q']],'P four Q three')
table(64,'Perbandingan pilihan cerita',['Nama','Sebelum','Sesudah'],[['Nia','Ikan','Kapal'],['Dito','Ikan','Ikan'],['Wina','Kapal','Ikan'],['Raka','Kapal','Kapal']],author[64],'Nia Wina change, Dito Raka unchanged')
im,d=base(1160,445,'Label dan hasil pemeriksaan');rect(d,(35,85,560,410));rect(d,(600,85,1125,410));tx(d,297,130,'Label kotak',26);tx(d,863,130,'Isi diperiksa',26);rect(d,(125,185,470,323),'#e2c49a');tx(d,298,250,'Isi 5 kartu',38)
for j in range(4):
 x=675+(j%2)*205;y=172+(j//2)*111;rect(d,(x,y,x+150,y+93),'#ffffff');shape(d,x+75,y+46,['s','c','t','q'][j],28)
save(69,im,author[69],'label 5 actual four pictured cards')
table(73,'Catatan dua kelompok',['Kelompok','Pilihan cerita Bulan','Pilihan cerita Kapal'],[['A','Fira, Danu','Nita'],['B','Belum dicatat','Belum dicatat']],author[73],'A chosen B unrecorded',widths=[1,2,2])
im,d=base(1160,440,'Dua gambar buku');rect(d,(35,85,560,410));rect(d,(600,85,1125,410));tx(d,297,125,'P — sampul',26);tx(d,863,125,'Q — punggung dan label',26);rect(d,(185,155,410,365),blue);shape(d,297,263,'s',65);rect(d,(755,155,835,365),green);rect(d,(866,220,1090,299),'#ffffff');tx(d,978,260,'24 halaman',28);save(77,im,author[77],'P cover star no count, Q spine and 24 pages label')
im,d=base(1160,490,'Papan karya sebelum dan sesudah')
for j,lab in enumerate(['Awal','Baru']):
 x=30+j*570;rect(d,(x,84,x+550,465),'#e7ddc9');tx(d,x+275,119,lab,27)
 for i,(col,row,k)in enumerate([(0,0,'c'),(1,0,'s'if j==0 else None),(2,0,'q'),(0,1,'t'),(1,1,None if j==0 else 's'),(2,1,None)]):
  xx=x+35+col*163;yy=154+row*147;rect(d,(xx,yy,xx+145,yy+125),'#ffffff')
  if k:shape(d,xx+72,yy+62,k,37)
save(82,im,author[82],'star moves upper to lower, other shapes fixed')
board(87,'Bintang dan lingkaran pada papan',['s','c','s','c','s','c'],'three each')
twopanels(96,'Ilustrasi dari dua pengamatan',['Pagi','Siang'],[['s','s','s'],['s','s']],'three stars morning two noon, unknown cause')
table(99,'Dua catatan tentang papan karya',['Penulis','Hasil hitung','Gambar paling indah menurut penulis'],[['Rafi','6','Pohon'],['Sari','6','Kapal']],author[99],'both 6, Rafi tree Sari boat',widths=[1,1,3])
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'bi2-07.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'111','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original visual evidence, observation cards, records and before/after illustrations.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
