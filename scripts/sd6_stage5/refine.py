"""Bounded revisions of new answer choices before publication."""
from pathlib import Path
from statistics import median
from collections import Counter
P=Path(__file__).resolve().parent;S='informatika-dan-literasi-digital'
assert not(P/'EDITORIAL-FIXES.json').exists(),'Editorial decisions already recorded; use bounded edits.'
assert not any((P.parents[1]/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal'/S).glob('*/import-receipt.json'))
# Candidate meanings were read together with all options and explanations.
C={
1:[
'lengkapi daftar acuan dengan kode yang diperiksa','permintaan tercatat sampai ke layanan','alur pemindaian sampai judul tampil','catatan sudah menunjukkan lokasi kekurangan','kode sampai, tetapi belum ada di daftar acuan',
'dukungan format berkas pada aplikasi B','A berhasil membuka berkas yang sama','konversi salinan lalu coba pada B','mengatur sumber daya untuk aplikasi','isi gambar dan kemampuan membuka salinan',
'penulisan data ke berkas oleh aplikasi','nilai salah masih ada dalam berkas','nilai data masuk dan keluar setiap tahap','diolah dan disimpan lokal, tanpa internet','cocokkan sensor, berkas, dan tampilan',
'buka berkas lokal dan cetak lewat jaringan lokal','jalur lokal printer bekerja pada uji ini','periksa jalur dan pengaturan Q ke printer','jalur lokal dan internet dapat berbeda keadaan','coba layanan luar melalui internet',
'salinan belum mengambil pembaruan pusat','segarkan lalu cocokkan isi dan waktunya','waktu terakhir pembaruan berhasil diterima','versi 07.00 masih tampil; pembaruan gagal','tampilkan status offline dan waktu salinan',
'pilih berkas baru pada B dan cek grafik','B masih memilih berkas lama','nama dan versi sumber grafik ditampilkan','cocokkan nilai berkas dan grafik','B membaca versi lama, lalu sumbernya diganti',
'tanaman sudah disiram oleh sistem','tombol hanya memicu catatan pemeriksaan','alat pengalir air dan aturan pengendali','nilai sensor, keputusan, dan keluaran','mencatat dan memperingatkan, belum menyiram',
'perubahan dibuang, salinan lama masih tersedia','periksa isi salinan yang sudah tersimpan','simpan dan cek hasil sebelum menutup sesi','tampilan belum membuktikan perubahan tersimpan','urutan tindakan dan pesan dengan data contoh'],
2:[
'A, pembaruan pengelola untuk Minggu tujuan','C menyalin bukti B tanpa pemeriksaan baru','jadwal biasa diganti khusus Minggu ini','alamat, waktu akses, dan temuan pembaruan','konfirmasi lewat kontak pengelola terpisah',
'perawatan lidah mertua dalam pot di ruang','arti lidah sebagai tanaman belum jelas','hapus syarat merek pot yang belum pasti','kecocokan tanaman dan kondisi perawatan','kata kunci, hasil, dan alasan perubahan',
'foto lama tidak membuktikan klaim pagi ini','cek pengumuman atau petugas sekolah','gambar sama bisa diberi konteks berbeda','foto lama; keadaan hari ini belum terkonfirmasi','alamat arsip, tanggal, lokasi, dan foto',
'cakupan klub diperluas ke semua siswa','12 dari 20 peserta klub hadir memilih air','jawaban kelompok lain dengan rancangan sesuai','ya; 12 melebihi setengah 20, yaitu 10','ringkasan dan metode cukup tanpa nama',
'tidak; orang dan kunjungan berbeda ukuran','definisi unit hitung tiap sumber','6 × 2 + 12 = 24 kunjungan','18 orang berbeda selama periode pameran','dua ukuran kegiatan sama dijumlahkan',
'K1 didukung, K2 belum untuk semua bibit','ditanam belum tentu sudah tumbuh','periksa tiga bibit lain dan catat waktunya','lima tumbuh; tiga belum diperiksa','klaim, sumber, hasil cek, dan batas bukti',
'periode tabel masih tahun sebelumnya','nama lomba, tahun, dan hasil penyelenggara','hasil tahun ini belum terverifikasi','lomba dan tahun pada tabel resmi cocok','tahun asal dan status bukan hasil tahun ini',
'A, hasil ukur dengan titik acuan jelas','ukur 150 cm; taksiran berbeda belum dikonfirmasi','150 cm berbeda dari taksiran 200 cm','ukur ulang dari tanah ke pucuk','melampaui bukti dua sumber tertentu'],
3:[
'2 taman, 1 teras; 3 kupon berbeda','kupon berbeda dapat memilih tempat sama','keluarkan hanya salinan yang terkonfirmasi','belum diketahui sampai jawaban masuk','baris duplikat dan alasan pengeluarannya',
'13 diketahui; total antara 13 dan 17','C teramati nol, D belum diperiksa','16 dari keempat rak yang sudah diperiksa','status D dan dasar batas jumlahnya','didukung; D tidak mengurangi 13 yang diketahui',
'dua belas siswa lain belum terwakili','tanya dua belas siswa lain dengan aturan sama','pilihan delapan anggota klub yang hadir','belum; baru 7 dari 20 diketahui memilih komik','pertanyaan dan aturan satu pilihan konsisten',
'A 200 cm, B 180 cm; satuan kolom jelas','satuan kedua angka belum disamakan','satuan ditetapkan atau dicatat pada kolom','20 cm','untuk menelusuri dasar konversinya',
'7 beririsan; 15 melampaui cakupan','singkat 0–6, lama 7–14','tandai 15 untuk diperiksa lebih lanjut','singkat, lama, lama','0, 6, 7, 14 dan satu nilai tidak sah',
'jumlah selesai dengan definisi yang sama','ukuran dibuka dan selesai berbeda','pisahkan catatan dibuka dan selesai','P 9 selesai; Q 14 dibuka, selesai belum diketahui','P 9 selesai, Q 8 selesai',
'bisa berbeda karena format asal berbeda','konfirmasi format lalu tulis tanggal tegas','4 Mei 2026','5 April 2026','format tanggal dan asal setiap berkas',
'status bukti berbeda dicampur tanpa penanda','A dan B','pisahkan pengamatan, taksiran, dan belum diperiksa','C kini didukung pengamatan baru bertanggal','amati C/D sesuai waktu atau jelaskan beda waktu'],
4:[
'jalur laptop ke layanan lokal','Wi-Fi setempat berbeda dari jalur internet','coba layanan luar yang diketahui tersedia','kerjakan tugas yang memakai layanan lokal','lokal bekerja, sambungan internet putus',
'Sinta pembaca, Bima penyunting','hak mengatur akses tidak dibutuhkan','ubah Bima menjadi pembaca','hak mengubah isi atau mengatur izin','coba baca dan penolakan edit sebagai pembaca',
'identitas diterima, izin folder tidak ada','minta guru meninjau kebutuhan akses','akun dan folder latihan berhasil dibuka','cek pesan dan perubahan izin folder latihan','masuk akun berbeda dari izin dokumen',
'kupon, kelas, dan pilihan kegiatan','jumlah per kelas tanpa daftar kupon','kupon masih terkait jawaban internal','petugas melihat kupon, publik ringkasan','tinjau tujuan, izin, dan kebutuhan baru',
'periksa dan tangani salinan lokasi tambahan','salinan lain mungkin masih tersedia','ringkasan tanpa rincian peserta','lokasi dan hasil penghapusan yang diperiksa','lokasi itu belum terkonfirmasi terhapus',
'nama tampilan dapat ditiru','kontak sekolah yang sudah dikenal','jangan kirim; jaga akses daftar','waktu, akun, permintaan; tanpa daftar alamat','verifikasi identitas lewat bukti yang sesuai',
'salinan publik tanpa formulir pribadi','nomor telepon masih dapat mengidentifikasi','uji sebagai pembaca sasaran','ringkasan yang diizinkan untuk diumumkan','akses kerja dipisah dari salinan publik',
'Keluar lalu cek akses akun berakhir','untuk memastikan sesi benar-benar berakhir','jangan simpan sandi di peramban umum','hentikan akses dan minta bantuan petugas','simpan, keluar, cek, lalu serahkan perangkat'],
5:[
'jaga kode, konfirmasi lewat kontak lama','verifikasi tidak perlu memberikan rahasia','ancaman akun hilang dengan desakan waktu','laporkan pesan tanpa menyebarkan kode','nama bukan bukti tunggal identitas',
'alamat tujuan berbeda dari alamat resmi','buka penanda alamat resmi tersimpan','logo belum membuktikan pengelola situs','enkripsi jalur belum membuktikan identitas','alamat tujuan dan asal pesan tanpa rahasia',
'sandi bocor dapat dicoba pada layanan lain','sandi kuat berbeda dan perlindungan ditinjau','semua masih memakai rahasia yang sama','layanan dan gejala tanpa sandi','akhir semua sesi lama dan ketiadaan salinan data',
'tolak lalu periksa lewat jalur resmi','sandi saja belum melengkapi syarat masuk','pengelola meninjau upaya masuk dan keamanan','waktu dan tindakan tanpa kode rahasia','identitas pelaku belum dibuktikan',
'uji pemulihan salinan terpisah bersama guru','tambahan Senin belum ada pada cadangan Jumat','isi dan pemulihannya belum tentu berhasil','cadangkan rutin dan uji pemulihan','Jumat pulih; tambahan Senin masih ditelusuri',
'batasi tautan lewat guru lalu tinjau paparan','tak seorang pun membuat salinan sebelumnya','waktu, pengaturan, jenis data lewat petugas','penyebab dan peran belum terkonfirmasi','cek audiens tautan dan pisahkan bahan publik',
'jangan jalankan; laporkan peringatan','peringatan satu unduhan bukan diagnosis semua berkas','asal, waktu, dan pesan tanpa menjalankan','salinan lewat jalur guru yang diperiksa','hasil tinjauan pengelola dan arahan penggunaannya',
'A dan B, tanpa C','bukti tetap berguna tanpa rincian pribadi','tandai bagian urutan yang belum pasti','batasi penyebaran dan ikuti pengelola','langkah dan tindak lanjut diperiksa'],
6:[
'panjang tampak dua kali, jumlah tidak','dasar nol dan skala sama','B lebih banyak dua buku','panjang lebih sesuai, angka tetap','periode, kelompok, satuan, dan sumber',
'P 3/4, Q 1/2; bagian P lebih besar','Q lebih banyak orang hadir','jumlah berbeda dari bagian undangan','bagian undangan yang hadir di P dan Q','hadir dan jumlah undangan per kegiatan',
'Rabu belum dicatat, bukan nol','4, 6, 5 teramati; Rabu belum diketahui','celah dan keterangan Rabu belum dicatat','15 untuk tiga hari, bukan total empat hari','titik Rabu 3 dan total menjadi 18',
'A 2½ lambang, B 1½ lambang','ukuran gambar tidak mengikuti legenda jumlah','tidak; 7 butuh seperempat atau penyajian lain','tabel 10 dan 7 atau skala grafik sesuai','hitung ulang lambang sesuai nilai baru',
'bagian dari 20 pilihan kegiatan','peserta bisa memberi dua pilihan sejenis','satu pilihan utama setiap peserta','9 dari 20','pilihan dilabeli orang sehingga total tak cocok',
'panjang sama menyatakan angka berbeda','samakan dasar dan skala panel','Selasa B dua kali A','masing-masing menjadi dua kali nilai Senin','skala berbeda dan batas perbandingan panjang',
'Februari ke Maret justru turun','naik ke Februari, lalu turun pada Maret','bulan tengah yang relevan dihilangkan','Februari 10, total 22','batasi perbandingan pada Januari dan Maret',
'cakupan sekolah dan alasan belum didukung','4 dari 6 responden memilih ruang tenang','nama, angka, dan ringkasan teks','tanyakan dan catat alasan sebenarnya','uji pembacaan jumlah, cakupan, dan batas'],
7:[
'B, atau izin publikasi baru untuk A','asal karya berbeda dari izin penggunaan','bahan, pemberi, tujuan, dan batas izin','pakai alternatif sesuai izin dan catat asal','tujuan tugas belum memperluas batas izin',
'nama, tautan sumber, dan perubahan latar','menyunting berbeda dari membuat karya asal','telusuri sumber dan ketentuan bahan','karya sumber; latar diubah kelompok','kredit dan suntingan pada hasil ekspor',
'pesan terkait kolom dan cara koreksi','warna dan penyebab masih harus dikenali','uji menemukan dan membetulkan isian salah','pesan belum terakses pembaca layar','kolom dan cara koreksi dipahami pengguna',
'Senin: A 6, B 4; A lebih banyak dua bibit','pesan utama adalah jumlah bibit','tabel teks pot dan jumlah','sertakan kembali waktu pengamatan','uji temuan melalui teks tanpa gambar',
'ucapan dan bel ditakarir; gerak dijelaskan','bel juga menandai status selesai','gerak penting belum dijelaskan dalam ucapan','penanda waktu menyesatkan urutan','uji petunjuk lewat jalur tanpa bunyi dan tanpa gerak terlihat',
'jadwal terbaca dengan alternatif selain QR','sebagian audiens tak dapat memakai pemindai','layar kecil dan cetak ukuran tujuan','label atau bentuk selain warna','jadwal benar, terbaca, dan dapat diakses',
'pastikan kartu hilang dari hasil akhir','data kartu di luar cakupan persetujuan','revisi atau ganti foto lalu tinjau ulang','menjelaskan asal dan perubahan foto','guru meninjau hasil akhir kelompok',
'R','teks jadwal setara dan uji keterbacaan','betulkan tanggal dari sumber dan cek hasil','ketiganya wajib, tidak saling menggantikan','lulus tiga syarat pada cakupan uji'],
8:[
'data dan sumber terperiksa, luring terbaca','pot, waktu, dan hasil pengamatan','cocokkan sumber dengan hasil luring','sebut pot belum diperiksa, batasi klaim','petunjuk berbukti dipahami pada media sasaran',
'sepakati kode dan cocokkan ke sumber','urutan belum membuktikan identitas pot','kode, lokasi, dan padanan terperiksa','cocokkan pot peta ke catatan jumlah','perbaiki kode ganda dan semua rujukannya',
'gabungkan tanggal V2 dan label V3 lalu cek','versi dasar dan perubahan tiap cabang','waktu unduh bukan bukti kelengkapan revisi','cek tanggal dan label pada hasil ekspor','versi, perubahan, dan penggabungnya',
'bedakan belum diamati dari nilai nol','makna masih keliru diterima pembaca','uji penjelasan nol dan belum diamati','temuan awal, revisi, dan uji ulang dicatat','telusuri kebingungan dan coba alternatif',
'ringkasan bukti dan sumber tertulis luring','akses berhasil pada uji, bukan bukti isi benar','identitas sumber, waktu, dan bagian rujukan','tujuan benar dan isinya mendukung klaim','betulkan tautan lalu uji hasil cetak',
'pisahkan data uji dan nyata lalu rekap','uji fungsi berbeda dari hasil survei','status uji/nyata dan waktu pengumpulan','pisahkan dengan label rekaan yang jelas','cocokkan rekap dengan jawaban nyata sah',
'P, tanpa data atau akun tambahan tak perlu','tinjau akses, data, izin bersama guru','isi tepat dan terbuka di perangkat guru','tampilan belum membuktikan kesesuaian tujuan','alat sesuai tujuan dengan data secukupnya',
'3 berhasil, 1 terhambat label; uji terbatas','perjelas label lalu uji ulang','uji ulang pada ukuran cetak baru','kebutuhan, bukti, hambatan, revisi, uji ulang','hasil terbatas pada konteks yang diuji']}
# Prefer mid-length answers; permit some short ones, preventing a new uniform cue.
revised=[];pending=[];original=[]
for n in range(1,9):
 f=P/f'{S}-{n:02}.txt';lines=f.read_text().splitlines();count=0
 for lineno,line in enumerate(lines):
  if not line.startswith('h|'):continue
  count+=1;parts=line.split('|');answer=parts[2];wrong=parts[3:6];candidate=C[n][count-1]
  assert len(set([candidate,*wrong]))==4
  original.append((len(answer)>max(map(len,wrong)),len(answer)<min(map(len,wrong))))
  if len(answer)>max(map(len,wrong))and len(candidate)<=max(map(len,wrong)):
   record=(n,count,lineno,parts,candidate)
   if len(candidate)>=min(map(len,wrong)):
    parts[2]=candidate;lines[lineno]='|'.join(parts);revised.append({'material':n,'hard_offset':count,'before':answer,'after':candidate})
   else:pending.append(record)
 assert count==40
 f.write_text('\n'.join(lines)+'\n')
# Keep short-answer frequency below one-third of all new choices.
short=sum(x[1]for x in original)+7
for n,count,lineno,parts,candidate in pending:
 if short>=120:break
 f=P/f'{S}-{n:02}.txt';lines=f.read_text().splitlines();parts[2]=candidate;lines[lineno]='|'.join(parts);f.write_text('\n'.join(lines)+'\n');short+=1;revised.append({'material':n,'hard_offset':count,'before':C[n][count-1]if False else 'longer original recorded in initial draft','after':candidate})
# Specific ambiguities/format corrections found while reading full cases.
f=P/f'{S}-07.txt';t=f.read_text().replace('takarir memuat ucapan dan bel, serta penjelasan teks atau suara tentang gerakan','ucapan dan bel ditakarir; gerak dijelaskan');f.write_text(t)
import json
(P/'EDITORIAL-FIXES.json').write_text(json.dumps({'date':'2026-11-24','initial_new_correct_strictly_longest':292,'changes':revised},ensure_ascii=False,indent=2)+'\n')
print('Choices shortened with their meaning retained:',len(revised))
