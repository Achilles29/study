"""Original science diagrams show stated inputs, without external artwork."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd5_stage12'))
from social_images import canvas,box,arrow,ft
HERE=Path(__file__).resolve().parent;OUT=HERE/'images';OUT.mkdir(exist_ok=True)
FILES={1:(1,'empat-kondisi-penguapan.png'),2:(4,'neraca-air-model.png'),3:(1,'jejaring-kebun.png'),4:(1,'dua-cabang-dan-sakelar.png'),5:(3,'batas-pelarutan.png'),6:(3,'posisi-bulan-dan-arah-cahaya.png'),7:(1,'pasokan-dan-simpanan.png'),8:(2,'dua-atap-tangkapan.png')}
def make(s,n):
 if n==1:
  im,d=canvas('Empat kondisi penguapan','Air awal tiap wadah: 40 gram. Angka = kehilangan setelah selang waktu sama.')
  d.text((370,150),'Tanpa tutup',font=ft(27,True),fill='#15334e');d.text((790,150),'Bertutup',font=ft(27,True),fill='#15334e')
  for yy,label,a,b,c in[(230,'Sejuk','6 gram','4 gram','#deecfa'),(415,'Hangat','12 gram','8 gram','#f6e6cf')]:
   d.text((55,yy+55),label,font=ft(30),fill='#15334e');box(d,(330,yy,630,yy+140),[a],c,32);box(d,(735,yy,1035,yy+140),[b],c,32)
 elif n==2:
  im,d=canvas('Neraca air pada model tubuh','Satuan rekaan untuk latihan, bukan kebutuhan minum atau ambang kesehatan.')
  box(d,(340,245,770,465),['Simpanan awal: 100','Masukan: 18'],'#deecfa',30)
  box(d,(35,145,295,290),['Minuman dan makanan'],'#ddf1e4',20);arrow(d,(295,235),(340,285))
  for yy,text,val in[(150,'Urine','7'),(335,'Kulit dan napas','8'),(510,'Jalur lain','2')]:
   box(d,(825,yy,1080,yy+115),[text,val],'#f6e6cf',23);arrow(d,(775,355),(820,yy+55))
 elif n==3:
  im,d=canvas('Jejaring kebun rekaan','Panah: makanan menuju pemakan. Tidak memuat seluruh hubungan di alam.')
  coords={'Rumput':(100,350),'Belalang':(395,220),'Kelinci':(395,495),'Katak':(690,165),'Burung':(690,390),'Ular':(990,270)}
  for a,b in [('Rumput','Belalang'),('Rumput','Kelinci'),('Belalang','Katak'),('Belalang','Burung'),('Katak','Ular'),('Burung','Ular')]:
   x,y=coords[a];xx,yy=coords[b];arrow(d,(x+92,y),(xx-92,yy))
  for label,(x,y)in coords.items():box(d,(x-88,y-45,x+88,y+45),[label],'#ddf1e4',24)
 elif n==4:
  im,d=canvas('Rangkaian dua cabang pada simulasi','M sakelar utama; A/B sakelar cabang. Simbol sakelar digambar tertutup.')
  # Common left/right rails, source represented as a labelled two-terminal block.
  d.line([(150,230),(150,565),(940,565),(940,230)],fill='#304b64',width=5)
  box(d,(350,515,650,615),['Baterai memadai','terminal + / -'],'#deecfa',23)
  d.line([(150,230),(430,230),(430,430)],fill='#304b64',width=5)
  for yy in [230,430]:
   d.line([(430,yy),(940,yy)],fill='#304b64',width=5)
  # Main is upstream of split; break wire under labelled components to make topology clear.
  box(d,(220,180,330,280),['M'],'#f6e6cf',32)
  box(d,(500,180,605,280),['A'],'#f6e6cf',32);box(d,(720,180,835,280),['P'],'#ddf1e4',32)
  box(d,(500,380,605,480),['B'],'#f6e6cf',32);box(d,(720,380,835,480),['Q'],'#ddf1e4',32)
  for x,y in[(430,230),(430,430),(940,230),(940,430)]:d.ellipse((x-6,y-6,x+6,y+6),fill='#15334e')
  d.text((660,310),'P / Q = lampu',font=ft(24),fill='#15334e')
 elif n==5:
  im,d=canvas('Batas pelarutan pada suhu yang sama','Data simulasi. Garam tidak menguap; tidak ada bahan tercecer.')
  box(d,(50,180,535,510),['Tahap awal','Air: 50 gram','Garam ditambah: 14 gram','Kapasitas larut: 10 gram'],'#deecfa',27)
  box(d,(600,180,1085,510),['Setelah residu dipisahkan','Air diuapkan: 20 gram','Air tersisa: 30 gram','Kapasitas larut: 6 gram'],'#f6e6cf',25)
  arrow(d,(545,350),(590,350))
 elif n==6:
  im,d=canvas('Posisi Bulan terhadap sumber dan Bumi','Tampak tegak lurus orbit. Urutan model: P > Q > R > S > P; bukan skala jarak.')
  d.ellipse((450,150,980,580),outline='#a5b5c6',width=3)
  for yy in [245,360,480]:arrow(d,(175,yy),(365,yy),'#b27f24')
  d.ellipse((25,300,150,425),fill='#f4d17e',outline='#b27f24',width=3);d.text((30,445),'Matahari',font=ft(24),fill='#15334e')
  d.ellipse((645,305,785,445),fill='#5999c1',outline='#304b64',width=3);d.text((676,355),'Bumi',font=ft(25),fill='white')
  for name,x,y,tx,ty in[('P',450,365,420,420),('Q',715,150,705,195),('R',980,365,1015,355),('S',715,580,705,610)]:
   d.ellipse((x-30,y-30,x+30,y+30),fill='#657087',outline='#304b64',width=2)
   d.pieslice((x-30,y-30,x+30,y+30),90,270,fill='#fff0b3')
   d.text((tx,ty),name,font=ft(28,True),fill='#15334e')
 elif n==7:
  im,d=canvas('Pasokan listrik dan simpanan pada model','Tidak ada kehilangan penyimpanan pada model; energi tidak dibuat oleh baterai.')
  box(d,(45,160,470,385),['Panel siang','Cerah: 12 satuan','Berawan: 4 satuan','Malam: 0'],'#f6e6cf',27)
  box(d,(650,160,1075,385),['Baterai','Isi awal: 3 satuan','Kapasitas: 5 satuan'],'#deecfa',28)
  arrow(d,(480,275),(640,275))
  box(d,(200,465,920,580),['Kebutuhan: 6 siang dan 4 malam','Pasokan langsung dipakai sebelum simpanan'],'#ddf1e4',26)
 else:
  im,d=canvas('Dua atap penangkap air hujan','Hujan 10 mm merata; pada 1 m² setara 10 liter. Air belum diuji untuk konsumsi.')
  box(d,(50,185,535,555),['Atap P','Luas: 1 m²','Tertangkap: 60%','Wadah awal kosong'],'#deecfa',30)
  box(d,(600,185,1085,555),['Atap Q','Luas: 2 m²','Tertangkap: 50%','Wadah awal kosong'],'#ddf1e4',30)
 if n!=6:d.text((35,638),'Ilustrasi asli untuk kasus ini; data dan batas model juga tercantum pada teks soal.',font=ft(20),fill='#304b64')
 im.save(OUT/FILES[n][1])
def decorate(s,n,items):
 case,name=FILES[n];q=next(q for q in items if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}
