"""Original labelled diagrams for grade-5 digital-literacy reasoning."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math
HERE=Path(__file__).resolve().parent;OUT=HERE/'images'
def ft(n=25,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold'if b else'')+'.ttf',n)
def canvas(title,subtitle):
 im=Image.new('RGB',(1120,680),'#f4f7fb');d=ImageDraw.Draw(im);d.text((35,25),title,font=ft(31,True),fill='#15334e');d.text((35,80),subtitle,font=ft(22),fill='#304b64');return im,d
def box(d,xy,lines,fill='white',size=25):
 d.rounded_rectangle(xy,14,fill=fill,outline='#42647f',width=3);x0,y0,x1,y1=xy;h=size+12;y=y0+((y1-y0)-len(lines)*h)/2
 for line in lines:
  w=d.textlength(line,font=ft(size));d.text(((x0+x1-w)/2,y),line,font=ft(size),fill='#15334e');y+=h
def arrow(d,a,b,color='#24618b'):
 d.line([a,b],fill=color,width=6);t=math.atan2(b[1]-a[1],b[0]-a[0]);pts=[b]+[(b[0]-20*math.cos(t+s*.5),b[1]-20*math.sin(t+s*.5))for s in[-1,1]];d.polygon(pts,fill=color)
def save(im,name):OUT.mkdir(exist_ok=True);im.save(OUT/name)
def make():
 im,d=canvas('Masukan dan jumlah yang sebenarnya','Baki A: 4 kartu; baki B: 6 kartu. Yang diketik: A=4, B=8.')
 box(d,(50,200,340,390),['Masukan','4 dan 8'],'#deecfa');box(d,(420,200,710,390),['Program','jumlahkan'],'#ddf1e4');box(d,(790,200,1080,390),['Layar','12'],'#eee6fa');arrow(d,(345,290),(410,290));arrow(d,(715,290),(780,290))
 d.text((65,490),'Simpan hanya dijalankan ketika tombol Simpan ditekan.',font=ft(26),fill='#304b64');save(im,'alur-jumlah.png')
 im,d=canvas('Dua salinan berawal dari V1','Model: mengganti berkas bersama mengganti seluruh isinya.')
 box(d,(70,260,320,390),['V1'],'#deecfa');box(d,(600,155,1040,300),['N: perbaikan judul'],'#ddf1e4');box(d,(600,410,1040,555),['B: perbaikan tabel'],'#eee6fa');arrow(d,(325,290),(590,225));arrow(d,(325,365),(590,475))
 d.text((60,605),'Tidak ada penggabungan otomatis pada model latihan ini.',font=ft(24),fill='#304b64');save(im,'cabang-berkas.png')
 im,d=canvas('Asal informasi pada empat laman','A mempunyai catatan panitia. D melakukan penghitungan sendiri.')
 for xy,lines,fill in[((50,190,330,330),['A: catatan asal'],'#deecfa'),((420,190,700,330),['B: salin A'],'white'),((790,190,1070,330),['C: kutip B'],'white'),((420,440,700,580),['D: hitung sendiri'],'#ddf1e4')]:box(d,xy,lines,fill,23)
 arrow(d,(335,260),(410,260));arrow(d,(705,260),(780,260));d.text((50,365),'Panah = isi berasal dari laman sebelumnya.',font=ft(24),fill='#304b64');save(im,'jalur-sumber.png')
 im,d=canvas('Piktogram kunjungan','Satu kotak penuh = 4 kunjungan; setengah = 2 kunjungan.')
 for y,label,num in[(230,'A',2),(410,'B',1)]:
  d.text((80,y+25),label,font=ft(32,True),fill='#15334e')
  for i in range(num):d.rectangle((230+i*190,y,365+i*190,y+110),fill='#306ab1',outline='#16395e',width=3)
  x=230+num*190;d.rectangle((x,y,x+135,y+110),fill='white',outline='#16395e',width=3);d.rectangle((x,y,x+67,y+110),fill='#306ab1',outline='#16395e',width=3)
 d.text((65,590),'Setiap baris berakhir dengan setengah kotak.',font=ft(24),fill='#304b64');save(im,'piktogram-kunjungan.png')
 im,d=canvas('Peta jaringan latihan','Semua garis dua arah; K–S putus, garis lain berfungsi.')
 pts={'A':(140,340),'H':(380,340),'K':(620,180),'J':(620,500),'S':(940,340)}
 for a,b in[('A','H'),('H','K'),('H','J'),('J','S')]:d.line([pts[a],pts[b]],fill='#24618b',width=6)
 a,b=pts['K'],pts['S']
 for i in range(0,20,2):
  p=tuple(a[j]+(b[j]-a[j])*i/20 for j in[0,1]);q=tuple(a[j]+(b[j]-a[j])*(i+1)/20 for j in[0,1]);d.line([p,q],fill='#ba3945',width=6)
 d.text((775,180),'putus',font=ft(23),fill='#9a2838')
 for label,(x,y)in pts.items():d.ellipse((x-38,y-38,x+38,y+38),fill='white',outline='#15334e',width=3);d.text((x-12,y-18),label,font=ft(28,True),fill='#15334e')
 d.text((65,595),'S menyimpan dokumen; jalur dan hak membaca diperiksa terpisah.',font=ft(24),fill='#304b64');save(im,'peta-jaringan.png')
 im,d=canvas('Dua jalur pemeriksaan pesan','Contoh simulasi; tidak memuat tautan, nomor, atau rahasia asli.')
 box(d,(50,150,520,340),['Pesan masuk mengaku sekolah','Minta kode dalam 3 menit','Sertakan nomor baru'],'#fff0df',24)
 box(d,(600,150,1070,340),['Kontak sekolah','yang sudah dikenal keluarga'],'#deecfa',25)
 box(d,(50,430,520,565),['Nomor dari pesan yang sama'],'white',24);arrow(d,(285,345),(285,420))
 d.text((610,425),'Pendamping membantu',font=ft(25),fill='#304b64');d.text((610,465),'memeriksa klaim melalui',font=ft(25),fill='#304b64');d.text((610,505),'jalur yang sudah dikenal.',font=ft(25),fill='#304b64');save(im,'dua-jalur-konfirmasi.png')
 im,d=canvas('Draf petunjuk yang perlu ditinjau','Nomor dan panah pada draf ini belum selaras.')
 box(d,(50,230,330,410),['A = langkah 1','Pilih gambar'],'#deecfa',24);box(d,(420,230,700,410),['C = langkah 3','Periksa kecocokan'],'#fff0df',23);box(d,(790,230,1070,410),['B = langkah 2','Beri keterangan'],'#ddf1e4',24)
 arrow(d,(335,320),(410,320));arrow(d,(705,320),(780,320));d.text((65,520),'Panah pada draf: A–C–B. Urutan yang diminta: A=1, B=2, C=3.',font=ft(24),fill='#304b64');save(im,'draf-urutan.png')
 im,d=canvas('Simulasi skor minat rekomendasi','Ini skor interaksi pada model, bukan nilai kebenaran isi.')
 for xy,lines,fill in[((60,170,370,320),['A: awal 1'],'#deecfa'),((405,170,715,320),['B: awal 2'],'#eee6fa'),((750,170,1060,320),['C: awal 0'],'#ddf1e4')]:box(d,xy,lines,fill)
 box(d,(120,390,1000,555),['Tonton C lengkap dua kali: +2 setiap kali','Lewati B sekali: −1'],'white',25)
 d.text((65,600),'Urut skor terbesar; seri memakai urutan nama A, B, C.',font=ft(24),fill='#304b64');save(im,'skor-minat.png')
FILES={1:(3,'alur-jumlah.png'),2:(1,'cabang-berkas.png'),3:(1,'jalur-sumber.png'),4:(3,'piktogram-kunjungan.png'),5:(1,'peta-jaringan.png'),6:(1,'dua-jalur-konfirmasi.png'),7:(2,'draf-urutan.png'),8:(2,'skor-minat.png')}
def decorate(n,items):
 case,name=FILES[n];q=next(q for q in items if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}
if __name__=='__main__':make()
