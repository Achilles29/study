"""Hand-written alternatives to repetitive fill-in stems in new foundations."""
from pathlib import Path
HERE=Path(__file__).resolve().parent
# Replace the terminal sentence with a context-specific question; retain the preceding facts.
QUESTIONS={2:'''Bagian mana yang diulang utuh?
Berapa bilangan berikutnya sesudah 3, 7, 11?
Bukti apa yang cukup untuk menyangkal dugaan itu?
Apa yang sudah dapat dinyatakan dari kecocokan empat contoh?
Bagaimana menilai kartu bertitik yang tidak diberi cap?
Apa tindakan keempat?
Berapa kancing pada tahap berikutnya?
Apa yang perlu dicari untuk membantah klaim itu?
Kapan perbaikan klaim menjadi sebagian bunga merah dapat sesuai bukti?
Bagaimana memeriksa apakah satu langkah mengikuti aturan tambah 3?
Pasangan mana membantah dugaan itu?
Bagaimana memperlakukan kartu tanpa bintang menurut informasi yang tersedia?
Huruf apa yang muncul berikutnya?
Kartu mana membantah klaim semua kartu merah kecil?
Kasus seperti apa yang membantu membedakan dua penjelasan tersebut?
Apa yang dapat digugurkan oleh satu pengecualian yang sah?
Apakah pita tepat 5 cm memenuhi batas?
Mengapa legenda simbol dibutuhkan untuk mengikuti pola?
Bagaimana menyebut dugaan lanjutan 13 tanpa menganggapnya satu-satunya aturan?
Apakah buku rusak pada rak B membantah klaim yang dibatasi rak A?
Bagaimana menilai kartu segitiga bernomor 2 menurut aturan itu?
Berapa banyak balok pada tiga tahap pertama?
Contoh mana yang membantah klaim tersebut?
Apa yang perlu dilakukan pada pengujian contoh lama jika definisi kelompok diubah?
Bagaimana urutan dua putaran A–A–B?
Mengapa usulan pola masih disebut dugaan?
Informasi apa diperlukan untuk menentukan apakah sebuah contoh melanggar aturan?
Bagaimana empat perpindahan pertama menurut pola itu?
Apa yang ditunjukkan oleh satu contoh yang cocok?
Apa yang perlu diperjelas sebelum membandingkan dua klaim tersebut?
Dari 15, 25, dan 35, mana yang membantah dugaan itu?
Bagaimana empat nilai awal kedua aturan?
Kartu mana yang terpilih?
Contoh mana membantah klaim itu?
Huruf apa berada pada posisi 10?
Contoh mana dapat membedakan model P dan Q?
Apakah kotak berlabel tetapi terbuka membantah aturan?
Bagaimana memperbaiki nilai sesudah 8 jika aturan tetap?
Apa yang dapat disimpulkan tentang empat benda dalam daftar?
Nomor mana langsung membedakan P dan Q?
Berapa bilangan berikutnya?
Apa persamaan dan perbedaan hasil P dan Q?
Pasangan buku seperti apa yang paling langsung membantah klaim itu?
Apa yang paling membantu selanjutnya?
Apakah kartu berbeda di luar meja menjadi penyangkal dalam cakupan aturan itu?
Dari 4, 7, 8, dan 10, mana yang diterima?
Apa yang masih dibutuhkan untuk menyimpulkan seseorang P hanya dari tanda?
Apa bentuk pada posisi 7 dan 8, berturut-turut?
Bagaimana melengkapi pengujian seluruh baki?
Bagaimana kedudukan benda bernilai 6 pada aturan baru?
Aturan mana yang paling langsung disangkal oleh contoh P?
Berapa empat nilai pertama mulai dari 2?
Apa yang perlu diperjelas sebelum menilai dukungan untuk kedua klaim?
Klaim apa yang didukung oleh pemeriksaan lengkap tersebut?
Apa langkah yang tepat setelah menemukan satu kontra contoh?
Apa yang perlu disamakan sebelum membandingkan hasil pola tindakan itu?
Mengapa 2+3=5 merupakan penyangkal klaim itu?
Bagian petunjuk mana membuat pola tidak berakhir B?
Apakah kartu yang memuat bintang dan bulan diterima?
Apa yang perlu dicatat agar perubahan aturan dapat ditelusuri?''',
3:'''Berapa jenis paket yang dapat dibuat?
Bagaimana mencatat semua pasangan warna dan bentuk tanpa terlewat?
Apa saja urutan tampil kedua tokoh?
Berapa pilihan penjaga meja?
Menu mana yang belum tercatat?
Apakah A–B dan B–A dihitung sebagai pasangan berbeda?
Berapa kode yang mungkin?
Berapa pilihan jika hanya satu kartu dipilih?
Berapa lencana berbeda yang dapat dibuat?
Bagaimana memperbaiki hitungan pasangan A–C yang tertulis dua kali?
Berapa pilihan untuk buku paling kiri?
Berapa rute melalui Q yang mungkin?
Berapa pilihan stiker yang diizinkan?
Apa yang harus dijelaskan sebelum menghitung pilihan ketua dan wakil?
Berapa pasangan pakaian boneka yang mungkin?
Berapa pilihan tunggal yang masih diizinkan?
Susunan mana yang diizinkan?
Apa kegunaan diagram cabang untuk mencatat pilihan bertahap?
Berapa jabat tangan yang terjadi?
Berapa pilihan simbol untuk kartu latihan itu?
Dari 1, 2, 3, dan 4, bilangan mana yang sah?
Berapa rute yang ditunjukkan?
Apakah banyak pilihan berubah ketika urutan daftar menjadi C, A, B?
Berapa penempatan bola yang mungkin?
Mengapa perlu dijelaskan bahwa pilihan dibedakan menurut judul, bukan salinan fisik?
Berapa susunan warna pada dua tempat itu?
Apa arti batas tepat satu kegiatan?
Apa yang perlu dicocokkan untuk memeriksa hitung ganda pada dua daftar pasangan?
Bagaimana memperhitungkan larangan pasangan roti dan minuman?
Bagaimana membuat kelengkapan daftar dapat diperiksa, bukan sekadar terlihat banyak?
Berapa pasangan dua anak yang berbeda?
Berapa pembagian peran ketua dan wakil yang mungkin?
Berapa kode tanpa pengulangan yang mungkin?
Berapa kode dua tempat jika pengulangan dibolehkan?
Berapa susunan dengan A pertama dan B terakhir?
Berapa menu yang sah setelah satu pasangan dilarang?
Bagaimana daftar AB, AC, BA, BC, CA, CB menghitung pasangan yang sama?
Berapa cara mengisi dua tempat kosong dengan C dan D?
Berapa gabungan jalur S–T–U yang mungkin?
Berapa penempatan menurut jumlah bola pada tiap kotak?
Berapa penempatan kedua bola berbeda itu?
Berapa susunan tiga buku seluruhnya?
Berapa gabungan tersisa setelah merah-segitiga dilarang?
Bilangan mana yang lebih dari 20?
Berapa calon yang masih bersedia menjadi ketua?
Berapa susunan dua tempat dengan warna berlainan?
Berapa menu minuman dan buah yang sah?
Berapa kartu yang masih dapat dipilih?
Berapa kode memuat setidaknya satu bintang?
Berapa pasangan yang masih diizinkan?
Berapa susunan menempatkan C di salah satu ujung?
Berapa susunan dengan angka 2 pada tempat pertama?
Apa akibat menambahkan QP pada daftar pasangan tanpa urutan?
Bagaimana mengelompokkan daftar susunan empat kartu agar lengkap dapat diperiksa?
Apakah dua rute dengan lintasan awal berbeda tetap berbeda jika bagian akhirnya sama?
Berapa susunan yang memuat tepat satu A?
Berapa pembagian bola yang memberi kedua kotak setidaknya satu?
Berapa menu yang sah menurut batas pasangan tiap roti?
Berapa calon wakil yang memenuhi ketersediaan hari tugas?
Kapan perkalian sederhana atas banyak pilihan tiap tahap perlu ditinjau?'''}
# Full replacement stems for entries with no separable background sentence or embedded final facts.
FULL={
(2,5):'Aturan “jika kartu bertitik, beri cap” berlaku. Bagaimana menilai kartu bertitik yang tidak diberi cap?',
(2,8):'Klaimnya “setiap kotak besar berlabel”. Apa yang perlu dicari untuk membantahnya?',
(2,9):'Ditemukan bunga putih, sehingga klaim “semua bunga merah” diperbaiki menjadi “sebagian bunga merah”. Kapan perbaikan itu dapat sesuai bukti?',
(2,10):'Bilangan 5, 8, 11, 14 mengikuti aturan tambah 3. Bagaimana memeriksa apakah satu langkahnya sesuai?',
(2,14):'P kecil-merah, Q besar-merah, R besar-biru. Kartu mana membantah klaim “semua kartu merah kecil”?',
(2,16):'Ada satu pengecualian yang sah terhadap klaim semua dalam cakupan yang sama. Apa yang dapat digugurkannya?',
(2,17):'Aturan panjang pita paling sedikit 5 cm. Apakah pita tepat 5 cm memenuhi batas?',
(2,18):'Mengapa legenda yang menjelaskan arti simbol membantu orang mengikuti pola berulang?',
(2,20):'Klaimnya “setiap buku pada rak A utuh”. Apakah buku rusak pada rak B membantahnya?',
(2,21):'Aturan permainan menyebut semua segitiga diberi nomor. Bagaimana menilai kartu segitiga bernomor 2?',
(2,22):'Mulai dari dua balok, setiap tahap menambah satu balok. Berapa banyak balok pada tiga tahap pertama?',
(2,23):'Klaimnya “tidak satu pun kartu biru mempunyai lubang”. Contoh mana yang membantahnya?',
(2,24):'Apa yang perlu dilakukan pada pengujian contoh lama jika definisi kelompok diubah?',
(2,25):'Unit A–A–B diulang utuh tanpa perubahan. Bagaimana urutan dua putarannya?',
(2,26):'Mengapa usulan aturan pola yang diperoleh dari beberapa pengamatan masih disebut dugaan?',
(2,27):'Informasi apa diperlukan untuk menentukan apakah sebuah contoh melanggar aturan?',
(2,29):'Apa yang ditunjukkan oleh satu contoh yang cocok dengan aturan?',
(2,34):'Klaimnya “setiap peserta yang memakai topi anggota regu A”. Contoh mana membantahnya?',
(2,35):'Unit [A; B; B; C] diulang utuh tiga kali. Huruf apa pada posisi 10?',
(2,37):'Aturan menyebut setiap kotak tertutup berlabel. Apakah temuan kotak berlabel tetapi terbuka membantahnya?',
(2,41):'Bilangan 2, 4, 8, 16 mengikuti aturan gandakan. Berapa bilangan berikutnya?',
(2,43):'Klaimnya “makin panjang nama buku selalu makin tebal bukunya”. Pasangan seperti apa yang paling langsung membantahnya?',
(2,45):'Aturan hanya berlaku pada kartu di meja ini. Apakah kartu berbeda di luar meja menjadi penyangkal dalam cakupan itu?',
(2,46):'Aturan menerima angka genap yang kurang dari 9. Dari 4, 7, 8, dan 10, mana yang diterima?',
(2,48):'Pola lingkaran–persegi–persegi diulang utuh. Apa bentuk pada posisi 7 dan 8, berturut-turut?',
(2,50):'Aturan lama kecil berarti kurang dari 6, aturan baru paling banyak 6. Bagaimana kedudukan benda bernilai 6 pada aturan baru?',
(2,51):'Contoh P memenuhi syarat A tetapi tidak memenuhi B. Aturan mana yang paling langsung disangkal?',
(2,53):'Dua klaim memakai kata selalu. Yang satu merujuk tiga putaran tertentu, yang lain semua putaran mendatang. Apa yang perlu diperjelas sebelum menilai buktinya?',
(2,55):'Apa langkah yang tepat setelah menemukan satu kontra contoh terhadap klaim semua A adalah B?',
(2,56):'Dalam aturan rute, belok tidak memindahkan posisi. Seseorang menganggap belok kanan sama dengan geser kanan. Apa yang perlu disamakan sebelum membandingkan hasil polanya?',
(2,57):'Klaimnya “jumlah dua bilangan selalu genap”. Mengapa 2+3=5 membantahnya?',
(2,59):'Aturan menerima tepat salah satu tanda bintang atau bulan. Apakah kartu yang memuat keduanya diterima?',
(2,60):'Aturan diperjelas setelah ditemukan pengecualian. Apa yang perlu dicatat agar revisinya dapat ditelusuri?',
(3,2):'Bagaimana mencatat semua pasangan warna dan bentuk tanpa terlewat?',
(3,3):'Tokoh A dan B harus tampil masing-masing sekali sebagai pembaca pertama dan kedua. Apa saja urutan tampil yang mungkin?',
(3,4):'Dari A, B, C dipilih satu penjaga meja. Berapa pilihan yang mungkin?',
(3,6):'Dua anak dipilih sebagai pasangan tanpa peran berbeda. Apakah A–B dan B–A dihitung berbeda?',
(3,8):'Ada empat kartu berbeda dan tidak ada larangan. Berapa pilihan jika hanya satu kartu dipilih?',
(3,9):'Lencana memakai satu warna dari merah atau hijau serta satu lambang dari bintang atau bulan. Berapa lencana berbeda yang dapat dibuat?',
(3,10):'A–C tertulis dua kali dalam daftar pasangan yang tidak memperhitungkan urutan. Bagaimana memperbaiki hitungannya?',
(3,11):'Tiga buku berbeda disusun satu baris, tetapi A wajib paling kiri. Berapa pilihan untuk buku paling kiri?',
(3,14):'Sebelum menghitung pilihan ketua dan wakil dari tiga anak, syarat apa yang perlu dijelaskan?',
(3,16):'Dari tiga pilihan P, Q, R, pilihan P dilarang. Berapa pilihan tunggal yang masih diizinkan?',
(3,18):'Apa kegunaan diagram cabang yang menuliskan setiap pilihan awal dan pilihan lanjutannya?',
(3,19):'Tiga peserta berbeda berjabat tangan sekali untuk setiap pasangan. Berapa jabat tangan yang terjadi?',
(3,21):'Satu bilangan dipilih dari 1, 2, 3, 4 dengan syarat genap. Bilangan mana yang sah?',
(3,23):'Daftar lengkap pilihan tunggal A, B, C ditulis ulang menjadi C, A, B. Apakah banyak pilihannya berubah?',
(3,25):'Satu pilihan buku dibedakan menurut judul dari tiga judul yang tersedia. Mengapa keterangan judul berbeda diperlukan?',
(3,26):'Dua tempat warna dibedakan kiri dan kanan. Tiap tempat merah atau biru, warna boleh sama. Berapa susunan yang mungkin?',
(3,27):'Untuk memilih satu kegiatan, tersedia menggambar, membaca, atau menyanyi. Apa arti batas tepat satu?',
(3,28):'Dua daftar pasangan ditulis dalam urutan berbeda. Apa yang perlu dicocokkan untuk memeriksa hitung ganda?',
(3,29):'Ada dua jenis roti dan dua minuman. Salah satu roti hanya boleh dengan satu minuman menurut aturan. Bagaimana memperhitungkan larangan ini?',
(3,30):'Seorang anak menganggap daftarnya lengkap karena “sudah kelihatan banyak”. Bagaimana membuat kelengkapannya dapat diperiksa?',
(3,31):'Dari A, B, C, D dipilih dua anak tanpa peran berbeda. Berapa pasangan yang mungkin?',
(3,32):'Empat anak bersedia menjadi ketua dan wakil; dua peran harus diisi orang berbeda. Berapa pembagian peran yang mungkin?',
(3,34):'Kode dua tempat memakai A, B, C dan pengulangan diperbolehkan. Berapa kode yang mungkin?',
(3,36):'Tiga jenis roti masing-masing dapat dipasangkan dengan dua minuman. Tepat satu pasangan dilarang. Berapa menu yang sah?',
(3,38):'Empat anak berbaris; dua tempat awal sudah terisi A lalu B. Berapa cara mengisi dua tempat sisanya dengan C dan D?',
(3,42):'Tiga buku berbeda disusun satu baris dan masing-masing dipakai sekali. Berapa susunan seluruhnya?',
(3,43):'Dua pita dan tiga label memberi enam gabungan awal. Jika merah-segitiga dilarang, berapa gabungan tersisa?',
(3,45):'Dari empat anak dipilih satu ketua. A tidak bersedia, ketiga anak lain tetap bersedia. Berapa calon yang tersedia?',
(3,46):'Tiga warna tersedia untuk dua tempat yang dibedakan kiri-kanan. Kedua tempat harus berlainan warna. Berapa susunan yang mungkin?',
(3,47):'Menu memakai satu minuman air atau susu dan satu buah apel, pisang, atau jeruk. Susu tidak boleh dengan jeruk. Berapa menu sah?',
(3,48):'Lima kartu berbeda memuat dua kartu merah. Satu dipilih dengan syarat bukan merah. Berapa pilihan yang tersedia?',
(3,49):'Kode dua tempat memakai lingkaran atau bintang, pengulangan boleh. Berapa kode memuat setidaknya satu bintang?',
(3,50):'Pasangan dua anak dipilih dari A, B, C, D tanpa membedakan peran. A dan B tidak boleh berpasangan. Berapa pasangan sah?',
(3,51):'A, B, C berbaris masing-masing sekali. C harus di ujung kiri atau ujung kanan. Berapa susunan yang memenuhi?',
(3,52):'Kartu 1, 2, 3 mengisi dua tempat tanpa pengulangan. Tempat pertama wajib 2. Berapa susunan yang mungkin?',
(3,54):'Empat kartu huruf berbeda disusun tanpa pengulangan. Bagaimana mengelompokkan daftarnya agar kelengkapan dapat diperiksa?',
(3,55):'Dua rute berbeda pada lintasan awal, lalu bertemu dan memakai jalan akhir yang sama. Apakah keduanya tetap berbeda bila identitas rute mencakup lintasan awal?',
(3,56):'Dua posisi diisi dari A, B, C tanpa pengulangan dan urutan penting. Tepat satu posisi harus A. Berapa susunan yang mungkin?',
(3,58):'Roti P hanya boleh dengan minuman A. Roti Q boleh dengan A, B, atau C. Berapa menu roti-minuman yang sah?',
(3,59):'Empat calon bersedia menjadi wakil, tetapi dua tidak dapat hadir pada hari tugas. Berapa calon yang memenuhi ketersediaan?',
(3,60):'Kapan perkalian sederhana atas banyak pilihan tiap tahap perlu ditinjau karena dapat memasukkan gabungan terlarang?'}
for n,questions in QUESTIONS.items():
 endings=questions.splitlines();assert len(endings)==60,(n,len(endings))
 p=HERE/f'logic-{n:02}-dasar.txt';lines=p.read_text().splitlines();out=[];i=0
 for line in lines:
  if not line or line.startswith('#'):out.append(line);continue
  i+=1;parts=line.split('|');old=parts[1]
  parts[1]=FULL.get((n,i),old.rsplit('. ',1)[0]+'. '+endings[i-1])
  assert '....'not in parts[1],(n,i)
  out.append('|'.join(parts))
 p.write_text('\n'.join(out)+'\n')
