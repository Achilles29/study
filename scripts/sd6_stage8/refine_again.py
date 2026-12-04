from build import *
assert not any(destination(SUBJECTS[0],n).joinpath('import-receipt.json').exists()for n in range(1,9))
assert not(HERE/'SECOND-CHOICE-REVIEW.json').exists()
F={'01':{18:'kelayakan ruas saat hujan',20:'dua wilayah punya kedua ciri',27:'makna mengikuti legenda tiaptema',28:'berpasir;penduduk≤1.000',40:'satu warna mencakup rentang'},'02-dasar':{16:'kepadatan merangkum rata-rata',19:'semua pengunjung menetap di dekatnya',27:'arus perjalanan berubah menurut waktu',30:'sesuai bukti dan konteks',49:'belum;cek kapasitas dan kebutuhan',52:'kelompok dengan hambatan waktu',56:'rasio turun jika definisi tetap',60:'nilai kedua kebutuhan dan kapasitas'},'02':{6:'kebutuhan ruang kelas tepat',30:'akses dan kapasitas nyata',46:'kelompok beda waktu terlewat'},'03':{14:'tujuan serta batas catatan pembuat',27:'tanggal hari selesai',35:'pisahkan sumber dan tafsir',41:'dibuat:belum tahu;ditemukan1975'},'04-dasar':{3:'penyesuaian praktik oleh pelaku',14:'tinjauan penjelasan oleh pelaku',16:'situs dan dampak bagi warga',17:'kemampuan generasi penerus',21:'catat alasan serta dampak',49:'belum menguji praktik simpul',50:'tinjauan yang dapat diakses',51:'usul, belum kesepakatan'},'04':{8:'bahas izin promosi baru',22:'kondisi situs dan warga',34:'belajar bentuk tiruan',39:'bahan berubah,unsur lain berlanjut',41:'uji fungsi dan perbaikan',47:'perbaiki akses kelompok terhalang',48:'hasil uji,akses dan rencana lanjut'},'05':{18:'perubahan harga dan pasokan teramati',23:'isi dan mutu setara',30:'tidak;stok bukan kas masuk',35:'belum;saldo kini20',36:'catat arus uang latihan',44:'peran pertukaran saling melengkapi',46:'semua produsen pasti lebih untung'},'06':{18:'variasi waktu dan kondisi rute',34:'defisit2,perlu peninjauan'},'07-dasar':{19:'tanyakan secara hormat',21:'irisan sudah dihitung',22:'pendapat dapat berubah',23:'hasil menyimpang dari sumber',43:'tebakan menjadi data',45:'pilihan dapat memaksa',47:'A tetap menang,terburuk7lawan5'},'07':{17:'belum;individu tak dilacak',18:'jelaskan bobot dan cakupan',24:'ukuran kebutuhan dan prioritas berbeda',30:'hasil dan hambatan layanan',46:'rekap agregat dan metode'},'08':{9:'belum;cakupan berbeda',15:'cakupan toko belum jelas',22:'bahas alasan dengan pihak terdampak',27:'akses dan asal karya juga syarat',28:'cukup bila terjadwal',46:'jam dan faktor lain sama'}}
import re
changes=[]
for suf,edits in F.items():
 p=HERE/f'{SUBJECTS[0]}-{suf}.txt';ls=p.read_text().splitlines()
 for n,a in edits.items():
  z=ls[n-1].split('|');assert len(z)==7
  a=re.sub(r'(?<=\d)(?=[A-Za-z])',' ',a);a=re.sub(r'(?<=[A-Za-z])(?=\d)',' ',a);a=re.sub(r'([,:;])(?=[A-Za-z])',r'\1 ',a);a=a.replace('tiaptema','tiap tema')
  changes.append({'file':p.name,'line':n,'before':z[2],'after':a});z[2]=a;assert len(set(z[2:6]))==4;ls[n-1]='|'.join(z)
 p.write_text('\n'.join(ls)+'\n')
(HERE/'SECOND-CHOICE-REVIEW.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('Further choices',len(changes))
