import csv,pathlib,json,hashlib,random,collections,itertools,math
OUT=pathlib.Path('/www/wwwroot/study/docs/kurikulum/kelas-03-sd/bank-soal/matematika/03-kelipatan-dan-faktor-awal')
def factors(n):return [x for x in range(1,n+1) if n%x==0]
def multiples(k,low,high):return [n for n in range(low,high+1) if n%k==0]
DATA='''mudah|Dua belas kancing disusun dalam baris sama banyak. Mana banyak baris yang tidak menyisakan kancing?|3|5|7|8|12 dapat disusun menjadi3baris masing-masing4kancing. Pilihan lain tidak membagi12tanpa sisa.
mudah|Angka setelah 6, 12, 18, 24 pada daftar kelipatan positif 6 ialah ...|30|28|32|36|Setiap langkah menambah6. Setelah24ialah30.
mudah|Kotak hadiah berisi 5 permen. Jumlah permen dalam 4 kotak merupakan kelipatan 5, yaitu ...|20|9|15|25|Empat kelompok5berjumlah20;20termasuk kelipatan5.
mudah|Bilangan 4 merupakan faktor 20 karena ...|20 dapat dibagi 4 tanpa sisa|4 lebih kecil daripada 20|20 selalu berakhir 0|4 dan 20 keduanya mempunyai angka genap|20=4×5. Pembagian20oleh4menghasilkan5tanpa sisa.
mudah|Mana yang bukan faktor positif 15?|4|1|3|5|Faktor15ialah1,3,5,15. Angka4tidak membagi15tanpa sisa.
mudah|Sembilan belas manik akan diisi 3 manik tiap kantong. Agar seluruh kantong penuh tanpa sisa, jumlah manik harus ...|ditambah 2|ditambah 1|dikurangi 2|dikurangi 3|Kelipatan3terdekat di atas19adalah21,sehingga perlu tambahan2.
mudah|Lima kelipatan positif pertama 4 ialah 4, 8, 12, 16, dan ...|20|18|22|24|Kelipatan kelima4adalah4×5=20.
mudah|Dua puluh empat telur dapat dibagi sama rata kepada 6 orang. Fakta ini menunjukkan ...|6 adalah faktor 24|24 adalah faktor 6|6 adalah kelipatan 24|24 tidak habis dibagi 6|24÷6=4tanpa sisa, sehingga6faktor24.
mudah|Faktor terbesar dari 18 ialah ...|18|9|6|36|Setiap bilangan positif membagi dirinya sendiri. Tidak ada faktor positif18yang melebihi18.
mudah|Bilangan terkecil yang menjadi faktor setiap bilangan positif adalah ...|1|0|2|10|Membagi bilangan positif dengan1memberi bilangan itu sendiri tanpa sisa.
mudah|Sebuah bel berbunyi tiap 7 menit. Jika dihitung sejak mulai, bunyi ketiga setelah mulai terjadi pada menit ...|21|14|28|10|Bunyi setelah mulai terjadi pada7,14,21menit. Yang ketiga pada21menit.
mudah|Bilangan mana yang ada pada daftar kelipatan positif 9?|45|43|46|49|45=9×5, sedangkan pilihan lain bukan hasil kali9dengan bilangan cacah positif.
mudah|Empat belas kartu disusun dua baris sama panjang. Isi setiap baris ...|7|6|8|12|14÷2=7. Dua baris7memuat seluruh14kartu.
mudah|Mana daftar lengkap faktor positif 10?|1, 2, 5, 10|1, 5, 10|2, 4, 5, 10|1, 2, 10, 20|Pasangan hasil kali10adalah1×10dan2×5. Jadi faktor lengkapnya1,2,5,10.
mudah|Daftar 8, 16, 24, 32 berisi kelipatan ...|8|6|7|9|Setiap bilangan pada daftar adalah8dikali1,2,3,atau4.
mudah|Sebuah wadah berisi 21 benda. Kelompok berukuran berapa dapat dibuat tanpa sisa?|7|4|5|8|21÷7=3kelompok tepat. Ketiga ukuran lain meninggalkan sisa.
mudah|Apakah 25 termasuk kelipatan positif 5?|ya, karena 5 × 5 = 25|tidak, karena 25 lebih besar dari 5|ya, karena semua angka ganjil kelipatan 5|tidak, karena 25 bukan bilangan genap|Kelipatan5diperoleh dari5dikali bilangan positif;5×5=25.
mudah|Mana dua bilangan yang sama-sama faktor 16?|2 dan 8|3 dan 8|4 dan 6|5 dan 16|16÷2=8dan16÷8=2. Kedua pembagian tanpa sisa.
mudah|Bilangan 36 ada pada daftar kelipatan 6 yang keberapa jika dimulai dari 6?|6|5|7|9|6×6=36,sehingga36kelipatan positif keenam6.
mudah|Dua belas pot dapat disusun menjadi 4 baris berisi 3 pot. Jika baris dan kolom ditukar, susunannya menjadi ...|3 baris berisi 4 pot|4 baris berisi 4 pot|3 baris berisi 3 pot|12 baris berisi 4 pot|Penukaran baris-kolom mengubah4×3menjadi3×4,jumlah tetap12.
mudah|Kelipatan positif 3 yang tepat sebelum 30 ialah ...|27|28|29|24|Daftar kelipatan3bergerak dengan selisih3. Sebelum30adalah27.
mudah|Pada perkalian 5 × 6 = 30, kedua faktor yang ditunjukkan ialah ...|5 dan 6|5 dan 30|6 dan 30|1 dan 30 saja|5dan6merupakan bilangan yang dikalikan. Hasilnya30.
mudah|Banyak siswa pada barisan berisi 4 orang per baris dapat berupa ...|28|26|27|30|28=4×7, sehingga dapat dibuat7baris penuh.
mudah|Mana faktor positif 27 selain 1 dan 27?|3|2|4|5|27=3×9,sehingga3dan9juga faktor27. Di antara pilihan,hanya3yang memenuhi.
mudah|Bilangan 12 dan 18 sama-sama habis dibagi ...|6|4|5|8|12=6×2dan18=6×3. Jadi keduanya habis dibagi6.
mudah|Pola kelipatan positif 10 bertambah ... setiap langkah.|10|1|5|100|Kelipatannya10,20,30,...;dua bilangan berurutan pada daftar berselisih10.
mudah|Enam belas balok dibagi dalam kelompok berisi 4. Banyak kelompok penuh ...|4|3|5|12|16÷4=4. Semua balok terpakai tanpa sisa.
mudah|Mana yang merupakan kelipatan 2 tetapi bukan kelipatan 4?|18|16|20|24|18genap dan habis dibagi2,tetapi18÷4masih bersisa2.
mudah|Faktor positif dari 7 adalah ...|1 dan 7|1, 2, dan 7|7 dan 14|1, 7, dan 21|Tidak ada bilangan2sampai6yang membagi7tanpa sisa. Hanya1dan7.
mudah|Sebuah daftar dimulai 11, 22, 33. Bilangan berikutnya ...|44|40|43|55|Daftar kelipatan11bertambah11setiap langkah, sehingga berikutnya44.
sedang|Mana daftar lengkap faktor positif 24?|1, 2, 3, 4, 6, 8, 12, 24|1, 2, 3, 4, 6, 12, 24|1, 2, 4, 6, 8, 12, 24|1, 2, 3, 4, 5, 6, 8, 24|Pasangan hasil kali24ialah1×24,2×12,3×8,4×6. Delapan bilangan itu merupakan seluruh faktor24.
sedang|Ada berapa kelipatan positif 7 yang kurang dari 40?|5|4|6|7|Kelipatannya7,14,21,28,35. Berikutnya42sudah lebih dari40.
sedang|Tiga puluh benda akan dibagi sama rata. Mana banyak kelompok yang mungkin jika harus lebih dari 4 tetapi kurang dari 10?|5 dan 6|5 dan 8|6 dan 9|7 dan 9|Faktor30di antara5dan9ialah5dan6;30÷5=6dan30÷6=5.
sedang|Bilangan mana kelipatan 4 sekaligus 6?|36|32|34|38|36=4×9dan6×6. Pilihan lain tidak memenuhi kedua pembagian.
sedang|Pita panjang 35 cm dipotong sama panjang tanpa sisa. Setiap potongan lebih dari 5 cm dan kurang dari 10 cm. Panjang tiap potongan ...|7|6|8|9|Faktor35ialah1,5,7,35. Satu-satunya dalam batas yang diminta7cm.
sedang|Sebuah bel berbunyi setiap 8 menit. Dalam 35 menit setelah bunyi awal, berapa kali bel berbunyi lagi?|4|3|5|8|Sesudah awal,bunyi terjadi pada menit8,16,24,32. Menit40belum termasuk.
sedang|Tambahan terkecil pada 46 agar menjadi kelipatan 9 adalah ...|8|7|9|10|Kelipatan9yang melebihi46dan paling dekat ialah54. Tambahannya54−46=8.
sedang|Pengurangan terkecil dari 53 agar tersisa kelipatan 8 yang positif adalah ...|5|4|6|7|Kelipatan8terbesar di bawah53adalah48. Kurangi53−48=5.
sedang|Mana faktor 36 yang tidak menjadi faktor 24?|9|2|3|6|36÷9=4,tetapi24÷9bersisa. Angka2,3,6membagi kedua bilangan.
sedang|Bilangan antara 20 dan 40 habis dibagi 5 dan 3. Bilangan itu ...|30|25|35|36|Kelipatan5dalam batas itu25,30,35. Hanya30juga kelipatan3.
sedang|Empat puluh delapan ubin disusun persegi panjang. Jika sisi pendeknya 6 ubin, sisi panjangnya ...|8|7|9|12|Jumlahubin6×sisipanjang=48,sehingga sisi panjang48÷6=8.
sedang|Kelipatan positif 6 yang kelima lebih besar berapa daripada kelipatan positif 4 yang kelima?|10|2|8|20|Kelipatan kelima6ialah30dan kelipatan kelima4ialah20. Selisihnya10.
sedang|Sebuah bilangan mempunyai pasangan faktor 1 dan 28, 2 dan 14, 4 dan 7. Ada berapa faktor positif yang berbeda?|6|3|5|8|Ketiga pasangan memuat1,2,4,7,14,28;semuanya berbeda,sehingga ada6.
sedang|Daftar faktor 18 adalah 1, 2, 3, 6, 9, 18. Mana pasangan yang hasil kalinya bukan 18?|3 dan 9|1 dan 18|2 dan 9|3 dan 6|3×9=27,bukan18. Ketiga pasangan lain menghasilkan18.
sedang|Sebuah nomor berada setelah 40 dan sebelum 60. Nomor itu kelipatan 7 dan genap. Nomor yang dimaksud ...|42 atau 56|42 atau 49|49 atau 56|hanya 49|Kelipatan7dalam batas itu42,49,56. Nomor genapnya42dan56.
sedang|Manakah bilangan yang hanya memiliki dua faktor positif?|13|9|15|21|13hanya habis dibagi1dan13. Angka9,15,21memiliki faktor lain.
sedang|Satu kantong berisi 6 manik. Dua puluh kantong disusun. Ada berapa manik pada 3 kantong terakhir?|18|12|20|120|Setiap kantongtetap6manik. Tiga kantong berisi3×6=18,meskipun jumlah seluruh kantong20.
sedang|Jika daftar kelipatan 8 dimulai dari 8, bilangan 72 berada pada urutan ...|9|8|10|12|72÷8=9. Jadi72adalah kelipatan positif kesembilan8.
sedang|Dari bilangan 12, 16, 20, dan 24, mana yang bukan faktor 48?|20|12|16|24|48÷20tidak bulat,sedangkan48dibagi12,16,24masing-masing4,3,2.
sedang|Nomor kursi diberi tanda setiap kelipatan 5 dari 1 sampai 32. Berapa nomor ditandai?|6|5|7|8|Nomor5,10,15,20,25,30ditandai. Ada6nomor.
sedang|Sebuah bilangan adalah faktor 40 dan lebih besar dari 8 tetapi kurang dari 30. Apa saja kemungkinannya?|10 dan 20|10 dan 25|16 dan 20|20 dan 24|Faktor40ialah1,2,4,5,8,10,20,40. Yang memenuhi kedua batas ialah10dan20.
sedang|Pada daftar kelipatan 3, 4, dan 5, bilangan 60 muncul pada ketiganya. Mana alasan yang benar?|60 dibagi 3, 4, dan 5 semuanya tanpa sisa|60 lebih besar daripada ketiganya|60 mempunyai angka 0 di satuan|semua bilangan genap ada di ketiga daftar|60=3×20=4×15=5×12. Jadi60merupakan kelipatan masing-masing.
sedang|Persegi panjang tersusun atas 42 petak. Salah satu sisinya 7 petak. Jika sisinya ditukar, jumlah petaknya ...|42|6|7|49|Susunan6×7dan7×6memiliki jumlah sama42petak.
sedang|Manakah kelipatan positif 12 terkecil yang lebih dari 50?|60|48|54|72|Kelipatan12berurutan48,60,72. Yang pertama melebihi50ialah60.
sedang|Lima puluh empat pensil dibagi dalam kelompok sama besar, tanpa sisa. Banyak kelompok dan isinya dapat berupa ...|6 kelompok berisi 9|5 kelompok berisi 10|7 kelompok berisi 8|8 kelompok berisi 6|6×9=54. Pilihan lainmenghasilkan50,56,atau48.
sedang|Faktor 25 yang juga faktor 35 ialah ...|1 dan 5|5 dan 25|1 dan 7|7 dan 35|Faktor25:1,5,25.Faktor35:1,5,7,35. Irisannya1dan5.
sedang|Sembilan puluh benda disusun 10 per kelompok. Jika tiap kelompok diubah menjadi 9 benda, berapa kelompok penuh terbentuk tanpa sisa?|10|9|11|12|90habis dibagi9menjadi10kelompok. Susunan lama mempunyai9kelompok berisi10.
sedang|Sebuah angka kelipatan 4 berada di antara 65 dan 72, kedua batas tidak termasuk. Angka itu ...|68|66|70|72|Kelipatan4terdekat64,68,72. Dalam batas terbuka65–72hanya68.
sedang|Mana yang pasti benar jika 6 adalah faktor sebuah bilangan positif?|bilangan itu dapat dikelompokkan 6 per kelompok tanpa sisa|bilangan itu harus lebih kecil dari 6|bilangan itu pasti berakhir 6|bilangan itu selalu mempunyai tepat 6 faktor|Arti faktor6adalah bilangan itu sama dengan6dikali bilangan bulat positif.
sedang|Dua puluh empat kursi dapat disusun 3 atau 4 per baris. Selisih banyak baris kedua susunan ...|2|1|3|4|Tiga per baris memerlukan8baris;empat per baris6baris. Selisihnya2.'''
items=[]
for line in DATA.splitlines():
 level,prompt,answer,w1,w2,w3,explanation=line.split('|');items.append(dict(level=level,prompt=prompt,answer=answer,wrong=[w1,w2,w3],explanation=explanation))
def h(prompt,answer,wrongs,explanation):items.append(dict(level='sulit',prompt=prompt,answer=str(answer),wrong=list(map(str,wrongs)),explanation=explanation))
a=[n for n in range(1,101) if n%6==0 and n%8==0];assert a[0]==24
h('Dua bel berbunyi bersama saat kegiatan dimulai. Satu berulang tiap 6 menit, satu tiap 8 menit. Berapa menit paling sedikit sampai keduanya bersama lagi?',a[0],[12,18,48],'Kelipatan6:6,12,18,24,...;kelipatan8:8,16,24,... . Pertemuan positif pertama24menit;12belum kelipatan8.')
a=[n for n in range(1,61) if n%4==0 and n%6==0];assert len(a)==5
h('Lampu A berkedip tiap 4 detik dan B tiap 6 detik, mulai bersama pada detik 0. Selama 60 detik berikutnya, berapa kali keduanya berkedip bersama lagi? Bunyi awal tidak dihitung.',len(a),[4,6,10],'Keduanya bersama pada12,24,36,48,60detik. Ada5pertemuan setelah awal,termasukdetik60.')
a=sorted(set(range(2,61,5))&set(range(3,61,7)));assert a[0]==17
h('Petugas A memeriksa rak pada menit 2, lalu tiap 5 menit. Petugas B mulai menit 3, lalu tiap 7 menit. Pada menit keberapa keduanya pertama kali memeriksa bersama?',a[0],[12,24,35],'JadwalA:2,7,12,17,...;jadwalB:3,10,17,... . Nomor pertama yang sama17,bukan kelipatan bersama yang dihitung dari nol.')
a=[n for n in range(1,61) if (n%4==0) != (n%6==0)];assert len(a)==15
h('Nomor 1 sampai 60 diberi tanda jika kelipatan 4 atau 6. Nomor yang memenuhi kedua syarat diberi dua tanda. Berapa nomor menerima tepat satu tanda?',len(a),[10,20,25],'Ada15kelipatan4dan10kelipatan6. Lima nomor kelipatan12terhitung pada kedua daftar. Untuk tepat satu tanda,keluarkan kedua hitungan masing-masing:15+10−5−5=15.')
a=set(factors(24))&set(factors(36));assert max(a)==12
h('Dua puluh empat pita merah dan 36 pita biru dibuat paket dengan isi setiap warna sama pada semua paket, tanpa sisa. Berapa paket paling banyak dapat dibuat?',max(a),[6,8,24],'Banyak paket harus membagi24dan36tanpa sisa. Faktor bersama1,2,3,4,6,12;terbesar12. Tiap paket berisi2merahdan3biru.')
a=[(r,45//r) for r in factors(45) if 1<r<=45//r];assert len(a)==2
h('Empat puluh lima ubin disusun menjadi persegi panjang dengan lebih dari satu baris dan lebih dari satu kolom. Susunan yang hanya berputar dianggap sama. Berapa bentuk susunan berbeda?',len(a),[1,3,4],'Pasangan faktor45ialah1×45,3×15,5×9. Susunan1×45dilarang,dan pertukaran baris-kolom tidak dihitung baru. Tersisa dua bentuk.')
a=factors(36);assert len(a)==9
h('Raka memasangkan faktor 36 dari yang terkecil dengan yang terbesar: 1–36, 2–18, dan seterusnya. Ada satu faktor yang berpasangan dengan dirinya sendiri. Berapa faktor positif berbeda seluruhnya?',len(a),[8,10,12],'Pasangan1–36,2–18,3–12,4–9memuat8faktor. Pasangan6–6hanya menambah satu faktor berbeda, sehingga total9.')
a=[n for n in range(1,51) if len(factors(n))==3];assert a==[4,9,25,49]
h('Di antara bilangan 1 sampai 50, ada berapa bilangan yang mempunyai tepat tiga faktor positif berbeda?',len(a),[3,5,6],'Bilanganitu4(faktor1,2,4),9(1,3,9),25(1,5,25),49(1,7,49). Kuadrat dengan akar bilangan yang mempunyai faktor lain,misalnya16atau36,mempunyai lebih dari tiga faktor.')
a=[n for n in range(21,30) if len(factors(n))==4];assert a==[21,22,26,27]
h('Semua faktor positif suatu bilangan yang lebih dari 20 dan kurang dari 30 ditulis. Daftarnya harus berisi tepat empat bilangan berbeda. Ada berapa bilangan asal yang mungkin?',len(a),[3,5,6],'Yang memenuhi21:1,3,7,21;22:1,2,11,22;26:1,2,13,26;27:1,3,9,27. Bilangan lain dalam rentang memiliki jumlah faktor berbeda.')
a=[n for n in range(31,60) if n%4==0 and n%6==0 and n%8!=0];assert a==[36]
h('Sebuah nomor lebih dari 30 dan kurang dari 60. Nomor itu dapat dibagi 4 dan 6 tanpa sisa, tetapi tidak dapat dibagi 8 tanpa sisa. Nomor yang dimaksud ...',a[0],[32,48,54],'Kelipatan bersama4dan6dalam rentangitu36dan48. Karena48juga kelipatan8,nomor yang memenuhi seluruh syarat36.')
a=[n for n in range(1,100) if n%6==0 and n%10==0 and n%9==0];assert a==[90]
h('Nomor di bawah 100 dapat dikelompokkan 6 per baris maupun 10 per baris tanpa sisa. Nomor yang sama juga kelipatan 9. Jika positif, nilainya ...',a[0],[30,60,72],'Yang habis dibagi6dan10di bawah100ialah30,60,90. Hanya90yang juga habis dibagi9.')
a=[(x,y) for x,y in itertools.combinations(factors(36),2) if x+y==13];assert a==[(1,12),(4,9)]
h('Dua faktor positif 36 yang berbeda dipilih sehingga jumlahnya 13. Berapa pasangan yang dapat dipilih jika urutannya diabaikan?',len(a),[1,3,4],'Faktor36ialah1,2,3,4,6,9,12,18,36. Pasangan yang jumlahnya13hanya1+12dan4+9;ada dua.')
a=[n for n in range(41,80) if n%6==0 and sum(map(int,str(n)))==9];assert a==[54,72]
h('Sebuah bilangan merupakan kelipatan 6 di antara 40 dan 80, kedua batas tidak termasuk. Jumlah digitnya 9. Ada berapa bilangan yang mungkin?',len(a),[1,3,4],'Kelipatan6dalam rentangitu42,48,54,60,66,72,78. Jumlah digit9dipenuhi54dan72,sehingga ada2kemungkinan.')
claims=[all(n%12==0 for n in range(1,201) if n%4==0 and n%6==0),all(n%24==0 for n in range(1,201) if n%4==0 and n%6==0),max(set(factors(24))&set(factors(36)))==12];assert claims==[True,False,True]
h('Tiga klaim ditulis: (1) setiap kelipatan bersama 4 dan 6 adalah kelipatan 12; (2) setiap kelipatan bersama 4 dan 6 adalah kelipatan 24; (3) faktor bersama terbesar 24 dan 36 adalah 12. Berapa klaim yang salah?',claims.count(False),[0,2,3],'Klaim1benar dari daftar kelipatan bersama12,24,36,... . Klaim2salah karena12dan36bukan kelipatan24. Klaim3benar,karena faktor bersama terbesar12. Jadi satu klaim salah.')
a=[n for n in range(61,121) if n%8==0 and n%12==0];assert a[0]==72
h('Dua regu mulai latihan bersama pukul 08.00. Regu A mengulang tiap 8 menit, B tiap 12 menit. Kapan pertama kali keduanya mulai bersama sesudah pukul 09.00?','09.12',['09.00','09.24','08.48'],'Keduanya bersama lagi setiap24menit:08.24,08.48,09.12. Sesudah09.00,pertemuan pertama09.12.')
a=[x for x in range(100) if (57+x)%4==0 and (57+x)%6==0];assert a[0]==3
h('Lima puluh tujuh kartu akan disusun 4 per baris pada satu kegiatan dan 6 per baris pada kegiatan lain. Berapa tambahan paling sedikit agar kedua susunan tidak bersisa?',a[0],[1,5,15],'Jumlah kartu harus kelipatan bersama4dan6,yaitu12,24,36,48,60,... . Setelah57,terdekat60,sehingga perlu3kartu.')
a=[n for n in range(21,40) if n%4==1 and n%6==1];assert a==[25,37]
h('Sebuah nomor lebih dari 20 dan kurang dari 40. Jika dibagi 4 maupun 6, sisanya selalu 1. Nomor terbesar yang mungkin ...',max(a),[25,31,39],'Kurangi1dari nomor:hasilnya harus kelipatan bersama4dan6. Dalam rentang24dan36memenuhi,sehingga nomornya25dan37;terbesar37.')
a=[n for n in range(1,101) if n%5==0 and n%8==0 and n//5-n//8==3];assert a==[40]
h('Sejumlah kursi dapat disusun 5 atau 8 per baris tanpa sisa. Susunan 5 per baris memiliki 3 baris lebih banyak. Jika kursi kurang dari 100, jumlahnya ...',a[0],[24,60,80],'Kelipatan bersama5dan8di bawah100ialah40dan80. Untuk40kursi,barisnya8dan5,selisih3. Untuk80kursi,selisih6. Jadi jumlah40.')
a=[n for n in set(factors(48))&set(factors(60)) if n>6];assert a==[12]
h('Ada 48 bunga merah dan 60 putih. Semuanya dibuat buket dengan isi setiap warna sama pada tiap buket, tanpa sisa. Buket harus lebih dari 6. Berapa bunga dalam tiap buket?',(48+60)//a[0],[6,8,12],'Banyak buket harus faktor bersama48dan60. Yang lebih dari6hanya12. Setiap buket memuat4merahdan5putih,total9bunga.')
a=[n for n in factors(24) if n>1 and n%2==1];assert a==[3]
h('Dua puluh empat murid dibagi dalam kelompok sama besar, tanpa sisa. Isi tiap kelompok harus ganjil dan lebih dari satu. Berapa kelompok yang terbentuk?',24//a[0],[3,6,12],'Faktor24ialah1,2,3,4,6,8,12,24. Isi kelompok yang ganjil lebih dari1hanya3;jumlah kelompok24÷3=8.')
a=[n for n in range(51,100) if n%10==5 and len(factors(n))==2];assert not a
h('Nomor lebih dari 50 dan kurang dari 100 berakhir 5. Seseorang menyatakan nomor itu mempunyai tepat dua faktor positif. Ada berapa nomor yang dapat memenuhi pernyataan tersebut?',len(a),[1,4,5],'Setiap nomor tersebut habis dibagi5dan lebih besar dari5,sehingga memiliki sedikitnya faktor1,5,dan dirinya. Jadi tidak ada yang mempunyai tepat dua faktor.')
a=(set(factors(18))&set(factors(30)))-{1};assert a=={2,3,6}
h('Sebuah bilangan selain 1 dapat membagi 18 pita maupun 30 pita menjadi kelompok sama banyak tanpa sisa. Ada berapa pilihan bilangan pembagi itu?',len(a),[2,4,6],'Faktor bersama18dan30ialah1,2,3,6. Karena1dilarang,tersisa2,3,6;ada3pilihan.')
a=set(factors(18))-set(factors(24));assert a=={9,18}
h('Semua faktor positif 18 ditulis pada kartu. Kartu yang juga menjadi faktor 24 dibuang. Berapa kartu yang tersisa?',len(a),[1,3,4],'Faktor18:1,2,3,6,9,18. Yang juga faktor24ialah1,2,3,6. Tersisa kartu9dan18,berjumlah2.')
a=[n for n in range(1,51) if n%3!=0 and n%5!=0];assert a[9]==17
h('Nomor 1 sampai 50 ditulis naik. Semua kelipatan 3 atau 5 dicoret. Nomor kesepuluh yang tidak dicoret adalah ...',a[9],[16,18,19],'Nomor yang bertahan berurutan1,2,4,7,8,11,13,14,16,17. Yang kesepuluh17;15tercoret karena kedua syarat,dan tidak dihitung dua kali sebagai nomor tersendiri.')
a=[n for n in range(1,101) if n%6==0 and n%4==2 and n%5==0];assert a==[30,90]
h('Sebuah jumlah benda dapat dibagi 6 per kelompok tanpa sisa. Jika dikelompokkan 4, tersisa 2. Jumlahnya juga kelipatan 5 dan kurang dari 100. Ada berapa jumlah positif yang mungkin?',len(a),[1,3,4],'Kelipatan bersama6dan5di bawah100ialah30,60,90. Dibagi4,30dan90bersisa2,sedangkan60tanpa sisa. Ada2kemungkinan.')
a=[r+42//r for r in factors(42) if r<=42//r];assert min(a)==13
h('Empat puluh dua botol disusun persegi panjang. Penata ingin jumlah banyak baris dan banyak kolom sekecil mungkin. Berapa nilai jumlah terkecil itu?',min(a),[12,14,23],'Pasangan faktor42ialah1dan42,2dan21,3dan14,6dan7. Jumlahnya43,23,17,13. Nilai terkecil13dari susunan6×7.')
a=[n for n in range(2,101) if min(factors(n)[1:-1],default=0)==3 and max(factors(n)[1:-1],default=0)==15];assert a==[45]
h('Di antara faktor positif sebuah bilangan, 1 dan bilangan itu sendiri dicoret. Faktor terkecil yang tersisa 3, sedangkan yang terbesar 15. Bilangan asalnya ...',a[0],[30,36,60],'Pasangan faktor terkecil setelah1dengan faktor terbesar sebelum bilangan itu menghasilkan bilangan asal. Maka3×15=45. Faktor45selain1dan45ialah3,5,9,15,memenuhi kedua batas.')
a=[n for n in [12,16,18,20] if sum(factors(n)[:-1])==16];assert a==[12]
h('Jumlah semua faktor positif suatu bilangan, kecuali bilangan itu sendiri, adalah 16. Di antara 12, 16, 18, dan 20, bilangan yang memenuhi ialah ...',a[0],[16,18,20],'Faktor12selain12ialah1,2,3,4,6;jumlah16. Untuk16jumlahnya15;untuk18jumlah21;untuk20jumlah22. Jadi hanya12.')
a=[n for n in range(1,81) if n%6==0 and n%10==0];assert a==[30,60]
h('Pada lintasan bernomor 1 sampai 80, tanda merah dipasang tiap kelipatan 6 dan tanda biru tiap kelipatan 10. Berapa jarak antara nomor terbesar dan terkecil yang memuat dua warna?',a[-1]-a[0],[20,40,60],'Dua warna bertemu pada kelipatan bersama6dan10,yaitu30dan60dalam batas tersebut. Selisih nomor60−30=30.')
a=[(x,y) for x,y in itertools.combinations(range(1,20),2) if len(factors(x))==2 and len(factors(y))==2 and x+y==20];assert a==[(3,17),(7,13)]
h('Dua bilangan berbeda masing-masing mempunyai tepat dua faktor positif. Jumlah keduanya 20. Ada berapa pasangan berbeda jika urutan tidak dibedakan?',len(a),[1,3,4],'Bilangan yang hanya mempunyai dua faktor di bawah20ialah2,3,5,7,11,13,17,19. Pasangan berjumlah20adalah3+17dan7+13. Angka1tidak termasuk karena hanya punya satu faktor.')
a=[n for n in range(31,60) if n%5==0 and n%3==1];assert a==[40,55]
h('Stok pensil lebih dari 30 tetapi kurang dari 60. Stok itu habis dibungkus 5 per bungkus, namun tersisa 1 jika dibungkus 3 per bungkus. Berapa kemungkinan stok?',len(a),[1,3,5],'Kelipatan5dalam batas itu35,40,45,50,55. Ketika dibagi3,hanya40dan55bersisa1. Ada2stok yang mungkin.')
a=[n for n in range(40,50) if n%6==0 and n%8==0];assert a==[48]
h('Nomor 4□ harus merupakan kelipatan 6 dan 8. Setelah nomor ditemukan, digit satuannya dijadikan banyak kelompok. Jika setiap kelompok berisi 3 benda, berapa benda yang diperlukan?',int(str(a[0])[-1])*3,[12,18,48],'Kelipatan bersama6dan8ialah24,48,72,... . Nomor dua angka berawalan4yang memenuhi48. Satuannya8,sehingga8kelompok masing-masing3memerlukan24benda.')
a=[n for n in factors(72) if n>12 and n%6==0];assert a==[18,24,36,72]
h('Nomor pada kartu adalah faktor positif 72, lebih dari 12, dan juga kelipatan 6. Berapa kartu berbeda memenuhi ketiganya?',len(a),[3,5,6],'Faktor72di atas12ialah18,24,36,72. Keempatnya kelipatan6,sehingga ada4kartu.')
a=[n for n in range(1,61) if len(factors(n))==8];assert a[0]==24
h('Seorang anak ingin bilangan positif sekecil mungkin yang mempunyai tepat delapan faktor berbeda. Bilangan berapa yang perlu dipilih?',a[0],[16,18,30],'Bilangan24memiliki faktor1,2,3,4,6,8,12,24,tepat8. Memeriksa bilangan1–23menunjukkan tidak ada yang punya8faktor;terbanyak sebelumnya6pada12,18,atau20.')
a=[r for r in factors(36) if r>1 and r%2==1];assert a==[3,9]
h('Tiga puluh enam pot disusun dalam baris sama panjang. Banyak baris harus ganjil dan lebih dari satu, sedangkan kolom boleh berapa saja. Berapa pilihan banyak baris yang mungkin?',len(a),[1,3,4],'Faktor36yang ganjil ialah1,3,9. Karena lebih dari1,yang boleh3atau9baris. Kedua susunan3×12dan9×4berbeda karena banyak baris ditentukan.')
a=min(x for x in range(6) if (20+x)%6==0)+min(x for x in range(6) if (28+x)%6==0);assert a==6
h('Dua puluh pita merah dan 28 pita biru masing-masing perlu dibagi kepada 6 kelompok sama banyak, tanpa sisa pada tiap warna. Berapa tambahan seluruh pita paling sedikit?',a,[4,8,12],'Merah20perlu menjadi24,dengan tambahan4. Biru28perlu menjadi30,dengan tambahan2. Total tambahan6,dan kedua warna kini habis dibagi6.')
a=[n for n in range(37) if n%8==0 and n%12==0];assert a==[0,24]
h('Dua lampu berkedip bersama pada detik 0. A berulang tiap 8 detik, B tiap 12 detik. Pengamatan berlangsung sampai detik 36. Termasuk kejadian awal, berapa kejadian keduanya berkedip bersama?',len(a),[1,3,4],'Pertemuan terjadi pada0dan24detik;berikutnya48di luar pengamatan. Karena awal dihitung,total2kejadian.')
a=[n for n in range(1,101) if n%6==0 and n%10==0 and n%18!=0];assert a==[30,60]
h('Lampu A dijadwalkan tiap 6 detik dan B tiap 10 detik, mulai bersama pada detik 0. Namun A tidak berkedip pada setiap jadwalnya yang ketiga setelah awal: 18, 36, 54, dan seterusnya. Dalam detik 1 sampai 100, berapa kali A dan B benar-benar berkedip bersama?',len(a),[1,3,5],'Jadwal bersama semula30,60,90. A melewatkan kelipatan18,termasuk90. Maka pertemuan yang benar-benar terjadi hanya30dan60,berjumlah2.')
a=[n for n in factors(84) if 10<n<50 and n%7==0 and n%3!=0];assert a==[14,28]
h('Pilih semua faktor positif 84 yang lebih dari 10 dan kurang dari 50, sekaligus kelipatan 7 tetapi bukan kelipatan 3. Berapa jumlah bilangan yang terpilih?',sum(a),[28,56,84],'Faktor84yang kelipatan7dalam batas itu14,21,28,42. Buang21dan42karena kelipatan3. Tersisa14dan28;jumlah42.')
a=[n for n in range(1,30) if n%3==0 and n%4==0 and 70%(n+2)==0];assert a==[12]
h('Suatu bilangan positif kurang dari 30 mempunyai faktor 3 dan 4. Jika ditambah 2, hasilnya menjadi faktor 70. Bilangan semula ...',a[0],[24,14,28],'Kelipatan bersama3dan4di bawah30ialah12dan24. Tambahkan2menjadi14dan26. Hanya14yang membagi70tanpa sisa,sehingga bilangan awal12.')
# Peer reading: clarify a sum and strengthen four direct hard drafts.
items[79].update(prompt='Tiga puluh enam murid dibagi menjadi kelompok sama besar. Isi tiap kelompok ganjil dan lebih dari satu. Dua kelompok kemudian digabung menjadi satu; setelah itu masih ada lebih dari5kelompok. Berapa murid dalam satu kelompok sebelum penggabungan?',answer='3',wrong=['9','12','4'],explanation='Isi kelompok ganjil yang membagi36ialah3atau9. Isi3memberi12kelompok,menjadi11sesudah digabung;isi9memberi4kelompok,menjadi3. Hanya pilihan3murid menyisakan lebih dari5kelompok.')
items[81].update(prompt='Delapan belas pita merah dan30pita biru dibagi ke kelompok sama banyak untuk tiap warna,tanpa sisa. Kelompok harus lebih dari satu. Setiap kelompok kemudian menerima satu pita merah baru. Jumlah seluruh pita merah setelah penambahan harus kelipatan4. Ada berapa pilihan banyak kelompok?',answer='2',wrong=['1','3','4'],explanation='Banyak kelompok selain1yang membagi18dan30ialah2,3,6. Pita merah akhir18ditambah banyak kelompok:20,21,24. Yang kelipatan4ialah20dan24,sehingga ada2pilihan.')
items[82].update(prompt='Semua faktor positif18ditulis pada kartu. Kartu yang juga faktor24dibuang. Bilangan pada kartu tersisa dijumlahkan,lalu ditambah bilangan cacah sekecil mungkin agar menjadi kelipatan6. Berapa tambahan tersebut?',answer='3',wrong=['2','6','9'],explanation='Kartu tersisa9dan18,berjumlah27. Kelipatan6pertama yang tidak kurang dari27ialah30,sehingga perlu tambahan3.')
items[94].update(prompt='Tiga puluh enam pot disusun dalam baris sama panjang. Banyak baris harus ganjil dan lebih dari satu. Pada setiap baris,satu pot diberi tanda merah. Berapa selisih banyak pot merah antara dua susunan yang memenuhi?',answer='6',wrong=['2','3','9'],explanation='Banyak baris ganjil lebih dari1yang membagi36ialah3dan9. Satu pot merah per baris menghasilkan3atau9pot merah. Selisih keduanya9−3=6.')
items[98]['prompt']='Pilih semua faktor positif84yang lebih dari10dan kurang dari50,sekaligus kelipatan7tetapi bukan kelipatan3. Berapa hasil penjumlahan semua bilangan yang terpilih?'
# Reading corrections before CSV creation.
items[44]['prompt']='Sebuah nomor berada setelah 40 dan sebelum 60. Nomor itu kelipatan 7 dan genap. Semua kemungkinan nomor tersebut adalah ...'
items[46].update(prompt='Dua puluh kantong masing-masing berisi6manik. Kantong diberi nomor1sampai20. Manik dari kantong bernomor kelipatan6digabung. Berapa manik gabungannya?',answer='18',wrong=['12','20','24'],explanation='Nomor kantong kelipatan6ialah6,12,18;ada3kantong. Gabungan isinya3×6=18manik.')
items[52].update(prompt='Persegi panjang tersusun dari42petak. Banyak kolom satu lebih banyak daripada banyak baris. Berapa baris pada susunan itu?',answer='6',wrong=['7','5','14'],explanation='Pasangan faktor42ialah1×42,2×21,3×14,6×7. Hanya6dan7berselisih satu;baris6dan kolom7.')
import re
for r in items:
 r['prompt']=re.sub(r'(?<=\d)(?=[A-Za-z])|(?<=[A-Za-z])(?=\d)',' ',r['prompt'])
 r['prompt']=re.sub(r'([,:;])(?=\S)',r'\1 ',r['prompt'])
 t=r['explanation'];t=re.sub(r'(?<=\d)(?=[A-Za-z])|(?<=[A-Za-z])(?=\d)',' ',t);t=re.sub(r'([+×=−÷])',r' \1 ',t);t=re.sub(r'([,:;])(?=\S)',r'\1 ',t)
 for a,b in [('Jumlahubin','Jumlah ubin'),('sisipanjang','sisi panjang'),('kantongtetap','kantong tetap'),('lainmenghasilkan','lain menghasilkan'),('dalam batasitu','dalam batas itu'),('rentangitu','rentang itu'),('termasukdetik','termasuk detik'),('merahdan','merah dan')]:t=t.replace(a,b)
 t=re.sub(r'\.(?=[A-Za-z])','. ',t)
 for a,b in [('JadwalA','Jadwal A'),('jadwalB','jadwal B'),('Bilanganitu','Bilangan itu')]:t=t.replace(a,b)
 r['explanation']=re.sub(r'\s+',' ',t)
assert collections.Counter(r['level'] for r in items)=={'mudah':30,'sedang':30,'sulit':40}
assert len({r['prompt'].casefold() for r in items})==100
for i,r in enumerate(items,1):assert len(set([r['answer']]+r['wrong']))==4,(i,r)
positions=list(range(4))*25;random.Random(303001).shuffle(positions)
OUT.mkdir(parents=True,exist_ok=True)
with (OUT/'impor.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan'])
 for i,r in enumerate(items):
  options=r['wrong'][:];random.Random(3030+i).shuffle(options);options.insert(positions[i],r['answer']);w.writerow(['matematika','sd_3','advanced' if r['level']=='sulit' else 'basic',r['prompt'],*options,'ABCD'[positions[i]],r['explanation'],'',r['level']])
with (OUT/'soal-dan-pembahasan.md').open('w') as f:
 f.write('# Kelipatan dan faktor awal — Kelas 3 SD, semester 1\n\n')
 for i,r in enumerate(items,1):f.write(f"{i}. **{r['level'].capitalize()} — {r['prompt']}**\n\n   Jawaban: {r['answer']}.\n\n   Pembahasan: {r['explanation']}\n\n")
print('written',len(items),hashlib.sha256((OUT/'impor.csv').read_bytes()).hexdigest())
