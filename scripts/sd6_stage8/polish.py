"""Explicit prepublication fixes and readable numeric/unit spacing."""
from build import *
import re
assert not any(destination(SUBJECTS[0],n).joinpath('import-receipt.json').exists()for n in range(1,9))
assert not(HERE/'EDITORIAL-FIXES.json').exists()
fixes=[]
for p in HERE.glob('*.txt'):
 s=p.read_text();before=s
 s=s.replace('komposisi responden antarketua RTberubah','komposisi responden antar-RTberubah')
 s=s.replace('Banyak yang tidak memilih kedua kebutuhan itu ialah ....','Banyak yang tidak memilih air maupun transportasi ialah ....')
 s=s.replace('Jika pencatat salah salin satu pilihanBmenjadiA, koreksi menghasilkan ....','Ditemukan satu dari6pilihanAtercatat sebenarnya jawabanB. Koreksi menghasilkan ....')
 s=s.replace('Xberbiaya8kupon, waktu ke P5,Q10,R25menit. Ybiaya10, waktu ke P15,Q10,R10. Anggaran10dan syarat semua permukiman paling lama20menit.','Xberbiaya8kupon, waktu ke P8,Q12,R18menit. Ybiaya10, waktu ke P6,Q11,R15. Anggaran10dan syarat semua permukiman paling lama20menit. Di antara calon yang lolos, tujuan berikutnya biaya terendah.')
 s=s.replace('Wawancara Rmenjelaskan jalur Xterhalang bagi kebutuhan mereka; data ini sudah masuk ukuran waktu kasus.','Wawancara Rmenjelaskan jembatan memengaruhi perjalanan; kondisi ini sudah masuk ukuran waktu kasus.')
 s=s.replace('Pilihan yang lolos seluruh syarat ialah ....|Y|X|keduanya|tidak ada|XgagalR25>20. Ymemenuhi waktu tiappermukiman dan biaya10yang termasuk batas.','Pilihan sesuai syarat dan prioritas biaya ialah ....|X|Y|keduanya sama biaya|tidak ada|Keduanya memenuhi waktu serta anggaran, tetapi Xbiaya8lebih rendah daripada Y10. Waktu lebih cepat Ytidak mengubah prioritas biaya yang dinyatakan.')
 s=s.replace('perjalanan|bahwa','perjalanan|bahwa').replace('kapasitas25perjalanandanbolehduaperjalanan','kapasitas25perjalanan dan boleh dua perjalanan').replace('belummenjawab','belum menjawab')
 # Keep identity labels/currency intact but separate ordinary prose quantities and units.
 s=re.sub(r'(?<=[0-9])(?=[A-Za-z])',' ',s);s=re.sub(r'(?<=[A-Za-z])(?=[0-9])',' ',s)
 words='berbiaya|berpenduduk|berpendapat|berkapasitas|berbiaya|biaya|total|hasil|tetap|hanya|menjadi|memberi|butuh|mengambil|menyisakan|gagal|lolos|awal|akhir|baru|lama|saja|menerima|naik|turun|yang|sudah|mulai|di|lebih|berikut|tanpa|saat|semula|dengan|memerlukan|mengubah|mempunyai|tidak|pada|sebagai|sebelum|sesudah|teruji|mencakup|terbaca|menyimpan|kepadatan|dapat|memilih|ke|dan|pasti|selalu|langsung|masih|sebenarnya|tercatat|perlu|menjelaskan|menunjukkan|ditutup|ditambah|dipesan|ditanya|memasok|mampu|datang|keluar|berangkat|tiba|mendahului|hampir|ikut|memenuhi|diterima|terbukti|sumber|sisa|berubah|sedikitnya|lebih|berpenduduk'
 s=re.sub(r'\b([APQBRSWXYZMNCD])(?=(?:'+words+r')\b)',r'\1 ',s)
 s=s.replace('tiappermukiman','tiap permukiman').replace('tiapbagian','tiap bagian').replace('tiapjenis','tiap jenis').replace('tiaptahun','tiap tahun').replace('setiaprumah','setiap rumah').replace('perkilometer','per kilometer').replace('perkeluarga','per keluarga').replace('satujawaban','satu jawaban').replace('antar-RTberubah','antar-RT berubah')
 if s!=before:fixes.append({'file':p.name,'before_sha256':hashlib.sha256(before.encode()).hexdigest(),'after_sha256':hashlib.sha256(s.encode()).hexdigest()});p.write_text(s)
(HERE/'EDITORIAL-FIXES.json').write_text(json.dumps({'date':'2026-11-27','files':fixes,'findings':['Dasar budaya kelas5yang sudah seluruhnya dipakai pada kelas6dikeluarkan; kependudukan/budaya/data sosial ditulis penuh baru.','Dua rute sama-sama minimum5km dinyatakan dalam satu opsi benar, bukan memaksa satu rute unik.','Tidak memilih kedua diubah menjadi tidak memilih air maupun transportasi untuk menghindari tafsir bukan keduanya sekaligus.','Koreksi salah salin suara dijelaskan sebagai kesalahan yang telah ada pada rekap, bukan transaksi baru.','Kasus lokasi perpustakaan dibedakan data serta prioritasnya dari kasus balai; kini dua calon lolos, biaya menentukan pilihan.','Spasi angka, satuan dan kode kelompok dirapikan; riwayat dokumen, peristiwa serta unggahan dipisahkan.']},ensure_ascii=False,indent=2)+'\n')
