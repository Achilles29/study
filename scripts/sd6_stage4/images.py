"""Original diagrams; their labels reproduce each question's declared inputs."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd5_stage12'))
from social_images import canvas,box,arrow,ft
HERE=Path(__file__).resolve().parent;OUT=HERE/'images';OUT.mkdir(exist_ok=True)
FILES={1:(1,'ketergantungan-tahap.png'),2:(3,'instruksi-pena.png'),3:(1,'blok-skor.png'),4:(2,'label-bentuk.png'),5:(1,'contoh-dan-uji.png'),6:(1,'catatan-dan-ringkasan.png'),7:(3,'catatan-lisensi.png'),8:(4,'versi-stok.png')}
def make(s,n):
 if n==1:
  im,d=canvas('Tahap persiapan paket kartu','Dua petugas tersedia. C menunggu keluaran A dan B; D menunggu C.')
  box(d,(45,185,330,325),['A: periksa kode','3 menit'],'#deecfa',27)
  box(d,(45,400,330,540),['B: siapkan kotak','2 menit'],'#ddf1e4',27)
  box(d,(455,290,740,455),['C: masukkan kartu','4 menit'],'#f6e6cf',26)
  box(d,(845,290,1080,455),['D: catat','1 menit'],'#e8e0f2',27)
  arrow(d,(335,255),(445,335));arrow(d,(335,465),(445,405));arrow(d,(750,370),(835,370))
 elif n==2:
  im,d=canvas('Kartu instruksi pena','Bidang cukup luas. Satu maju = dua petak; putaran tidak memindahkan pena.')
  box(d,(65,175,510,545),['Mulai: (0, 0)','Hadap: utara','Pena: menyentuh kertas'],'#deecfa',28)
  box(d,(610,175,1055,545),['Ulangi 4 kali','1. Maju 2 petak','2. Putar kanan 1/4 putaran'],'#ddf1e4',26)
  arrow(d,(520,355),(600,355));d.text((85,580),'Timur: x bertambah. Utara: y bertambah.',font=ft(25),fill='#15334e')
 elif n==3:
  im,d=canvas('Satu sentuhan bintang','Periksa memakai nilai terbaru, setelah blok penambahan selesai.')
  for y,t,c in[(155,['Skor awal = 4'],'#deecfa'),(290,['Tambah skor 2'],'#ddf1e4'),(425,['Jika skor >= 6: lampu menyala','Selain itu: lampu padam'],'#f6e6cf')]:box(d,(200,y,920,y+100),t,c,27)
  arrow(d,(560,260),(560,280));arrow(d,(560,395),(560,415))
 elif n==4:
  im,d=canvas('Tabel label awal kartu bentuk','L = lingkaran; S = segitiga; K = bentuk lain. Warna bukan penentu label.')
  for i,(ident,shape,color,label)in enumerate([('01','lingkaran','#5592c5','L'),('02','segitiga','#c16b65','S'),('03','persegi','#c16b65','K'),('04','segitiga','#5592c5','L')]):
   x=45+i*275;box(d,(x,175,x+250,555),[],'white',29)
   d.text((x+102,210),ident,font=ft(29,True),fill='#15334e');d.text((x+53,465),'Label: '+label,font=ft(29),fill='#15334e')
   if shape=='lingkaran':d.ellipse((x+70,290,x+180,400),fill=color)
   elif shape=='segitiga':d.polygon([(x+125,275),(x+60,405),(x+190,405)],fill=color)
   else:d.rectangle((x+70,290,x+180,400),fill=color)
 elif n==5:
  im,d=canvas('Latihan dan uji bentuk kartu','Label acuan berdasarkan bentuk. Warna pada uji ditukar dari pasangan latihan.')
  for x,title,colors in[(65,'Contoh latihan',['#c16b65','#5592c5']),(610,'Contoh uji',['#5592c5','#c16b65'])]:
   box(d,(x,175,x+445,555),[title,'','','','',''],'white',29)
   d.ellipse((x+75,290,x+175,390),fill=colors[0]);d.polygon([(x+320,285),(x+260,400),(x+380,400)],fill=colors[1])
   d.text((x+45,445),'Lingkaran',font=ft(25),fill='#15334e');d.text((x+255,445),'Segitiga',font=ft(25),fill='#15334e')
 elif n==6:
  im,d=canvas('Sumber dan ringkasan pinjaman Senin','Periksa setiap klaim ringkasan terhadap catatan, termasuk hitungan totalnya.')
  box(d,(65,175,510,555),['Catatan asli','A: 4 buku','B: 3 buku','C: 2 buku'],'#deecfa',30)
  box(d,(610,175,1055,555),['Ringkasan AI','Total: 10 buku','A paling banyak','C: 2 buku'],'#f6e6cf',29)
 elif n==7:
  im,d=canvas('Bahan ilustrasi untuk poster digital','Ilustrasi pada kasus berlisensi CC BY 4.0; tepinya dipotong oleh kelompok.')
  box(d,(55,170,520,565),['Bahan asal','Halaman pencipta','Tautan sumber','Lisensi CC BY 4.0'],'#deecfa',27)
  box(d,(610,170,1075,565),['Rencana penggunaan','Poster digital','Tepi ilustrasi dipotong','Periksa catatan kredit'],'#ddf1e4',26)
  arrow(d,(530,365),(600,365))
 else:
  im,d=canvas('Dua salinan dari stok versi 1','Mira menyimpan lebih dahulu; Joko masih memegang salinan lama.')
  box(d,(365,145,755,245),['Awal: 10 buku, versi 1'],'#deecfa',28)
  box(d,(65,345,510,560),['Mira: tambah 2','Simpan 12 sebagai versi 2'],'#ddf1e4',27)
  box(d,(610,345,1055,560),['Joko: buka versi 1','Hendak kurangi 1'],'#f6e6cf',28)
  arrow(d,(465,255),(285,335));arrow(d,(655,255),(825,335))
 d.text((35,635),'Ilustrasi dibuat untuk kasus; informasi dan aturan lengkap tersedia pada soal.',font=ft(21),fill='#304b64')
 im.save(OUT/FILES[n][1])
def decorate(s,n,items):
 case,name=FILES[n];q=next(q for q in items if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}
