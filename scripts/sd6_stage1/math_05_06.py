from math_author import *
def cases():
 C(5,'Bangun L dibuat dari persegi panjang12cm×10cm dengan memotong persegi panjang4cm×3cm tepat di pojok kanan atas. Sisi potongan sejajar sisi luar. Pertanyaan perubahan potongan selalu memakai persegi panjang awal yang sama.',[
 N('Luas bangun L?',108,'Luas awal120dikurangi potongan12menjadi108.',unit=' cm²',wrong=[120,132,98]),
 N('Keliling bangun L?',44,'Dua ruas luar yang hilang diganti ruas dalam sama panjang. Keliling tetap2×(12+10)=44.',unit=' cm',wrong=[38,50,58]),
 N('Jika potongan4×3dipindah ke tengah sisi atas sehingga bukan di pojok, keliling baru?',50,'Potongan tengah menambah dua sisi kedalaman3. Keliling44+6=50.',unit=' cm',wrong=[44,38,56]),
 N('Jika persegi panjang4×3justru ditempel di luar tanpa tumpang tindih luas, berapa luas gabungannya?',132,'120+12=132; sisi tempel tidak memengaruhi jumlah luas.',unit=' cm²',wrong=[108,120,144]),
 N('Bangun Lmula-mula diubah menjadi persegi panjang sama luas dengan lebar9cm. Panjangnya?',12,'Luas108dibagi lebar9memberi panjang12.',unit=' cm',wrong=[9,10,18])])
 C(5,'Bingkai berbentuk persegi panjang memiliki ukuran luar18cm×14cm. Lebar bingkai sama pada semua sisi, yaitu2cmke arah dalam. Bagian tengah berlubang dan tidak termasuk bahan bingkai.',[
 N('Luas bahan satu bingkai?',112,'Ukuran lubang14×10, luas140. Luas luar252; bahan252−140=112.',unit=' cm²',wrong=[140,252,128]),
 N('Keliling lubang tengah?',48,'Ukuran dalam18−4=14dan14−4=10; keliling2×24=48.',unit=' cm',wrong=[64,56,40]),
 N('Jumlah panjang tepi luar dan dalam?',112,'Tepi luar64dan dalam48; jumlah112.',unit=' cm',wrong=[64,48,128]),
 N('Dengan ukuran luar sama, jika lebar bingkai1cm, luas bahannya?',60,'Lubang16×12=192;252−192=60.',unit=' cm²',wrong=[56,112,64]),
 N('Bahan untuk dua bingkai lebar2cm tanpa sisa potongan tambahan?',224,'Dua bingkai masing-masing112cm², total224cm².',unit=' cm²',wrong=[252,280,240])])
 C(5,'Pada kertas koordinat bersatuan cm, persegi panjang A membentang x=0sampai8,y=0sampai6. B membentang x=5sampai11,y=2sampai7. Semua sisi horizontal/vertikal. Luas gabungan menghitung daerah tumpang tindih sekali; keliling hanya garis batas luar gabungan.',[
 N('Luas gabungan?',66,'A48,B30, tumpang tindih lebar3tinggi4=12. Gabungan48+30−12=66.',unit=' cm²',wrong=[78,54,60]),
 N('Luas daerah tumpang tindih?',12,'Rentang bersama x5..8lebar3dan y2..6tinggi4, jadi12.',unit=' cm²',wrong=[18,15,24]),
 N('Keliling garis luar gabungan?',36,'Ikuti ruas luar8+2+3+5+6+1+5+6=36.',unit=' cm',wrong=[50,38,34]),
 N('Luas yang berada tepat pada satu persegi panjang, bukan keduanya?',54,'Jumlah luas48+30dikurangi dua kali overlap12, hasil54.',unit=' cm²',wrong=[66,78,42]),
 N('Jika luas A dan B langsung dijumlah tanpa koreksi, berapa kelebihan hasilnya terhadap luas gabungan?',12,'Daerah overlap12dihitung dua kali pada jumlah mentah, sehingga kelebihan12.',unit=' cm²',wrong=[24,6,30])])
 C(5,'Sebuah gambar rumah datar terdiri atas persegi panjang lebar12cmtinggi5cm dan segitiga siku-siku di atas seluruh sisi12cm. Segitiga mempunyai alas12cm, tinggi9cm, dan sisi miring15cm. Sudut siku-siku berada di ujung kiri alas. Kedua bagian hanya berbagi alas, tidak tumpang tindih luas.',[
 N('Luas seluruh bangun?',114,'Persegi panjang60ditambah segitiga1/2×12×9=54, jumlah114.',unit=' cm²',wrong=[168,108,120]),
 N('Keliling garis luar?',46,'Sisi luar12+5+15+(5+9)=46; alas segitiga di dalam tidak ikut.',unit=' cm',wrong=[70,58,34]),
 N('Luas segitiga di atas bagian persegi panjang?',54,'Setengah alas12dikali tinggi9=54.',unit=' cm²',wrong=[108,60,45]),
 N('Jika tinggi persegi panjang menjadi7cm dan segitiga tetap, luas gabungan?',138,'Persegi panjang84ditambah segitiga54menjadi138.',unit=' cm²',wrong=[114,168,126]),
 N('Jumlah keliling dua bagian terpisah lebih besar berapa daripada keliling gabungan?',24,'Sisi bersama12dihitung dua kali saat terpisah, sehingga dikurangi24.',unit=' cm',wrong=[12,9,15])])
 C(5,'Lantai tersusun10baris×10kolom petak persegi. Setiap petak bersisi5cm. Bagian tengah6×6petak tidak dipasang bahan khusus; sisanya membentuk bingkai selebar2petak di semua sisi. Semua petak tetap mempunyai ukuran sama.',[
 N('Berapa petak menjadi bingkai?',64,'Seluruh100dikurangi tengah36, tersisa64.',unit=' petak',wrong=[36,40,60]),
 N('Luas bingkai sebenarnya?',1600,'Setiap petak25cm². Total64×25=1600cm².',unit=' cm²',wrong=[320,2500,900]),
 N('Keliling luar bingkai?',200,'Sisi luar10×5=50cm; keliling4×50=200cm.',unit=' cm',wrong=[40,100,160]),
 N('Keliling lubang tengah?',120,'Sisi tengah6×5=30cm; keliling120cm.',unit=' cm',wrong=[24,60,180]),
 N('Total panjang kedua tepi bingkai?',320,'Tepi luar200dan dalam120dijumlah320cm.',unit=' cm',wrong=[80,200,1600])])
 C(5,'Bangun U berasal dari persegi panjang14cm×10cm. Dari tengah sisi atas dipotong takikan lebar6cmdan dalam7cm. Takikan tidak menyentuh sisi kiri, kanan atau bawah. Dua lengan tersisa sama lebar4cm; pita alas setinggi3cm.',[
 N('Luas bangun U?',98,'Luas luar140dikurangi takikan42menjadi98.',unit=' cm²',wrong=[140,42,84]),
 N('Kelilingnya?',62,'Keliling awal48bertambah dua kedalaman7, jadi62.',unit=' cm',wrong=[48,76,56]),
 N('Luas gabungan dua lengan di atas pita alas?',56,'Dua lengan masing-masing4×7=28; jumlah56.',unit=' cm²',wrong=[28,42,70]),
 N('Luas pita alas?',42,'Panjang14dikali tinggi3=42.',unit=' cm²',wrong=[21,28,98]),
 N('Jika takikan hanya sedalam5cm dengan lebar tetap6cm, luas bangun tersisa?',110,'Luas yang dipotong6×5=30;140−30=110.',unit=' cm²',wrong=[98,100,120])])
 C(5,'Persegi panjang mempunyai keliling36cm. Kedua sisinya bilangan bulat positif sentimeter. Menukar panjang dan lebar dianggap pasangan yang sama, sehingga ambil panjang≥lebar. Persegi diizinkan kecuali pertanyaan melarangnya.',[
 N('Luas terbesar yang mungkin?',81,'Jumlah sisi berdekatan18. Produk terbesar saat9×9=81.',unit=' cm²',wrong=[80,90,72]),
 N('Jika harus bukan persegi, luas terbesar?',80,'Pasangan paling dekat yang berbeda10dan8memberi80.',unit=' cm²',wrong=[81,72,85]),
 N('Luas terkecil?',17,'Pasangan1dan17memberi17; semua pasangan lain mempunyai produk lebih besar.',unit=' cm²',wrong=[18,9,16]),
 N('Ada berapa pasangan ukuran yang kedua sisinya kelipatan3?',3,'Pasangannya3/15,6/12,9/9. Menukar sisi tidak dihitung lagi.',wrong=[2,4,6]),
 Q('Pasangan yang menghasilkan luas72cm²?','12 cm dan 6 cm',['9 cm dan 8 cm','18 cm dan 4 cm','16 cm dan 2 cm'],'12+6=18dan12×6=72. Opsi lain tidak memenuhi kedua syarat.')])
 C(5,'Halaman persegi panjang20m×16m dilalui dua jalur tegak lurus. Jalur mendatar selebar2m sepanjang20m; jalur membujur selebar3m sepanjang16m. Persilangan kedua jalur berada sepenuhnya dalam halaman. Daerah jalur dihitung sekali pada persilangan.',[
 N('Luas seluruh jalur?',82,'Jalur40dan48, persilangan2×3=6. Gabungan40+48−6=82.',unit=' m²',wrong=[88,76,48]),
 N('Luas halaman di luar jalur?',238,'Luas320dikurangi82menjadi238.',unit=' m²',wrong=[232,244,320]),
 N('Jalur dilapisi ubin persegi sisi0,5m tanpa sisa. Berapa ubin?',328,'Luas ubin0,25m²;82÷0,25=328ubin.',unit=' ubin',wrong=[164,82,656]),
 N('Berapa luas yang dihitung dua kali jika kedua jalur langsung dijumlah?',6,'Persilangan2m×3m=6m².',unit=' m²',wrong=[12,5,8]),
 N('Jika semua jalur selain persilangannya diubah menjadi taman, tambahan luas taman?',76,'Seluruh jalur82dikurangi persilangan6yang tetap, tambahan76.',unit=' m²',wrong=[82,88,238])])
 C(6,'Tangki berbentuk balok mempunyai ukuran bagian dalam12cm×10cm×12cm. Air mula-mula setinggi6cm. Balok padat5cm×4cm×3cm dimasukkan dan terendam seluruhnya; tidak menyerap air atau menyebabkan tumpah. Luas alas tangki tetap120cm².',[
 N('Volume air mula-mula?',720,'Luas alas120dikali tinggi6=720cm³.',unit=' cm³',wrong=[1440,120,600]),
 N('Kenaikan tinggi permukaan akibat balok?',F(1,2),'Volume balok60cm³dibagi alas120cm²memberi0,5cm.',unit=' cm',decimal=True,wrong=[F(3,10),1,F(3,2)]),
 N('Tinggi permukaan sesudah balok masuk?',F(13,2),'Tinggi awal6ditambah0,5menjadi6,5cm.',unit=' cm',decimal=True),
 N('Balok diangkat, lalu120cm³air ditambahkan. Tinggi air sekarang?',7,'Air menjadi840cm³. Tinggi840/120=7cm.',unit=' cm',wrong=[F(15,2),6,8]),
 N('Kapasitas penuh tangki?',1440,'12×10×12=1440cm³.',unit=' cm³',wrong=[720,1200,1320])])
 C(6,'Kubus besar penuh tersusun5×5×5kubus satuan. Seluruh enam bidang luar dicat, lalu kubus satuan dipisahkan tanpa menambah cat pada bagian dalam. Banyak sisi terkena cat dinilai untuk setiap kubus kecil.',[
 N('Berapa kubus kecil tepat tiga sisinya dicat?',8,'Tepat tiga sisi terjadi pada delapan sudut.',unit=' kubus',wrong=[12,6,27]),
 N('Berapa yang tepat dua sisinya dicat?',36,'Pada12rusuk, tiap rusuk memiliki5−2=3kubus bukan sudut. Total36.',unit=' kubus',wrong=[60,44,24]),
 N('Berapa yang tepat satu sisinya dicat?',54,'Pada setiap bidang, bagian bukan rusuk3×3=9; enam bidang54.',unit=' kubus',wrong=[36,96,27]),
 N('Berapa yang tidak terkena cat?',27,'Bagian dalam3×3×3=27kubus.',unit=' kubus',wrong=[8,64,98]),
 N('Berapa yang sedikitnya dua sisinya dicat?',44,'Tepat dua36ditambah tepat tiga8=44.',unit=' kubus',wrong=[36,54,98])])
 C(6,'Balok A berukuran4cm×6cm×10cm. Balok B mempunyai alas8cm×5cm dan volume sama dengan A. Untuk pengisian kubus2cm, semua rusuk kubus harus sejajar rusuk kotak dan tidak boleh dipotong. Kedua balok padat dapat digabung tanpa tumpang tindih volume.',[
 N('Volume A?',240,'4×6×10=240cm³.',unit=' cm³',wrong=[120,480,20]),
 N('Tinggi B?',6,'Volume240dibagi luas alas40memberi tinggi6cm.',unit=' cm',wrong=[3,5,8]),
 N('Volume gabungan A dan B tanpa tumpang tindih?',480,'Keduanya240cm³sehingga total480cm³.',unit=' cm³',wrong=[240,400,960]),
 N('Berapa kubus sisi2cm mengisi A penuh?',30,'Banyaknya(4/2)×(6/2)×(10/2)=2×3×5=30.',unit=' kubus',wrong=[60,120,240]),
 Q('Apakah B dapat diisi penuh kubus2cm dengan aturan itu?','tidak, sisi5cm tidak habis dibagi2cm',['ya, karena volume B habis dibagi8','ya, karena A bisa diisi','tidak, karena B bukan balok'],'Pembagian volume saja belum cukup; ukuran sisi harus cocok untuk susunan sejajar tanpa potong.')])
 C(6,'Tumpukan kubus padat berlapis persegi: lapisan paling atas1×1, di bawahnya2×2, lalu3×3, dan alas4×4kubus. Tidak ada rongga; tiap lapisan tingginya satu kubus. Untuk ukuran sebenarnya, rusuk setiap kubus2cm.',[
 N('Banyak kubus seluruh tumpukan?',30,'1+4+9+16=30.',unit=' kubus',wrong=[16,64,24]),
 N('Jika ditambahkan alas baru5×5di bawahnya, jumlah kubus menjadi?',55,'Tumpukan lama30ditambah25menjadi55.',unit=' kubus',wrong=[45,125,50]),
 N('Banyak kubus tambahan untuk alas baru itu?',25,'Lapisan5×5memuat25kubus.',unit=' kubus',wrong=[5,20,30]),
 N('Volume sebenarnya tumpukan empat lapis mula-mula?',240,'Setiap kubus2³=8cm³;30×8=240cm³.',unit=' cm³',wrong=[60,120,480]),
 N('Tinggi tumpukan empat lapis?',8,'Empat lapis masing-masing2cm, tinggi8cm.',unit=' cm',wrong=[4,10,16])])
 C(6,'Kotak terbuka di atas mempunyai ukuran luar12cm×10cm×8cm. Dinding kiri, kanan, depan dan belakang masing-masing tebal1cm, dasar tebal1cm. Tinggi ruang dalam berhenti pada tepi atas kotak; tidak ada tutup. Semua sudut siku-siku.',[
 N('Kapasitas ruang dalam?',560,'Ukuran dalam10×8×7cm, volume560cm³.',unit=' cm³',wrong=[960,720,480]),
 N('Volume balok pembungkus menurut ukuran luar?',960,'12×10×8=960cm³.',unit=' cm³',wrong=[560,400,800]),
 N('Volume bahan kotak?',400,'Balok luar960dikurangi rongga560menjadi400cm³.',unit=' cm³',wrong=[1520,560,200]),
 N('Berapa volume isi ketika ruang dalam terisi setengah kapasitas?',280,'Setengah dari560cm³adalah280cm³.',unit=' cm³',wrong=[480,400,320]),
 N('Berapa kubus1cm mengisi ruang dalam tanpa celah?',560,'Ketiga ukuran dalam bulat10,8,7; banyak kubus1cm sama dengan volumenya560.',unit=' kubus',wrong=[400,960,280])])
 C(6,'Balok kayu12cm×8cm×6cm dipotong menjadi kubus sisi2cm. Rusuk potongan sejajar balok dan dianggap tidak ada bahan hilang oleh gergaji. Setelah dipisahkan, semua bidang kecil dihitung, termasuk yang semula di dalam balok.',[
 N('Jumlah potongan kubus2cm?',72,'6×4×3=72potongan.',unit=' kubus',wrong=[36,144,288]),
 N('Volume kayu sebelum dan sesudah dipotong?',576,'12×8×6=576cm³; pemotongan tanpa kehilangan bahan menjaga volume.',unit=' cm³',wrong=[72,288,1152]),
 N('Rusuk kubus terbesar yang dapat membagi ketiga ukuran tanpa sisa?',2,'FPB12,8,6adalah2.',unit=' cm',wrong=[4,6,1]),
 N('Jumlah luas semua permukaan potongan kubus2cm?',1728,'Satu kubus berluas6×4=24cm²;72×24=1728cm².',unit=' cm²',wrong=[432,576,864]),
 N('Berapa pertambahan luas permukaan dibanding balok utuh?',1296,'Luas awal2(96+72+48)=432. Tambahan1728−432=1296.',unit=' cm²',wrong=[1728,864,1152])])
 C(6,'Tangki A beralas30cm×20cm dan tinggi15cm. A terisi4/5kapasitas, lalu seluruh airnya dipindah ke tangki B beralas25cm×12cm dan tinggi40cm. Semua ukuran bagian dalam dan tidak ada tumpahan.',[
 N('Volume air yang dipindahkan?',7200,'Kapasitas A9000cm³;4/5nya7200cm³.',unit=' cm³',wrong=[9000,6000,4800]),
 N('Tinggi air dalam B sesudah pemindahan?',24,'Alas B300cm²;7200/300=24cm.',unit=' cm',wrong=[12,30,36]),
 N('Kapasitas B?',12000,'25×12×40=12000cm³.',unit=' cm³',wrong=[9000,7200,3000]),
 N('Ruang volume B yang masih kosong?',4800,'12000−7200=4800cm³.',unit=' cm³',wrong=[7200,3000,6000]),
 N('Tambahan air agar tinggi B menjadi30cm, bukan sampai penuh?',1800,'Kenaikan6cm pada alas300cm²memerlukan1800cm³.',unit=' cm³',wrong=[4800,9000,600])])
 C(6,'Kerangka balok mempunyai jumlah seluruh12rusuk48cm. Ukuran panjang, lebar dan tinggi berupa bilangan bulat positif. Menukar urutan ketiga ukuran tidak membuat bentuk ukuran baru. Karena tiap ukuran muncul empat kali, jumlah panjang+lebar+tinggi=12cm.',[
 N('Volume terbesar yang mungkin?',64,'Untuk jumlah sisi12, produk terbesar pada4×4×4=64; dapat diperiksa semua pasangan ukuran bulat.',unit=' cm³',wrong=[60,72,48]),
 N('Volume terkecil yang mungkin?',10,'Ukuran10,1,1memberi volume10, paling kecil pada ukuran positif dengan jumlah12.',unit=' cm³',wrong=[12,1,9]),
 N('Jika tinggi ditetapkan2cm, volume terbesar?',50,'Dua ukuran lain berjumlah10; maksimum5×5. Volume5×5×2=50.',unit=' cm³',wrong=[64,48,40]),
 N('Jika ketiga ukuran wajib berbeda, volume terbesar?',60,'Ukuran5,4,3memberi60; enumerasi tiga ukuran positif berbeda dengan jumlah12tidak memberi produk lebih besar.',unit=' cm³',wrong=[64,54,50]),
 N('Ada berapa pilihan ukuran balok jika urutan diabaikan dan ukuran sama diperbolehkan?',12,'Enumerasi p≥l≥t≥1dan p+l+t=12memberi12pilihan.',unit=' pilihan',wrong=[10,15,18])])
