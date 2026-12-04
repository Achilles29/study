"""Final grammar edits before publication; keep a trace and refuse frozen packages."""
from build import *
assert not any(destination(SUBJECTS[0],n).joinpath('import-receipt.json').exists()for n in range(1,9))
fixes={
1:{4:'syarat wajib, tetapi belum cukup membuktikan persetujuan',6:'ada kotak di meja yang berisi kancing merah',20:'contoh memberi dugaan; pasangan membuktikannya pada model',22:'D hanya mempunyai satu pintu keluar',25:'semua anggota daftar terbatas dapat diperiksa',33:'P tidak memenuhi syarat; Bayu hanya membawa biru',35:'cari pembawa kartu merah pada setiap regu',36:'bentuknya sah, tetapi premis universalnya bermasalah'},
5:{4:'hari dengan suhu sebanding',5:'pola penjualan es dan kunjungan pada hari yang diamati',20:'menunjukkan variasi pada kondisi yang sama',29:'telusuri perkembangan tanpa mencabut bantuan yang diperlukan',35:'B unggul dua keping pada kedua jenis kertas'},
6:{3:'langkah yang sulit dan kondisi ketiga pembaca',5:'tetapkan kriteria dan catat semua uji yang sah',7:'cek sumber pengelola dan masa berlakunya',9:'tidak; jumlah suka bukan ukuran kebenaran',14:'dua dari total yang berbeda menghasilkan bagian berbeda',24:'tiga video dianggap mewakili hampir semua layang-layang',33:'arahnya benar dan petunjuknya dapat dibaca',40:'Q benar pada soal ini; jawaban lainnya belum dinilai'},
7:{5:'lakukan uji terbatas dengan kriteria dan evaluasi',13:'periksa dua kotak lagi atau batasi klaim pada enam kotak',23:'P gagal memenuhi syarat akses semua anggota; Q memenuhi',27:'jumlah yang sama belum tentu mencukupi kebutuhan',31:'belum; dua peserta belum memahami langkah utama',32:'dua peserta belum paham; langkahnya perlu diperbaiki',34:'dukung sesuai cakupan bukti dan tinjau sebelum memperluas',39:'dasar penilaian berubah secara tidak konsisten'},
8:{1:'waktu sesudah lebih rendah pada ketiga pengamatan',3:'bandingkan ada/tidaknya papan dengan loket dan kondisi sebanding',10:'catat waktu dan kondisi pengamatan baru',14:'sebutkan hasil sementara dan bagian yang belum diperiksa',20:'metode, semua hasil yang sah, dan batasnya',21:'laporkan dengan jujur tanpa membuka identitas yang tidak perlu',23:'konfirmasi duplikasi, lalu hitung satu jawaban per peserta',32:'rata-rata 3 menit; empat peserta 1 menit, satu peserta 11 menit',36:'perbaiki simbol, pertahankan manfaat, lalu uji kembali'}}
changes=[]
for n,edits in fixes.items():
 p=HERE/f'{SUBJECTS[0]}-{n:02}.txt';lines=p.read_text().splitlines();off=0
 for i,line in enumerate(lines):
  if line.startswith('h|'):
   off+=1
   if off in edits:
    parts=line.split('|');changes.append({'material':n,'hard_offset':off,'before':parts[2],'after':edits[off]});parts[2]=edits[off];assert len(set(parts[2:6]))==4;lines[i]='|'.join(parts)
 p.write_text('\n'.join(lines)+'\n')
(HERE/'GRAMMAR-FIXES.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
