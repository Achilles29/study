"""Original code-native schematic illustrations; inputs remain available in question text."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd5_stage12'))
from social_images import canvas,box,arrow,ft
HERE=Path(__file__).resolve().parent;OUT=HERE/'images';OUT.mkdir(exist_ok=True)
FILES={1:(1,'ketergantungan-tugas.png'),2:(1,'program-loop-dan-kondisi.png'),3:(1,'daftar-terurut.png'),4:(1,'jaringan-lokal-dan-luar.png'),5:(3,'hasil-uji-dua-label.png'),6:(4,'dua-jenis-kesalahan.png'),7:(6,'baki-dan-bibit.png'),8:(3,'anggaran-fitur-proyek.png')}
def make(s,n):
 if n==1:
  im,d=canvas('Ketergantungan persiapan pameran','Panah berarti tugas asal harus selesai sebelum tugas tujuan; durasi dalam menit.')
  pos={'A':(70,200,380,330),'B':(470,200,780,330),'C':(70,440,380,570),'D':(820,350,1080,480)}
  for a,b in[('A','B'),('B','D'),('C','D')]:
   aa=pos[a];bb=pos[b];arrow(d,(aa[2]+4,(aa[1]+aa[3])/2),(bb[0]-5,(bb[1]+bb[3])/2))
  for k,t in{'A':'Alas: 2','B':'Contoh: 3','C':'Judul: 2','D':'Foto: 1'}.items():box(d,pos[k],[k,t],'#deecfa',27)
  d.text((65,625),'Batas meja dan petugas mengikuti ketentuan pada setiap pertanyaan.',font=ft(23),fill='#304b64')
 elif n==2:
  im,d=canvas('Program simulasi dengan keadaan x','Setiap putaran memeriksa syarat sesudah penambahan, bukan sebelum.')
  box(d,(65,170,470,310),['Awal: x = 1'],'#ddf1e4',31)
  box(d,(65,390,470,535),['Ulangi 3 kali'],'#deecfa',31)
  box(d,(650,170,1060,540),['Di dalam loop:','x ditambah 2','Jika x > 4,','x dikurangi 1'],'#f6e6cf',30)
  arrow(d,(270,320),(270,380));arrow(d,(480,460),(640,350))
 elif n==3:
  im,d=canvas('Delapan nilai terurut untuk pencarian','Posisi dimulai dari 1. Tengah kiri dipakai jika bagian tersisa berjumlah genap.')
  for i,v in enumerate(range(2,17,2)):
   x=45+i*133;box(d,(x,260,x+115,410),[str(v)],'#deecfa',36);d.text((x+43,440),str(i+1),font=ft(25),fill='#304b64')
  d.text((70,540),'Hitung satu pemeriksaan setiap melihat satu anggota daftar.',font=ft(27),fill='#15334e')
 elif n==4:
  im,d=canvas('Jaringan lokal dan sambungan layanan luar','T, S, P tetap bekerja saat I putus. Dokumen D di S; E hanya di L.')
  box(d,(35,205,305,340),['Tablet T'],'#deecfa',29);box(d,(400,205,680,340),['Server S','D tersimpan'],'#ddf1e4',27)
  box(d,(400,470,680,605),['Printer P'],'#deecfa',29);box(d,(825,205,1095,340),['Layanan L','E tersimpan'],'#eee6fa',26)
  arrow(d,(315,270),(390,270));arrow(d,(540,350),(540,460))
  d.line((690,270,815,270),fill='#be5e49',width=5);d.line((735,242,775,298),fill='#be5e49',width=7);d.line((735,298,775,242),fill='#be5e49',width=7)
  d.text((705,355),'I putus',font=ft(24,True),fill='#9a4233');d.text((45,110),'Panah menunjukkan alur data cetak; sambungan luar ditandai putus.',font=ft(21),fill='#304b64')
 elif n==5:
  im,d=canvas('Hasil uji 12 rekaman baru','Baris = label rujukan yang diperiksa; kolom = prediksi model.')
  d.text((475,160),'Prediksi satu',font=ft(26,True),fill='#15334e');d.text((805,160),'Prediksi dua',font=ft(26,True),fill='#15334e')
  for y,label,a,b in[(225,'Rujukan satu','5','1'),(420,'Rujukan dua','2','4')]:
   d.text((55,y+60),label,font=ft(26,True),fill='#15334e');box(d,(440,y,700,y+145),[a],'#deecfa',40);box(d,(780,y,1040,y+145),[b],'#ddf1e4',40)
 elif n==6:
  im,d=canvas('Dua model dan dua jenis kesalahan','Beban latihan: alarm keliru 1; kelalaian 4. Bukan bobot universal.')
  box(d,(50,190,530,545),['Model A','Alarm keliru: 3','Kelalaian: 2'],'#deecfa',31)
  box(d,(590,190,1070,545),['Model B','Alarm keliru: 5','Kelalaian: 1'],'#ddf1e4',31)
  d.text((65,605),'Syarat tambahan, bila disebutkan, diperiksa sebelum memilih beban minimum.',font=ft(22),fill='#304b64')
 elif n==7:
  im,d=canvas('Ilustrasi baki dan bibit untuk latihan','Enam baki dengan tiga bibit pada tiap baki. Bukan foto kegiatan nyata.')
  for i in range(6):
   x=70+(i%3)*355;y=175+(i//3)*235;d.rounded_rectangle((x,y,x+280,y+165),16,fill='#eee0bf',outline='#8d7960',width=3)
   for k in range(3):
    xx=x+55+k*85;d.line((xx,y+125,xx,y+65),fill='#416b43',width=5);d.ellipse((xx-25,y+60,xx,y+80),fill='#70a372');d.ellipse((xx,y+42,xx+25,y+62),fill='#70a372')
  d.text((75,635),'Jumlah dan perbandingan target tetap perlu dihitung dari data.',font=ft(23),fill='#304b64')
 else:
  im,d=canvas('Rencana waktu prototipe rekaan','Anggaran awal: 8 kupon. Angka model, bukan estimasi waktu proyek nyata.')
  box(d,(45,165,535,555),['Wajib','Pencatatan: 4','Pembatasan akses: 2','Uji pemulihan: 1'],'#deecfa',29)
  box(d,(585,165,1075,555),['Tambahan pilihan','Petunjuk bantuan: 1','Animasi pembuka: 3'],'#ddf1e4',29)
  d.text((65,610),'Seluruh fitur wajib harus selesai sebelum memilih tambahan.',font=ft(25),fill='#304b64')
 im.save(OUT/FILES[n][1])
def decorate(s,n,items):
 case,name=FILES[n];q=next(q for q in items if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}
