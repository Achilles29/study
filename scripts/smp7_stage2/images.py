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
def chain(d,texts,y=290,size=24):
 width=1020/len(texts)
 for i,t in enumerate(texts):
  x=45+i*width;box(d,(x,y,x+width-30,y+150),t,size=size)
  if i<len(texts)-1:arrow(d,(x+width-25,y+75),(x+width-2,y+75))
def make(s,n):
 title={'bahasa-inggris':'English','pendidikan-pancasila':'Pendidikan Pancasila','ips':'IPS'}[s]+f' · materi {n}'
 im,d=canvas(title);p=OUT/f'{s}-{n:02}.png'
 if s=='bahasa-inggris':
  if n==1:
   chain(d,['Solo\nprevious city','Moved\nlast month','New school\nwelcome desk']);label(d,(300,525),'Preferred name: Lani',31)
  elif n==2:
   box(d,(65,245,480,420),'Other dry school days\nWalk with her brother');box(d,(635,245,1065,420),'Tuesdays\nTake the bus');box(d,(245,490,885,610),'Other rainy school days: take the bus',size=24)
  elif n==3:
   box(d,(150,190,980,625),'');d.rectangle((330,185,450,210),fill='#7dd3fc');d.rectangle((670,185,790,210),fill='#7dd3fc');d.line((200,520,930,520),fill='#8b5e3c',width=10)
   for j in range(2):
    for k in range(3):box(d,(260+k*220,260+j*115,410+k*220,335+j*115),'desk',size=22)
   label(d,(240,550),'low shelf near entrance',25);label(d,(510,220),'garden-facing windows',22)
  elif n==4:
   chain(d,['PDF\ngroup filename','Upload once\nwait for message','No message in 2 min?\nCheck connection'],y=245,size=23);label(d,(230,490),'Do not press Upload during a transfer.',28)
  elif n==5:
   box(d,(240,210,880,535),'LIBRARY CARD\n\nName: ? ? ?\nFound near the school gate',size=30);label(d,(170,600),'Librarian contacts the owner; no full-card public post.',23)
  elif n==6:
   chain(d,['Monday\nRoom A · 9.00','Tuesday update\nRoom C · 9.00','Wednesday\nWorkshop'],size=23);label(d,(240,525),'Bring the materials listed on Monday.',27)
  elif n==7:
   box(d,(180,200,940,590),'');label(d,(290,260),'CLASS EXHIBITION',38);label(d,(305,440),'Contact number',28,'#cbd5e1');label(d,(310,625),'Readability test: 1 metre',27)
  else:
   chain(d,['POSTER\nMap + source notes','SPOKEN REPORT\nWhy the place matters'],size=26);label(d,(205,525),'A photograph alone does not cover the whole brief.',24)
 elif s=='pendidikan-pancasila':
  if n==1:
   chain(d,['1 Juni 1945\nGagasan Sukarno\ndalam BPUPK','22 Juni 1945\nPiagam Jakarta\nPanitia Sembilan','18 Agustus 1945\nPengesahan UUD\nPPKI'],size=24);label(d,(260,530),'Rangkaian proses dengan peran tahap berbeda.',25)
  elif n==2:
   box(d,(70,230,510,510),'Membaca mandiri\nSuara pelan\nSesuai area dan waktu',size=27);box(d,(610,230,1050,510),'Diskusi terjadwal\nPercakapan diperbolehkan\nDi area tertentu',size=25);label(d,(220,585),'Periksa kegiatan, jadwal, dan area.',27)
  elif n==3:
   chain(d,['Kelompok A\npernah meminjam','Kabel\nbelum kembali','Kelompok B\ngiliran berikut'],size=25);label(d,(240,535),'Kesempatan belajar dan kewajiban pengembalian',24)
  elif n==4:
   box(d,(100,235,500,485),'Keluarga 1\nSapaan versi A');box(d,(620,235,1020,485),'Keluarga 2\nSapaan versi B');label(d,(210,555),'Nama bahasa sama; konteks perlu diperiksa.',26)
  elif n==5:
   vals=[3,2,1];labs=['A','B','Abstain']
   for i,v in enumerate(vals):x=170+310*i;d.rectangle((x,540-v*85,x+150,540),fill=['#3b82f6','#16a34a','#94a3b8'][i]);label(d,(x+60,495-v*85),str(v),28);label(d,(x+20,570),labs[i],27)
   label(d,(100,175),'8 wakil · 6 hadir · batas kehadiran 6',28)
  elif n==6:
   for xy in [(100,240,310,350),(420,220,600,315),(700,245,990,365),(280,465,500,575),(700,485,920,590)]:d.ellipse(xy,fill='#86b991',outline='#265343',width=4)
   arrow(d,(320,290),(405,280));arrow(d,(610,280),(690,290));arrow(d,(530,500),(680,520));label(d,(90,640),'Skema kepulauan dan hubungan; bukan peta batas wilayah resmi.',22)
  elif n==7:
   chain(d,['Kejelasan suara','Persiapan isi','Kesediaan latihan'],size=24);label(d,(180,525),'Tiga kriteria peran yang diumumkan klub',28)
  else:
   chain(d,['Pengembalian\nbuku','Petugas\npenerimaan','Pencatatan\nbuku'],size=27);label(d,(160,530),'Data awal: satu hari dengan petugas terlambat.',26)
 else:
  if n==1:
   chain(d,['2010\nRumah lama','2012\nKelahiran','2018\nPindah','2020\nUsaha'],size=24);label(d,(180,520),'Urutan skematis; jarak kartu bukan skala waktu.',26)
  elif n==2:
   box(d,(80,230,510,525),'Peta A\n1 : 100.000\nRute tergambar: 3 cm',size=26);box(d,(610,230,1040,525),'Peta B\n1 : 50.000\nRute sama, skala berbeda',size=25)
  elif n==3:
   box(d,(70,225,430,520),'Persediaan\nCukup untuk\n2 kegiatan',size=29);arrow(d,(455,375),(600,375));box(d,(630,205,1060,555),'Usul penggunaan:\n1. Minum\n2. Kebersihan dasar\n3. Penyiraman hiasan',size=25)
  elif n==4:
   chain(d,['Serat diolah\nperajin','Keranjang\nke koperasi','Dikirim\nke toko','Keluarga\nmenggunakan'],size=23);label(d,(200,535),'Sebagian keluarga juga menjual kembali.',26)
  elif n==5:
   box(d,(80,190,770,300),'Pengirim: tempat kerja bakti sudah disebut.',size=25);box(d,(320,365,1050,475),'Penerima: kapan kegiatan dimulai?',fill='#dcfce7',size=27);arrow(d,(740,315),(740,355));label(d,(170,570),'Klarifikasi melengkapi informasi waktu.',29)
  elif n==6:
   for i,txt in enumerate(['Artefak\nKegiatan manusia','Fosil\nSisa / jejak organisme','Lingkungan\nKonteks temuan']):box(d,(45+i*365,250,365+i*365,440),txt,size=23)
   label(d,(150,530),'Praaksara dipelajari melalui bukti dan konteks.',28)
  elif n==7:
   chain(d,['Keluarga 1\nTeknik A','Keluarga 2\nTeknik B','Keluarga 3\nBelajar dari kerabat'],size=24);label(d,(120,535),'Contoh tiga keluarga di dua desa; bukan seluruh perajin.',24)
  else:
   d.line((160,570,1020,570),fill='#334155',width=4)
   for x,v,lab in [(260,20,'Diwawancarai'),(670,14,'Memilih lebih awal')]:d.rectangle((x,570-v*14,x+180,570),fill='#3b82f6');label(d,(x+65,525-v*14),str(v),31);label(d,(x-20,595),lab,24)
   label(d,(150,180),'Sampel: pengunjung pagi saja',29)
 label(d,(30,687),'Project Pintar · ilustrasi asli untuk latihan kelas 7',17,'#64748b');im.save(p);return p

def decorate(s,n,a):
 p=make(s,n);q=next(q for q in a if'existing'not in q and q['difficulty']=='sulit');q['prompt']+=f'\n[GAMBAR: {p.name}]';q['new_images']={p.name:str(p)}
if __name__=='__main__':
 for s in ['bahasa-inggris','pendidikan-pancasila','ips']:
  for n in range(1,9):make(s,n)
 tiles=Image.new('RGB',(1600,6*290),'white')
 for i,p in enumerate(sorted(OUT.glob('*.png'))):
  im=Image.open(p);im.thumbnail((400,260));tiles.paste(im,((i%4)*400,(i//4)*290));ImageDraw.Draw(tiles).text(((i%4)*400+8,(i//4)*290+263),p.stem,font=ft(16),fill='#123')
 tiles.save(HERE/'contact-sheet.jpg')
