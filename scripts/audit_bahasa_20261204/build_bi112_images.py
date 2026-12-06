"""Original SD2 story retelling panels and evidence."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-112';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/08-menceritakan-kembali-bacaan-secara-runtut';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'bi2-08.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-bindo-cerita-ulang-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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

def box(d,x,y,opened=False):
 d.rectangle((x-106,y-55,x+106,y+55),fill='#d5b58f',outline=ink,width=3)
 if opened:
  d.polygon([(x-106,y-55),(x-140,y-94),(x+70,y-94),(x+106,y-55)],fill='#e6c8a2',outline=ink)
  for i,col in enumerate([blue,green,red]):
   a=x-83+i*56;rect(d,(a,y-114,a+49,y-29),col)
 else:line(d,[(x-106,y-22),(x+106,y-22)],'#93755a',4)
im,d,c=panels('Tiga bagian cerita Bimo',['Bimo mengisi','Kakak menutup','Di ruang baca'])
box(d,c[0],246,True);box(d,c[1],246);box(d,c[2],260)
d.rectangle((c[2]-115,145,c[2]+115,185),fill='#dceaf3',outline=ink,width=2);tx(d,c[2],165,'Ruang baca',22);save(2,im,author[2],'box filled by Bimo closed by Kakak placed reading room')
def blossom(d,x,y):
 for a in range(0,360,72):
  z=math.radians(a);cx=x+35*math.cos(z);cy=y+35*math.sin(z);d.ellipse((cx-23,cy-23,cx+23,cy+23),fill=red,outline=ink)
 d.ellipse((x-18,y-18,x+18,y+18),fill=yellow,outline=ink)
im,d,c=panels('Tiga bagian cerita Sela',['Memilih gambar','Menulis judul','Ibu melihat hasil'])
for i,x in enumerate(c):
 cx=x if i<2 else x-75
 rect(d,(cx-92,146,cx+92,321),'#ffffff');blossom(d,cx,211)
 if i>0:tx(d,cx,292,'Bunga',25)
 if i==2:person(d,x+98,236,green)
save(9,im,author[9],'flower selected then Bunga title then mother sees')
im,d=base(1160,440,'Dua gambar dalam buku Dafa');rect(d,(35,85,560,410));rect(d,(600,85,1125,410))
x=295;y=235;d.ellipse((x-45,y-15,x+45,y+75),fill='#e8d9c9',outline=ink,width=3);d.ellipse((x-37,y-90,x-8,y-15),fill='#e8d9c9',outline=ink,width=3);d.ellipse((x+8,y-90,x+37,y-15),fill='#e8d9c9',outline=ink,width=3);d.ellipse((x-43,y-37,x+43,y+44),fill='#e8d9c9',outline=ink,width=3);d.ellipse((x+12,y-13,x+22,y-3),fill=ink)
tx(d,295,361,'Kelinci',27);line(d,[(80,132),(100,151),(143,109)],green,9)
x=862;y=240;d.ellipse((x-65,y-38,x+50,y+38),fill=blue,outline=ink,width=3);d.ellipse((x+22,y-79,x+89,y-12),fill=blue,outline=ink,width=3);d.polygon([(x+85,y-50),(x+122,y-40),(x+85,y-31)],fill=yellow,outline=ink);d.ellipse((x+65,y-60,x+75,y-50),fill=ink);tx(d,862,361,'Burung',27)
save(19,im,author[19],'rabbit chosen marked check, bird unmarked')
rows(24,'Tiga bagian pertunjukan boneka',[[1,'Siang: kami melihat pertunjukan.'],[2,'Pagi: kami menyiapkan catatan cerita.'],[3,'Sesudah pertunjukan: kami berterima kasih.']],'2 preparation 1 performance 3 thanks')
im,d,c=panels('Cerita kepingan puzzle Sinta',['Keping ditemukan','Keping dipasang','Gambar lengkap'])
for j,x in enumerate(c):
 xx=x-84;yy=184
 for i,k in enumerate(['s','c','q','t']):
  bx=xx+(i%2)*84;by=yy+(i//2)*82;isgap=(i==3 and j==0)
  rect(d,(bx,by,bx+78,by+76),'#ffffff' if isgap else '#e4e9dc')
  if not isgap:shape(d,bx+39,by+37,k,23)
 if j==0:rect(d,(x+110,225,x+165,277));shape(d,x+137,251,'t',19)
save(35,im,author[35],'missing bottom right triangle found then fitted then complete')
im,d,c=panels('Tiga bagian karya kupu-kupu',['Sayap kanan','Kedua sayap','Hasil diperlihatkan'])
for i,x in enumerate(c):
 cx=x if i<2 else x-58;y=230
 d.ellipse((cx+9,y-62,cx+101,y+5),fill=yellow,outline=ink,width=3);d.ellipse((cx+9,y+7,cx+82,y+65),fill=red,outline=ink,width=3)
 if i>0:
  d.ellipse((cx-101,y-62,cx-9,y+5),fill=yellow,outline=ink,width=3);d.ellipse((cx-82,y+7,cx-9,y+65),fill=red,outline=ink,width=3)
 d.ellipse((cx-9,y-62,cx+9,y+68),fill=ink)
 if i==2:person(d,x+116,237,green)
save(43,im,author[43],'viewer-right wing first both wings second result shown last')
table(50,'Pembagian tugas kartu nama',['Tokoh','Tugas'],[['Nuri','Menulis nama teman'],['Indra','Menggambar bunga di tepi kartu']],author[50],'Nuri names Indra flowers',widths=[1,3])
table(72,'Pembagian tugas awal dan perubahan',['Tokoh','Tugas awal','Catatan terakhir'],[['Tia','Menyiapkan judul','Tetap judul'],['Banu','Membuat gambar','Tetap gambar'],['Wati','Memeriksa daftar','Selesai memeriksa; membantu Tia']],author[72],'Wati joins title while Banu remains picture',widths=[1,2,3])
table(73,'Catatan dua karya Rudi',['Waktu','Merah','Kuning'],[['Pagi','Dipamerkan','Belum; judul salah'],['Siang','Tetap dipajang','Judul diperbaiki'],['Sore','Tetap dipajang','Diperlihatkan; komentar belum dicatat']],author[73],'red displayed morning; yellow title corrected noon shown later unknown comment',widths=[1,2,3])
rows(85,'Empat potongan cerita Puti',[[1,'Kemarin siang: aku mencari judul.'],[2,'Pagi ini: aku memperlihatkan hasil.'],[3,'Kemarin pagi: aku memilih gambar.'],[4,'Kemarin sore: aku menulis judul.']],'3 1 4 2 chronological')
im,d=base(1160,330,'Tiga tokoh dan tugas')
for i,(name,job)in enumerate([('Raka','Menulis awal'),('Sita','Menulis akhir'),('Nino','Menerima buku')]):
 x=30+i*385;rect(d,(x,87,x+330,290));tx(d,x+165,148,name,33);tx(d,x+165,225,job,27)
 if i<2:line(d,[(x+330,188),(x+367,188)],ink,4);d.polygon([(x+370,188),(x+355,178),(x+355,198)],fill=ink)
save(93,im,author[93],'Raka writes beginning -> Sita ending -> Nino receives, no later task listed')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'bi2-08.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'112','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original story panels, narrative timeline and task-change evidence.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
