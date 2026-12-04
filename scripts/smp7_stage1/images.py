from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,textwrap
HERE=Path(__file__).resolve().parent;OUT=HERE/'images';OUT.mkdir(exist_ok=True)
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def ft(n=25):return ImageFont.truetype(FONT,n)
def canvas(title,sub='Skema belajar; ukuran tidak berskala kecuali dinyatakan.'):
 im=Image.new('RGB',(1120,720),'#f8fafc');d=ImageDraw.Draw(im);d.rectangle((0,0,1120,98),fill='#16335e');d.text((35,22),title,font=ft(31),fill='white');d.text((35,115),sub,font=ft(20),fill='#334155');return im,d
def label(d,xy,txt,size=25,color='#153553'):d.multiline_text(xy,txt,font=ft(size),fill=color,spacing=8)
def box(d,xy,txt,fill='#dbeafe',size=25):
 d.rounded_rectangle(xy,radius=13,fill=fill,outline='#476a8b',width=3);x,y,x2,y2=xy;lines=txt.split('\n');h=len(lines)*(size+8);d.multiline_text((x+16,y+(y2-y-h)/2),txt,font=ft(size),fill='#133451',spacing=8)
def arrow(d,p1,p2):
 d.line([p1,p2],fill='#234b6c',width=5);angle=math.atan2(p2[1]-p1[1],p2[0]-p1[0]);tip=[p2,(p2[0]-18*math.cos(angle-.45),p2[1]-18*math.sin(angle-.45)),(p2[0]-18*math.cos(angle+.45),p2[1]-18*math.sin(angle+.45))];d.polygon(tip,fill='#234b6c')
def make(s,n):
 name=f'{s}-{n:02}.png';p=OUT/name
 title={'matematika':'Matematika','bahasa-indonesia':'Bahasa Indonesia','ipa':'IPA'}[s]+f' · materi {n}'
 im,d=canvas(title)
 if s=='matematika':
  if n==1:
   for i,v in enumerate([-7,-3,2,6]):box(d,(70+i*260,265,265+i*260,470),str(v),size=54)
   label(d,(165,535),'Pilih dua kartu berbeda. Bandingkan hasil kalinya.',28)
  elif n==2:
   box(d,(70,250,410,390),'Merah: 2k\nBiru: 5k');arrow(d,(430,320),(650,320));label(d,(440,250),'masing-masing\nditambah 12',23);box(d,(680,250,1040,390),'Rasio baru\n4 : 7');label(d,(80,500),'k menyatakan banyak kelereng dalam satu bagian.',26)
  elif n==3:
   for i in range(3):d.rectangle((120+180*i,240,300+180*i,420),outline='#236483',width=8)
   d.line((800,270,800,420),fill='#e67427',width=8);d.line((900,270,900,420),fill='#e67427',width=8);label(d,(120,485),'Contoh n = 3: sisi bersama dipakai satu kali.',25);label(d,(730,470),'2 penyangga\nterpisah',24)
  elif n==4:
   for i,txt in enumerate(['Anggaran\nRp50000','Biaya kirim\nRp7000','Satu buku\nRp6000']):box(d,(65+i*355,255,380+i*355,430),txt)
   label(d,(120,525),'Total belanja dan kirim tidak boleh melebihi anggaran.',25)
  elif n==5:
   A=(150,580);B=(950,580);cx=150+800*math.tan(math.radians(30))/(math.tan(math.radians(40))+math.tan(math.radians(30)));C=(cx,580-(cx-150)*math.tan(math.radians(40)));ca=math.dist(C,A);cb=math.dist(C,B);D=(150+800*ca/(ca+cb),580);d.line([A,B,C,A],fill='#256487',width=5);d.line([C,D],fill='#df7427',width=4);label(d,(140,590),'A: 40°');label(d,(865,590),'B: 30°');label(d,(C[0]-10,C[1]-45),'C');label(d,(580,380),'Pembagi ∠C',23)
  elif n==6:
   d.polygon([(180,230),(780,230),(780,630),(180,630),(180,330),(280,330),(280,230)],fill='#bfdbfe',outline='#164e63',width=4);d.rectangle((180,230,280,330),outline='#e67427',width=4);label(d,(410,185),'12 cm');label(d,(800,400),'8 cm');label(d,(290,265),'potongan 2 × 2 cm',23)
  elif n==7:
   vals=[2,5,5,7,11];d.line((120,580,1030,580),fill='#334155',width=3)
   for i,v in enumerate(vals):x=160+i*170;d.rectangle((x,580-v*31,x+90,580),fill='#3b82f6');label(d,(x+22,540-v*31),str(v));label(d,(x+10,600),f'H{i+1}',22)
   label(d,(60,170),'Pengunjung per hari (orang)',26)
  else:
   for i in range(6):
    for j in range(6):x=185+j*90;y=190+i*65;d.rectangle((x,y,x+90,y+65),outline='#73879c',width=1);label(d,(x+16,y+18),f'{i+1},{j+1}',18)
   label(d,(180,610),'36 pasangan terurut; tiap pasangan sama mungkin.',24)
 elif s=='bahasa-indonesia':
  if n==1:
   box(d,(120,220,980,600),'');box(d,(240,290,600,490),'Rak berkas\nberdasarkan tahun',size=25);d.rectangle((780,215,850,250),fill='#93c5fd');label(d,(740,270),'jendela',22);d.rectangle((500,570,650,610),fill='#f8fafc');arrow(d,(575,660),(575,550));label(d,(660,630),'pengamat di pintu',23)
  elif n==2:
   for i,txt in enumerate(['Janji belum\nditepati','Lentera\ndikembalikan','Janji\ndisebut lagi']):box(d,(55+i*360,240,365+i*360,420),txt)
   arrow(d,(370,330),(410,330));arrow(d,(730,330),(770,330));label(d,(235,520),'Kabut menjadi pijakan setelah syarat terpenuhi.',26)
  elif n==3:
   for i,txt in enumerate(['Siapkan PDF\ndan nama berkas','Unggah\ndan tunggu','Periksa hasil\nyang berhasil']):box(d,(45+i*365,230,365+i*365,410),txt,size=23)
   arrow(d,(370,320),(400,320));arrow(d,(735,320),(765,320));box(d,(420,490,790,625),'Jika gagal:\nperiksa sambungan',fill='#ffedd5',size=23);arrow(d,(590,420),(590,480))
  elif n==4:
   for i,txt in enumerate(['08.00\nRencana: halaman','09.00\nKoreksi: aula','09.15\nTerlihat di aula']):box(d,(45+i*365,270,365+i*365,440),txt,size=24)
   label(d,(90,520),'Urutkan sumber dan waktu sebelum menetapkan lokasi.',25)
  elif n==5:
   lines=['Ke pasar pagi membeli sukun,','Singgah sebentar membeli peti.','Bila belajar dengan tekun,','Ilmu bertambah mengisi hati.']
   for i,txt in enumerate(lines):box(d,(115,180+i*105,1000,265+i*105),txt,fill='#dbeafe'if i%2==0 else'#dcfce7',size=27)
  elif n==6:
   box(d,(90,265,420,440),'Raka\nmengirim buku');box(d,(690,265,1030,440),'Nisa\nmembaca buku');arrow(d,(430,300),(680,300));arrow(d,(680,410),(430,410));label(d,(450,450),'surat balasan',24)
  elif n==7:
   box(d,(120,220,1000,595),'');d.line((150,450,970,450),fill='#365670',width=8)
   for i in range(3):box(d,(200+i*260,480,400+i*260,555),f'Label {i+1}',fill='#e2e8f0',size=24)
   label(d,(200,290),'Tiga label di rak bawah\nKeterbacaan dinilai dari garis pembatas.',28)
  else:
   for i,txt in enumerate(['Identitas\nbacaan','Ringkasan\nperistiwa inti','Penilaian\ndan bukti']):box(d,(45+i*365,280,365+i*365,440),txt)
   arrow(d,(370,350),(400,350));arrow(d,(735,350),(765,350));label(d,(185,535),'Kutipan disertai sumber dan nomor halaman.',26)
 else:
  if n==1:
   for i,txt in enumerate(['Identitas cairan\nbelum pasti','Alat tampak\nretak','Pelindung\nbelum tersedia']):box(d,(45+i*365,250,365+i*365,440),txt,fill='#ffedd5',size=24)
   label(d,(140,540),'Simulasi: guru belum menilai rencana pemanasan.',26)
  elif n==2:
   for i in range(13):x=90+i*75;d.line((x,420,x,450),fill='#294f6a',width=3);label(d,(x-8,470),str(i),22)
   d.line((90,420,990,420),fill='#294f6a',width=4);d.rounded_rectangle((240,325,765,395),radius=10,fill='#eab308');d.line((240,315,240,440),fill='#a16207',width=2);d.line((765,315,765,440),fill='#a16207',width=2);label(d,(350,250),'Batang dari tanda 2 ke tanda 9 cm',26)
  elif n==3:
   box(d,(60,230,495,590),'Bertulang belakang\nA: bulu\nB: rambut',fill='#dbeafe',size=28);box(d,(595,230,1060,590),'Tanpa tulang belakang\nC: kaki beruas\nD: tubuh lunak',fill='#dcfce7',size=27)
  elif n==4:
   pts={'Rumput':(60,335),'Belalang':(370,205),'Katak':(680,205),'Kelinci':(370,495),'Ular':(910,335)}
   for a,b in [('Rumput','Belalang'),('Belalang','Katak'),('Katak','Ular'),('Rumput','Kelinci'),('Kelinci','Ular')]:
    x,y=pts[a];xx,yy=pts[b];arrow(d,(x+120,y+35),(xx,yy+35))
   for txt,(x,y)in pts.items():box(d,(x,y,x+150,y+85),txt,size=21)
   label(d,(130,640),'Panah: organisme yang dimakan → pemakannya',24)
  elif n==5:
   box(d,(90,240,450,500),'Sebelum pelarutan\nWadah tertutup\nTotal: 250 g');box(d,(660,240,1030,500),'Sesudah pelarutan\nWadah tertutup\nTotal: 250 g');arrow(d,(470,360),(640,360));label(d,(200,570),'Tidak ada bahan masuk atau keluar.',28)
  elif n==6:
   box(d,(70,230,420,460),'Air dingin\n1 kg · 20 °C');box(d,(700,230,1050,460),'Air panas\n2 kg · 60 °C');arrow(d,(420,490),(530,570));arrow(d,(700,490),(590,570));label(d,(240,610),'Wadah terisolasi; kalor jenis air sama.',27)
  elif n==7:
   d.line((120,400,1000,400),fill='#245579',width=5);arrow(d,(150,350),(500,350));arrow(d,(600,350),(950,350));label(d,(200,470),'6 m pada 2 m/s',27);label(d,(650,470),'6 m pada 3 m/s',27);label(d,(335,570),'Tidak berhenti di antara dua lintasan.',25)
  else:
   d.ellipse((60,270,220,430),fill='#facc15',outline='#e2a400',width=4);arrow(d,(250,350),(590,350));d.ellipse((620,210,940,530),fill='#1e3a5f');d.pieslice((620,210,940,530),90,270,fill='#93c5fd');d.ellipse((905,350,925,370),fill='#f97316');label(d,(60,470),'Lampu',26);label(d,(650,570),'Bola Bumi',26);label(d,(835,150),'stiker pengamat',22);d.arc((590,175,980,565),235,320,fill='#e87420',width=7);label(d,(350,300),'cahaya',24)
 label(d,(30,687),'Project Pintar · ilustrasi asli untuk latihan kelas 7',17,'#64748b');im.save(p);return p
SELECT={('matematika',1):'optimasi perkalian tanda',('matematika',2):'rasio setelah penambahan sama',('matematika',3):'generalisasi pola batang',('matematika',4):'anggaran diskret',('matematika',5):'bisektor dan sudut luar',('matematika',6):'potongan sudut dan keliling',('matematika',7):'membaca jumlah data',('matematika',8):'jumlah dua dadu',('ipa',2):'selisih dua tanda',('ipa',6):'campuran air terisolasi',('ipa',7):'rata-rata dua lintasan sama panjang'}
def decorate(s,n,a):
 image=make(s,n);desired=SELECT.get((s,n));candidates=[q for q in a if'existing'not in q and(q['source'].get('skill')==desired if desired else q['difficulty']=='sulit')];assert candidates,(s,n);q=candidates[0];q['prompt']+=f'\n[GAMBAR: {image.name}]';q['new_images']={image.name:str(image)}
if __name__=='__main__':
 for s in ['matematika','bahasa-indonesia','ipa']:
  for n in range(1,9):make(s,n)
 tiles=Image.new('RGB',(4*400,6*290),'white')
 for i,p in enumerate(sorted(OUT.glob('*.png'))):
  im=Image.open(p);im.thumbnail((400,260));tiles.paste(im,((i%4)*400,(i//4)*290));ImageDraw.Draw(tiles).text(((i%4)*400+8,(i//4)*290+263),p.stem,font=ft(16),fill='#123')
 tiles.save(HERE/'contact-sheet.jpg')
