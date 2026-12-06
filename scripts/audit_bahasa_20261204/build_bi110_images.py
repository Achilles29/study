"""Original SD2 experience and sequence illustrations."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-110';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/06-menyusun-paragraf-pengalaman';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'bi2-06.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-bindo-paragraf-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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

def rows(n,title,rows,desc):
 table(n,title,['Nomor','Catatan'],rows,author[n],desc,widths=[1,5])
def panels(title,labels):
 w=1170;im,d=base(w,430,title);gap=375;centers=[]
 for i,lab in enumerate(labels):
  x=25+i*gap;rect(d,(x,82,x+355,400));cx=x+177.5;centers.append(cx);tx(d,cx,118,str(i+1),23);tx(d,cx,363,lab,24)
 return im,d,centers
def fish(d,x,y,col=None):
 d.ellipse((x-62,y-37,x+66,y+37),fill=col or '#ffffff',outline=ink,width=3);d.polygon([(x-56,y),(x-116,y-40),(x-116,y+40)],fill=col or '#ffffff',outline=ink);d.ellipse((x+31,y-14,x+41,y-4),fill=ink)
def book(d,x,y,k=None,c=pale):
 rect(d,(x-91,y-78,x+91,y+78),c);line(d,[(x,y-78),(x,y+78)],'#9ab5c4',2)
 if k:shape(d,x+44,y,k,30)
def person(d,x,y,c=blue):
 d.ellipse((x-24,y-85,x+24,y-37),fill='#ebbc92',outline=ink,width=2);d.rounded_rectangle((x-43,y-35,x+43,y+44),radius=12,fill=c,outline=ink,width=2)
im,d,c=panels('Tiga tahap gambar ikan',['Garis ikan','Ikan berwarna','Teman melihat'])
fish(d,c[0]+18,233);fish(d,c[1]+18,233,blue);person(d,c[2]+75,236,green);rect(d,(c[2]-145,180,c[2]+13,286),'#ffffff');fish(d,c[2]-50,233,blue)
save(2,im,author[2],'fish outline then colored then friend sees drawing')
table(4,'Dua catatan Joni',['Kartu','Kegiatan'],[[1,'Joni memilih buku'],[2,'Joni membaca buku pilihannya']],author[4],'choose then read',widths=[1,4])
table(9,'Catatan kegiatan Tia',['Waktu','Kegiatan'],[['Pagi','Memilih cerita'],['Siang','Membaca cerita'],['Sore','Menggambar tokoh cerita']],author[9],'pagi choose siang read sore draw',widths=[1,3])
im,d,c=panels('Tiga kotak cerita',['Buku masih kosong','Ada gambar bintang','Teman melihat hasil'])
book(d,c[0],232,None,'#ffffff');book(d,c[1],232,'s','#ffffff');person(d,c[2]+95,236,green);book(d,c[2]-59,232,'s','#ffffff')
save(12,im,author[12],'blank book then star then friend looks')
table(17,'Kartu pengalaman Rina',['Bagian','Isi'],[['Awal','Aku dan Kakak memilih teka-teki gambar.'],['Akhir','Kami berhasil menyusun semua kepingnya.']],author[17],'puzzle with older sibling',widths=[1,4])
im,d,c=panels('Tiga catatan bentuk',['Memilih','Menambahkan','Hasil'])
shape(d,c[0],230,'c',57);shape(d,c[1],230,'s',63);rect(d,(c[2]-129,158,c[2]+130,309),'#ffffff');shape(d,c[2]-62,232,'c',39);shape(d,c[2]+60,232,'s',45)
save(24,im,author[24],'circle chosen then star added then both')
im,d=base(1160,440,'Awal dan akhir gambar');rect(d,(30,85,560,410));rect(d,(600,85,1130,410));tx(d,295,120,'Awal',24);tx(d,865,120,'Akhir',24)
for x in [295,865]:
 d.polygon([(x-125,251),(x+125,251),(x+85,293),(x-85,293)],fill=red,outline=ink);line(d,[(x,155),(x,250)],ink,4);d.polygon([(x+5,165),(x+5,242),(x+95,242)],fill=yellow,outline=ink)
tx(d,295,365,'Aku memilih gambar kapal.',25);tx(d,865,365,'Kapal Merah',32);save(30,im,author[30],'title Kapal Merah after selection')
rows(32,'Tiga catatan Lala',[[1,'Siang: Aku membaca isi cerita.'],[2,'Pagi: Aku memilih buku cerita.'],[3,'Sore: Aku menulis kesan.']],'2 pagi 1 siang 3 sore')
im,d,c=panels('Perubahan menara balok',['Menara utuh','Menara runtuh','Menara kembali utuh'])
for i in [0,2]:
 x=c[i];y=305
 for j in range(4):
  d.rectangle((x-38,y-(j+1)*42,x+38,y-j*42),fill=[blue,green,red,yellow][j],outline=ink,width=2)
x=c[1]
for j,(dx,dy)in enumerate([(-110,0),(-45,-19),(25,5),(95,-25)]):d.rectangle((x+dx-28,280+dy,x+dx+28,320+dy),fill=[blue,green,red,yellow][j],outline=ink,width=2)
save(35,im,author[35],'tower before then scattered blocks then rebuilt')
rows(39,'Tiga peristiwa pengalaman',[[1,'Halaman ceritaku tertukar.'],[2,'Aku bingung ketika membaca.'],[3,'Kususun halaman sesuai nomor.']],'cause confusion, resolution')
rows(50,'Empat catatan',[[1,'Aku memilih gambar untuk kartu ulang tahun.'],[2,'Aku menuliskan ucapan selamat.'],[3,'Kemarin aku bermain congklak.'],[4,'Aku memberikan kartu kepada Kakak.']],'third unrelated')
rows(53,'Catatan kelompok B',[[1,'Kami membuat daftar buku.'],[2,'Kami menyusun buku di rak menurut daftar itu.'],[3,'Kami memeriksa kembali susunannya.']],'book list organization')
rows(63,'Rancangan paragraf',[[1,'Aku membaca cerita.'],[2,'Aku menggambar tokohnya.'],[3,'Aku memajang gambar.'],[4,'Aku memilih judul.']],'move fourth after first')
rows(69,'Empat kartu pengalaman',[[1,'Aku mewarnai gambar.'],[2,'Aku menulis judul.'],[3,'Aku memilih gambar.'],[4,'Aku memperlihatkan hasil.']],'3 2 1 4')
table(72,'Dua catatan keluarga',['Tokoh','Kartu miliknya','Tempat akhir'],[['Lala','Hijau','Map'],['Ibu (sesudah Lala)','Merah','Rak']],author[72],'Lala green map then Ibu red rack',widths=[2,1,1])
rows(75,'Empat kartu buku mini',[[1,'Aku menggambar tokoh.'],[2,'Aku memilih cerita.'],[3,'Aku menunjukkan buku.'],[4,'Aku menulis judul.']],'2 1 4 3')
rows(81,'Empat catatan Rina',[[1,'Aku mengambil kertas.'],[2,'Aku menemukan pensil.'],[3,'Aku membuat gambar.'],[4,'Aku meminta Kakak melihat hasil.']],'2 1 3 4')
rows(92,'Catatan membuat dua gambar',[[1,'Aku membuat gambar bintang.'],[2,'Ibu membantu menambahkan bingkai pada gambar pertama.'],[3,'Sesudahnya, aku membuat gambar kedua tanpa bingkai.']],'mother helps first frame only')
table(94,'Perpindahan dua kartu',['Kartu','Awal','Perpindahan 1','Perpindahan 2'],[['P','Rak','Meja kelompok','Rak'],['Q','Map','Meja kelompok','Meja baca']],author[94],'P rack Q reading table',widths=[1,1,2,2])
rows(97,'Potongan paragraf melukis',[[1,'Aku mewarnai pohon.'],[2,'Aku menggambar pohon.'],[3,'Aku menunjukkan hasil.'],[4,'Aku menunggu cat kering.']],'swap slots1 2 then3 4')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'bi2-06.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'110','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original narrative illustrations and cards, sequence and editorial evidence.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
