"""Original teaching diagrams in code; no photographs or personal data."""
from pathlib import Path
import json,textwrap
from PIL import Image,ImageDraw,ImageFont
HERE=Path(__file__).resolve().parent;OUT=HERE/'images';OUT.mkdir(exist_ok=True)
def font(n=25):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
def text(d,xy,t,n=25,fill='#18344b'):d.text(xy,t,font=font(n),fill=fill)
def panel(d,rect,t,fill='#e1edff'):
 d.rounded_rectangle(rect,18,fill=fill,outline='#3b607b',width=3)
 x,y,xx,yy=rect;lines=[]
 for line in t.split('\n'):lines+=textwrap.wrap(line,width=max(12,int((xx-x-34)/13)))or['']
 for i,line in enumerate(lines):text(d,(x+16,y+18+i*34),line,23)
def arrow(d,a,b):
 d.line([a,b],fill='#375b73',width=4);x,y=b;d.polygon([(x,y),(x-14,y-8),(x-14,y+8)],fill='#375b73')
def make(s,n):
 names={'pjok':'PJOK','informatika':'Informatika','koding-dan-kecerdasan-artifisial':'Koding dan AI'}
 im=Image.new('RGB',(1120,720),'#f8fafc');d=ImageDraw.Draw(im);d.rectangle((0,0,1120,95),fill='#163353');text(d,(35,28),f'{names[s]} · materi {n}',33,'white')
 text(d,(35,118),'Ilustrasi kasus latihan; diagram skematis, bukan skala atau target fisik.',21)
 if s=='pjok':
  plans={1:['Persiapan bertahap\nGerak sesuai aktivitas','Area tengah kering\nSudut masih licin'],2:['A: dijaga rapat','B: jalur terbuka','C: dekat sasaran\nJalur terhalang'],3:['Titik A\nDekat; jalur terbuka','Titik B\nJauh; jalur tertutup'],4:['A\n60 meter / 12 detik','B\n80 meter / 16 detik'],5:['Matras A\nUtuh; bergeser','Matras B\nStabil; sobek'],7:['Pengukuran 1\nSegera setelah tugas','Pengukuran 2\nSetelah 2 menit istirahat'],8:['Menu A\nNasi dan lauk','Menu B\nNasi, lauk, sayur, buah']}
  if n==6:
   for i in range(8):
    x=40+i*132;col='#dbeafe'if i<4 else('#dcfce7'if i<6 else'#fef3c7');d.rectangle((x,260,x+118,390),fill=col,outline='#456');text(d,(x+40,285),str(i+1),34)
   text(d,(85,425),'1–4: langkah        5–6: ayunan        7–8: berhenti terkendali',26)
  else:
   entries=plans[n];width=970//len(entries)
   for i,t in enumerate(entries):panel(d,(50+i*(width+18),240,50+i*(width+18)+width-8,490),t)
 elif s=='informatika':
  if n==1:
   for rect,t in [((40,305,265,440),'A: 3 menit\nPeriksa data'),((385,195,660,320),'B: 5 menit\nTata gambar'),((385,435,660,560),'C: 3 menit\nKeterangan'),((830,305,1080,440),'D: 2 menit\nGabungkan')]:panel(d,rect,t)
   for a,b in [((265,345),(385,255)),((265,405),(385,495)),((660,255),(830,345)),((660,495),(830,405))]:arrow(d,a,b)
  elif n==2:
   panel(d,(100,250,500,490),'Kode panjang tetap\nSetiap bit: 0 atau 1');panel(d,(620,250,1020,490),'Kebutuhan kasus\n9 label berbeda')
  elif n==3:
   panel(d,(45,250,345,480),'Mulai x = 5\nTambah 3');arrow(d,(350,365),(405,365));panel(d,(410,250,710,480),'Uji nilai baru\nx > 7?');arrow(d,(715,365),(770,365));panel(d,(775,250,1075,480),'Ya: kali 2\nTidak: kurangi 1')
  elif n==4:
   panel(d,(70,250,470,490),'Tombol mulai\nAtur skor = 3');arrow(d,(480,370),(605,370));panel(d,(615,250,1050,490),'Ulang 4 kali\nUbah skor +3')
  elif n==5:
   for i,t in enumerate(['Papan ketik\nJudul buku','Pencarian katalog\nSebagian lokasi lama','Layar\nLokasi rak']):panel(d,(35+i*365,250,365+i*365,480),t)
   arrow(d,(368,365),(395,365));arrow(d,(733,365),(760,365))
  elif n==6:
   d.rounded_rectangle((45,205,710,560),22,fill='#e0f2fe',outline='#315676',width=3);text(d,(70,220),'Jaringan lokal',28)
   panel(d,(70,290,340,470),'Komputer\nLayanan lokal');panel(d,(400,290,675,470),'Pencetak\nDapat diakses');arrow(d,(345,370),(395,370));panel(d,(805,290,1080,490),'Situs luar\nGagal diakses');d.line((730,350,780,410),fill='#b91c1c',width=7);d.line((780,350,730,410),fill='#b91c1c',width=7)
  elif n==7:
   panel(d,(60,240,500,500),'Pesan kontak baru\nMeminta kode rahasia\nIdentitas belum diperiksa',fill='#fff1dd');panel(d,(630,240,1060,500),'Kanal resmi terpisah\nUntuk memeriksa klaim')
  else:
   panel(d,(45,240,345,500),'Syarat peta\nLegenda\nTanggal\nFungsi terverifikasi');panel(d,(410,240,710,500),'Draf\nLegenda hilang\nSatu fungsi dugaan');panel(d,(775,240,1075,500),'Revisi dan uji\nPeriksa isi\nUji pembaca')
 else:
  plans={1:['Bahan: 3 menit','Gambar: 3 menit\nTeks: 4 menit\nBoleh bersamaan','Gabungan: 2 menit\nTunggu keduanya'],2:['Mulai x = 0','Ulang 3 kali\nDi dalam: ulang 3 kali','Tiap gerak\nKanan 2'],3:['A / versi 1 / nilai 3\nB / versi 1 / nilai 1','A / versi 2 / nilai 6\nC / versi 1 / nilai 2','Pakai versi terbesar\nPer ID'],4:['Sistem A\nAturan buatan manusia','Sistem B\nDibangun dari contoh'],5:['Contoh latihan\nA: 90','Contoh latihan\nB: 10','Uji terpisah\nJumlah seimbang'],6:['SUMBER\nJumat, 15.00\nPeriksa kanal sekolah','KELUARAN DRAF\nSabtu\nSyarat hilang'],7:['Isi wawancara\nRelevan terhadap tujuan','Data tambahan\nTelepon; cerita pribadi','Tinjau izin\nKurangi data tak perlu'],8:['Tujuan\nTemukan buku per tema','Bandingkan\nKategori manual / AI','Tinjau\nManfaat dan risiko']}
  entries=plans[n];width=970//len(entries)
  for i,t in enumerate(entries):panel(d,(45+i*(width+20),235,45+i*(width+20)+width-5,510),t)
 text(d,(35,665),'Project Pintar · gambar asli untuk memahami syarat pada bacaan.',21)
 im.save(OUT/f'{s}-{n:02}.png');return im
def decorate(s,n,items):
 q=next(x for x in items if'existing'not in x and x['difficulty']=='sulit');name=f'smp7-tahap3-{s}-{n:02}.png';q['prompt']+='\n\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/f'{s}-{n:02}.png')}
if __name__=='__main__':
 tiles=[]
 for s in ['pjok','informatika','koding-dan-kecerdasan-artifisial']:
  for n in range(1,9):
   im=make(s,n);im.thumbnail((400,258));tiles.append((s,n,im))
 sheet=Image.new('RGB',(1600,6*290),'white');d=ImageDraw.Draw(sheet)
 for i,(s,n,im)in enumerate(tiles):x=(i%4)*400;y=(i//4)*290;sheet.paste(im,(x,y));d.text((x+6,y+260),f'{s}-{n:02}',font=font(17),fill='#123')
 sheet.save(HERE/'contact-sheet.jpg')
