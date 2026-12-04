"""Original labelled diagrams for grade-5 logic reasoning."""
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
 im,d=canvas('Keanggotaan dan pemakai lencana','Aturan latihan: semua anggota P memakai lencana; non-P juga boleh.')
 d.ellipse((170,160,950,570),fill='#deecfa',outline='#24618b',width=4)
 d.ellipse((240,255,580,500),fill='#ddf1e4',outline='#2b7255',width=4)
 d.text((450,185),'Pemakai lencana',font=ft(29,True),fill='#15334e')
 d.text((335,345),'Anggota P',font=ft(27,True),fill='#15334e')
 d.text((650,355),'Non-P boleh',font=ft(24),fill='#15334e');d.text((650,393),'berada di sini',font=ft(24),fill='#15334e')
 d.text((70,605),'Diagram menyatakan arah aturan, bukan jumlah peserta.',font=ft(24),fill='#304b64');save(im,'anggota-dan-lencana.png')
 im,d=canvas('Empat kartu yang sisi baliknya belum terlihat','Tiap kartu: satu sisi warna, satu sisi angka. Tidak ada kartu lain dalam uji.')
 for x,label,face,fill in[(40,'R','MERAH','#ffdfe3'),(310,'B','BIRU','#deecfa'),(580,'N2','2','white'),(850,'N5','5','white')]:
  box(d,(x,210,x+230,460),[label,face],fill,30)
 d.text((65,550),'Aturan: jika merah, angkanya lebih dari 3.',font=ft(29,True),fill='#15334e')
 d.text((65,600),'Warna dan angka yang tersembunyi belum diketahui.',font=ft(24),fill='#304b64');save(im,'empat-kartu.png')
 im,d=canvas('Rute hanya ke kanan atau ke atas','Mulai (0,0), tujuan (3,2). Larangan titik hanya jika disebut dalam soal.')
 ox,oy,step=280,540,165
 for x in range(4):d.line((ox+x*step,oy,ox+x*step,oy-2*step),fill='#92abc1',width=3)
 for y in range(3):d.line((ox,oy-y*step,ox+3*step,oy-y*step),fill='#92abc1',width=3)
 for x in range(4):
  for y in range(3):
   xx,yy=ox+x*step,oy-y*step;d.ellipse((xx-8,yy-8,xx+8,yy+8),fill='#24618b');d.text((xx-31,yy+15),f'({x},{y})',font=ft(21),fill='#15334e')
 arrow(d,(60,480),(190,480));d.text((60,515),'kanan',font=ft(24),fill='#15334e');arrow(d,(115,350),(115,220));d.text((75,165),'atas',font=ft(24),fill='#15334e');save(im,'petak-rute.png')
 im,d=canvas('Lima nilai dalam urutan naik','Satu kartu menyatakan satu nilai; jarak kartu tidak menjadi skala bilangan.')
 for i,value in enumerate([2,3,3,4,18]):box(d,(45+i*215,230,225+i*215,430),[str(value)],'#deecfa',42)
 d.text((65,540),'Data lengkap dipakai untuk menghitung dan membandingkan ringkasan.',font=ft(24),fill='#304b64');save(im,'lima-nilai.png')
 im,d=canvas('Bahan dan bentuk pada uji rekaan','Hasil berupa banyak kartu sejenis yang ditahan. Ukuran dan cara uji sebanding.')
 for x,label in[(420,'Datar'),(790,'Lipat')]:d.text((x,165),label,font=ft(28,True),fill='#15334e')
 for y,label,values in[(240,'Bahan M',[2,5]),(420,'Bahan N',[4,7])]:
  d.text((65,y+55),label,font=ft(29,True),fill='#15334e')
  for i,v in enumerate(values):box(d,(340+i*370,y,640+i*370,y+140),[str(v)],'#ddf1e4'if i else'#deecfa',36)
 d.text((65,600),'Ini satu rangkaian uji, bukan jaminan semua ulangan sama.',font=ft(24),fill='#304b64');save(im,'dua-faktor.png')
 im,d=canvas('Komposisi sasaran dan sampel','A dan B adalah nama kelas. Banyak murid ditulis pada tiap kelompok.')
 box(d,(60,180,1060,345),['Sasaran: A = 12, B = 8','Jumlah = 20'],'#deecfa',29)
 box(d,(60,405,1060,570),['Sampel: A = 6, B = 2','Jumlah = 8'],'#ddf1e4',29)
 d.text((65,610),'Banyak orang dan bagian tiap kelompok perlu dibedakan.',font=ft(24),fill='#304b64');save(im,'sasaran-sampel.png')
 im,d=canvas('Jejak angka pada penerbit dan catatan asal','Panah menunjukkan arah penyalinan isi. T menghitung sendiri.')
 box(d,(50,170,325,300),['S: catatan petugas'],'#deecfa',22);box(d,(430,170,705,300),['P: ringkas S'],'white',24)
 box(d,(805,130,1080,245),['Q: salin P'],'white',24);box(d,(805,300,1080,415),['R: salin P'],'white',24)
 arrow(d,(330,235),(420,235));arrow(d,(710,210),(795,185));arrow(d,(710,260),(795,350))
 box(d,(200,470,920,600),['T: hitungan sendiri','Rentang jam belum dicocokkan'],'#ddf1e4',24);save(im,'jejak-sumber.png')
 im,d=canvas('Nilai kualitas dan jangkauan','Semua rancangan lolos syarat. Nilai lebih tinggi lebih baik.')
 for x,label in[(430,'Kualitas'),(790,'Jangkauan')]:d.text((x,150),label,font=ft(27,True),fill='#15334e')
 for y,label,values in[(220,'P',[5,1]),(350,'Q',[3,4]),(480,'R',[2,5])]:
  d.text((140,y+25),label,font=ft(33,True),fill='#15334e')
  for i,v in enumerate(values):box(d,(370+i*350,y,650+i*350,y+100),[str(v)],'#deecfa'if not i else'#ddf1e4',30)
 d.text((65,620),'Bobot menentukan perhitungan; tidak ditentukan oleh warna kotak.',font=ft(23),fill='#304b64');save(im,'dua-kriteria.png')
FILES={1:(6,'anggota-dan-lencana.png'),2:(4,'empat-kartu.png'),3:(4,'petak-rute.png'),4:(1,'lima-nilai.png'),5:(8,'dua-faktor.png'),6:(6,'sasaran-sampel.png'),7:(1,'jejak-sumber.png'),8:(2,'dua-kriteria.png')}
def decorate(n,items):
 case,name=FILES[n];q=next(q for q in items if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}
if __name__=='__main__':make()
