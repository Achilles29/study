"""Explicit editorial revisions made before export, never run on frozen packages."""
from pathlib import Path
import re
HERE=Path(__file__).resolve().parent
PROMPTS={
1:'''Apa yang perlu terjadi pada gelas agar usul itu benar-benar mengurangi gelas terbuang?
Catatan apa yang paling membantu menguji asumsi penggunaan ulang?
Apakah belum adanya tempat cuci membuktikan gagasan itu pasti gagal?
Rencana tambahan mana yang menghubungkan penggunaan gelas dengan tujuan pengurangan sampah?
Bagaimana menilai potensi usul itu sesuai bukti yang tersedia?
Apa yang dapat disimpulkan tentang Q?
Syarat tambahan apa yang membuat alasan “Q tercatat, maka Q boleh dibawa” menjadi sah?
Contoh apa yang menunjukkan bahwa Q tercatat belum memastikan izin membawanya pulang?
Apa artinya jika R boleh dibawa pulang tetapi tidak tercatat?
Bagaimana memperbaiki simpulan tentang Q tanpa menambah asumsi?
Apa asumsi tersembunyi pada simpulan “dua meja itu pasti cukup”?
Temuan mana langsung melemahkan kecukupan tempat duduk itu?
Kursi layak ada 12, tetapi satu meja baru bebas setelah kunjungan selesai. Apakah kebutuhan waktu sudah terpenuhi?
Apa yang perlu diperiksa untuk melengkapi alasan tentang kecukupan kursi?
Apakah kegagalan rencana awal membuktikan kunjungan tidak mungkin dilakukan di mana pun?
Mengapa belum ada usul yang terbukti memenuhi tujuan lengkap?
Informasi apa yang masih dibutuhkan untuk menilai usul pagi?
Jika ruang siang ternyata juga tersedia, bagaimana dukungan bagi usul siang?
Mengapa alasan Tika dan Arga tidak harus bertentangan?
Catatan seperti apa yang memudahkan perbandingan kedua usul?
Bagian mana dari simpulan tentang tiga baki melampaui pengamatan?
Apa yang langsung didukung oleh pemeriksaan baki?
Temuan apa yang cukup membantah klaim awal ketiga baki tanpa kertas?
C kemudian diperiksa dan kosong pada waktu berbeda. Apa yang perlu diperhatikan sebelum menyimpulkan keadaan ketiganya pada satu saat?
Mengapa mengakui “C belum diketahui” memperkuat laporan?
Apa yang mengikuti aturan tentang Sita?
Apakah lencana Bima cukup untuk memastikan keanggotaannya di P?
Bagaimana hubungan alasan dan simpulan pada “Nara P, jadi Nara berlencana”?
Apa yang perlu ditinjau jika ditemukan anggota P tanpa lencana pada putaran itu?
Bagaimana menggambarkan kelompok P dan kelompok pemakai lencana sesuai aturan?
Premis mana yang digugurkan temuan kartu lingkaran itu?
Apakah lingkaran lain itu membuktikan R juga tidak bersudut?
Khusus dalam latihan penarikan, premis umum dianggap benar. Bagaimana kedudukan simpulan tentang R?
Bagaimana melaporkan hasil pemeriksaan tanpa menebak bentuk R?
Apa yang perlu diperiksa ketika menilai argumen seperti ini?
Apa yang sudah didukung alasan A?
Asumsi apa yang masih harus diuji sebelum menyebut A pasti memenuhi tujuan?
Temuan mana paling melemahkan kecukupan ruang A?
Usul B belum diuji sama sekali. Apakah kelemahan A membuktikan B memenuhi semua tujuan?
Bagaimana membandingkan usul dengan bukti yang lebih kuat?''',
2:'''Berapa prediksi nilai berikutnya menurut P dan Q, berturut-turut?
Mengapa awalan itu belum menentukan satu aturan saja?
Nilai berikutnya dikonfirmasi 12. Bagaimana kedudukan kedua aturan sekarang?
Jika secara tegas diminta memakai P, berapa nilai sesudah 8?
Bagaimana melaporkan hubungan dua aturan dengan awalan itu secara cermat?
Jumlah awal berapa yang menjadi kontra contoh?
Bagian mana dari klaim yang dibantah oleh kasus nol?
Bagaimana membatasi jumlah awal agar kasus nol tidak lagi menjadi penyangkal?
Mengapa mencoba 1, 2, 3 saja tidak menemukan masalah awal?
Mengapa menggandakan jumlah cacah positif membuatnya lebih besar?
Berapa panjang batas luar P dan Q, berturut-turut?
Apa yang dibuktikan perbandingan P dan Q tentang banyak ubin saja?
Berapa panjang batas luar R?
Pasangan mana membantah klaim “lebih banyak ubin selalu berarti batas luar lebih panjang”?
Selain banyak ubin, informasi apa yang dibutuhkan untuk menilai panjang batasnya?
Kartu mana perlu dibalik untuk memeriksa semua kemungkinan pelanggaran?
Mengapa N5 tidak wajib dibalik untuk mencari pelanggaran aturan itu?
R ternyata berangka 4 dan N2 ternyata biru. Apa hasil pemeriksaan keempat kartu?
Apa artinya bagi aturan jika N2 ternyata merah?
Aturan tambahan mana berbeda dari aturan awal?
Warna apa yang menempati posisi 18?
Apa warna pada posisi 20 dan 21, berturut-turut?
Dari pilihan posisi berikut, mana yang sudah membantah klaim “setiap posisi ganjil merah”?
Apakah ada tiga warna sama berturut-turut pada pola ini?
Jika dimulai dari biru pertama dalam unit yang sama, bagaimana urutan satu putaran?
Berapa jumlah titik pada tahap 5?
Berapa titik yang bertambah dari tahap 4 ke tahap 5?
Mengapa dugaan “jumlah selalu bertambah satu” tidak sesuai aturan?
Tahap 4 tercatat 9 titik. Pemeriksaan apa yang paling langsung menemukan kesalahannya?
Mengapa nilai tahap 5 dapat ditetapkan di sini, berbeda dari awalan tanpa aturan?
Mengapa jumlah dua bilangan ganjil genap?
Bagaimana kedudukan contoh 3+5=8 dibanding penjelasan dengan pasangan titik?
Jika yang digabung adalah ganjil dan genap, bagaimana sisanya dan jenis jumlahnya?
Contoh mana membantah klaim “jumlah dua bilangan selalu genap”?
Mengapa syarat “dua bilangan ganjil” penting dalam alasan pasangan titik?
Kartu mana diterima aturan baru tetapi tidak diterima aturan lama?
Mengapa kartu 6 dan 8 tidak dapat membedakan kedua aturan?
Apakah menguji hanya 6 dan 8 cukup untuk menyebut kedua aturan setara pada seluruh koleksi?
Kartu mana ditolak oleh kedua aturan?
Bagaimana memeriksa seluruh koleksi tanpa melewatkan hasil kedua aturan?''',
3:'''Berapa menu yang diizinkan?
Berapa menu yang memakai teh?
Ditambahkan syarat air hanya boleh dengan buah. Berapa menu yang masih sah?
Mengapa 3×3 belum menjadi jawaban akhir untuk aturan awal?
Bagaimana menyusun daftar yang kelengkapannya dapat diperiksa?
Berapa susunan yang memenuhi seluruh syarat?
Jika A ditetapkan pertama, berapa susunan sah yang tersisa?
A dan B kini juga harus berdampingan dalam urutan A–B. Berapa susunan sah?
Jika D ditetapkan terakhir, berapa susunan sah yang tersisa?
Mengapa menghitung setengah dari 24 lalu langsung menjawab 12 belum cukup?
Berapa pembagian peran yang sah?
Jika B tidak boleh menjadi ketua, berapa pembagian sah yang tersisa?
Berapa pembagian sah yang melibatkan D pada salah satu peran?
Jika ketua A sudah dipilih, pembagian lanjut apa yang mungkin?
Mengapa A-ketua/B-pencatat berbeda dari B-ketua/A-pencatat?
Berapa rute yang mungkin tanpa titik terlarang?
Berapa rute melewati titik (1,1)?
Jika titik (1,1) dilarang, berapa rute yang masih boleh?
Tanpa larangan titik, berapa rute wajib melewati (2,1)?
Tanpa larangan, berapa rute melewati (1,1) lalu (2,1)?
Berapa susunan manik tanpa larangan tambahan?
Jika dua merah tidak boleh berdampingan, berapa susunan yang mungkin?
Dua merah tidak boleh berdampingan dan posisi pertama harus merah. Berapa susunan sah?
Tanpa larangan berdampingan, berapa susunan memiliki warna berbeda pada kedua ujung?
Mengapa hitungan 4×3×2×1 terlalu besar untuk aturan awal?
Berapa pembagian kancing yang mungkin?
Jika B paling banyak dua kancing, berapa pembagian yang sah?
Tanpa syarat tambahan pada B, berapa pembagian membuat jumlah A sama dengan C?
Jika A sama dengan C dan B paling banyak dua, pembagian mana yang memenuhi?
Mengapa A3-B1-C1 berbeda dari A1-B3-C1?
Berapa jadwal yang diizinkan?
Jika R wajib mengisi siang, berapa jadwal yang mungkin?
Jika Q wajib mengisi salah satu sesi, berapa jadwal yang mungkin?
Jika P dan S tidak boleh sama-sama dipilih, berapa jadwal sah dari aturan awal?
Mengapa pasangan kegiatan tidak boleh sekadar dipertukarkan urutannya?
Berapa bilangan yang dapat dibentuk?
Berapa bilangan genap yang dapat dibentuk?
Berapa bilangan yang lebih dari 200?
Berapa bilangan memiliki jumlah ketiga digit tepat 3?
Khusus untuk kode tiga simbol, angka awal 0 kini dibolehkan. Berapa kode tanpa pengulangan yang mungkin?''',
4:'''Berapa rata-rata dan median, berturut-turut?
Ukuran apa yang sesuai bila pertanyaannya khusus meminta nilai posisi tengah?
Berapa rentang data itu?
Jika 18 dikoreksi menjadi 8, bagaimana rata-rata dan mediannya?
Apa yang ditunjukkan oleh perubahan satu nilai tinggi tersebut?
Berapa rata-rata hasil P dan Q, berturut-turut?
Berapa rentang hasil P dan Q, berturut-turut?
Mengapa rentang P sama dengan rentang awal?
Bagaimana rata-rata dan rentang Q dibanding data awal?
Mengapa hasil P dan Q tidak boleh disebut bukti perubahan peserta sebenarnya?
Berapa median keempat data?
Mengapa mengambil dua angka pertama dari daftar awal keliru untuk median?
Berapa rata-rata dan rentangnya?
Jika angka 8 diganti 12 dan yang lain tetap, bagaimana median berubah?
Apakah mengetahui median 5 dari empat data cukup untuk menentukan semua nilainya?
Apakah kesan B tiga kali A dari panjang pada Q sesuai dengan jumlah sebenarnya?
Berapa selisih jumlah B dan A?
Apa keuntungan memakai dasar nol dan skala sepadan pada kedua batang?
Mengapa label angka perlu dibaca bersama skala?
Bagaimana melaporkan perbedaan B dan A beserta masalah tampilan Q?
Berapa rata-rata P dan Q, berturut-turut?
Bagaimana membandingkan total dan rata-rata kedua kelompok secara tepat?
Berapa rata-rata gabungan seluruh 10 murid?
Mengapa (5+4)/2 tidak menjawab rata-rata gabungan di sini?
Informasi apa yang belum dapat ditetapkan dari total dan rata-rata itu?
Berapa peserta seluruhnya?
Berapa jumlah kunjungan seluruhnya?
Berapa median jumlah kunjungan?
Berapa rentang jumlah kunjungan?
Mengapa 0+1+2 bukan cara yang tepat untuk memperoleh total kunjungan?
Berapa median dan rata-ratanya, berturut-turut?
Bagaimana memperlakukan nilai 12 dalam laporan?
Pada berapa uji waktu paling lama 5 menit?
Apa masalah pernyataan “semua uji selesai sekitar median 5 dan tidak ada yang jauh”?
Ringkasan mana memenuhi permintaan guru tanpa menyembunyikan perbedaan data?
Berapa rata-rata dua hari yang angkanya diketahui?
Mengapa rata-rata seluruh tiga hari belum diketahui tepat?
Jika Rabu kemudian tercatat 3, berapa rata-rata tiga hari?
Jika Rabu ternyata 9, berapa rata-rata tiga hari?
Bagaimana menyampaikan rata-rata sementara tanpa menganggap hari yang hilang bernilai nol?''',
5:'''Dua faktor apa yang bercampur dengan perbedaan metode?
Bagaimana memperbaiki rancangan agar lebih sesuai dengan pertanyaan tentang metode?
Apakah data awal membuktikan A tidak bermanfaat?
Data apa membantu menilai perubahan kemampuan kedua kelompok?
Apa manfaat dan batas pembagian peserta dengan undian yang sah?
Mengapa lima uji P belum sepadan dengan lima benda Q?
Bagaimana merancang uji yang lebih sesuai dengan tujuan membandingkan beberapa benda?
Jika hasil P menurun pada pemakaian berikutnya, penjelasan apa perlu ditelaah?
Catatan apa yang memungkinkan setiap uji ditelusuri?
Mengapa hasil pada lima benda Q tidak otomatis membuktikan semua benda Q selalu sama?
Mengapa urutan waktu melemahkan dugaan bahwa label menyebabkan retak awal?
Arah hubungan apa yang patut dipertimbangkan dalam kasus ini?
Apa yang belum dapat dipastikan hanya dari catatan tersebut?
Perbandingan seperti apa yang berkaitan langsung dengan manfaat peringatan?
Simpulan mana sesuai urutan kejadian pada alat itu?
Mengapa metode cepat belum terbukti menjadi satu-satunya sebab?
Data apa paling membantu memeriksa penjelasan alternatif tentang kemampuan peserta?
Perbaikan rancangan seperti apa dapat dipertimbangkan bersama guru?
Jika kelompok lambat lebih rendah nilainya, apakah setiap anggotanya pasti belajar lebih sedikit?
Bagaimana melaporkan hasil kelompok yang memilih sendiri secara teliti?
Dua perbaikan apa yang terkait dengan penilaian kerapian?
Bagaimana membantu mengurangi pengaruh identitas kelompok pada penilai?
Mengapa kode karya saja belum menjamin penilaian adil?
Bukti apa membantu menilai kestabilan cara pemberian skor?
Simpulan mana tidak melebihi data penilaian awal?
Berapa penurunan kesalahan P dan Q?
Berapa selisih besar penurunan antara P dan Q pada data ini?
Mengapa seluruh penurunan P belum boleh dikaitkan hanya dengan pengingat?
Apakah data ini membuktikan pengingat tidak pernah berpengaruh pada keadaan apa pun?
Data apa membantu kajian lanjutan mengenai pengingat?
Penjelasan alternatif mana sesuai konteks pameran dan urutan tindakan petugas?
Mengapa hubungan jumlah kipas dan pengunjung belum membuktikan arah sebab yang diklaim?
Data apa relevan untuk menelaah dugaan bahwa kipas mendatangkan pengunjung?
Jika pengunjung sudah bertambah sebelum kipas tambahan dinyalakan, apa batas penjelasan kipas tersebut?
Bagaimana merangkum hubungan yang diamati tanpa melebihkan bukti sebab?
Pasangan uji mana menjaga bahan M tetap sama?
Berapa tambahan hasil lipat terhadap datar pada masing-masing bahan?
Apa hasil perbandingan bahan pada keadaan datar?
Mengapa selisih M datar 2 ke N lipat 7 tidak boleh disebut seluruhnya perbedaan lipatan saja?
Simpulan mana sesuai dengan satu rangkaian uji ini?''',
6:'''Simpulan mana didukung oleh jawaban yang terkumpul?
Mengapa menambah 10 salinan jawaban yang sama tidak memperbaiki cakupan?
Perbaikan apa langsung berkaitan dengan sasaran survei?
Apakah 10 anggota klub itu pasti memberi jawaban salah?
Judul sementara mana yang sesuai dengan siapa yang sudah menjawab?
Apa dua masalah utama dalam draf pertanyaan?
Bagaimana memperbaiki pertanyaan agar lebih netral?
Mengapa respons belum mencoba tidak boleh diubah menjadi tidak suka?
Uji coba seperti apa membantu menemukan masalah pertanyaan?
Penanya memuji setiap jawaban setuju di depan teman. Apa pengaruh yang perlu diperhatikan?
Apa kelemahan simpulan tentang kemampuan kedua regu?
Temuan mana langsung menyangkal kata semua Q lemah menurut tugas yang sama?
Bagaimana menilai murid yang belum diuji tanpa memakai cap regu?
Jika perbedaan pengalaman latihan ditemukan, bagaimana memperlakukannya dalam penilaian?
Bagaimana merangkum bukti yang terbatas itu secara tepat?
Apakah A pasti tetap terbanyak setelah semua menjawab?
Jika tiga dari enam kemudian memilih A dan tiga memilih B, berapa hasil akhirnya?
Apa yang sudah dapat disampaikan dari 14 jawaban awal?
Mengapa menganggap tidak menjawab sebagai pilihan B tidak tepat?
Bagaimana memperluas kesempatan menjawab dengan tetap menjaga pilihan responden?
Pengalaman siapa yang berisiko terlewat dalam survei taman?
Mengapa menambah banyak responden hanya pada tempat dan jam sama belum tentu cukup?
Bagaimana memperbaiki jangkauan survei sesuai tujuannya?
Bagaimana menilai judul “akses mudah bagi semua murid” dari data itu?
Sikap apa yang menjaga kesempatan responden saat survei diperbaiki?
Berapa bagian murid A dalam sasaran dan dalam sampel, berturut-turut?
Apa yang perlu diwaspadai jika jawaban sampel langsung dijumlah tanpa menjelaskan komposisinya?
Untuk sampel 10 orang dengan bagian kelas sesuai sasaran, alokasi mana yang cocok?
Apakah alokasi 6 dan 4 menjamin pilihan sampel persis sama dengan pilihan seluruh 20 murid?
Informasi apa yang perlu disertakan agar pembaca dapat menilai hasil survei?
Apa masalah penggabungan jawaban lembar P dan Q?
Apa yang perlu dilakukan sebelum membandingkan atau merangkum kedua lembar?
Satu murid membuka tiga buku tetapi menyelesaikan satu. Bagaimana ia dapat menjawab P dan Q tanpa bertentangan?
Mengapa pertanyaan “tidak pernah lupa tidak membaca” juga bermasalah?
Bagaimana menguji pemahaman pembaca terhadap pertanyaan yang telah direvisi?
Apa yang belum didukung oleh lima kutipan positif itu?
Bagaimana membuat ringkasan yang lebih dapat diperiksa?
Mengapa kutipan positif tidak otomatis menjadi tidak sah?
Aturan kategori diubah setelah melihat hasil agar lebih banyak dianggap puas. Apa yang perlu ditinjau?
Bagaimana melaporkan keadaan bukti sebelum ringkasan lengkap selesai?'''
}
for n,s in PROMPTS.items():
 p=HERE/f'logic-{n:02}.txt';lines=p.read_text().splitlines();prompts=s.splitlines();assert len(prompts)==40
 j=0
 for i,line in enumerate(lines):
  if line and not line.startswith(('@','#')):
   parts=line.split('|');parts[1]=prompts[j];j+=1;lines[i]='|'.join(parts)
 text='\n'.join(lines)+'\n'
 if n in[4,5,6]:
  text=re.sub(r'(?<=[A-Za-z])(?=\d)|(?<=\d)(?=[A-Za-z])',' ',text)
 p.write_text(text)
