"""Original observation, incomplete-information and evidence comparison diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-78';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/informatika-dan-literasi-digital/06-berkomunikasi-dengan-sopan';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#273b51';blue='#438fbd';red='#d45e68';green='#67a16d';yellow='#edc653';grey='#a6abb3';bg='#edf5fa';pale='#fffdf7';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
cl={'B':blue,'R':red,'G':green,'Y':yellow}
def txt(d,p,t,z=24,c=ink):d.text(p,t,font=ImageFont.truetype(font,z),fill=c,anchor='mm')
def ln(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def circ(d,x,y,r,c=pale):d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
def rect(d,b,c=pale,r=10):d.rounded_rectangle(b,radius=r,fill=c,outline='#94aebd',width=3)
def shape(d,x,y,k,c,s=1):
 r=31*s
 if k=='C':circ(d,x,y,r,c)
 elif k=='S':d.rectangle((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
 elif k=='T':d.polygon([(x,y-r*1.13),(x-r,y+r*.85),(x+r,y+r*.85)],fill=c,outline=ink)
 elif k=='*':
  pts=[(x+(r if i%2==0 else r*.45)*math.cos(i*math.pi/5-math.pi/2),y+(r if i%2==0 else r*.45)*math.sin(i*math.pi/5-math.pi/2))for i in range(10)]
  d.polygon(pts,fill=c,outline=ink)
 else:raise ValueError(k)
def book(d,x,y,c,s=1):
 d.rounded_rectangle((x-25*s,y-33*s,x+25*s,y+33*s),radius=4,fill=c,outline=ink,width=3)
 ln(d,[(x-16*s,y-31*s),(x-16*s,y+31*s)],ink,3)
 ln(d,[(x-6*s,y-15*s),(x+16*s,y-15*s)],'#fffdf7',3)
def arrow(d,x,y,k):
 dx,dy={'R':(47,0),'L':(-47,0),'U':(0,-47),'D':(0,47)}[k];p=(x-dx,y-dy);q=(x+dx,y+dy)
 ln(d,[p,q],blue,7);x,y=q;a=math.atan2(dy,dx);d.polygon([q,(x-18*math.cos(a-.48),y-18*math.sin(a-.48)),(x-18*math.cos(a+.48),y-18*math.sin(a+.48))],fill=blue)
def base(w,h,title):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);txt(d,(w/2,36),title,29);return im,d
def card(d,x,y,w,h,k):
 rect(d,(x,y,x+w,y+h))
 if k:txt(d,(x+(60 if len(k)>1 else 24),y+24),k,23)
files={};rec={}
author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'id1-06.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);name=f'revisi-digital-pesan-{n:03}.png';b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();rec[str(n)]=dict(file=name,answer=ans,description=desc)
def tile(d,x,y,w,h,l='',c=pale,sh=None,col='B',size=1,dots=None,mark=None,lined=False,status=None,frame='S'):
 if status:d.rounded_rectangle((x-7,y-7,x+w+7,y+h+7),radius=12,fill=status)
 if frame=='C':d.ellipse((x,y,x+w,y+h),fill=c,outline=ink,width=3)
 else:d.rounded_rectangle((x,y,x+w,y+h),radius=8,fill=c,outline=ink,width=3)
 if lined:
  for xx in range(x+10,x+w-5,13):
   ln(d,[(xx,y+3),(xx,y+13)],ink,2);ln(d,[(xx,y+h-13),(xx,y+h-3)],ink,2)
 if l:txt(d,(x+w/2,y+h-20),l,21)
 if sh:shape(d,x+w/2,y+h/2-9,sh,cl[col],size)
 if dots is not None:
  for j in range(dots):circ(d,x+w/2+(j-(dots-1)/2)*24,y+h/2-10,7,ink)
 if mark:shape(d,x+21,y+20,mark,ink,.42)
def choices(n,title,items,ans,desc):
 im,d=base(900,320,title)
 for i,v in enumerate(items):
  tile(d,30+216*i,100,192,190,**v)
 save(n,im,ans,desc)
def device(d,cx,cy,k,s=1):
 # generic pictograms, not branded interface
 def box(x1,y1,x2,y2,col=pale,r=6):d.rounded_rectangle((cx+x1*s,cy+y1*s,cx+x2*s,cy+y2*s),radius=max(1,round(r*s)),fill=col,outline=ink,width=max(1,round(3*s)))
 def line(pts,c=ink,w=3):ln(d,[(cx+x*s,cy+y*s)for x,y in pts],c,max(1,round(w*s)))
 def circle(x,y,r,c):circ(d,cx+x*s,cy+y*s,r*s,c)
 def word(x,y,t,z=21,c=ink):txt(d,(cx+x*s,cy+y*s),t,max(10,round(z*s)),c)
 if k=='printer':
  box(-68,-26,68,43,'#a9bac6');box(-41,-69,41,-27,pale,2);line([(-50,19),(50,19)]);box(-44,21,44,70,pale,2);line([(-31,39),(30,39)],blue,3);line([(-31,49),(20,49)],blue,3);circle(47,-10,5,green)
 elif k=='kamera':
  box(-63,-41,63,48,'#b6c3ca');box(-39,-59,-13,-40,'#b6c3ca');circle(12,4,34,'#566e87');circle(12,4,21,'#8ebbd4');circle(44,-27,5,yellow)
 elif k=='mic':
  box(-19,-57,19,3,'#a8bfcb',16);line([(-30,-5),(-30,15),(0,32),(30,15),(30,-5)],ink,4);line([(0,32),(0,55),(-25,55),(25,55)],ink,4)
 elif k=='mouse':
  box(-37,-57,37,55,'#b5c7cf',30);line([(0,-55),(0,-5)],ink,3);line([(-34,-5),(34,-5)],ink,2)
 elif k=='store':
  box(-65,-42,65,53,'#b5c7cf',6);box(-48,-28,48,-6,pale,3);word(0,24,'Simpan',15)
 elif k=='speaker':
  box(-39,-64,39,64,'#b4c4ce',10);circle(0,-28,15,'#536b82');circle(0,27,24,'#536b82')
 elif k=='keyboard':
  box(-79,-42,79,42,'#bac8d1')
  for j in range(3):
   for i in range(7):box(-66+i*19,-31+j*22,-50+i*19,-13+j*22,pale,1)
 elif k=='ruler':
  box(-78,-23,78,23,yellow,4)
  for i in range(11):
   x=-65+i*13;line([(x,-18),(x,-1 if i%5==0 else -8)],ink,2)
   if i%5==0:word(x,11,str(i),11)
 elif k in ['screen','tablet']:
  box(-76,-55,76,47,'#809aae',10);box(-65,-44,65,36,'#dcecf4',3)
  shape(d,cx-29*s,cy-5*s,'C',blue,.7*s);shape(d,cx+27*s,cy-5*s,'T',green,.7*s)
  if k=='screen':line([(0,48),(0,63),(-30,63),(30,63)],ink,5)
 elif k=='audio':
  box(-39,-62,39,64,'#a7b9c7',10);box(-27,-48,27,-8,pale,3);circle(0,28,14,red);line([(-17,53),(17,53)],ink,2)
 elif k=='pencil':
  box(-11,-53,11,48,yellow,2);d.polygon([(cx-11*s,cy-53*s),(cx,cy-71*s),(cx+11*s,cy-53*s)],fill='#d4bc8f',outline=ink)
 elif k=='clock':
  circle(0,0,57,pale);line([(0,-38),(0,0),(28,3)],ink,4);word(0,-49,'12',12);word(49,0,'3',12)
 elif k=='fileaudio':
  box(-64,-48,64,48,'#dce8ef')
  d.polygon([(cx-47*s,cy-14*s),(cx-47*s,cy+14*s),(cx-23*s,cy)],fill=blue,outline=ink)
  pts=[(-12,0),(-4,-13),(5,14),(14,-23),(23,16),(32,-9),(44,0)]
  line(pts,blue,3)
 else:raise ValueError(k)
def devcards(n,title,ks,ans,desc,labels=None,caption=False):
 im,d=base(1000,365,title)
 for i,k in enumerate(ks):
  x=25+i*245;tile(d,x,90,230,245,labels[i] if labels else '')
  device(d,x+115,192,k,.95)
  if caption:txt(d,(x+115,285),{'printer':'Printer','kamera':'Kamera','speaker':'Speaker','keyboard':'Papan ketik','ruler':'Penggaris','audio':'Perekam','screen':'Layar','tablet':'Tablet','pencil':'Pensil','clock':'Jam','fileaudio':'Rekaman'}[k],20)
 save(n,im,ans,desc)
def tag(d,x,y,k):txt(d,(x,y),k,24)
def straight(d,x1,y1,x2,y2):
 ln(d,[(x1,y1),(x2,y2)],ink,4);a=math.atan2(y2-y1,x2-x1);d.polygon([(x2,y2),(x2-15*math.cos(a-.5),y2-15*math.sin(a-.5)),(x2-15*math.cos(a+.5),y2-15*math.sin(a+.5))],fill=ink)
def person(d,cx,cy,c,s=1):
 circ(d,cx,cy-43*s,27*s,'#e6be9e');d.rounded_rectangle((cx-36*s,cy-10*s,cx+36*s,cy+60*s),radius=12,fill=c,outline=ink,width=3)
 circ(d,cx-9*s,cy-47*s,2.5*s,ink);circ(d,cx+9*s,cy-47*s,2.5*s,ink)
def table(n,title,headers,rs,ans,desc,w=1000):
 h=75+80*(len(rs)+1);im,d=base(w,h,title);card(d,25,75,w-50,h-85,'');cw=(w-80)/len(headers)
 for j,l in enumerate(headers):txt(d,(40+cw*(j+.5),115),l,23 if len(l)<15 else 18)
 for i,row in enumerate(rs):
  y=75+80*(i+1);ln(d,[(40,y),(w-40,y)],'#9ab4c4',2)
  for j,l in enumerate(row):txt(d,(40+cw*(j+.5),y+40),str(l),23 if len(str(l))<15 else 17)
 save(n,im,ans,desc)
def textscreen(d,x,y,t,s=1,touch=False):
 d.rounded_rectangle((x-130*s,y-95*s,x+130*s,y+95*s),radius=10,fill='#a9c0ce',outline=ink,width=3)
 d.rectangle((x-116*s,y-80*s,x+116*s,y+80*s),fill=pale,outline=ink,width=2)
 yy=y-30*s if touch else y
 txt(d,(x,yy),t,int(35*s))
 if touch:
  for j,k in enumerate('ABCD'):
   xx=x+(j-1.5)*49*s;d.rectangle((xx-22*s,y+18*s,xx+22*s,y+60*s),fill='#e1ebf0',outline=ink,width=2);txt(d,(xx,y+39*s),k,int(21*s))
def wrapped(d,t,w,size=29):
 fontobj=ImageFont.truetype(font,size)
 lines=[];cur=''
 for word in t.split():
  a=(cur+' '+word).strip()
  if cur and fontobj.getlength(a)>w:lines.append(cur);cur=word
  else:cur=a
 if cur:lines.append(cur)
 return lines
def block(d,x,y,w,h,t,size=29,c=ink):
 # center wrapped line block, maintain explicit separate paragraphs where requested
 ls=[]
 for line in t.split('\n'):ls.extend(wrapped(d,line,w-20,size) if line else [''])
 lead=size*1.42
 assert len(ls)*lead<=h,(t,len(ls),h,size)
 for j,line in enumerate(ls):txt(d,(x+w/2,y+h/2+(j-(len(ls)-1)/2)*lead),line,size,c)
def messagechoices(n,title,items,ans,desc,header=None,w=1040,h=None):
 if not h:h=160+len(items)*138+(100 if header else 0)
 im,d=base(w,h,title);y=75
 if header:
  card(d,25,y,w-50,100,'');block(d,60,y+8,w-120,84,header,24);y+=115
 rh=(h-y-20)/len(items)
 for i,(l,t)in enumerate(items):
  yy=y+i*rh;card(d,25,yy,w-50,rh-12,'');tag(d,72,yy+(rh-12)/2,l)
  block(d,128,yy+8,w-178,rh-28,t,28)
 save(n,im,ans,desc)
def messages(n,title,items,ans,desc,w=1000,h=None):
 if not h:h=100+len(items)*145
 im,d=base(w,h,title);rh=(h-90)/len(items)
 for i,(who,t) in enumerate(items):
  yy=75+i*rh;card(d,25,yy,w-50,rh-12,'');txt(d,(155,yy+30),who,24)
  block(d,260,yy+8,w-320,rh-28,t,28)
 save(n,im,ans,desc)
messagechoices(3,'Dua kartu permintaan',[('P','Boleh kupakai bukunya sekarang?'),('Q','Boleh kupakai setelah kamu selesai?')],'Q','Q requests after other finishes.')
messagechoices(6,'Empat pengingat kelompok',[('P','Jangan lupa pensil warna, ya.'),('Q','Jangan lupa membawa benda itu besok.'),('R','Jangan lupa membawa pensil warna besok.'),('S','Jangan lupa membawa sesuatu, ya.')],'R','R contains object and time.')
messages(9,'Percakapan pada kartu',[('Dita','Bu, bagaimana cara memilih judul?'),('Guru','Pilih judul yang sesuai gambar.'),('Dita','...')],'Terima kasih, Bu. Saya akan mencoba.','Question followed by teacher explanation.')
messagechoices(12,'Empat kartu tujuan',[('P','Untuk: Guru kelas'),('Q','Untuk: Kelompok'),('R','Untuk: Perpustakaan'),('S','Untuk: Catatan sendiri')],'P','Teacher destination P.')
im,d=base(1000,475,'Pertanyaan dan barang Rani')
card(d,25,75,950,125,'');block(d,50,86,900,100,'Kamu membawa buku merah?',30)
card(d,25,230,950,220,'');txt(d,(250,273),'Barang Rani',26);book(d,625,337,red,1.5);txt(d,(625,423),'Buku merah',24)
save(15,im,'Ya, aku membawa buku merah.','Question + Rani red book.')
def turns(n,title,names,dones,ans,desc):
 im,d=base(880,540,title);txt(d,(440,84),'✓ Sudah berbicara      ○ Belum',23)
 for i,(name,done)in enumerate(zip(names,dones)):
  yy=120+i*96;card(d,70,yy,740,80,'');txt(d,(180,yy+40),str(i+1),24);txt(d,(435,yy+40),name,30)
  if done:txt(d,(700,yy+40),'✓',40,green)
  else:circ(d,700,yy+40,18,pale)
 save(n,im,ans,desc)
turns(18,'Urutan giliran diskusi',['Rani','Bima','Dita','Tio'],[True,False,False,False],'Bima','Only first done, next Bima.')
im,d=base(1000,730,'Pertanyaan dan empat kartu balasan')
card(d,25,75,950,165,'');circ(d,160,157,51,blue);circ(d,160,157,21,pale);txt(d,(610,155),'Apa bentuk roda pada gambar?',28)
for i,(l,t)in enumerate(zip('PQRS',['Roda berwarna biru.','Roda berbentuk lingkaran.','Ada dua buku.','Judul cerita Hujan.'])):
 yy=270+i*107;card(d,25,yy,950,94,'');tag(d,72,yy+47,l);block(d,130,yy+8,800,78,t,28)
save(21,im,'Q','Q round shape of illustrated wheel.')
messages(24,'Pesan latihan',[('Pesan','Bawa buku gambar.')],'Kapan buku gambar dibawa?','Object given, time missing.',h=250)
im,d=base(1000,420,'Draf sebelum diserahkan')
card(d,25,75,950,125,'');block(d,50,85,900,100,'Bu, boleh saya bertanya tentang gambar?',30)
for i,(t,done)in enumerate([('Draf ditulis',True),('Draf dibaca ulang',False)]):
 yy=225+i*85;card(d,25,yy,950,72,'');txt(d,(355,yy+36),t,26)
 if done:txt(d,(825,yy+36),'✓',37,green)
 else:txt(d,(725,yy+36),'Belum dibaca ulang',22,red)
save(27,im,'membaca ulang draf','Draft exists, reread status not done.')
messagechoices(30,'Dita mendapat bantuan memilih judul',[('P','Terima kasih sudah meminjamkan buku.'),('Q','Terima kasih sudah memberi pensil.'),('R','Boleh pilih warna lain?'),('S','Terima kasih sudah membantu memilih judul.')],'S','S names actual help.')
messages(31,'Dua sumber informasi',[('Guru','Tugas dikumpulkan Jumat.'),('Kelompok','Tugas dikumpulkan Kamis.')],'Di pengumuman guru tertulis Jumat. Mari kita cek lagi.','Teacher Friday, group Thursday.')
messagechoices(34,'Dua balasan tentang warna',[('P','Aku memilih warna hitam.'),('Q','Aku usul hitam agar tulisan terlihat pada latar terang.')],'Q','Q provides readability reason.')
table(37,'Peran yang tersedia',['Peran','Anggota'],[['Menulis','Rani'],['Menggambar','Bima'],['Membaca','Tio'],['Periksa judul','Belum dipilih']],'Dita, apakah kamu ingin membantu memeriksa judul?','Only check title unassigned.')
messages(40,'Percakapan tentang buku',[('Guru','Siapa membawa buku cerita?'),('Dita','Aku membawa buku cerita.'),('Rani','...')],'Aku tidak membawa buku cerita.','Question about books, Rani has pencil only per stem.')
messagechoices(43,'Dua contoh pesan',[('P','Tunggu!'),('Q','Tunggu sebentar, ya.')],'apakah penulis sedang marah','Exclamation alone not evidence of emotion.')
messagechoices(45,'Empat draf koreksi',[('P','Bawa buku 2.'),('Q','Bawa buku 4.'),('R','Maaf, nomor tadi keliru.'),('S','Maaf, buku 4, bukan buku 2.')],'S','S corrects previous number explicitly.',header='Pesan lama: Bawa buku 2. Nomor yang benar: 4.')
table(47,'Tujuan dan isi empat draf',['Draf','Tujuan','Isi pertanyaan'],[['P','Guru kelas','Halaman 5'],['Q','Kelompok','Halaman 4'],['R','Guru kelas','Halaman 4'],['S','Kelompok','Halaman 5']],'R','R teacher and page4.')
messagechoices(49,'Empat draf pertanyaan',[('P','Bu, apakah kami membuat gambar? Apakah judul perlu ditulis?'),('Q','Bu, apakah judul perlu ditulis?'),('R','Bu, apakah kami membuat gambar?'),('S','Bu, judul sudah ditulis.')],'Q','Q only title question and address.',h=800)
table(52,'Jadwal dari guru',['Hari','Kegiatan'],[['Selasa','Membaca'],['Rabu','Menggambar']],'Menurut jadwal guru, menggambar hari Rabu.','Drawing Wednesday.')
table(55,'Daftar giliran membaca',['Giliran','Nama'],[['1','Tio'],['2','Dita'],['3','Bima'],['4','Tio']],'ganti salah satu giliran Tio menjadi Rani','Tio twice Rani absent.')
messagechoices(57,'Pilihan draf kelompok',[('P','Gambar belum lengkap. Bisa bantu?'),('Q','Gambar perlu selesai sebelum pulang.'),('R','Gambar belum lengkap. Bisa kita selesaikan bersama sebelum pulang?'),('S','Gambar belum lengkap. Bisa kita selesaikan besok?')],'R','R task, request, before departure.',h=820)
messagechoices(60,'Empat permintaan meminjam buku',[('P','Selamat pagi. Boleh kupinjam buku?'),('Q','Boleh kupinjam buku nomor 3?'),('R','Selamat pagi. Ini buku nomor 3.'),('S','Selamat pagi. Boleh kupinjam buku nomor 3?')],'S','S greeting, book3 and permission.',h=730)
messagechoices(61,'Empat draf pertanyaan',[('P','Selamat pagi, Bu. Apakah halaman 4 perlu gambar?'),('Q','Apakah halaman 5 perlu gambar?'),('R','Selamat pagi, Bu. Apakah halaman 5 perlu gambar?'),('S','Selamat pagi, Bu. Apakah halaman 5 perlu gambar? Apakah perlu judul?')],'R','R greeting one question on page5.',h=820)
messagechoices(64,'Jadwal dan draf pemberitahuan',[('P','Membaca Selasa, menggambar Rabu.'),('Q','Membaca Selasa. Hari menggambar belum diketahui.'),('R','Membaca Rabu. Hari menggambar belum diketahui.'),('S','Hari membaca dan menggambar belum diketahui.')],'Q','Q preserves known day and marks missing.',header='Jadwal guru: Membaca — Selasa. Menggambar — belum ditentukan.',h=880)
im,d=base(1040,1000,'Poster dan saran terhadap hasil')
card(d,25,75,990,300,'');d.rectangle((270,95,770,346),fill=pale,outline=ink,width=3);txt(d,(520,129),'AYO BACA',31);book(d,520,205,blue,1.1)
# Show visible part of final word and simulated clipping outside poster area, keep other evidence
txt(d,(700,310),'Mari baca buku',28)
d.rectangle((771,278,990,343),fill=pale)
for i,(l,t)in enumerate([('P','Judul belum terlihat. Besarkan judul.'),('Q','Gambar terpotong. Geser gambar.'),('R','Judul terbaca dan gambar utuh.'),('S','Kata terakhir terpotong. Geser tulisan agar utuh.')]):
 yy=405+i*143;card(d,25,yy,990,131,'');tag(d,72,yy+65,l);block(d,130,yy+8,850,115,t,27)
save(67,im,'S','Title fully visible, book intact, final word outside boundary; S constructive.')
table(70,'Pilihan draf sesuai waktu',['Draf','Tujuan','Waktu','Isi'],[['P','Guru','9.00','Tanya tugas'],['Q','Guru','9.30','Tanya tugas'],['R','Teman','9.00','Tanya tugas'],['S','Guru','9.00','Salam saja']],'P','P teacher9.00, question.',w=1100)
messages(73,'Tiga kartu percakapan',[('Riko','Bawa buku besok.'),('Sari','Buku cerita atau buku gambar?'),('Riko','Buku gambar.')],'bawa buku gambar besok','Combine tomorrow and drawing book.')
turns(76,'Daftar giliran kelompok',['Rani','Bima','Dita','Tio'],[True,False,False,True],'Dita','Rani Tio done, Dita/Bima pending; ordering constraint in stem.')
table(79,'Empat pesan jadwal',['Rencana','Kelompok A','Kelompok B'],[['P','Menit 1–2','Menit 2–3'],['Q','Menit 1–2','Menit 3–4'],['R','Menit 3–4','Menit 1–2'],['S','Menit 1','Menit 3–4']],'Q','Q exact availability and two minutes.')
messagechoices(82,'Empat draf pengingat',[('P','Jangan lupa mengumpulkan gambar.'),('Q','Gambar dikumpulkan Kamis, ya.'),('R','Gambar dikumpulkan Jumat, ya.'),('S','Gambar dikumpulkan Jumat. [Cerita pribadi teman]')],'R','R date and task only; S private placeholder.',h=800)
messagechoices(85,'Empat balasan tentang kemajuan',[('P','Halaman 2 dan 3 sudah kubaca.'),('Q','Halaman 3 sudah kubaca, halaman 2 belum.'),('R','Aku sudah membaca buku.'),('S','Halaman 2 sudah kubaca. Halaman 3 belum.')],'S','S reports correct two states.')
messagechoices(88,'Tiga kartu tindakan',[('P','Periksa pengumuman dari guru.'),('Q','Sampaikan jadwal yang sudah dipastikan.'),('R','Baca pesan yang menyebut jadwal berubah.')],'R, P, Q','Read then verify then communicate.')
messagechoices(95,'Empat draf tujuan dan isi',[('P','Untuk guru: Selamat pagi, Bu. Apa tugas halaman 5?'),('Q','Untuk kelompok: Selamat pagi. Apa tugas halaman 3?'),('R','Untuk guru: Selamat pagi, Bu. Apa tugas halaman 3?'),('S','Untuk guru: Selamat pagi, Bu. Apa tugas halaman 3? Rani sudah selesai.')],'R','R teacher greeting one page3 question, no unnecessary peer name.',h=910)
assert set(map(int,rec))=={int(x.split('|')[0])for x in(H/'id1-06.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='78',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original fictional paper message cards and classroom role/schedule tables; no real identifying details or live accounts',cards=rec),ensure_ascii=False,indent=2)+'\n')
ns=list(rec)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/rec[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(rec))
