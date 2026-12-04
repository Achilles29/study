"""Original input diagrams, with text transcriptions in each case."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd5_stage12'))
from social_images import canvas,box,arrow,ft
HERE=Path(__file__).resolve().parent;OUT=HERE/'images';OUT.mkdir(exist_ok=True)
FILES={1:(1,'alur-pencarian.png'),2:(1,'asal-jadwal.png'),3:(2,'status-empat-rak.png'),4:(2,'peran-folder.png'),5:(2,'alamat-dan-tautan.png'),6:(1,'draf-sumbu-terpotong.png'),7:(5,'informasi-video.png'),8:(3,'cabang-revisi.png')}
def make(s,n):
 if n==1:
  im,d=canvas('Alur pencarian kode buku','Kode terbaca benar dan permintaan sampai; kode belum ada pada daftar acuan.')
  for i,(title,lines,c)in enumerate([('Pemindai',['Kode terbaca'],'#deecfa'),('Aplikasi',['Kode dikirim'],'#ddf1e4'),('Layanan',['Cari di daftar'],'#f6e6cf'),('Layar',['Tampilkan hasil'],'#e8e0f2')]):
   x=35+i*275;box(d,(x,250,x+220,450),[title,*lines],c,24)
   if i<3:arrow(d,(x+225,350),(x+265,350))
  box(d,(290,505,835,585),['Permintaan tiba; kode belum terdaftar'],'white',25)
 elif n==2:
  im,d=canvas('Tiga sumber jadwal museum sekolah','Pertanyaan: Minggu setelah pembaruan Jumat. C menyalin B, bukan pemeriksaan baru.')
  box(d,(45,190,350,540),['A: pengelola','Jumat','Tutup Minggu ini'],'#ddf1e4',25)
  box(d,(415,190,720,540),['B: blog lama','Sebulan lalu','Biasanya buka'],'#deecfa',25)
  box(d,(790,190,1095,540),['C: unggahan','Sabtu','Menyalin B'],'#f6e6cf',25)
  arrow(d,(730,360),(780,360))
 elif n==3:
  im,d=canvas('Jumlah buku baru per rak','C sudah diperiksa; D belum diperiksa dan hanya diketahui batas 0 sampai 4.')
  for i,(name,value,state)in enumerate([('A','8','Diperiksa'),('B','5','Diperiksa'),('C','0','Diperiksa'),('D','?','Belum diperiksa')]):
   x=35+i*275;box(d,(x,190,x+250,555),[name,value,state],'#deecfa'if i<3 else'#f6e6cf',26)
 elif n==4:
  im,d=canvas('Peran pada folder proyek','Sinta memeriksa laporan; Bima memperbaiki diagram. Tidak perlu mengatur akses orang lain.')
  for i,lines in enumerate([['Pemilik','Lihat, ubah isi','Atur akses'],['Penyunting','Lihat, ubah isi'],['Pembaca','Lihat isi saja']]):
   x=35+i*365;box(d,(x,200,x+330,555),lines,['#e8e0f2','#ddf1e4','#deecfa'][i],27)
 elif n==5:
  im,d=canvas('Bandingkan tujuan tautan dengan alamat resmi','Alamat contoh untuk simulasi; bukan layanan nyata dan tidak perlu dibuka.')
  box(d,(50,170,1070,300),['Alamat resmi yang dikonfirmasi','katalog.sekolah.example'],'#ddf1e4',29)
  box(d,(50,365,1070,530),['Teks pesan: Katalog Sekolah','Tujuan: katalog.sekolah.example.hadiah.example'],'#f6e6cf',27)
 elif n==6:
  im,d=canvas('Draf grafik: dasar sumbu bukan nol','A = 12 buku, B = 14 buku. Draf ini menjadi bahan kritik pada soal.')
  x0,y0=230,550;d.line((x0,210,x0,y0,950,y0),fill='#15334e',width=4)
  for val in range(10,15):
   y=y0-(val-10)*75;d.line((x0-8,y,950,y),fill='#b8c5d2',width=2);d.text((170,y-14),str(val),font=ft(25),fill='#15334e')
  for x,val,name,c in[(380,12,'A','#5b91b7'),(700,14,'B','#8d70a5')]:
   y=y0-(val-10)*75;d.rectangle((x,y,x+120,y0-2),fill=c);d.text((x+42,y-38),str(val),font=ft(27,True),fill='#15334e');d.text((x+48,565),name,font=ft(27),fill='#15334e')
 elif n==7:
  im,d=canvas('Informasi penting pada video petunjuk','Sebagian pesan terdengar; sebagian hanya terlihat. Alternatif perlu menjaga maknanya.')
  box(d,(65,185,515,550),['Bunyi','Ucapan: tekan tombol biru','Bel: tanda selesai'],'#deecfa',25)
  box(d,(605,185,1055,550),['Gambar','Putar penutup dahulu','Tidak disebut dalam ucapan'],'#ddf1e4',25)
 else:
  im,d=canvas('Dua cabang revisi dari V1','Kedua perubahan diperlukan. V3 dibuat dari V1, belum memuat koreksi V2.')
  box(d,(365,145,755,255),['V1: draf dasar'],'#deecfa',29)
  box(d,(65,360,510,555),['V2 dari V1','Koreksi tanggal'],'#ddf1e4',28)
  box(d,(610,360,1055,555),['V3 dari V1','Label diperjelas'],'#f6e6cf',28)
  arrow(d,(460,265),(285,350));arrow(d,(660,265),(825,350))
 d.text((35,635),'Skema dibuat untuk kasus ini; aturan dan data lengkap juga tersedia dalam teks soal.',font=ft(21),fill='#304b64');im.save(OUT/FILES[n][1])
def decorate(s,n,items):
 c,name=FILES[n];q=next(q for q in items if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==c)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}
