from math_author import *
def cases():
 C(3,'Campuran rekaan terdiri atas cairan X dan Y dengan perbandingan volume2:3. Jumlahnya35liter. Campuran diaduk merata; mengambil sebagian campuran mempertahankan perbandingan isinya. Penambahan yang ditanya selalu mulai dari keadaan awal kecuali dinyatakan lain.',[
 N('Volume X mula-mula?',14,'Total5bagian setara35liter; satu bagian7, sehingga X14.',unit=' liter',wrong=[21,7,17]),
 N('Berapa liter X harus ditambah agar volume X dan Y sama?',7,'Y21liter dan X14liter; selisih7liter ditambah pada X.',unit=' liter',wrong=[14,21,3]),
 N('Dari7liter campuran awal yang diambil, berapa volume X?',F(14,5),'Bagian X2/5. Dalam7liter terdapat14/5=2,8liter X.',unit=' liter',decimal=True,wrong=[F(21,5),F(7,5),F(7,2)]),
 N('Berapa liter Y ditambah pada keadaan awal agar X:Y menjadi1:2?',7,'Xtetap14, sehingga Yharus28. Tambahan28−21=7.',unit=' liter',wrong=[14,10,21]),
 N('Berapa volume Y dalam15liter campuran dengan rasio awal yang sama?',9,'BagianY3/5dari15liter, yaitu9.',unit=' liter',wrong=[6,10,12])])
 C(3,'Denah berskala1:25000memuat dua ruas yang harus dilalui berurutan: P3,2cm dan Q4,8cm. Jarak mengikuti ruas, bukan garis lurus pengganti. Rute alternatif menambah0,6km pada jumlah jarak sebenarnya.',[
 N('Jarak sebenarnya ruas P?',800,'Satu cm setara250m;3,2×250=800m.',unit=' m',wrong=[80,320,8000]),
 N('Jarak sebenarnya ruas Q?',1200,'4,8×250=1200m.',unit=' m',wrong=[480,120,12000]),
 N('Jumlah jarak sebenarnya P dan Q?',2,'Delapan cm pada denah setara2000m atau2km.',unit=' km',wrong=[F(4,5),F(6,5),20]),
 N('Panjang rute alternatif?',F(13,5),'Jarak2km ditambah0,6km menjadi2,6km.',unit=' km',decimal=True,wrong=[F(7,5),F(23,5),F(206,100)]),
 Q('Denah diperbesar dua kali pada semua sisi. Skala angka barunya?','1:12500',['1:50000','1:25000 tetap','2:50000'],'Satu cm pada gambar baru mewakili separuh jarak lama; penyebut25000/2=12500.')])
 C(3,'Label dijual dalam paket utuh: A berisi6label seharga18unit uang; B berisi10label seharga28unit uang. Mutu sama, tanpa ongkos lain. Paket tidak boleh dipecah. Kebutuhan minimum boleh terlampaui kecuali pertanyaan meminta tepat.',[
 N('Biaya terendah untuk tepat30label?',84,'Pilihan tepat30ialah5paketA biaya90atau3paketB biaya84; pilih84.',unit=' unit uang',wrong=[90,86,80]),
 N('Biaya terendah untuk sedikitnya20label?',56,'Dua Bmemberi20label biaya56; pilihan Aatau campuran yang cukup lebih mahal.',unit=' unit uang',wrong=[54,60,64]),
 N('Biaya terendah untuk sedikitnya16label?',46,'Satu Aditambah satu Bmemberi16label biaya18+28=46.',unit=' unit uang',wrong=[48,54,56]),
 N('Dengan dana paling banyak60, jumlah label terbanyak?',20,'Dua Bmemberi20biaya56. Tiga Amemberi18biaya54; kombinasi lebih banyak melampaui60.',unit=' label',wrong=[18,22,24]),
 N('Harga per label pada paket B berapa?',F(14,5),'28dibagi10=2,8unit per label; nilai ini belum menentukan paket termurah untuk setiap kebutuhan.',unit=' unit uang',decimal=True,wrong=[3,F(18,10),F(24,5)])])
 C(3,'Tangki model kosong berkapasitas80liter. Pompa A mengalirkan6liter setiap2menit, B8liter setiap4menit; laju masing-masing tetap. Saluran keluar membuang1liter per menit. Ketiganya bekerja bersamaan sejak awal, tanpa kehilangan lain.',[
 N('Laju A per menit?',3,'Enam liter dibagi dua menit sama dengan3liter per menit.',unit=' liter/menit',wrong=[6,12,2]),
 N('Laju B per menit?',2,'Delapan liter dibagi empat menit sama dengan2liter per menit.',unit=' liter/menit',wrong=[8,4,1]),
 N('Laju penambahan isi saat ketiganya bekerja?',4,'Masuk3+2, keluar1. Bersih4liter per menit.',unit=' liter/menit',wrong=[5,6,3]),
 N('Waktu yang diperlukan sampai penuh?',20,'Kapasitas80dibagi laju bersih4=20menit.',unit=' menit',wrong=[16,40,24]),
 N('Jika saluran keluar ditutup sejak awal, berapa menit sampai penuh?',16,'Laju menjadi3+2=5;80/5=16menit.',unit=' menit',wrong=[20,18,40])])
 C(3,'Denah sebuah halaman berbentuk persegi panjang5cm×3cm dengan skala1:400. Semua sisi mengikuti skala yang sama. Pertanyaan luas memakai satuan yang sesuai, bukan mengalikan luas hanya dengan faktor panjang.',[
 N('Panjang halaman sebenarnya?',20,'5cm×400=2000cm=20m.',unit=' m',wrong=[2000,2,200]),
 N('Luas halaman sebenarnya?',240,'Lebar3×400=1200cm=12m. Luas20×12=240m².',unit=' m²',wrong=[60,15,6000]),
 N('Keliling halaman sebenarnya?',64,'Dua kali(20+12)=64m.',unit=' m',wrong=[32,240,128]),
 Q('Halaman sama digambar pada skala1:200. Ukuran denah barunya?','10 cm × 6 cm',['5 cm × 3 cm','2,5 cm × 1,5 cm','10 cm × 3 cm'],'Penyebut skala menjadi separuh; kedua ukuran gambar menjadi dua kali.'),
 N('Berapa faktor pengali dari luas denah dalam cm² ke luas sebenarnya dalam cm²?',160000,'Faktor panjang400berlaku pada dua arah, sehingga faktor luas400×400=160000.',wrong=[400,800,40000])])
 C(3,'Banyak kartu A:B=2:3 dan B:C=4:5. Ketiga kelompok terpisah dan jumlah semua kartu140. Pada pertanyaan pemindahan, hanya CkeAyang berubah, jumlah keseluruhan tetap.',[
 Q('Rasio A:B:C dalam bilangan bulat paling sederhana?','8:12:15',['2:3:5','2:4:5','8:12:20'],'Samakan Bmenjadi12:rasio pertama8:12dan kedua12:15.'),
 N('Banyak kartu B?',48,'Total bagian8+12+15=35; setiap bagian4kartu. B12×4=48.'),
 N('Banyak kartu A?',32,'A8bagian, masing-masing4, jadi32.'),
 N('Banyak kartu C?',60,'C15bagian, masing-masing4, jadi60.'),
 N('Berapa kartu dipindah dari C ke A agar keduanya sama banyak?',14,'Selisih60−32=28. Setengahnya14dipindah, sehingga keduanya46.',wrong=[28,7,18])])
 C(3,'Denah petak memodelkan A=(0,0) dan B=(3,2). Timur menambah koordinat pertama, utara menambah kedua. Perjalanan terpendek hanya memakai langkah timur atau utara; tiap langkah50m. Pada gambar, satu sisi petak1cm.',[
 N('Panjang setiap rute terpendek AkeB?',250,'Tiga langkah timur dan dua utara berjumlah5;5×50=250m.',unit=' m',wrong=[150,100,300]),
 N('Ada berapa urutan rute terpendek yang berbeda?',10,'Tentukan dua tempat untuk langkah utara di antara5langkah:10pilihan.'),
 N('Berapa rute terpendek melewati(1,1)?',6,'Dari Ake(1,1)ada2urutan; lanjut2timur1utara ada3. Total2×3=6.',wrong=[5,4,8]),
 N('Berapa rute terpendek menghindari(1,1)?',4,'Total10dikurangi6yang melewati titik itu, tersisa4.',wrong=[6,5,8]),
 Q('Skala angka denah?','1:5000',['1:50','1:500','1:25000'],'Satu cm mewakili50m=5000cm, jadi1:5000.')])
 C(3,'Layanan cetak model A mengenakan10unit uang biaya tetap ditambah2unit per lembar. Layanan B3unit per lembar tanpa biaya tetap. Semua lembar sejenis dan tidak ada ongkos lain. Pilih berdasarkan total pembayaran, bukan tarif per lembar saja.',[
 N('Pada berapa lembar biaya kedua layanan sama?',10,'10+2n=3n berarti n=10. Keduanya30unit uang.',unit=' lembar',wrong=[5,15,20]),
 N('Untuk8lembar, biaya termurah berapa?',24,'A26, B24; jadi pilih Bbiaya24.',unit=' unit uang',wrong=[26,16,34]),
 N('Untuk15lembar, biaya termurah berapa?',40,'A10+30=40, B45. Pilih A.',unit=' unit uang',wrong=[45,30,55]),
 N('Dengan40unit uang, paling banyak berapa lembar dapat dicetak pada satu layanan?',15,'Adiizinkan sampai15lembar; Bmaksimal13lembar. Pilih15.',unit=' lembar',wrong=[13,20,10]),
 Q('Apakah total biaya A sebanding langsung dengan jumlah lembar sejak nol?','tidak, ada biaya tetap10yang tidak bergantung banyak lembar',['ya, karena biaya per lembar2','ya, setiap biaya selalu proporsional','tidak, karena tarif per lembar harus berubah'],'Untuk proporsi langsung sejak nol, biaya nol saat jumlah nol; Atetap10.')])
 C(4,'Bentuk ke-n disusun menjadi persegi penuh dengan n baris dan n kolom ubin satuan. Nomor bentuk dimulai1dan n bilangan bulat positif. Seluruh pertanyaan mengikuti konstruksi ini, bukan dugaan dari beberapa suku tanpa aturan.',[
 N('Nomor bentuk terkecil yang memuat lebih dari100ubin?',11,'Bentuk10berisi100, belum lebih. Bentuk11berisi121, sehingga nomor11.'),
 N('Jumlah ubin pada tujuh bentuk pertama jika dibuat terpisah?',140,'1+4+9+16+25+36+49=140.',unit=' ubin',wrong=[49,196,126]),
 N('Nomor bentuk yang membutuhkan17ubin lebih banyak daripada bentuk sebelumnya?',9,'Selisih n²−(n−1)²=2n−1. Jika17, n=9;81−64=17.'),
 N('Selisih banyak ubin bentuk ke10dan ke7?',51,'100−49=51.',unit=' ubin',wrong=[3,30,149]),
 N('Jumlah ubin bentuk ke5sampai ke8 jika dibuat terpisah?',174,'25+36+49+64=174.',unit=' ubin',wrong=[64,164,210])])
 C(4,'Rantai persegi dari korek dibuat berdampingan dalam satu baris. Persegi pertama memakai4korek; setiap persegi baru berbagi satu sisi sehingga menambah3korek. Korek tidak dipotong dan rantai terpisah tidak berbagi sisi.',[
 N('Berapa korek untuk rantai12persegi?',37,'Kebutuhan4+11×3=37, atau3n+1.',unit=' korek',wrong=[48,36,40]),
 N('Dengan50korek, paling banyak berapa persegi dalam satu rantai?',16,'3n+1≤50; n16memakai49, n17memakai52.',unit=' persegi',wrong=[12,17,15]),
 N('Rantai31persegi membutuhkan berapa korek?',94,'3×31+1=94.',unit=' korek',wrong=[93,124,96]),
 N('Rantai8dan12persegi terpisah memakai berapa korek lebih banyak daripada satu rantai20persegi?',1,'Terpisah25+37=62; menyatu61. Ada satu sisi tambahan pada pemisahan.',unit=' korek',wrong=[0,3,4]),
 N('Tambahan korek untuk memperpanjang rantai7menjadi20persegi?',39,'Ada13persegi tambahan, masing-masing3korek, jadi39.',unit=' korek',wrong=[13,40,52])])
 C(4,'Mesin bilangan menjalankan urutan “gandakan nilai, lalu tambah3”. Satu putaran memakai hasil terbaru. Nilai awal2dan mesin dijalankan tiga putaran kecuali pertanyaan menetapkan keadaan lain.',[
 N('Nilai sesudah dua putaran?',17,'Jejak2→7→17.'),
 N('Nilai sesudah tiga putaran?',37,'Sesudah17, gandakan34lalu tambah3menjadi37.',wrong=[21,31,58]),
 N('Jika hasil sesudah tiga putaran53, berapa nilai awalnya?',4,'Telusuri balik:(53−3)/2=25,(25−3)/2=11,(11−3)/2=4.',wrong=[5,3,6]),
 N('Urutan dibalik menjadi “tambah3, lalu gandakan”. Mulai2dan tiga putaran, hasilnya?',58,'Jejak2→10→26→58.',wrong=[37,52,64]),
 N('Pada urutan awal, berapa selisih hasil akhir jika nilai awal3dibanding2?',8,'Selisih awal1digandakan pada tiap putaran:1→2→4→8.',wrong=[1,3,6])])
 C(4,'Pola nilai dimulai3. Perubahan bergantian: tambah4, lalu kali2, lalu tambah4, lalu kali2, dan seterusnya. Suku pertama ialah nilai awal, bukan hasil perubahan pertama.',[
 N('Suku ketujuh?',80,'Urutan3,7,14,18,36,40,80.'),
 N('Suku kesembilan?',168,'Sesudah80, tambah4menjadi84, lalu kali2menjadi168.',wrong=[160,164,172]),
 N('Nomor suku pertama yang nilainya paling sedikit100?',9,'Suku8bernilai84, suku9bernilai168.',wrong=[7,8,10]),
 N('Jumlah lima suku pertama?',78,'3+7+14+18+36=78.',wrong=[36,75,82]),
 N('Jika aturan sama tetapi suku kelima52, tentukan nilai awal baru.',7,'Balik52÷2=26,−4=22,÷2=11,−4=7.',wrong=[5,9,13])])
 C(4,'Empat paket identik dan tiga benda lepas berisi39benda seluruhnya. Isi setiap paket tetap sama untuk pertanyaan berikut. Paket tidak berubah isi ketika jumlah paket berubah.',[
 N('Isi satu paket?',9,'39−3=36benda dalam4paket;36/4=9.',unit=' benda',wrong=[12,10,8]),
 N('Tujuh paket dikurangi dua benda lepas menghasilkan berapa benda?',61,'7×9−2=61.',unit=' benda',wrong=[65,63,45]),
 N('Dua paket ditambah sejumlah benda lepas berjumlah25. Berapa benda lepas itu?',7,'25−2×9=7.',unit=' benda',wrong=[16,9,5]),
 N('Jumlah benda di enam paket?',54,'6×9=54.',unit=' benda'),
 N('Selisih jumlah “tiga paket tambah5” dan “dua paket tambah14” berapa?',0,'Keduanya32benda:27+5dan18+14.',wrong=[9,5,14])])
 C(4,'Sebuah deret menggabungkan dua pola. Posisi ganjil1,3,5,...bernilai2,5,8,...bertambah3. Posisi genap2,4,6,...bernilai10,20,40,...selalu dua kali nilai genap sebelumnya. Aturan posisi tidak boleh dipertukarkan.',[
 N('Nilai pada posisi9?',14,'Posisi ganjil kelima:2+4×3=14.'),
 N('Nilai pada posisi10?',160,'Posisi genap kelima:10,20,40,80,160.'),
 N('Jumlah nilai posisi7dan8?',91,'Posisi7bernilai11dan posisi8bernilai80; jumlah91.',wrong=[88,90,120]),
 N('Nilai80terdapat pada posisi berapa?',8,'80adalah nilai genap keempat, sehingga posisi2×4=8.'),
 Q('Pasangan nilai posisi11dan12?','17 dan 320',['14 dan 160','20 dan 320','17 dan 240'],'Posisi ganjil keenam17; genap keenam320.')])
 C(4,'Pita simbol mengulang siklus A,B,C,C,D tanpa jeda. Posisi pertama A. Dua C dalam setiap siklus tetap dihitung sebagai dua simbol, bukan satu. Penomoran tidak dimulai dari nol.',[
 Q('Simbol pada posisi2026?','A',['B','C','D'],'2026=5×405+1, jadi kembali ke posisi pertama siklus.'),
 N('Banyak simbol C pada2026posisi pertama?',810,'Ada405siklus penuh yang masing-masing berisi2C; simbol tambahanA.',wrong=[405,811,812]),
 N('Banyak D pada2030posisi pertama?',406,'2030/5=406siklus penuh, masing-masing satuD.',wrong=[405,407,812]),
 N('Banyak A dari posisi100sampai199, termasuk batas?',20,'Seratus posisi berurutan mencakup20siklus lengkap, sehingga20A.',wrong=[19,21,40]),
 N('Berapa posisi paling sedikit harus diambil dari awal agar memperoleh25simbol C?',63,'Dua belas siklus60posisi memberi24C. Posisi61A,62B,63CmemberiCke25.',wrong=[60,62,65])])
 C(4,'Susunan kursi mempunyai8kursi pada baris pertama. Setiap baris berikutnya bertambah2kursi. Tidak ada baris kosong dan nomor dimulai1. Seluruh pertanyaan mengikuti pola yang sama.',[
 N('Banyak kursi baris12?',30,'8+11×2=30.',unit=' kursi',wrong=[32,24,28]),
 N('Jumlah kursi sepuluh baris pertama?',170,'Baris10berisi26; jumlah10×(8+26)/2=170.',unit=' kursi',wrong=[260,160,180]),
 N('Baris yang berisi40kursi bernomor berapa?',17,'40−8=32atau16kenaikan; nomor baris17.',wrong=[16,20,18]),
 N('Dalam sepuluh baris, berapa selisih jumlah empat baris terakhir dengan empat baris pertama?',48,'Empat terakhir20+22+24+26=92; empat awal8+10+12+14=44; selisih48.',unit=' kursi',wrong=[44,40,52]),
 N('Jumlah kursi setelah baris11ditambahkan?',198,'Sepuluh baris170ditambah baris11sebanyak28, menjadi198.',unit=' kursi',wrong=[196,190,200])])
