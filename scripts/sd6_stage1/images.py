"""Original labelled diagrams; every image is linked to one declared case."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'sd5_stage12'))
from social_images import canvas,box,arrow,ft
HERE=Path(__file__).resolve().parent;OUT=HERE/'images'
FILES={}
def register(s,n,case,name):FILES[s,n]=(case,name)
for n,(case,name)in enumerate([(1,'syarat-dua-bilangan'),(1,'tangki-pecahan'),(2,'dua-ruas-denah'),(2,'rantai-persegi'),(3,'dua-persegi-panjang'),(1,'tangki-dan-balok'),(3,'jaring-kubus'),(6,'sumbu-terpotong')],1):register('matematika',n,case,name+'.png')
for n,(case,name)in enumerate([(1,'cakupan-laporan'),(1,'bibit-dan-batas'),(1,'aliran-dan-butiran'),(1,'hasil-survei'),(1,'urutan-cerita'),(5,'dua-versi-data'),(1,'jendela-pengamatan'),(3,'grafik-terbaru')],1):register('bahasa-indonesia',n,case,name+'.png')
for n,(case,name)in enumerate([(1,'lapisan-saringan'),(1,'hubungan-sistem'),(1,'jejaring-makanan'),(1,'rangkaian-dua-cabang'),(7,'dua-susunan-gerhana'),(1,'rangkaian-kemerdekaan'),(2,'rantai-global'),(1,'rantai-biaya')],1):register('ipas',n,case,name+'.png')
def cards(d,groups,y=180,h=350,size=28):
 width=(1050-40*(len(groups)-1))/len(groups)
 for i,lines in enumerate(groups):
  x=35+i*(width+40);box(d,(x,y,x+width,y+h),lines,['#deecfa','#ddf1e4','#eee6fa','#f7ead8'][i%4],size)
def footer(d,text):d.text((50,615),text,font=ft(23),fill='#304b64')
def make(s,n):
 case,name=FILES[s,n];OUT.mkdir(exist_ok=True)
 if s=='matematika':
  if n==1:
   im,d=canvas('Dua bilangan yang harus memenuhi semua syarat','a dan b bilangan bulat, dengan a lebih kecil daripada b.')
   cards(d,[['20 <= a < b <= 70'],['FPB = 6'],['KPK = 180']],size=25);footer(d,'Gunakan batas ukuran, faktor bersama dan kelipatan bersama sekaligus.')
  elif n==2:
   im,d=canvas('Dua pengambilan dari satu tangki','Pengambilan kedua memakai sisa setelah pengambilan pertama.')
   cards(d,[['Mula-mula','Penuh'],['Hari pertama','Ambil 1/3 isi awal'],['Hari kedua','Ambil 1/4 sisa','Akhir: 24 liter']],size=25);footer(d,'Tidak ada penambahan atau tumpahan di antara kedua pengambilan.')
  elif n==3:
   im,d=canvas('Dua ruas pada denah','Skala 1:25.000; perjalanan mengikuti P kemudian Q.')
   points=[(120,470),(480,200),(990,470)]
   d.line(points,fill='#24618b',width=7)
   for p,label in zip(points,['Awal','Sambungan','Tujuan']):
    d.ellipse((p[0]-8,p[1]-8,p[0]+8,p[1]+8),fill='#15334e');d.text((p[0]-40,p[1]+20),label,font=ft(22),fill='#15334e')
   d.text((160,240),'P: 3,2 cm',font=ft(30,True),fill='#15334e');d.text((735,240),'Q: 4,8 cm',font=ft(30,True),fill='#15334e');footer(d,'Sketsa jalur; panjang pada soal yang dipakai, bukan mengukur gambar PNG.')
  elif n==4:
   im,d=canvas('Rantai persegi dari korek','Persegi bersebelahan berbagi satu sisi; gambar ini contoh tiga persegi.')
   for i in range(4):d.line((250+160*i,230,250+160*i,390),fill='#986237',width=8)
   d.line((250,230,730,230),fill='#986237',width=8);d.line((250,390,730,390),fill='#986237',width=8)
   footer(d,'Hitung sisi yang dipakai bersama sekali; korek tidak dipotong.')
  elif n==5:
   im,d=canvas('Dua persegi panjang bertumpang tindih','Koordinat dalam cm; luas gabungan menghitung bagian bersama sekali.')
   x0=155;y0=545;k=44
   d.rectangle((x0,y0-6*k,x0+8*k,y0),fill='#deecfa',outline='#24618b',width=4)
   d.rectangle((x0+5*k,y0-7*k,x0+11*k,y0-2*k),fill='#ddf1e4',outline='#26784b',width=4)
   d.rectangle((x0+5*k,y0-6*k,x0+8*k,y0-2*k),fill='#d8cbed',outline='#735c9b',width=3)
   d.text((x0+70,y0-4*k),'A',font=ft(32,True),fill='#15334e');d.text((x0+9*k,y0-4*k),'B',font=ft(32,True),fill='#15334e')
   for x in range(12):d.text((x0+x*k-6,y0+10),str(x),font=ft(18),fill='#15334e')
   for y in range(8):d.text((x0-30,y0-y*k-9),str(y),font=ft(18),fill='#15334e')
   footer(d,'A: x 0..8, y 0..6. B: x 5..11, y 2..7.')
  elif n==6:
   im,d=canvas('Tangki dan balok padat','Ukuran bagian dalam tangki; tinggi air pada gambar adalah keadaan awal.')
   d.rectangle((130,185,520,545),outline='#24618b',width=5);d.rectangle((135,365,515,540),fill='#b9dcf5');d.text((170,280),'tinggi air 6 cm',font=ft(24),fill='#15334e')
   d.text((180,560),'panjang 12 cm',font=ft(24),fill='#15334e');d.text((130,125),'tinggi tangki 12 cm',font=ft(24),fill='#15334e')
   box(d,(620,210,1070,510),['Balok padat','5 cm x 4 cm x 3 cm','Lebar tangki: 10 cm'],'#ddf1e4',26)
   footer(d,'Balok tidak menyerap air; tidak ada air yang tumpah.')
  elif n==7:
   im,d=canvas('Jaring-jaring kubus berlabel','Sisi petak yang bersentuhan dilipat; gambar bukan susunan enam kubus.')
   for label,(x,y)in{'A':(0,1),'B':(1,1),'C':(2,1),'D':(3,1),'E':(1,0),'F':(1,2)}.items():
    px=240+x*130;py=160+(2-y)*130;d.rectangle((px,py,px+130,py+130),fill='#deecfa',outline='#42647f',width=3);d.text((px+50,py+45),label,font=ft(31,True),fill='#15334e')
   footer(d,'Tentukan bidang berhadapan setelah dilipat, bukan hanya jarak di kertas.')
  else:
   im,d=canvas('Batang dengan sumbu mulai 35','Nilai asli P = 40 benda dan Q = 50 benda. Perhatikan awal sumbu.')
   for v in range(35,56,5):
    y=550-(v-35)*18;d.line((230,y,950,y),fill='#c5d3df',width=2);d.text((165,y-15),str(v),font=ft(25),fill='#15334e')
   for x,v,label in[(350,40,'P'),(680,50,'Q')]:
    y=550-(v-35)*18;d.rectangle((x,y,x+150,550),fill='#71afd9',outline='#24618b',width=3);d.text((x+50,y-40),str(v),font=ft(28,True),fill='#15334e');d.text((x+55,565),label,font=ft(25),fill='#15334e')
   footer(d,'Awal sumbu 35, bukan nol. Rasio tinggi tampak berbeda dari rasio jumlah.')
 elif s=='bahasa-indonesia':
  if n==1:
   im,d=canvas('Cakupan dua catatan sampah','Kedua catatan untuk satu pekan; jumlah rumah berubah.')
   cards(d,[['Catatan awal','20 rumah','40 kg'],['Catatan berikut','10 rumah','30 kg']]);footer(d,'Periksa cakupan sebelum menerima klaim bahwa setiap rumah mengurangi sampah.')
  elif n==2:
   im,d=canvas('Hasil pengamatan bibit','Data rekaan; penyebab enam bibit tidak bertahan belum dipastikan.')
   cards(d,[['Ditanam','30 bibit'],['Masih hidup','24 bibit'],['Waktu pengamatan','Sesudah 3 pekan']],size=27);footer(d,'Ringkasan perlu mempertahankan hasil, cakupan dan batas sebab.')
  elif n==3:
   im,d=canvas('Rangkaian proses pada teks','Skema membantu membaca penjelasan; bukan klaim setiap hujan pasti banjir.')
   groups=[['Tanah jenuh'],['Aliran permukaan','dapat bertambah'],['Butiran tanah','terbawa'],['Sungai lebih keruh']]
   for i,lines in enumerate(groups):
    x=35+i*275;box(d,(x,245,x+225,430),lines,'#deecfa',22)
    if i<3:arrow(d,(x+230,335),(x+268,335))
   footer(d,'Hubungan sebab-proses-akibat mengikuti kondisi yang dinyatakan dalam teks.')
  elif n==4:
   im,d=canvas('Dua temuan survei isi ulang','25 peserta; laporan pengalaman tidak menjamin semua kebutuhan sudah terpenuhi.')
   cards(d,[['16 peserta','Akses terasa mudah'],['9 peserta','Menyebut antrean panjang']],size=29);footer(d,'Tampilkan dukungan dan hambatan secara jujur dalam ajakan.')
  elif n==5:
   im,d=canvas('Urutan cerita Nara dan Bayu','Panah menunjukkan urutan penceritaan, bukan bukti tuduhan terhadap Bayu.')
   for i,lines in enumerate([['Kotak bibit','jatuh'],['Bayu menunjuk','roda dan lantai'],['Nara memeriksa','keadaan meja'],['Nara memberi','pengganjal']]):
    x=35+i*275;box(d,(x,245,x+225,430),lines,'#ddf1e4',23)
    if i<3:arrow(d,(x+230,335),(x+268,335))
   footer(d,'Baca tindakan tokoh untuk menilai perubahan sikapnya.')
  elif n==6:
   im,d=canvas('Dua versi angka tanaman','Tabel terbaru menjadi acuan pada kasus. Grafik lama belum diperbaiki.')
   cards(d,[['Tabel terbaru','A: 7','B: 11'],['Grafik lama','A: 12','B: 8']],size=30);footer(d,'Teks alternatif lama masih menyebut A lebih banyak; perlu dicocokkan.')
  elif n==7:
   im,d=canvas('Batas pengamatan halaman','Catatan rekaan untuk belajar menulis laporan, bukan sensus seluruh desa.')
   cards(d,[['Lokasi','Petak dekat pagar'],['Waktu','08.00-08.20'],['Catatan','5 kupu-kupu terlihat']],size=25);footer(d,'Jumlah terlihat belum otomatis sama dengan jumlah individu unik seluruh wilayah.')
  else:
   im,d=canvas('Grafik terbaru proyek majalah','A = 9 tanaman; B = 6 tanaman. Cocokkan dengan teks alternatif.')
   for x,v,label in[(300,9,'A'),(680,6,'B')]:
    y=550-v*36;d.rectangle((x,y,x+150,550),fill='#71afd9',outline='#24618b',width=3);d.text((x+55,y-40),str(v),font=ft(29,True),fill='#15334e');d.text((x+55,565),label,font=ft(26),fill='#15334e')
   d.line((220,550,950,550),fill='#42647f',width=3);footer(d,'Draf teks lama menyebut B lebih banyak; itu bahan yang harus dikoreksi.')
 else:
  if n==1:
   im,d=canvas('Dua perlakuan saringan','Air awal, volume, jenis kain dan cara penilaian dibuat setara.')
   cards(d,[['P','1 lapisan kain'],['Q','3 lapisan kain']],size=32);footer(d,'Air uji hanya untuk pengamatan; kejernihan bukan jaminan mutu air minum.')
  elif n==2:
   im,d=canvas('Hubungan tiga fungsi tubuh','Bagan fungsi sederhana, bukan letak anatomi atau alat diagnosis.')
   cards(d,[['A','Penyerapan banyak','zat gizi'],['B','Pertukaran gas','dengan darah'],['C','Pemompaan','darah']],size=26);footer(d,'Tentukan organ dan hubungan perannya dari fungsi yang dijelaskan.')
  elif n==3:
   im,d=canvas('Jejaring makanan pada kasus','Panah dari makanan menuju pemakan. Ini bukan seluruh hubungan di alam.')
   pos={'Rumput':(100,300),'Belalang':(420,190),'Tikus':(420,450),'Katak':(730,190),'Ular':(990,360)}
   for a,b in[('Rumput','Belalang'),('Rumput','Tikus'),('Belalang','Katak'),('Katak','Ular'),('Tikus','Ular')]:
    x,y=pos[a];xx,yy=pos[b];arrow(d,(x+80,y),(xx-85,yy))
   for label,(x,y)in pos.items():box(d,(x-83,y-45,x+83,y+45),[label],'#ddf1e4',24)
   footer(d,'Beberapa jalur dapat menghubungkan produsen dan pemangsa secara tidak langsung.')
  elif n==4:
   im,d=canvas('Dua cabang rangkaian model','Sumber kecil yang sesuai; U tertutup, P terbuka, Q tertutup pada gambar.')
   # Positive lead through U to the left bus; right bus returns to the negative terminal.
   for pts in[[(100,320),(100,150),(180,150)],[(280,150),(350,150),(350,510)],[(100,380),(100,570),(950,570),(950,150)]]:d.line(pts,fill='#42647f',width=5)
   d.line((72,320,128,320),fill='#15334e',width=5);d.line((85,380,115,380),fill='#15334e',width=5);d.text((48,275),'+',font=ft(26),fill='#15334e');d.text((48,380),'-',font=ft(26),fill='#15334e')
   d.line((180,150,280,150),fill='#24618b',width=5);d.text((215,105),'U',font=ft(25,True),fill='#15334e')
   for x in[180,280]:d.ellipse((x-5,145,x+5,155),fill='#15334e')
   for y,label,lamp,closed in[(280,'P','A',False),(450,'Q','B',True)]:
    d.line((350,y,470,y),fill='#42647f',width=5);d.line((550,y,730,y),fill='#42647f',width=5);d.line((790,y,950,y),fill='#42647f',width=5)
    d.line((470,y,550,y if closed else y-35),fill='#24618b',width=5)
    for x in[470,550]:d.ellipse((x-5,y-5,x+5,y+5),fill='#15334e')
    d.ellipse((730,y-30,790,y+30),outline='#15334e',width=3);d.line((739,y-20,781,y+20),fill='#15334e',width=3);d.line((739,y+20,781,y-20),fill='#15334e',width=3)
    d.text((500,y+18),label,font=ft(25,True),fill='#15334e');d.text((749,y-70),lamp,font=ft(25,True),fill='#15334e')
   footer(d,'Gambar untuk penelusuran jalur; bukan petunjuk mengutak-atik listrik rumah.')
  elif n==5:
   im,d=canvas('Dua susunan geometri gerhana','Skema tidak berskala. Cahaya dari kiri; gunakan nama benda dan letak bayangan.')
   for yy,labels in[(260,['Matahari','Bulan','Bumi']),(465,['Matahari','Bumi','Bulan'])]:
    for i,label in enumerate(labels):
     x=60+i*375;box(d,(x,yy-60,x+280,yy+60),[label],'#f7ead8'if i==0 else'#deecfa',27)
     if i<2:arrow(d,(x+285,yy),(x+360,yy))
   footer(d,'Bayangan benda tengah mengenai benda terakhir pada susunan yang diberikan.')
  elif n==6:
   im,d=canvas('Sebagian rangkaian kemerdekaan','Tanggal peristiwa berbeda dari tanggal pembuatan gambar atau salinan sumber.')
   groups=[['16 Agustus 1945','Rengasdengklok'],['Menjelang pembacaan','Perumusan','di kediaman Maeda'],['17 Agustus 1945','Pembacaan','di Pegangsaan Timur'],['18 Agustus 1945','Pengesahan','UUD 1945']]
   for i,lines in enumerate(groups):
    x=25+i*277;box(d,(x,220,x+230,470),lines,'#deecfa',20)
    if i<3:arrow(d,(x+234,345),(x+268,345))
   footer(d,'Empat kartu memilih sebagian tahap, bukan seluruh sejarah perjuangan bangsa.')
  elif n==7:
   im,d=canvas('Rantai produk lintas wilayah pada contoh rekaan','Komponen dari Q dan R dipakai untuk perakitan di P, lalu dijual di Indonesia.')
   box(d,(50,175,300,300),['Komponen Q'],'#ddf1e4',25);box(d,(50,410,300,535),['Komponen R'],'#ddf1e4',25)
   box(d,(445,290,700,420),['Perakitan P'],'#deecfa',25);box(d,(845,290,1090,420),['Toko Indonesia'],'#eee6fa',24)
   arrow(d,(305,240),(435,330));arrow(d,(305,470),(435,380));arrow(d,(710,355),(835,355));footer(d,'Asal komponen, tempat perakitan dan tempat penjualan merupakan tahap berbeda.')
  else:
   im,d=canvas('Biaya dan penerimaan satu kelompok produk','Angka rekaan dalam unit uang; biaya lain terpisah dari harga beli bahan/barang.')
   cards(d,[['Petani','Terima: 40','Biaya: belum diketahui'],['Pengolah','Beli: 40','Biaya lain: 20','Jual: 100'],['Pedagang','Beli: 100','Biaya lain: 15','Jual: 130']],size=24);footer(d,'Penjualan terbesar belum tentu sisa setelah biaya terbesar.')
 im.save(OUT/name)
def decorate(s,n,items):
 case,name=FILES[s,n];q=next(q for q in items if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}
