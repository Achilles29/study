from math_author import *
def cases():
 C(1,'Dua bilangan bulat a<b masing-masing antara20dan70, termasuk batas. FPB keduanya6 dan KPK keduanya180. Semua pertanyaan berikut memakai pasangan yang memenuhi seluruh syarat.',[
 Q('Pasangan bilangan itu apa?','30 dan 36',['18 dan 60','12 dan 90','24 dan 45'],'Tuliskan a=6x,b=6y. x dan y saling prima, xy=30. Batas bilangan menyisakan x=5,y=6.'),
 N('Berapa jumlah a dan b?',66,'Tiga puluh ditambah tiga puluh enam sama dengan enam puluh enam.'),
 N('Berapa hasil kali a dan b?',1080,'Hasil kali dua bilangan sama dengan FPB×KPK, yaitu6×180.',wrong=[186,540,2160]),
 N('Berapa FPB dari a+b dan a×b?',6,'FPB(66,1080)=6; dapat diperiksa melalui sisa pembagian.'),
 N('Dari1sampai180, berapa bilangan habis dibagi a atau b, dengan yang memenuhi keduanya dihitung sekali?',10,'Ada6kelipatan30 dan5kelipatan36. Kelipatan bersama180dihitung dua kali, jadi6+5−1=10.',wrong=[11,9,12])])
 C(1,'Pada garis waktu latihan, bel A berbunyi mulai menit0lalu setiap12menit. Bel B pertama kali pada menit6lalu setiap18menit. Semua waktu dinyatakan sejak menit0dan tidak ada bunyi di luar pola ini.',[
 N('Pada menit berapa A dan B pertama kali berbunyi bersama?',24,'Kelipatan12yang juga berbentuk6+18k pertama adalah24.',unit=' menit',wrong=[18,36,6]),
 N('Bunyi bersama pertama setelah menit100terjadi pada menit berapa?',132,'Pertemuan terjadi24,60,96,132dan seterusnya; yang pertama sesudah100ialah132.',unit=' menit',wrong=[108,120,144]),
 N('Berapa pertemuan A dan B dari menit0sampai120, termasuk kedua batas?',3,'Pertemuan yang masuk rentang adalah24,60dan96.'),
 N('Bel C mulai menit0dan berulang setiap24menit. Setelah pertemuan ketiganya pada menit24, kapan ketiganya bersama lagi?',96,'Pertemuan A/B berjarak36. Yang juga kelipatan24setelah24adalah96.',unit=' menit',wrong=[48,60,72]),
 N('Berapa kali A berbunyi dari menit0sampai pertemuan A/B ketiga, termasuk bunyi awal?',9,'Pertemuan ketiga pada96; bunyi A pada0,12,...,96sebanyak96/12+1=9.',wrong=[8,10,7])])
 C(1,'Panitia mempunyai72pensil,96penghapus dan120penggaris. Semuanya dibagi menjadi paket identik tanpa sisa, dengan jumlah paket sebanyak mungkin. Semua barang tiap jenis dibagi sama banyak.',[
 N('Berapa paket terbanyak?',24,'Banyak paket harus membagi72,96,120. FPB ketiganya24.',unit=' paket',wrong=[12,48,6]),
 Q('Isi satu paket bagaimana?','3 pensil, 4 penghapus, 5 penggaris',['4 pensil, 3 penghapus, 5 penggaris','3 pensil, 5 penghapus, 4 penggaris','6 pensil, 8 penghapus, 10 penggaris'],'Bagi setiap persediaan dengan24, bukan menjumlahkannya dahulu.'),
 N('Berapa seluruh benda di dua paket?',24,'Satu paket berisi3+4+5=12benda; dua paket24.'),
 N('Jika sebelum dibagi enam pensil hilang, berapa paket identik terbanyak dari persediaan baru?',6,'FPB(66,96,120)=6, sehingga jumlah paket berubah menjadi6.',unit=' paket',wrong=[24,12,18]),
 Q('Hanya pensil boleh ditambah. Dapatkah jumlah paket identik tanpa sisa dibuat lebih dari24?','tidak, karena jumlah paket juga harus membagi96 dan120',['ya, setiap tambahan satu pensil menambah satu paket','ya, cukup menambah24pensil','ya, penghapus dan penggaris boleh diabaikan'],'FPB96dan120adalah24. Menambah jenis lain saja tidak mengubah batas itu.')])
 C(1,'Bilangan N lebih dari200dan kurang dari400. N habis dibagi8dan9, serta jumlah ketiga digitnya18. Pembalikan digit berarti menukar urutan ratusan-puluhan-satuan, tanpa mengubah digit.',[
 N('Berapakah N?',288,'Kelipatan72dalam rentang adalah216,288,360. Hanya288berjumlah digit18.',wrong=[216,360,324]),
 N('Berapa selisih bilangan hasil pembalikan digit dengan N?',594,'Pembalikan288menjadi882;882−288=594.',wrong=[606,576,882]),
 N('Berapa hasil N dibagi24?',12,'Dua ratus delapan puluh delapan dibagi dua puluh empat sama dengan dua belas.'),
 N('Kelipatan bersama8dan9yang pertama sesudah N ialah berapa?',360,'Kelipatan bersama berjarak72;288+72=360.',wrong=[296,297,324]),
 N('Jika batas atas diganti1000dan syarat lain tetap, bilangan terbesar yang mungkin berapa?',936,'Periksa kelipatan72di bawah1000 dengan jumlah digit18; yang terbesar936.',wrong=[864,972,984])])
 C(1,'Lantai84cm×126cm ditutup ubin persegi bersisi bilangan bulat sentimeter. Rusuk ubin sejajar sisi lantai, tanpa celah, tumpang tindih atau pemotongan. Ukuran ubin harus sama untuk seluruh lantai.',[
 N('Sisi ubin terbesar yang mungkin?',42,'Sisi membagi84dan126; yang terbesar FPB(84,126)=42.',unit=' cm',wrong=[21,28,63]),
 N('Berapa ubin diperlukan jika memakai ukuran terbesar?',6,'Ada84/42=2baris dan126/42=3kolom, sehingga6ubin.',unit=' ubin',wrong=[5,12,9]),
 N('Jika sisi ubin tidak boleh melebihi20cm, berapa ukuran terbesar yang masih memenuhi?',14,'Pembagi42yang tidak lebih dari20:1,2,3,6,7,14. Terbesar14.',unit=' cm',wrong=[20,21,12]),
 N('Ada berapa pilihan ukuran sisi bulat positif yang dapat dipakai?',8,'Pembagi42adalah1,2,3,6,7,14,21,42. Semua membagi kedua sisi lantai.'),
 N('Jika memilih sisi21cm, berapa ubin diperlukan?',24,'Empat baris dikali enam kolom menghasilkan24ubin.',unit=' ubin',wrong=[12,18,6])])
 C(1,'Suatu bilangan bulat N lebih dari100dan kurang dari200. Jika dibagi6sisanya5, dibagi8sisanya7, dan dibagi5sisanya2. Ketiga syarat berlaku sekaligus.',[
 N('Tentukan N.',167,'Dua syarat pertama memberi N+1 kelipatan24. Di rentang itu119,143,167,191; hanya167bersisa2saat dibagi5.',wrong=[119,143,191]),
 N('Tambahan terkecil agar N menjadi kelipatan6sekaligus8?',1,'N+1=168merupakan kelipatan24, sehingga tambahan1cukup.'),
 N('Berapa FPB dari N+1 dan120?',24,'FPB168dan120adalah24.',wrong=[12,48,6]),
 N('Jika rentang menjadi100<N<300, berapa bilangan memenuhi?',2,'Solusinya167dan287; pola ketiga sisa berulang tiap120.',wrong=[1,3,4]),
 N('Berapa selisih dua solusi berurutan bila rentang tidak dibatasi?',120,'Selisih harus kelipatan6,8dan5. KPK ketiganya120.',wrong=[24,30,240])])
 C(1,'Lima bilangan ganjil positif berurutan berjumlah225. Setiap bilangan berikutnya lebih besar2dari sebelumnya. Pertanyaan KPK memakai bilangan pertama dan terakhir dari kelompok itu.',[
 N('Bilangan terbesar berapa?',49,'Rata-rata sekaligus bilangan tengah45; urutannya41,43,45,47,49.'),
 N('Jumlah tiga bilangan tengah berapa?',135,'Tiga bilangan tengah43+45+47=135.',wrong=[129,141,225]),
 N('FPB kelima bilangan berapa?',1,'Dua ganjil berurutan seperti41dan43sudah saling prima, sehingga faktor bersama semua hanya1.'),
 N('KPK bilangan pertama dan terakhir berapa?',2009,'FPB41dan49=1. KPK=41×49=2009.',wrong=[90,2000,1960]),
 N('Lima bilangan ganjil berikutnya, mulai sesudah49, berjumlah berapa?',275,'Kelompok berikut51,53,55,57,59; jumlahnya5×55=275.',wrong=[235,250,225])])
 C(1,'Dua bilangan bulat positif a<b mempunyai FPB12dan jumlah132. Tuliskan a=12x dan b=12y. x dan y harus saling prima, x<y, dan x+y=11.',[
 N('Ada berapa pasangan a,b?',5,'Pasangan x,y:1/10,2/9,3/8,4/7,5/6. Semuanya saling prima.'),
 N('KPK terbesar yang mungkin berapa?',360,'KPK=12xy. Produk terbesar pada x=5,y=6, jadi12×30=360.',wrong=[120,720,132]),
 Q('Pasangan yang memberi KPK terbesar?','60 dan 72',['12 dan 120','24 dan 108','48 dan 84'],'Pasangan x,y paling dekat5dan6memberi produk terbesar untuk jumlah tetap11.'),
 N('KPK terkecil yang mungkin berapa?',120,'Produk xy terkecil1×10, sehingga KPK12×10=120.',wrong=[12,132,240]),
 Q('Dapatkah dua bilangan berjumlah132mempunyai FPB24?','tidak, karena jumlah dua kelipatan24juga harus kelipatan24',['ya, karena132lebih besar dari24','ya, cukup salah satunya kelipatan24','ya, semua jumlah punya FPBapa pun'],'132bukan kelipatan24, jadi kedua bilangan tidak mungkin sama-sama kelipatan24.')])
 C(2,'Tangki mula-mula penuh. Hari pertama diambil1/3isinya. Hari kedua diambil1/4dari sisa setelah hari pertama, bukan1/4kapasitas awal. Setelah itu tersisa24liter.',[
 N('Berapa kapasitas tangki?',48,'Sisa=(2/3)×(3/4)=1/2kapasitas, sehingga kapasitas24×2=48.',unit=' liter',wrong=[36,72,96]),
 N('Air yang diambil pada hari pertama?',16,'Sepertiga dari48adalah16.',unit=' liter'),
 N('Air yang diambil pada hari kedua?',8,'Sisa hari pertama32; seperempatnya8.',unit=' liter',wrong=[12,6,16]),
 N('Pecahan kapasitas awal yang tersisa setelah kedua pengambilan?',F(1,2),'Dua pertiga dikalikan tiga perempat menjadi setengah.',wrong=[F(5,12),F(7,12),F(1,3)]),
 N('Jika kemudian ditambah8liter, berapa bagian kapasitas yang terisi?',F(2,3),'Isi menjadi32dari48liter, yaitu2/3.',wrong=[F(1,2),F(3,4),F(5,6)])])
 C(2,'Pada model harga untuk latihan, satu barang berharga200000unit uang. Diskon20%diberikan dahulu, lalu diskon10%dari harga sesudah diskon pertama. Tidak ada biaya lain kecuali disebutkan pada pertanyaan.',[
 N('Harga setelah kedua diskon?',144000,'Sesudah20%harga160000; kurangi10%dari160000yaitu16000, hasil144000.',unit=' unit uang',wrong=[140000,160000,180000]),
 N('Diskon gabungan setara berapa persen dari harga awal?',28,'Potongan56000dari200000setara28%, bukan30%.',unit='%',wrong=[30,20,10]),
 N('Harga tepat sebelum diskon kedua?',160000,'Diskon pertama menyisakan80%×200000=160000.',unit=' unit uang'),
 N('Tiga barang dibeli dengan pola diskon itu, lalu potongan total tambahan12000. Jumlah dibayar?',420000,'Tiga kali144000=432000, lalu kurangi12000menjadi420000.',unit=' unit uang',wrong=[432000,408000,428000]),
 N('Bandingkan dengan diskon tunggal30%. Berapa lebih mahal harga diskon berurutan?',4000,'Diskon30%memberi140000;144000−140000=4000.',unit=' unit uang',wrong=[2000,6000,16000])])
 C(2,'Dua wadah masing-masing berkapasitas500mL. A terisi2/5kapasitas, B terisi0,6kapasitas. Seluruh isinya dipindah ke wadah C berkapasitas1liter tanpa tumpah.',[
 N('Isi A mula-mula?',200,'Dua perlima dari500mL adalah200mL.',unit=' mL'),
 N('Isi B mula-mula?',300,'Nol koma enam kali500mL adalah300mL.',unit=' mL'),
 N('Bagian C yang terisi setelah pemindahan?',F(1,2),'Jumlah200+300=500mL dari1000mL, yaitu1/2.',wrong=[F(2,5),F(3,5),F(4,5)]),
 N('Jika ditambah1/4liter lagi, berapa bagian C terisi?',F(3,4),'Tambahan250mL membuat750mL dari1000mL.',wrong=[F(1,2),F(2,3),F(4,5)]),
 N('Dari isi terakhir, diambil2/5. Berapa mL tersisa?',450,'Dua perlima750=300diambil;750−300=450.',unit=' mL',wrong=[300,500,600])])
 C(2,'Survei rekaan membagi seluruh peserta ke tiga pilihan yang tidak tumpang tindih. Sebanyak1/4memilihP,2/5memilihQ, dan sisanya memilihR. Jumlah pemilihR adalah21orang.',[
 N('Jumlah seluruh peserta?',60,'BagianR=1−1/4−2/5=7/20. Jika7/20setara21, keseluruhan60.',unit=' orang',wrong=[48,84,70]),
 N('Berapa pemilihP?',15,'Seperempat dari60adalah15.',unit=' orang'),
 N('Berapa pemilihQ?',24,'Dua perlima dari60adalah24.',unit=' orang'),
 N('Jumlah pemilihP merupakan berapa bagian jumlah pemilihQ?',F(5,8),'15/24disederhanakan menjadi5/8.',wrong=[F(1,4),F(2,5),F(8,5)]),
 N('Dua pemilihRberalih keP. Berapa bagian seluruh peserta kini memilihP?',F(17,60),'Pmenjadi17sementara total60tetap.',wrong=[F(17,58),F(15,60),F(19,60)])])
 C(2,'Pada garis bilangan, ujung kiriA=3/5dan kananB=7/8. TitikTtepat di tengah A dan B. Selisih dibaca sebagai jarak positif pada garis bilangan.',[
 N('Nilai T berapa?',F(59,80),'T=(3/5+7/8)/2=(24/40+35/40)/2=59/80.',wrong=[F(59,40),F(11,40),F(3,4)]),
 N('Jarak A ke B?',F(11,40),'7/8−3/5=35/40−24/40=11/40.',wrong=[F(4,3),F(4,40),F(59,40)]),
 Q('Mana lebih dekat keT:3/4atau5/8?','3/4',['5/8','keduanya sama jauh','tidak dapat dibandingkan'],'3/4=60/80berjarak1/80dari59/80;5/8=50/80berjarak9/80.'),
 N('Jika ruasABdibagi lima sama panjang, panjang satu bagian?',F(11,200),'Jarak11/40dibagi5menjadi11/200.',wrong=[F(11,8),F(11,45),F(1,5)]),
 N('Jika nilai B ditambah0,125, hasilnya berapa?',1,'0,125=1/8;7/8+1/8=1.',wrong=[F(9,8),F(3,4),F(7,8)])])
 C(2,'Dana rekaan dipakai bertahap:2/5dana awal, lalu1/3dari sisa, lalu25%dari sisa terakhir. Tidak ada tambahan dana. Sesudah tiga pengeluaran masih ada18unit uang.',[
 N('Dana awal berapa?',60,'Sisa awal×3/5×2/3×3/4=3/10awal;18÷3/10=60.',unit=' unit uang',wrong=[40,54,72]),
 N('Pengeluaran pertama?',24,'Dua perlima dari60adalah24.',unit=' unit uang'),
 N('Pengeluaran kedua?',12,'Sisa36; sepertiga36adalah12.',unit=' unit uang'),
 N('Pengeluaran ketiga?',6,'Sisa24;25%×24=6.',unit=' unit uang'),
 N('Bagian dana awal yang sudah digunakan?',F(7,10),'Sisa3/10, jadi terpakai7/10.',wrong=[F(3,10),F(2,5),F(3,4)])])
 C(2,'Empat pita panjangnya1,21m;1,22m;1,23m;1,24m. Untuk pembulatan satu angka di belakang koma, digit berikutnya5atau lebih dibulatkan naik. Jumlah tepat tidak dihitung dari angka yang sudah dibulatkan.',[
 N('Jumlah tepat seluruh panjang?',F(49,10),'1,21+1,22+1,23+1,24=4,90.',unit=' m',decimal=True,wrong=[F(48,10),5,F(491,100)]),
 N('Jika setiap pita dibulatkan lebih dahulu lalu dijumlah, hasilnya?',F(48,10),'Masing-masing menjadi1,2; empat kali1,2=4,8.',unit=' m',decimal=True),
 N('Selisih jumlah tepat dengan jumlah hasil pembulatan tiap pita?',F(1,10),'4,9−4,8=0,1.',unit=' m',decimal=True),
 N('Pita1,25makan dibulatkan menjadi berapa menurut aturan?',F(13,10),'Digit perseratus5membulatkan1,2ke1,3.',unit=' m',decimal=True,wrong=[F(12,10),F(125,100),F(14,10)]),
 Q('Mengapa dua cara menjumlah dapat berbeda?','pembulatan tiap bagian mengubah nilai sebelum penjumlahan',['jumlah tepat selalu sama dengan semua jumlah perkiraan','pita berubah panjang fisik saat ditulis','tanda koma membuat operasi penjumlahan tak berlaku'],'Pengurangan kecil pada tiap pembulatan dapat terkumpul dalam jumlah akhir.')])
 C(2,'Dua pita berjumlah panjang1,5m. PitaPlebih panjang0,3mdaripadaQ. Semua ukuran dinyatakan tepat dalam model, bukan hasil pembulatan.',[
 N('Panjang P?',F(9,10),'Jumlah ditambah selisih lalu dibagi2:(1,5+0,3)/2=0,9.',unit=' m',decimal=True),
 N('Panjang Q?',F(3,5),'(1,5−0,3)/2=0,6.',unit=' m',decimal=True),
 N('Hasil kali bilangan panjang P dan Q dalam meter?',F(27,50),'0,9×0,6=0,54.',decimal=True,wrong=[F(15,10),F(54,10),F(3,10)]),
 N('Bilangan panjang P dibagi panjang Q berapa?',F(3,2),'0,9÷0,6=1,5.',decimal=True,wrong=[F(6,10),F(9,10),F(3,10)]),
 N('Panjang P berapa persen dari jumlah kedua pita?',60,'0,9/1,5=3/5=60%.',unit='%',wrong=[90,40,150])])
