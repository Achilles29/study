"""Original code-drawn illustrations tied to the first new hard case per chapter."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import textwrap
HERE=Path(__file__).resolve().parent;OUT=HERE/'images';OUT.mkdir(exist_ok=True)
def f(n=24):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
def txt(d,p,t,n=24,col='#17324d'):d.text(p,t,font=f(n),fill=col)
def box(d,r,t,col='#e0ecff'):
 d.rounded_rectangle(r,15,fill=col,outline='#47657b',width=3);x,y,xx,yy=r;lines=[]
 for line in t.split('\n'):lines+=textwrap.wrap(line,max(12,int((xx-x-32)/12)))or['']
 for i,line in enumerate(lines):txt(d,(x+15,y+18+i*32),line,22)
def arrow(d,a,b):
 d.line((a,b),fill='#41627a',width=4);x,y=b;d.polygon([(x,y),(x-13,y-8),(x-13,y+8)],fill='#41627a')
def make(s,n):
 name={'seni-musik':'Seni Musik','seni-rupa':'Seni Rupa','seni-tari':'Seni Tari'}[s];im=Image.new('RGB',(1120,720),'#f8fafc');d=ImageDraw.Draw(im);d.rectangle((0,0,1120,88),fill='#193855');txt(d,(32,25),f'{name} · materi {n}',32,'white');txt(d,(32,110),'Ilustrasi kasus latihan; bukan dokumentasi tradisi atau skala ruang nyata.',21)
 if s=='seni-musik':
  if n==1:
   for i,(label,col)in enumerate([('A','#dceafe'),('B','#fae9c4'),('A kembali\nlebih lembut','#dceafe')]):box(d,(50+i*355,260,365+i*355,475),label,col)
  elif n==2:
   d.rectangle((90,395,620,445),fill='#b6c7d8');d.rectangle((170,320,950,345),fill='#5fa0c9');d.rectangle((190,280,255,380),fill='#60758a');txt(d,(100,465),'Meja dan bagian dijepit',24);txt(d,(680,455),'Bagian bebas bergetar',24)
   for k in [-1,1]:d.arc((680,250+k*8,990,410+k*8),5,155,fill='#2563eb',width=3)
  elif n==3:
   box(d,(65,255,495,490),'Arsip latihan\nMengiringi kerja bersama');box(d,(630,255,1060,490),'Rekaman konser\nSusunan pemain berbeda')
  elif n==4:
   box(d,(55,235,510,505),'ACUAN\nLirik sama\nNada tetap\nFrasa kedua lebih lembut');box(d,(625,235,1080,505),'DRAF LATIHAN\nLirik sama\nNada frasa kedua diturunkan', '#fff0d6')
  elif n==5:
   for i,label in enumerate(['do','re','mi','fa','sol']):
    x=105+i*180;d.rounded_rectangle((x,240,x+145,485),10,fill='#d6b27c',outline='#735437',width=3);txt(d,(x+38,345),label,31)
   txt(d,(190,535),'Motif yang diminta: do – mi – re; satu ketukan per nada.',25)
  elif n==6:
   box(d,(50,235,510,500),'Motif awal\ndo – re – mi – do\nDurasi: 1 – 1 – 1 – 1');box(d,(625,235,1080,500),'Pilihan A\ndo – mi – re – do\nDurasi: 1 – 1 – 1 – 1')
  elif n==7:
   for i,t in enumerate(['P\nMelodi','Q\nPengiring ritmis\nMakin keras','R\nNada panjang']):box(d,(35+i*365,245,365+i*365,495),t)
   txt(d,(185,545),'Ketukan selaras; melodi tertutup pada latihan.',25)
  else:
   for i,t in enumerate(['Pembuka\nSerempak','Melodi\nTerdengar jelas','Penutup\nPengiring terlambat']):box(d,(35+i*365,245,365+i*365,495),t)
 elif s=='seni-rupa':
  if n==1:
   for x,label in [(55,'Draf awal'),(610,'Draf dengan pesaing')]:d.rectangle((x,210,x+450,530),fill='#f5edce',outline='#789',width=2);txt(d,(x+20,550),label,23)
   d.ellipse((235,335,275,375),fill='#263850')
   for x,y in [(725,300),(860,360),(950,280),(750,440),(935,440),(840,260)]:d.ellipse((x,y,x+40,y+40),fill='#263850')
  elif n==2:
   d.polygon([(460,260),(760,260),(845,315),(845,505),(545,505),(460,450)],fill='#e3c89d',outline='#765a35');d.line((760,260,760,450,460,450),fill='#765a35',width=3)
   d.rounded_rectangle((300,290,555,555),50,fill='#79acc9',outline='#24516b',width=4);d.rectangle((370,225,485,320),fill='#79acc9',outline='#24516b',width=3);d.rectangle((365,212,490,238),fill='#315b73');txt(d,(120,590),'Botol di depan menutup sebagian batas kotak.',24)
  elif n==3:
   for row in range(2):
    txt(d,(45,245+row*180),'Arah sama'if row==0 else'Arah bergantian',23)
    for i in range(5):
     x=300+i*145;y=235+row*180;flip=row==1 and i%2==1
     points=[(x,y+45),(x+85,y),(x+85,y+90)]if flip else[(x,y),(x+85,y+45),(x,y+90)];d.polygon(points,fill='#4c9973',outline='#245b42')
  elif n==4:
   d.rectangle((290,185,830,600),fill='#fdf2d3',outline='#37516b',width=3);txt(d,(305,205),'Pameran karya kelas',20,'#bdbbaa');d.ellipse((390,270,735,505),fill='#7cae95');txt(d,(315,545),'Waktu dan lokasi kurang kontras',20,'#d7cfb8')
  elif n==5:
   box(d,(65,235,500,530),'P: permukaan dibasahi\nTepi sapuan lebih lembut');box(d,(625,235,1060,530),'Q: permukaan kering\nTepi sapuan lebih tegas')
   for radius,col in [(82,'#d0e1f6'),(65,'#a7c5ed'),(45,'#6b9fd9')]:d.ellipse((282-radius,445-radius//2,282+radius,445+radius//2),fill=col)
   d.polygon([(735,400),(945,405),(955,480),(745,485)],fill='#6b9fd9')
  elif n==6:
   d.polygon([(535,315),(230,245),(370,425),(535,385),(560,385),(750,425),(900,245),(560,315)],fill='#94b6d1',outline='#31546d');d.rectangle((525,380,565,515),fill='#a6bccb',outline='#31546d');d.rectangle((515,515,575,535),fill='#6a859b');txt(d,(160,580),'Model ringan: sayap lebar, alas sempit; perlu uji penopang.',23)
  elif n==7:
   txt(d,(55,205),'Tema: proses perubahan bahan',28)
   for i,t in enumerate(['Sketsa','Sampel uji','Karya akhir']):box(d,(45+i*365,285,365+i*365,465),t)
   txt(d,(70,535),'Penataan perlu membantu membaca hubungan antartahap.',24)
  else:
   d.rectangle((160,205,960,580),fill='#f1ece4',outline='#6b7280',width=2);d.rectangle((270,430,325,480),fill='#3b5c78');txt(d,(225,610),'Tujuan karya pada kasus: suasana sunyi.',24)
 else:
  if n==1:
   box(d,(65,245,500,505),'Motif A\nLambat\nTekanan kuat');box(d,(625,245,1060,505),'Motif B\nCepat\nKualitas ringan')
  elif n==2:
   box(d,(65,220,500,335),'Versi sanggar pertama');box(d,(625,220,1060,335),'Versi sanggar kedua')
   for i in range(4):d.ellipse((130+i*80,405,170+i*80,445),fill='#4079a6')
   for x,y in [(700,400),(810,460),(920,400)]:d.ellipse((x,y,x+40,y+40),fill='#5a9771')
   txt(d,(135,560),'Skema perbedaan susunan; jumlah hanya ilustrasi.',23)
  elif n==3:
   d.rectangle((210,205,910,570),outline='#36566e',width=4);d.ellipse((510,355,560,405),fill='#386a91');d.line((535,380,630,440),fill='#2b8259',width=6);d.line((535,380,990,520),fill='#bf6145',width=6);txt(d,(70,610),'Jangkauan perlu sesuai kontrol dan area yang diizinkan.',24)
  elif n==4:
   txt(d,(70,190),'Susunan baris ≠ arah hadap',28)
   for i in range(4):
    x=270+i*170;y=355;d.ellipse((x-22,y-22,x+22,y+22),fill='#447fa9');d.line((x,y,x+45,y-45),fill='#b35e40',width=4)
   txt(d,(390,565),'PENONTON / DEPAN',25)
  elif n==5:
   box(d,(65,245,500,510),'P: iringan internal\nTepuk dan suara penari');box(d,(625,245,1060,510),'Q: iringan dari luar\nRekaman')
  elif n==6:
   box(d,(65,245,500,510),'Motif awal\nBuka → tutup\nDi tempat');box(d,(625,245,1060,510),'Variasi\nBuka → tutup\nArah hadap berbeda')
  elif n==7:
   txt(d,(105,210),'Rancangan gelombang: motif sama, awal berselang',25)
   for i,(name,start)in enumerate([('P',1),('Q',3),('R',5)]):
    txt(d,(80,285+i*90),name,28);d.rectangle((180+start*80,275+i*90,180+(start+2)*80,315+i*90),fill=['#4985b4','#5d9d7c','#c4934e'][i]);txt(d,(780,280+i*90),f'mulai {start}',23)
  else:
   box(d,(65,245,500,510),'Bagian awal\nGerak kecil\nLambat');box(d,(625,245,1060,510),'Bagian akhir\nMeluas\nGerak lebih rapat')
 txt(d,(30,675),'Project Pintar · gambar asli sebagai pendamping bacaan.',20);im.save(OUT/f'{s}-{n:02}.png');return im
def decorate(s,n,items):
 q=next(x for x in items if'existing'not in x and x['difficulty']=='sulit');name=f'smp7-tahap4-{s}-{n:02}.png';q['prompt']+='\n\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/f'{s}-{n:02}.png')}
if __name__=='__main__':
 sheet=Image.new('RGB',(1600,6*290),'white');d=ImageDraw.Draw(sheet);i=0
 for s in ['seni-musik','seni-rupa','seni-tari']:
  for n in range(1,9):
   im=make(s,n);im.thumbnail((400,258));x=i%4*400;y=i//4*290;sheet.paste(im,(x,y));d.text((x+4,y+260),f'{s}-{n:02}',font=f(17),fill='#123');i+=1
 sheet.save(HERE/'contact-sheet.jpg')
