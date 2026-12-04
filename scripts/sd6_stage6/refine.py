"""Shorten selected new choices without changing their logic or source items."""
from pathlib import Path
import json
P=Path(__file__).resolve().parent;S='logika-dan-berpikir-kritis'
assert not(P/'EDITORIAL-FIXES.json').exists(),'Use bounded edits after recorded refinement.'
assert not any((P.parents[1]/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal'/S).glob('*/import-receipt.json'))
C={
1:[
'Arum dicatat; Beni tidak disetujui','belum; arah balik tidak dinyatakan','bertanda tangan, tetapi belum dicatat','wajib, belum bukti cukup persetujuan','tidak disetujui, status dicatat belum pasti',
'ada kotak di meja berisi merah','diizinkan; arah balik tidak diwajibkan','Q tidak berbintang','tidak; keberadaan anggota belum dijamin','berbintang tanpa kancing merah',
'P 32, Q 17','keduanya cocok dengan empat angka awal','Q terbantah pada kartu kelima, P masih cocok','gandakan 32 menjadi 64','nilai kartu kelima',
'semua batu berpasangan tanpa sisa','masing-masing 3 batu','menjelaskan struktur untuk setiap jumlah','satu batu tersisa, gabungan ganjil','contoh menduga, pasangan membuktikan pada model',
'didukung tiga ruang, D belum diperiksa','D hanya satu pintu keluar','empat ruang pada daftar tetap ini','E belum dicakup pemeriksaan lama','seluruh daftar berhingga dapat diperiksa habis',
'kartu hijau sobek','aturan atau catatan tidak konsisten','kartu merah itu tidak sobek','belum; utuh tidak otomatis diizinkan','izinkan hijau hanya bila utuh',
'P punya Ana, Q punya Dodi','salah; tidak ada anggota yang bersama','P tidak memenuhi, Bayu hanya biru','tambah anggota Q yang membawa merah','cari saksi merah pada setiap regu',
'bentuk sah, premis universal bermasalah','klaim semua prioritas tiba hari itu','periksa catatan kedatangan T','T tiba, klaim semua tetap terbantah','bedakan bentuk sah dan kebenaran premis'],
5:[
'hubungan tercatat, sebab belum pasti','suhu atau kondisi hari','arah sebab mana pun belum dipastikan','hari bersuhu sebanding','pola es dan kunjungan pada hari teramati',
'lipatan dan lapisan berubah bersama','samakan bahan/lapisan, bedakan lipatan','beban standar sebelum batas gagal','A unggul pada ketiga uji tersebut','menyembunyikan hasil yang kurang mendukung',
'pengalaman tugas pertama membantu tugas kedua','seimbangkan urutan X–Y dan Y–X','urutan, tugas, dan petunjuk yang dipakai','bukti menguat pada kondisi uji itu','kemampuan awal dapat memengaruhi waktu',
'A 3 cm, B 4 cm','A sudah lebih tinggi pada awal','belum; faktor lain belum disamakan','samakan bibit/cahaya, beda air, catat perubahan','menunjukkan variasi pada kondisi sama',
'empat baris hanya salinan satu hasil','lakukan uji tambahan yang benar-benar diamati','mobil, titik mulai, dan cara melepas','laporkan hasil sah dan variasinya','alat, langkah, kondisi dan ukuran hasil',
'nilai rendah bisa mendahului bantuan','nilai awal, waktu bantuan, perkembangan','kelompok sudah berbeda pada awal','telusuri tanpa mencabut bantuan diperlukan','bantuan pada nilai awal rendah, akibat belum diketahui',
'tipis–A 2 dan tipis–B 4','2 keping pada keduanya','4 keping','kertas dan lipatan berubah bersama','B unggul dua pada dua jenis yang diuji',
'kurangi pengaruh reputasi versi','label benar dari lima yang diuji','samakan jarak kedua tim','unggul satu label pada uji tersebut','memeriksa konsistensi pada uji yang dijelaskan'],
6:[
'bukti mendukung dipilih, kegagalan disembunyikan','5 berhasil, 3 masih kesulitan','langkah sulit dan kondisi tiga pembaca','tidak; lima berhasil tetap bukti','kriteria dan pencatatan semua uji sah',
'semua kembali ke satu unggahan asal','cek sumber pengelola dan masa berlaku','popularitas dianggap bukti cukup','tidak; suka bukan ukuran kebenaran','asal klaim, salinan, sumber pembanding',
'data sama, penekanan berbeda','8 tepat waktu, 2 terlambat dari 10','data pembanding yang sebanding','bagian dua dari total berbeda-beda','penyebab dua keterlambatan',
'Q, P, R','peringkat interaksi tidak memeriksa fakta','P dan Q seri 11 poin','urutan seri belum ditentukan','periksa sumber dan isi di luar skor',
'sampel dipilih khusus kejadian sobek','2 dari 100 penggunaan tercatat sobek','telusuri asal dan identitas kejadian','tiga video dijadikan kesan hampir semua sobek','revisi kesan, sebut batas sumber',
'32, berdasarkan hitungan terperiksa','terpengaruh angka awal tanpa bukti','hitung sebelum melihat perkiraan','telusuri selisih pada objek dan aturan','kesepakatan mungkin meniru tebakan sama',
'perbaiki atau pakai versi akurat teruji','usaha lama belum membuktikan syarat terpenuhi','arah benar dan dapat dibaca','uji hasil akhir sesudah perbaikan','pilihan berubah setelah ditemukan salah arah',
'Q','status penulis bukan isi alasan','samarkan nama, pakai kriteria sama','terima revisi setelah diperiksa','Q benar pada soal ini, belum semua soalnya'],
7:[
'usul terbatas diubah menjadi larangan total','uji durasi dan kebutuhan diskusi awal','rangkum usul lalu minta konfirmasi','uji kebutuhan pada durasi yang dicoba','coba terbatas dengan kriteria dan evaluasi',
'kesalahan lain belum membantah usul ini','uji keterbacaan dan kemudahan mengambil buku','tidak; usul tetap perlu diperiksa','revisi rancangan tanpa menyerang orang','tiga label tidak terbaca pada posisi uji',
'belum terbukti kurang bukan bukti lengkap','belum diketahui','periksa dua lagi atau batasi klaim enam','semua terbantah, enam hasil tetap','delapan kotak lengkap saat diperiksa',
'pilih Q sesuai bukti baru dan catat alasan','ubah pilihan karena arah P terbukti terbalik','tidak; nilai versi dan temuan tertentu','uji revisi dengan kriteria sama','hanya mengikuti mayoritas tanpa bukti',
'Q','syarat akses semua belum terpenuhi','P gagal akses semua, Q memenuhi','jalur yang bisa diakses semua anggota','bedakan preferensi dari syarat wajib',
'jelaskan arti adil dan tujuan kegiatan','jumlah sama belum menilai kecukupan','uji apakah semua anggota dapat bekerja','kecukupan untuk partisipasi setiap anggota','perjelas kriteria serta kebutuhan dahulu',
'belum; dua belum memahami','dua belum paham, langkah perlu diperbaiki','kriteria berhasil dan pengamatan jelas','dukung sesuai cakupan, tinjau perluasan','bukti dapat mengubah posisi kedua pihak',
'P','diskusi kurang dari 8 menit','revisi 12/8 kini memenuhi','dasar penilaian berubah tidak konsisten','P lolos; Q awal gagal, revisi 12/8 lolos'],
8:[
'waktu sesudah lebih rendah pada tiga uji','papan dan loket berubah bersama','bedakan papan, jaga loket/kondisi sebanding','7 dan 4 menit','catat hasil gabungan lalu uji peran papan',
'koreksi salinan B menjadi 7','20 cm','salinan salah masih dapat dipakai ulang','objek, data asli, koreksi, poster','catat waktu/kondisi pengamatan baru',
'periksa empat label tersisa pada B','klaim semua label benar perlu dikoreksi','menentukan batas klaim dan perbaikan','sebut hasil parsial dan bagian tersisa','klaim, bukti, celah, biaya pemeriksaan',
'prosedur, kondisi, dan arti lebih baik','ukuran yang dimaksud dapat berbeda','ukuran bahan menjadi faktor tambahan','tinjau metode, kondisi, dan variasi','metode dan seluruh hasil sah dengan batas',
'jujur tanpa membuka identitas tak perlu','ringkasan pilihan per kelas','konfirmasi lalu hitung sesuai satu jawaban','guru memeriksa dengan akses terbatas','cakupan dan kelas yang belum terwakili',
'belum terkonfirmasi untuk seluruh denah','telusuri D sampai tujuan sebenarnya','perbaiki D dan tinjau bagian terkait','empat jalur versi revisi sudah benar','membedakan bukti sebelum/sesudah revisi',
'rata-rata dianggap nilai setiap peserta','rata-rata 3; empat 1, satu 11 menit','telusuri hambatan peserta 11 menit','tidak; terbatas pada kondisi uji','uji tugas mencari sumber dengan ukuran waktu',
'perbaiki simbol, jaga manfaat, lalu uji','temuan, tafsir, batas, rekomendasi','makna simbol dipahami kelompok uji','laporkan hambatan dan revisi keputusan','cakupan uji, hasil, dan batas pemeriksaan']}
changes=[];pending=[]
for n,candidates in C.items():
 f=P/f'{S}-{n:02}.txt';lines=f.read_text().splitlines();offset=0
 for line_no,line in enumerate(lines):
  if not line.startswith('h|'):continue
  candidate=candidates[offset];offset+=1;parts=line.split('|');old=parts[2];wrong=parts[3:6];assert len({candidate,*wrong})==4
  if len(old)>max(map(len,wrong))and len(candidate)<=max(map(len,wrong)):
   record={'material':n,'hard_offset':offset,'before':old,'after':candidate}
   if len(candidate)>=min(map(len,wrong)):
    parts[2]=candidate;lines[line_no]='|'.join(parts);changes.append(record)
   else:pending.append((n,line_no,parts,candidate,record))
 assert offset==40;f.write_text('\n'.join(lines)+'\n')
# Some concise choices are natural; prevent the shorter option becoming a uniform cue.
for n,line_no,parts,candidate,record in pending[:60]:
 f=P/f'{S}-{n:02}.txt';lines=f.read_text().splitlines();parts[2]=candidate;lines[line_no]='|'.join(parts);f.write_text('\n'.join(lines)+'\n');changes.append(record)
(P/'EDITORIAL-FIXES.json').write_text(json.dumps({'date':'2026-11-25','initial_new_correct_strictly_longest':212,'changes':changes,'other_fixes':['Batas kedatangan hari paket diperjelas agar belum tiba sebelum tenggat tidak disamakan dengan terlambat.','Dua opsi pecahan setara dihindari pada hitungan responden: 8/14 menjadi satu-satunya pilihan nilai yang cocok.','Aturan ambilan merata pada dua soal dasar peluang dipertegas.']},ensure_ascii=False,indent=2)+'\n')
print('New choices shortened:',len(changes))
