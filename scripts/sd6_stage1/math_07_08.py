from math_author import *
def cases():
 C(7,'Pada peta petak, timur menambah x dan utara menambah y. Titik A=(2,1). B berada5petak timur A; C3petak utara B; D3petak utara A. Keempat titik dihubungkan A–B–C–D–A mengikuti sisi petak. Satu petak panjangnya1satuan.',[
 Q('Koordinat C?','(7,4)',['(5,3)','(7,3)','(4,7)'],'Dari A:(2+5,1+3)=(7,4).'),
 Q('Koordinat D?','(2,4)',['(5,1)','(2,3)','(4,2)'],'Dhanya3petak utara Asehingga x2tetap dan ymenjadi4.'),
 N('Keliling bangun ABCD?',16,'Lebar5dan tinggi3memberi keliling2(5+3)=16.',unit=' satuan',wrong=[8,15,30]),
 N('Luasnya?',15,'Persegi panjang berukuran5×3, luas15.',unit=' satuan persegi',wrong=[16,8,30]),
 N('Berapa rute terpendek AkeCyang hanya memakai timur atau utara?',56,'Setiap rute8langkah berisi3utara. Pilih3posisi utara di antara8, ada56urutan.',unit=' rute',wrong=[8,35,28])])
 C(7,'Aturan pemindahan titik: pindahkan ke sisi berlawanan garis x=4dengan jarak ke garis sama; ytetap. P=(1,2), Q=(3,5), R=(4,4). Sesudah pemindahan itu, pertanyaan tertentu menambah geseran2petak kanan dan1petak bawah. Batas grid0≤x,y≤8.',[
 Q('Posisi P sesudah aturan pertama?','(7,2)',['(3,2)','(1,6)','(2,7)'],'Pberjarak3di kiri garis4; pasangan di kanan4+3=7, ytetap2.'),
 Q('Posisi Q sesudah aturan pertama?','(5,5)',['(3,5)','(7,5)','(5,3)'],'Qberjarak1di kiri garis4; posisi kanan5dengan y5.'),
 Q('Titik yang tetap pada tempat semula oleh aturan pertama?','R',['P','Q','P dan Q'],'Rberada tepat pada garis, sehingga jaraknya nol dan tidak berpindah.'),
 Q('Posisi akhir P setelah aturan pertama lalu geseran tambahan?','(9,1)',['(5,3)','(7,2)','(9,3)'],'Dari(7,2), kanan2menjadi9dan bawah1menjadi1.'),
 Q('Sesudah kedua tahap, titik mana keluar batas grid?','P saja',['Q saja','R saja','P dan Q'],'Pmenjadi(9,1)di luar x≤8; Q(7,4),R(6,3)masih di dalam.')])
 C(7,'Jaring-jaring kubus terdiri atas enam persegi pada koordinat petak: A=(0,1),B=(1,1),C=(2,1),D=(3,1),E=(1,0),F=(1,2). Petak berbagi sisi bila jarak mendatar atau tegaknya satu. Kertas dilipat mengikuti sisi sehingga menjadi kubus tertutup tanpa tumpang tindih.',[
 Q('Bidang yang berhadapan dengan B?','D',['A','C','E'],'Empat bidang A–B–C–Dmengelilingi sabuk kubus; Bberhadapan D.'),
 Q('Bidang yang berhadapan dengan A?','C',['B','D','F'],'Pada sabuk empat bidang, Aberselang satu bidang dari C.'),
 Q('Bidang yang berhadapan dengan E?','F',['A','B','D'],'Dua bidang di atas dan bawah Bmenjadi penutup pada sisi berlawanan.'),
 Q('Dapatkah A dan C berbagi satu rusuk pada kubus terlipat?','tidak, keduanya berhadapan',['ya, karena semula berjarak dua petak','ya, semua bidang kubus saling berbagi rusuk','tidak, karena A tidak dipakai'],'Bidang berhadapan tidak bersinggungan pada rusuk.'),
 N('Label angka pada A,B,C,D,E adalah1,2,6,5,3. Jika bidang berhadapan harus berjumlah7, angka Fberapa?',4,'Eberhadapan F;7−3=4. PasanganA/CdanB/Djuga berjumlah7.',wrong=[1,5,6])])
 C(7,'Enam kolom kubus satuan berdiri penuh dari alas, tanpa rongga atau kubus tersembunyi selain yang dijelaskan. Baris y=1memiliki tinggi pada x1,2,3berturut2,1,3; baris y=2tingginya1,4,2. Tampak depan dilihat dari arah ynegatif, tampak kanan dari xpositif. Luas seluruh permukaan mencakup alas yang menyentuh lantai.',[
 N('Banyak kubus seluruh susunan?',13,'Jumlah tinggi2+1+3+1+4+2=13.',unit=' kubus',wrong=[6,12,15]),
 N('Banyak persegi yang terlihat pada tampak atas?',6,'Keenam posisi mempunyai kolom setidaknya satu kubus, sehingga tampak atas6petak.',unit=' persegi',wrong=[13,9,7]),
 Q('Tinggi tampak depan dari x1ke x3?','2,4,3',['2,1,3','1,4,2','3,4,2'],'Ambil maksimum tiap kolom xdi antara kedua baris:2,4,3.'),
 Q('Tinggi tampak kanan berurutan untuk y1dan y2?','3 dan 4',['2 dan 1','2 dan 4','3 dan 2'],'Pada y1maksimum3, pada y2maksimum4.'),
 N('Luas seluruh permukaan luar termasuk alas?',46,'Ada13kubus, total bidang78. Enam belas pasangan bidang saling menempel di dalam;78−2×16=46.',unit=' satuan persegi',wrong=[40,52,78])])
 C(7,'Jalan petak pada grid0sampai4boleh ditempuh ke timur, barat, utara, selatan satu petak per langkah. TitikA=(1,1),B=(3,1),D=(2,1)ditutup sehingga tidak boleh diinjak. Jalur lain tidak ditutup. Rute terpendek tidak menambah putaran yang tak diperlukan.',[
 N('Panjang rute terpendek AkeB?',4,'Jalur langsung terhalang D. Perlu satu langkah ke baris atas atau bawah, dua timur, lalu kembali.',unit=' langkah',wrong=[2,3,6]),
 N('Berapa rute dengan panjang terpendek itu?',2,'Satu melalui baris y2dan satu melalui y0. Kembali terlalu cepat akan menginjak D.',unit=' rute',wrong=[1,4,6]),
 N('Jika daerah yang boleh dilalui dibatasi y≥1, berapa rute terpendek yang tersisa?',1,'Jalur bawah y0dilarang; hanya jalur atas tersisa.',unit=' rute',wrong=[0,2,3]),
 N('Dengan grid awal, jika wajib melalui C=(2,3), panjang rute terpendek AkeCkeB?',6,'AkeCmemerlukan1timur2utara=3; CkeB1timur2selatan=3. Jalur menghindari D tersedia.',unit=' langkah',wrong=[4,5,8]),
 Q('Letak C terhadap D?','2 petak utara',['2 petak timur','1 petak utara','2 petak selatan'],'Keduanya x2; yC3dan yD1berbeda2ke utara.')])
 C(7,'Empat kolom kubus mengisi grid2×2; semuanya setidaknya satu kubus dan tidak berlubang. Tinggi a=(x1,y1),b=(x2,y1),c=(x1,y2),d=(x2,y2). Tampak depan memberi maksimum tiap x3dan2; tampak samping memberi maksimum tiap y2dan3. Tinggi semua kolom bilangan bulat.',[
 N('Jumlah kubus paling sedikit yang cocok?',7,'a=1,b=2,c=3,d=1memenuhi semua maksimum, total7; c3dan satu tinggi2diperlukan.',unit=' kubus',wrong=[6,8,9]),
 N('Jumlah paling banyak?',9,'Batas tiap sel a≤2,b≤2,c≤3,d≤2. Semuanya pada batas memberi9dan memenuhi tampak.',unit=' kubus',wrong=[10,12,8]),
 N('Tinggi c yang pasti?',3,'Kolom x1harus mencapai3, tetapi a≤2dari baris y1; maka c=3.',unit=' kubus',wrong=[1,2,4]),
 N('Jika b=1, berapa jumlah seluruh kubus?',8,'Baris y1memerlukan a2; kolom x2memerlukan d2; c3. Total2+1+3+2=8.',unit=' kubus',wrong=[7,9,6]),
 N('Ada berapa susunan tinggi yang memenuhi seluruh tampak?',5,'Jika b2, adan dmasing-masing1atau2memberi4susunan. Jika b1, a2dan d2memberi1. Total5.',unit=' susunan',wrong=[4,6,8])])
 C(7,'Tiga ukuran bidang yang bertemu pada satu sudut balok adalah24cm²,18cm²dan12cm². Semua rusuk panjangnya bilangan bulat positif. Model kubus yang mengisi balok harus sejajar rusuk dan tanpa pemotongan.',[
 Q('Ukuran rusuk balok?','6 cm, 4 cm, 3 cm',['8 cm, 3 cm, 2 cm','6 cm, 3 cm, 2 cm','12 cm, 2 cm, 1 cm'],'6×4=24,6×3=18,4×3=12. Ketiga pasangan luas harus dipenuhi sekaligus.'),
 N('Volume balok?',72,'6×4×3=72cm³.',unit=' cm³',wrong=[54,108,144]),
 N('Panjang seluruh kerangka12rusuk?',52,'Empat kali(6+4+3)=52cm.',unit=' cm',wrong=[26,13,72]),
 N('Luas keenam bidang balok?',108,'Dua kali jumlah tiga bidang24+18+12=108cm².',unit=' cm²',wrong=[54,72,216]),
 Q('Bisakah semua ruangnya diisi kubus sisi2cm sesuai aturan?','tidak, rusuk3cm tidak habis dibagi2',['ya, karena volume72habis dibagi8','ya, karena keenam bidang berpasangan','tidak, karena semua balok tak bisa diisi kubus'],'Kecocokan ukuran tiap arah perlu diperiksa, bukan hanya pembagian volume.')])
 C(7,'Balok penuh tersusun3×2×2kubus satuan. Koordinat x=1..3,y=1..2,z=1..2. Kubus sudut(3,2,2)diambil. Tampak depan dilihat sepanjang y, kanan sepanjang x, atas sepanjang z. Semua kubus lain tetap, dan luas permukaan luar mencakup alas.',[
 N('Kubus yang tersisa?',11,'Awal3×2×2=12, diambil satu menjadi11.',unit=' kubus',wrong=[10,12,8]),
 N('Banyak petak pada tampak atas?',6,'Setiap dari3×2posisi masih mempunyai kubus lapis bawah.',unit=' petak',wrong=[5,11,4]),
 N('Banyak petak pada tampak depan?',6,'Pada tiap xdan zmasih ada sedikitnya satu kubus di arah y; tampak3×2=6.',unit=' petak',wrong=[5,4,11]),
 N('Banyak petak pada tampak kanan?',4,'Setiap posisi y,zmasih diwakili kubus lain pada arah x; tampak2×2=4.',unit=' petak',wrong=[3,5,6]),
 N('Luas seluruh permukaan setelah satu sudut diambil?',32,'Luas awal2(6+6+4)=32. Tiga bidang luar hilang, tiga bidang baru terbuka; total tetap32.',unit=' satuan persegi',wrong=[29,35,31])])
 C(8,'Kelompok A berisi4peserta dengan rata-rata nilai7. Kelompok B berisi6peserta dengan rata-rata12. Semua nilai tepat, bukan pembulatan. Pertanyaan perubahan kelompok dimulai dari data awal kecuali disebutkan lain.',[
 N('Jumlah seluruh nilai A dan B?',100,'A4×7=28dan B6×12=72, total100.',wrong=[19,95,120]),
 N('Rata-rata gabungan?',10,'Total100dibagi10peserta=10.',wrong=[F(19,2),12,7]),
 N('Seorang peserta baru ditambah agar rata-rata11peserta menjadi11. Nilainya harus berapa?',21,'Total baru121; peserta baru bernilai121−100=21.',wrong=[11,10,20]),
 Q('Mengapa(7+12)/2tidak memberi rata-rata gabungan yang tepat?','jumlah anggota kedua kelompok tidak sama',['rata-rata tidak dapat dijumlah pada keadaan apa pun','semua nilai peserta wajib sama','angka12selalu harus dibuang'],'Rata-rata tiap kelompok harus diberi bobot sesuai banyak anggotanya.'),
 N('Dari kelompok Bseorang bernilai17keluar. Rata-rata lima peserta Btersisa?',11,'Jumlah B72dikurangi17menjadi55;55/5=11.',wrong=[12,10,13])])
 C(8,'Tabel frekuensi mempunyai nilai2sebanyak3kali, nilai4sebanyak2kali, nilai6sebanyak5kali. Frekuensi berarti banyak kemunculan. Median untuk jumlah data genap adalah rata-rata dua data tengah setelah diurutkan.',[
 N('Banyak data?',10,'3+2+5=10, bukan jumlah nilai yang berbeda.',unit=' data',wrong=[3,12,30]),
 N('Rata-rata?',F(22,5),'Jumlah berbobot2×3+4×2+6×5=44;44/10=4,4.',decimal=True,wrong=[4,5,F(44,5)]),
 N('Median?',5,'Data ke5bernilai4dan ke6bernilai6. Rata-ratanya5.',wrong=[4,6,2]),
 N('Modus?',6,'Nilai6paling sering muncul, yakni5kali.',wrong=[5,4,2]),
 N('Jangkauan?',4,'Nilai terbesar6dikurangi terkecil2sama dengan4.',wrong=[10,5,6])])
 C(8,'Kantong berisi3bola merah,2biru,1hijau. Setiap bola individu sama mungkin terambil. Dua bola diambil berurutan tanpa pengembalian kecuali pertanyaan terakhir. Bola yang warnanya sama tetap merupakan benda berbeda.',[
 N('Peluang kedua bola merah?',F(1,5),'Tiga dari enam untuk pertama, lalu dua dari lima untuk kedua:6/30=1/5.',wrong=[F(1,4),F(1,2),F(2,5)]),
 N('Peluang sedikitnya satu bola biru?',F(3,5),'Tanpa biru berarti dua dari4bola nonbiru:4/6×3/5=2/5. Peluang komplemennya3/5.',wrong=[F(2,5),F(1,3),F(4,5)]),
 N('Peluang warna kedua bola berbeda?',F(11,15),'Sama warna:merah6/30dan biru2/30,total4/15. Berbeda1−4/15=11/15.',wrong=[F(4,15),F(2,3),F(3,5)]),
 N('Peluang salah satu dari dua bola hijau?',F(1,3),'Hijau hanya satu; urutan mengandung hijau ada10dari30, jadi1/3.',wrong=[F(1,6),F(2,5),F(1,2)]),
 N('Jika bola pertama dikembalikan sebelum ambil kedua, peluang keduanya merah?',F(1,4),'Setiap pengambilan peluang merah1/2; hasil1/2×1/2=1/4.',wrong=[F(1,5),F(1,2),F(1,3)])])
 C(8,'Sebuah dadu adil bernomor1sampai6dilempar dua kali, hasil lemparan saling bebas. Ada36pasangan hasil berurutan yang sama mungkin. Selisih berarti nilai mutlak, bukan hasil negatif.',[
 N('Peluang jumlah kedua hasil7?',F(1,6),'Enam pasangan:1/6,2/5,3/4,4/3,5/2,6/1dari36.',wrong=[F(1,12),F(1,3),F(7,36)]),
 N('Peluang hasil kali kedua angka genap?',F(3,4),'Produk ganjil hanya jika keduanya ganjil, peluang1/4. Komplemennya3/4.',wrong=[F(1,2),F(1,4),F(5,6)]),
 N('Peluang selisih kedua hasil tepat1?',F(5,18),'Ada10pasangan bertetangga dua arah, jadi10/36=5/18.',wrong=[F(5,36),F(1,6),F(1,3)]),
 N('Peluang sedikitnya satu hasil6?',F(11,36),'Lempar pertama6ada6pasangan, kedua6ada6, pasangan6/6terhitung dua kali; total11.',wrong=[F(1,3),F(1,6),F(1,36)]),
 N('Peluang satu hasil genap dan satu ganjil?',F(1,2),'Genap-ganjil9pasangan dan ganjil-genap9, total18/36.',wrong=[F(1,4),F(3,4),F(1,3)])])
 C(8,'Lima data panjang dalam cm adalah4,5,5,6,30. Semua angka dipertahankan saat menghitung data awal. Pertanyaan penghapusan atau penggantian selalu mulai dari data awal, bukan hasil pertanyaan sebelumnya.',[
 N('Rata-rata data awal?',10,'Jumlah50dibagi5=10.',unit=' cm',wrong=[5,6,12]),
 N('Median data awal?',5,'Data terurut sudah diberikan; yang ketiga5.',unit=' cm',wrong=[10,6,4]),
 N('Jika30dikeluarkan, rata-rata empat data tersisa?',5,'4+5+5+6=20;20/4=5.',unit=' cm',wrong=[4,6,10]),
 N('Jika30diganti10, rata-rata lima data baru?',6,'Jumlah baru30;30/5=6.',unit=' cm',wrong=[5,8,10]),
 Q('Apa yang keliru pada “rata-rata10berarti setiap data minimal10”?','rata-rata tidak menetapkan batas bawah semua anggota',['setiap rata-rata selalu sama dengan data terkecil','semua data harus diganti menjadi10','angka30tidak boleh dipakai sama sekali'],'Empat nilai4,5,5,6berada di bawah10meskipun rata-rata10.')])
 C(8,'Diagram batang rekaan menunjukkan P40benda dan Q50benda. Sumbu vertikal dimulai35bukan nol, sehingga tinggi batang yang tampak setara5dan15satuan. Pembaca harus membedakan tinggi gambar yang terpotong dari jumlah asli.',[
 N('Selisih jumlah Q dan P?',10,'50−40=10benda, bukan selisih rasio tinggi gambar.',unit=' benda',wrong=[15,5,30]),
 N('Kenaikan jumlah PkeQsebagai persen jumlah P?',25,'Kenaikan10dari40setara25%.',unit='%',wrong=[20,50,200]),
 N('Tinggi batang tampak Q berapa kali tinggi tampak P pada sumbu terpotong?',3,'Tinggi15dibagi5=3. Ini rasio gambar setelah pemotongan.',wrong=[F(5,4),2,10]),
 Q('Apakah jumlah Qtiga kali P?','tidak, rasio jumlah sebenarnya50:40=5:4',['ya, karena tinggi tampak15:5','ya, karena selisih10','tidak, karena kedua jumlah sama'],'Sumbu terpotong dapat memperbesar kesan perbandingan tinggi.'),
 N('Jika digambar dari nol dengan1cmuntuk10benda, selisih tinggi kedua batang?',1,'P4cm dan Q5cm, selisih1cm.',unit=' cm',wrong=[3,10,2])])
 C(8,'Dari20murid,12mengikuti klub A,11klub B, dan18mengikuti sedikitnya salah satu. Murid boleh ikut kedua klub. Semua20termasuk dalam pencatatan. Jika memilih seorang secara acak, setiap murid sama mungkin.',[
 N('Banyak anggota kedua klub sekaligus?',5,'12+11−18=5orang terhitung pada kedua kelompok.',unit=' murid',wrong=[3,7,6]),
 N('Banyak yang hanya klub A?',7,'12dikurangi5yang jugaB, tersisa7.',unit=' murid',wrong=[12,5,6]),
 N('Banyak yang hanya klub B?',6,'11dikurangi5yang jugaA, tersisa6.',unit=' murid',wrong=[11,5,7]),
 N('Banyak yang tak ikut keduanya?',2,'20−18=2.',unit=' murid',wrong=[5,3,0]),
 N('Peluang terpilih murid yang ikut kedua klub?',F(1,4),'Ada5dari20murid, jadi1/4.',wrong=[F(1,5),F(1,2),F(3,5)])])
 C(8,'Kantong Pberisi1bola merah dan1biru; Q3merah dan1biru. Dalam caraI, kantong dipilih dengan peluang sama1/2, lalu satu bola di dalamnya diambil acak seragam. CaraII mencampur semua bola dahulu lalu memilih satu acak. Tidak ada penggantian jumlah bola antarpertanyaan.',[
 N('Peluang merah pada cara I?',F(5,8),'Setengah×1/2ditambah setengah×3/4=1/4+3/8=5/8.',wrong=[F(2,3),F(1,2),F(3,4)]),
 N('Peluang merah pada cara II?',F(2,3),'Gabungan4merah dari6bola memberi2/3.',wrong=[F(5,8),F(1,2),F(3,4)]),
 N('Jika selalu memilih Q, peluang merah?',F(3,4),'Qmempunyai3merah dari4bola.',wrong=[F(5,8),F(2,3),F(1,2)]),
 N('Jika Pdipilih dengan peluang1/3dan Q2/3, peluang merah?',F(2,3),'1/3×1/2+2/3×3/4=1/6+1/2=2/3.',wrong=[F(5,8),F(3,4),F(1,2)]),
 N('Selisih peluang merah cara II dengan cara I?',F(1,24),'2/3−5/8=16/24−15/24=1/24.',wrong=[F(1,8),F(1,12),F(1,6)])])
