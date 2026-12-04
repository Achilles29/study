"""Original diagrams: all essential data are also stated in question text."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd5_stage12'))
from social_images import canvas,box,arrow,ft
HERE=Path(__file__).resolve().parent;OUT=HERE/'images';OUT.mkdir(exist_ok=True)
FILES={1:(1,'jumlah-dan-luas.png'),2:(1,'arus-penduduk.png'),3:(1,'jadwal-kongres-pemuda.png'),4:(4,'rencana-kunjungan-situs.png'),5:(2,'komponen-harga.png'),6:(1,'pasokan-dan-jembatan.png'),7:(5,'grafik-sumbu-terpotong.png'),8:(6,'kebutuhan-air.png')}
def make(s,n):
 if n==1:
  im,d=canvas('Jumlah penduduk dan luas dua wilayah','Data rekaan; arsiran kepadatan perlu dihitung dari jumlah dan luas.')
  box(d,(60,175,520,490),['Wilayah P','600 orang','2 km²'],'#deecfa',32)
  box(d,(600,175,1060,490),['Wilayah Q','900 orang','6 km²'],'#ddf1e4',32)
  d.text((75,545),'Legenda: gelap ≥200 orang/km²; terang <200 orang/km².',font=ft(25),fill='#15334e')
  d.text((75,590),'Warna tidak menyatakan mutu layanan atau kesejahteraan.',font=ft(24),fill='#15334e')
 elif n==2:
  im,d=canvas('Neraca daftar warga rekaan','Aturan tempat tinggal dan luas wilayah tetap; semua kejadian terpisah.')
  box(d,(365,245,755,465),['Awal: 1.000 orang','Luas: 5 km²'],'#deecfa',30)
  for xy,lines in [((35,155,315,300),['Kelahiran: 30']),((35,435,315,580),['Masuk: 80']),((805,155,1085,300),['Kematian: 10']),((805,435,1085,580),['Keluar: 50'])]:box(d,xy,lines,'#ddf1e4',26)
  arrow(d,(320,225),(360,295));arrow(d,(320,505),(360,420));arrow(d,(760,295),(800,225));arrow(d,(760,420),(800,505))
 elif n==3:
  im,d=canvas('Tiga pertemuan Kongres Pemuda II','Urutan menurut Museum Sumpah Pemuda; panel memilih pertemuan utama.')
  for x,date,period in[(40,'27 Oktober 1928','Malam'),(405,'28 Oktober 1928','Pagi'),(770,'28 Oktober 1928','Sore')]:
   box(d,(x,220,x+310,490),[date,period],'#deecfa',25)
  arrow(d,(355,355),(395,355));arrow(d,(720,355),(760,355))
  d.text((65,565),'Pada pertemuan terakhir: Indonesia Raya diperdengarkan',font=ft(25),fill='#15334e')
  d.text((65,607),'dengan biola sebelum keputusan kongres dibacakan.',font=ft(25),fill='#15334e')
 elif n==4:
  im,d=canvas('Dua rencana kunjungan situs rekaan','50 peminat; maksimal 20 orang/sesi; biaya 2 kupon/sesi; anggaran 6.')
  box(d,(55,185,525,550),['Rencana A','2 sesi','Jalan samping ditutup'],'#deecfa',29)
  box(d,(595,185,1065,550),['Rencana B','3 sesi','Jalan samping terbuka'],'#ddf1e4',29)
  d.text((65,605),'Kebutuhan warga: jalan samping tetap dapat digunakan.',font=ft(25),fill='#15334e')
 elif n==5:
  im,d=canvas('Harga satu barang dari dua toko','Angka dalam kupon latihan. Mutu sama; satu barang, tanpa promo lain.')
  box(d,(55,180,525,555),['Toko A','Harga: 30','Potongan: 6','Ongkir: 5'],'#deecfa',30)
  box(d,(595,180,1065,555),['Toko B','Harga: 27','Potongan: 0','Ongkir: 1'],'#ddf1e4',30)
  d.text((65,610),'Bandingkan total pembayaran, bukan potongan saja.',font=ft(25),fill='#15334e')
 elif n==6:
  im,d=canvas('Sumber berbeda, jalur dapat tetap sama','Model satu periode; kapasitas dalam unit barang. Kebutuhan kota: 10.')
  box(d,(40,155,300,295),['P: kapasitas 6'],'#deecfa',25)
  box(d,(40,335,300,475),['Q: kapasitas 4'],'#deecfa',25)
  box(d,(430,260,675,400),['Jembatan J'],'#eee6fa',25)
  box(d,(840,260,1090,400),['Kota'],'#ddf1e4',30)
  arrow(d,(305,230),(425,310));arrow(d,(305,405),(425,355));arrow(d,(680,330),(835,330))
  box(d,(360,510,760,610),['R: 3, bila dipesan'],'#f6e6cf',26)
  arrow(d,(765,560),(965,410));d.text((785,565),'Jalur mandiri',font=ft(21),fill='#15334e')
 elif n==7:
  im,d=canvas('Grafik yang perlu dibaca dengan cermat','Dua periode setara: 12 dan 15 kunjungan. Sumbu vertikal dimulai dari 11.')
  x0,y0=190,570;scale=88
  d.line((x0,170,x0,y0,1000,y0),fill='#304b64',width=3)
  for v in range(11,16):
   y=y0-(v-11)*scale;d.line((x0,y,1000,y),fill='#cad5df',width=1);d.text((120,y-14),str(v),font=ft(24),fill='#15334e')
  for x,val,label in[(390,12,'Periode 1'),(720,15,'Periode 2')]:
   y=y0-(val-11)*scale;d.rectangle((x,y,x+145,y0),fill='#6291b7',outline='#304b64',width=3)
   d.text((x+45,y-40),str(val),font=ft(27,True),fill='#15334e');d.text((x-5,y0+15),label,font=ft(25),fill='#15334e')
  d.text((35,140),'Kunjungan',font=ft(23),fill='#15334e')
  d.text((235,635),'Awal sumbu 11 ditampilkan sengaja untuk latihan kritik grafik.',font=ft(21),fill='#304b64')
 else:
  im,d=canvas('Pembagian air pada kasus rekaan','Pasokan 20 unit; satu unit adalah ukuran model, bukan kebutuhan nyata universal.')
  box(d,(50,180,530,545),['Hulu','Kebutuhan dasar: 8','Tambahan diminta: 5'],'#deecfa',29)
  box(d,(590,180,1070,545),['Hilir','Kebutuhan dasar: 6','Tambahan diminta: 4'],'#ddf1e4',29)
  d.text((65,605),'Aturan: kebutuhan dasar kedua wilayah dipenuhi lebih dahulu.',font=ft(25),fill='#15334e')
 im.save(OUT/FILES[n][1])
def decorate(s,n,items):
 case,name=FILES[n];q=next(q for q in items if 'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}
