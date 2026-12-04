"""Record prepublication edits: keep distractors related to programming/project concepts."""
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent
FIXES={4:{
1:['mengulang rangkaian selama bendera masih terlihat','memastikan semua blok gerak hanya berjalan sekali sepanjang proyek','mengakhiri rangkaian ketika bendera tidak disentuh'],
3:['bergeser ke kanan','menjalankan ucapan dan gerak bersamaan','menunggu klik kedua sebelum mengucap Halo'],
7:['ditambah satu', 'diatur menjadi nol', 'dikurangi satu'],
15:['ubah semua angka sebelum menelusuri blok terkait','tambahkan pengulangan agar kesalahan tidak terlihat','lanjutkan dari hasil lama tanpa mencoba perubahan'],
17:['pemicu klik dengan gambar tombol tanpa tindakan','blok tanggapan dengan judul file saja','posisi tombol dengan nilai skor tanpa pemicu'],
21:['latar tempat tokoh bergerak','letak tokoh pada panggung','nilai langkah yang disimpan'],
23:['mengganti nama versi tanpa menyimpan isinya','menyimpan hanya hasil tampilan akhir','menimpa satu-satunya salinan sebelum perubahan dicoba'],
24:['jumlah semua tekanan tombol sejak proyek dibuat','nama tombol yang terakhir digambar','tindakan yang akan dipilih pada percobaan berikutnya'],
26:['urutan gerak latar','angka jarak pada tokoh A tanpa melihat pemiliknya','pemicu A saja tanpa memeriksa rangkaian B'],
27:['jalankan blok terakhir saja lalu anggap seluruh rangkaian sudah dicoba','ubah jarak gerak sebelum mencoba pemicu','atur ulang skor saja tanpa menjalankan pemicu'],
29:['hasil tampilan saja tanpa memperhatikan aturan','banyak blok tanpa menelusuri urutannya','rangkaian lain yang tujuannya belum disamakan'],
30:['menganggap lebih sedikit blok selalu memenuhi tujuan','mencocokkan judul saja karena ucapan masih tersedia','memakai hasil uji versi sebelum blok dihapus'],
38:['ubah warna tokoh pada setiap uji tanpa mengatur posisi','mulai tiap uji dari tempat yang tersisa','bandingkan hanya gambar akhir tanpa mencatat posisi awal'],
42:['tetap terlihat dengan ucapan terakhir','muncul kembali secara otomatis sebelum waktu tunggu selesai','berpindah ke posisi awal karena disembunyikan'],
44:['tetap memindahkan empat petak tanpa mengubah hadap', 'melakukan perpindahan dan putaran sekaligus pada kedua blok', 'hanya mengubah nama blok tanpa mengubah tindakan'],
48:['dua masukan yang sama-sama benar saja','masukan terakhir dari satu percobaan yang berhasil','hanya keadaan awal tanpa memicu pemeriksaan'],
52:['ubah nama A menjadi B tanpa membuat rangkaian B','salin gambar B tetapi biarkan tanpa rangkaian ucapan','tempel ucapan baru di bawah penghentian rangkaian A'],
54:['menganggap hasil satu uji sudah mencakup semua bagian','hanya membuka versi lama yang belum diperbaiki','mengganti semua blok yang belum pernah bermasalah'],
58:['angka skor akhir tanpa mencoba pemicu','ukuran gambar tombol tanpa melihat peristiwanya','nama file proyek tanpa melihat objek penerima'],
60:['bunyi yang lebih keras tanpa pesan visual','warna yang belum dijelaskan artinya','kedipan singkat tanpa keterangan hasil'],
},8:{
1:['daftar gambar dua akhir tanpa hubungan pilihan','susunan musik tiap adegan tanpa masukan pembaca','rancangan judul dan kredit tanpa alur cabang'],
2:['tampilan layar akhir saja tanpa aturan mencapainya','jumlah gambar buah tanpa cara menghitung nilai','pilihan musik tanpa perilaku permainan'],
3:['mencatat hasil uji seolah program sudah dibuat','menentukan semua adegan harus selalu tampil bersamaan','menghapus kebutuhan menuliskan hubungan antarkejadian'],
4:['mengulang adegan terakhir tanpa menyiapkan awal','langsung menampilkan hasil tanpa mulai bermain','mengakhiri permainan yang belum dimulai'],
5:['hasil akhir yang tidak dipengaruhi pembaca','perubahan judul tanpa perpindahan adegan','perintah mengatur ulang semua pilihan menjadi sama'],
6:['membaca labelnya tanpa melakukan klik','menghitung jumlah tombol pada gambar rancangan','mencocokkan warna tombol saja'],
8:['hanya siapa yang lebih dahulu menyimpan file','siapa membuat judul tanpa bagian lain','daftar anggota tanpa pembagian hasil pekerjaan'],
9:['melanjutkan keadaan kalah tanpa perubahan','menambah nilai pada hasil lama lalu memakai layar sama','mengganti judul percobaan tanpa menyiapkan keadaan'],
10:['semua pemain pasti selalu menang','pengujian perilaku tidak diperlukan lagi','semua masukan dianggap benar'],
11:['V2 pasti bebas kesalahan','V1 otomatis berubah mengikuti V2','hasil uji V1 langsung berlaku untuk V2'],
13:['gambar pintu tanpa tujuan cabang','judul akhir tanpa jalan untuk mencapainya','urutan kredit sebelum semua pilihan'],
14:['nama penguji saja tanpa tindakan yang dicoba','warna tombol saja tanpa respons yang terjadi','jumlah blok seluruh proyek tanpa langkah pemicu'],
15:['pemilik akun sebagai pembuat seluruh bahan','tokoh yang terlihat pada gambar sebagai pembuat nyata','anggota yang terakhir mengunggah sebagai pembuat tunggal'],
17:['membuktikan semua pilihan berikutnya pasti benar','menggantikan seluruh usaha mencoba lagi','menjamin pemain langsung mendapat nilai penuh'],
18:['seluruh daftar judul tanpa perilaku','dua gambar akhir yang belum terhubung masukan','banyak tokoh yang belum menerima perintah'],
19:['warna tampilan skor tanpa batas nilai','nama layar menang tanpa syarat pembukaannya','gambar target tanpa hubungan dengan skor'],
20:['hanya layar pembuka meski aturan bermain berubah','hasil uji lama tanpa mencoba versi baru','catatan nama pembuat meski kontribusinya tetap'],
21:['mengganti nama folder tanpa membuka cerita','memutar suara penutup tanpa memilih tombol','membuka daftar gambar tanpa menjalankan alur'],
22:['mengubah skor agar latar dianggap benar','mengganti nama gambar tanpa melihat perpindahan','menghapus kredit gambar tanpa menjalankan cerita'],
24:['diganti nama filenya agar dianggap karya sendiri','dipasang tanpa sumber jika ukurannya kecil','dianggap bebas pakai karena dapat diunduh'],
26:['file yang ukurannya terbesar pasti versi benar','gambar sampul terlihat tajam meski file belum dibuka','jumlah tokoh sama dengan rancangan meski proyek tidak tersedia'],
27:['menjamin semua pemain menyukai proyek','mengganti bukti uji dengan daftar rencana saja','menetapkan semua perubahan pasti memperbaiki hasil'],
28:['menganggap penguji tidak perlu membaca','menghapus semua petunjuk tanpa mencoba','mengulang petunjuk sama tanpa meninjau bagian sulit'],
29:['kapan musik pembuka selesai tanpa aturan ambil','di mana kredit pembuat ditempatkan saja','berapa kostum tersedia tanpa pemicu pengambilan'],
32:['hanya mengganti judul tombol Ulang','menghapus angka skor dari tampilan saja','memakai nilai nyawa dari permainan sebelumnya'],
34:['warna layar awal','nama tokoh utama','jumlah gambar kredit'],
35:['menjalankan pembuka sekali lagi untuk setiap klik tanpa batas','memakai hasil uji satu klik sebagai bukti klik berulang','mengubah label Mulai tanpa mengubah penerimaan klik'],
37:['semua gambar harus dibuat orang yang sama','dua bagian harus selalu disimpan terpisah agar tidak bertemu','nama file kedua bagian harus identik tanpa meninjau pesan'],
40:['judul yang sama dibaca berulang','warna file di folder saja','menu awal tanpa pernah menang atau kalah'],
41:['nama variabel terpanjang dipakai tanpa menelusuri perubahan','semua angka di layar dianggap sudah sama','gambar akhir diubah tanpa meninjau kondisi'],
42:['nama penguji saja','kesimpulan semua tombol salah','jumlah tombol tanpa jenis kesulitan'],
43:['ukuran kredit pembuat','jenis kabel layar','nama folder gambar'],
45:['ganti warna kolom alamat tanpa menghapus kewajiban mengisi','pindahkan kolom alamat ke layar akhir','minta alamat teman sebagai pengganti'],
47:['hapus semua penanda versi dan tanggal','pakai file terbesar tanpa melihat isinya','gabungkan semua hasil uji tanpa membedakan versi'],
49:['nama tokoh pada kredit saja','jumlah gambar pintu di folder saja','warna tombol yang tidak memicu pintu'],
51:['ganti nama adegan B tanpa mengubah tujuan tombol','hapus keterangan tombol tetapi pertahankan kode salah','ubah ukuran gambar tanpa mengubah kode'],
52:['tingkatkan target skor saja','ubah gambar layar kalah tanpa aturan','hapus teks nilai dari layar'],
55:['buat merah dan hijau lebih terang tanpa tanda lain','hapus seluruh hasil benar dan salah','andalkan pemain menebak arti warna'],
56:['tambah jeda suara tetapi tetap proses semua klik','perbesar tombol Kirim tanpa penanda keadaan','ganti label tombol saja'],
57:['ubah gambar bintang tanpa melihat nilai','hapus catatan perubahan dan biarkan petunjuk lama','ganti nama bintang saja'],
59:['ganti nama menu tanpa mengatur bunyi','tambahkan musik ketiga','hilangkan angka skor dari tampilan'],
}}
assert not any((HERE.parents[1]/'docs/kurikulum/kelas-05-sd/bank-soal/koding-dan-kecerdasan-artifisial').glob('*/import-receipt.json')),'Published packages frozen.'
records=[]
for n,fixes in FIXES.items():
 p=HERE/f'kka-{n:02}-dasar.txt';lines=p.read_text().splitlines();indices=[i for i,line in enumerate(lines)if line and not line.startswith(('#','@'))]
 for number,wrong in fixes.items():
  i=indices[number-1];parts=lines[i].split('|');before=parts[3:6];parts[3:6]=wrong
  assert len(set(parts[2:6]))==4
  lines[i]='|'.join(parts);records.append({'material':n,'number_in_base':number,'before':before,'after':wrong})
 p.write_text('\n'.join(lines)+'\n')
p=HERE/'kka-08.txt';s=p.read_text().replace('Awalnya Menu.','Awalnya Menu dengan skor 0.');p.write_text(s)
(HERE/'EDITORIAL-FIXES.json').write_text(json.dumps({'date':'2026-11-22','distractor_revisions':records,'other_fixes':['Dua dasar dengan salah ketik P ada diganti baru tanpa mengubah sumber.','Keadaan awal skor pada kasus Ulang dinyatakan eksplisit untuk soal perbandingan tanpa reset.','Kasus percabangan awal diganti stok dan antrean agar tidak mengulang soal dasar merah-bulat.','Karakter tak terlihat pada satu pengecoh dihapus.']},ensure_ascii=False,indent=2)+'\n')
print('Revised distractor sets:',len(records))
