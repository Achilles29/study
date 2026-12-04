import pathlib,csv,random,hashlib,json,collections
OUT=pathlib.Path(__file__).resolve().parents[1] / 'docs/kurikulum/kelas-03-sd/bank-soal/matematika/02-operasi-bilangan-cacah'
# Pertanyaan ditulis per butir; ekspresi di kolom ketiga dipakai menghitung kunci.
DATA='''mudah|Sebanyak 235 buku cerita dan 142 buku pengetahuan berada di perpustakaan kecil. Jumlah bukunya ...|235+142|367|387|477|Gabungkan 200+100, 30+40, dan5+2. Totalnya377 buku.
mudah|Dari 684 bibit, 230 sudah ditanam. Berapa bibit yang belum ditanam?|684-230|464|434|584|Kurangi dua ratusan dan tiga puluhan dari684. Tersisa454 bibit.
mudah|Enam kotak masing-masing berisi 8 bola. Berapa bola semuanya?|6*8|42|54|14|Enam kelompok berisi delapan berarti6×8=48bola.
mudah|Tujuh puluh dua pensil dibagi sama rata ke 9 kantong. Isi tiap kantong ...|72//9|7|9|63|Delapan pensil pada setiap kantong menghasilkan9×8=72pensil.
mudah|Nilai yang melengkapi 450 + □ = 700 adalah ...|700-450|150|350|1150|Cari jaraknya:700−450=250.
mudah|Setelah 125 stiker diberikan, tersisa 360 stiker. Banyak stiker mula-mula ...|125+360|235|475|495|Kembalikan bagian yang diberikan:360+125=485stiker.
mudah|Sembilan baris kursi masing-masing berisi 7 kursi. Jumlah kursi ...|9*7|56|72|16|Ada9kelompok dengan isi7, sehingga jumlah63kursi.
mudah|Ada 56 biskuit. Setiap piring harus berisi 8 biskuit. Berapa piring yang diperlukan?|56//8|6|8|48|56 dibagi8=7. Tujuh piring tepat menampung semuanya.
mudah|Bilangan yang dikurangi 218 menghasilkan 402 adalah ...|218+402|184|610|630|Bilangan awal merupakan jumlah402dan218, yaitu620.
mudah|Sebuah kotak berisi 390 manik. Tambahan 110 manik membuat isinya ...|390+110|400|490|510|390+10=400, kemudian tambah100menjadi500.
mudah|Berapa hasil 800 − 375?|800-375|435|525|475|800−300=500;500−75=425.
mudah|Bagas melangkah 10 langkah pada setiap putaran. Ia menuntaskan 8 putaran. Total langkahnya ...|10*8|18|800|70|Delapan kelompok sepuluh menghasilkan80langkah.
mudah|Empat kelompok berbagi 36 kartu sama rata. Masing-masing memperoleh ...|36//4|8|10|32|Karena4×9=36, setiap kelompok memperoleh9kartu.
mudah|Kotak kosong pada □ × 6 = 42 berisi ...|42//6|6|8|36|Tujuh kelompok6menghasilkan42, jadi kotaknya7.
mudah|Dari angka 675, kurangi satu ratusan. Hasilnya ...|675-100|665|775|565|Mengurangi100membuat ratusan turun satu;675−100=575.
mudah|Terdapat 208 pengunjung pagi dan 96 pengunjung sore. Totalnya ...|208+96|294|314|204|208+100=308;karena96empat kurang dari100, hasilnya304.
mudah|Lima puluh benda disusun menjadi 10 kelompok sama besar. Berapa isi satu kelompok?|50//10|4|6|40|50dibagi10sama dengan5.
mudah|Rani menukar 6 bungkus yang masing-masing berisi 9 kancing menjadi kancing lepas. Banyak kancingnya ...|6*9|45|63|15|Enam bungkus berisi sembilan menghasilkan54kancing.
mudah|Hasil 497 + 3 ialah ...|497+3|490|499|503|Tiga satuan melengkapi497ke500.
mudah|Ada 905 lembar kertas. Sebanyak 5 lembar rusak. Kertas yang tidak rusak ...|905-5|895|910|950|Kurangi lima satuan dari905;hasilnya900.
mudah|Kebun memiliki 8 petak, setiap petak ditanami 4 pohon. Banyak pohon ...|8*4|24|36|12|Delapan petak dengan4pohon per petak menghasilkan32pohon.
mudah|Tiga puluh buku dimasukkan ke 5 tas sama banyak. Tiap tas berisi ...|30//5|5|7|25|Lima tas masing-masing6buku memuat30buku.
mudah|Pada penjumlahan 186 + 214, jumlah kedua angka satuan menyebabkan penukaran menjadi ...|1|0|2|10|6+4=10satuan. Sepuluh satuan ditukar menjadi1puluhan.
mudah|Selisih banyak kelereng 512 dan 289 adalah ...|512-289|233|323|201|512−200=312,lalu312−89=223.
mudah|Satu rak menampung 9 buku. Empat rak penuh menampung ... buku.|9*4|32|45|13|Empat kelompok9buku adalah36buku.
mudah|Berapa kelompok berisi 7 dapat dibentuk dari 49 benda tanpa sisa?|49//7|6|8|42|49=7×7, sehingga terdapat7kelompok.
mudah|Hasil 320 + 180 − 100 adalah ...|320+180-100|300|500|600|Gabungkan320dan180menjadi500, kemudian kurangi100menjadi400.
mudah|Angka yang melengkapi 63 ÷ □ = 9 adalah ...|63//9|6|8|54|Pembaginya7karena63dibagi7sama dengan9.
mudah|Jika 7 × 8 = 56, nilai 56 ÷ 7 adalah ...|56//7|7|9|49|Pembagian membalik perkalian:7kelompok8berjumlah56,sehingga56÷7=8.
mudah|Sepuluh dari 298 benda dipindahkan. Berapa yang tertinggal?|298-10|297|308|278|Mengurangi satu puluhan dari298menghasilkan288.
sedang|Pagi hari terjual 128 tiket, siang 175 tiket, dan sore 97 tiket. Jumlah tiket terjual ...|128+175+97|390|410|303|128+175=303;lalu303+97=400tiket.
sedang|Sebuah gudang berisi 650 paket. Sebanyak 125 dikirim pagi dan 208 siang. Paket yang tersisa ...|650-125-208|307|327|442|Paket keluar125+208=333,sehingga sisanya650−333=317.
sedang|Delapan paket masing-masing berisi 6 kartu. Setelah 13 kartu dibagikan, sisanya ...|8*6-13|25|45|61|Seluruh kartu8×6=48. Setelah dibagikan13,tersisa35.
sedang|Sembilan anak berbagi 63 pita sama banyak. Masing-masing lalu mendapat 2 pita baru. Tiap anak sekarang memiliki ...|63//9+2|7|8|11|Pembagian memberi7pita per anak;ditambah2menjadi9.
sedang|Panitia menyiapkan 5 kotak berisi 8 hadiah per kotak. Sebanyak 17 hadiah sudah dibagikan. Berapa hadiah tambahan diperlukan agar persediaan kembali 40?|17|23|40|57|Awalnya40hadiah. Memberi17menyisakan23;untuk kembali40perlu menambah17.
sedang|Di sebuah toko ada 280 penghapus. Datang 165 lagi, lalu 98 terjual. Berapa yang masih ada?|280+165-98|337|357|445|Jumlah setelah datang445. Kurangi98dengan mengurangi100lalu menambah2:347.
sedang|Satu regu mendapat 4 kantong berisi 9 kelereng dan satu kantong berisi 6. Total yang diterima ...|4*9+6|40|44|54|Empat kantong penuh memuat36;ditambah6menjadi42.
sedang|Tujuh rak berisi 8 buku per rak. Buku dipindahkan ke kelompok berisi 7. Ada berapa kelompok penuh?|7*8//7|7|9|56|Seluruhnya56buku. Dibagi7per kelompok menghasilkan8kelompok.
sedang|Kotak A berisi 375 kartu, kotak B berisi 260 kartu. Berapa kartu perlu ditambahkan ke B agar isinya sama dengan A?|375-260|105|125|635|Tambahan yang diperlukan adalah selisih375−260=115.
sedang|Sebuah bilangan ditambah 185 menjadi 420. Jika bilangan yang sama ditambah 65, hasilnya ...|420-185+65|290|310|355|Bilangan awal420−185=235;lalu235+65=300.
sedang|Jarak tiga pos berturut-turut 125 m, 218 m, dan 157 m. Total jarak melewati ketiganya ...|125+218+157|490|510|400|125+157=282;lalu282+218=500m.
sedang|Ada 74 stiker untuk 8 anak. Setiap anak menerima sebanyak mungkin dengan jumlah sama. Berapa stiker yang belum dibagikan?|74%8|1|3|9|Masing-masing memperoleh9stiker,memakai72stiker. Sisanya74−72=2.
sedang|Dua keranjang berisi 90 dan 65 buah. Setelah 27 buah dari keranjang pertama dipindah ke keranjang kedua, jumlah seluruh buah ...|90+65|128|182|135|Pemindahan tidak menambah atau mengurangi buah. Total tetap90+65=155.
sedang|Hasil 215 + 399 dapat dihitung dengan 215 + 400, lalu ...|1|10|100|0|399satu kurang dari400,sehingga hasil215+400perlu dikurangi1.
sedang|Lima puluh delapan peserta membentuk kelompok 6 orang. Berapa kelompok penuh dan berapa peserta tersisa?|9|8|10|7|58=9×6+4. Ada9kelompok penuh dan4peserta tersisa;yang ditanyakan jumlah kelompok penuh.
sedang|Petugas membungkus 7 paket masing-masing 5 pensil. Ia memiliki 52 pensil. Berapa yang belum masuk paket?|52-7*5|12|22|35|Paket memakai35pensil. Sisanya52−35=17.
sedang|Banyak buku di tiga rak 185, 215, dan 190. Berapa tambahan diperlukan agar jumlahnya 600?|600-185-215-190|5|15|20|185+215=400,lalu tambah190menjadi590. Tambahan10mencapai600.
sedang|Edo menghitung 8 × 7 dengan 8 × 5 lalu menambah dua kelompok 8. Nilai tambahannya ...|2*8|2|14|40|Dari5kelompok ke7kelompok ada2kelompok lagi;masing-masing8jadi tambahan16.
sedang|Tiga kantong berisi 8 kancing dan empat kantong berisi 6 kancing. Selisih isi kedua kumpulan ...|abs(3*8-4*6)|6|8|2|Kumpulan pertama24dan kedua24. Banyaknya sama,sehingga selisih0.
sedang|Jika 700 − □ = 285, berapa nilai □ + 35?|700-285+35|440|460|380|Kotak700−285=415. Ditambah35menjadi450.
sedang|Ruang A mempunyai 8 baris dengan 7 kursi tiap baris. Ruang B mempunyai 6 baris dengan 9 kursi tiap baris. Ruang A lebih banyak berapa kursi?|8*7-6*9|1|3|4|RuangA56kursi,ruangB54kursi. Selisihnya2.
sedang|Seorang siswa menulis 405 − 178 = 337. Berapa hasil yang benar?|405-178|237|327|217|405−100=305,lalu kurangi78menjadi227. Hasil337tidak sesuai.
sedang|Sebanyak 6 kelompok menerima 54 manik sama banyak. Dua kelompok menggabungkan maniknya. Jumlah manik gabungan ...|54//6*2|9|12|27|Tiap kelompok9manik. Gabungan dua kelompok berisi18manik.
sedang|Buku seharga 275 satuan uang mainan dibayar dengan 500 satuan. Berapa kembaliannya?|500-275|215|235|325|Kembalian500−275=225satuan;cek275+225=500.
sedang|Dua bilangan berjumlah 800. Salah satunya 365. Bilangan lain ...|800-365|425|445|535|Kurangi jumlah dengan bagian yang diketahui:800−365=435.
sedang|Bilangan 56 dibagi 8, lalu hasilnya dikalikan 9. Nilai akhirnya ...|56//8*9|56|72|49|56÷8=7;lalu7×9=63.
sedang|Terdapat 8 nampan masing-masing berisi 7 kue. Sembilan kue jatuh dan tidak dipakai. Sisanya ...|8*7-9|45|49|65|Kue mula-mula56. Setelah9tidakdipakai,tersisa47.
sedang|Sebuah kelas membutuhkan 85 lembar kertas. Persediaannya 7 ikat berisi 10 lembar dan 8 lembar lepas. Kekurangannya ...|85-7*10-8|5|8|15|Persediaan70+8=78lembar. Kurang85−78=7lembar.
sedang|Nala menulis 328 + 276 = 504. Selisih hasil yang benar dan hasil Nala adalah ...|328+276-504|10|90|200|Jumlah benar604. Hasil504kurang100,kemungkinan satu ratusan belum tercatat.
sedang|Empat regu masing-masing perlu 9 tanda peserta. Persediaan tanda ada 40. Berapa tanda yang tersisa setelah semua regu menerima jatahnya?|40-4*9|3|5|9|Regu memakai4×9=36tanda. Sisanya4.'''
items=[]
for line in DATA.splitlines():
 level,prompt,formula,w1,w2,w3,explanation=line.split('|');answer=eval(formula,{'__builtins__':{}},{'abs':abs});items.append(dict(level=level,prompt=prompt,answer=str(answer),wrong=[w1,w2,w3],explanation=explanation))
# Reading catches mismatch: q45 asks two quantities but options are numbers.
items[44]['prompt']='Lima puluh delapan peserta membentuk kelompok berisi 6 orang. Berapa kelompok penuh yang dapat terbentuk?'
def h(prompt,formula,wrongs,explanation):
 value=eval(formula,{'__builtins__':{}},{'abs':abs,'sum':sum,'range':range,'len':len,'min':min,'max':max});items.append(dict(level='sulit',prompt=prompt,answer=str(value),wrong=list(map(str,wrongs)),explanation=explanation))
h('Dua rak berisi 246 buku. Setelah 18 buku dari rak atas dipindahkan ke rak bawah, isinya sama. Berapa buku di rak atas semula?','246//2+18',[105,123,159],'Setelah sama, tiap rak berisi123buku. Rak atas telah memberikan18, sehingga mula-mula123+18=141buku.')
h('Tiga anak akhirnya masing-masing memegang 24 kartu. Sebelumnya Nisa memberi 6 kepada Bimo, lalu Bimo memberi 9 kepada Tia. Berapa kartu Bimo sebelum kedua perpindahan?','24+9-6',[15,21,33],'Telusuri mundur:sebelum memberi9,Bimo memiliki33. Sebelum menerima6dariNisa, ia memiliki27kartu.')
h('Toko menyiapkan paket berisi 6 atau 9 pensil. Tepat 45 pensil dimasukkan ke 6 paket. Berapa paket yang berisi 9 pensil?','(45-6*6)//3',[2,4,5],'Jika semua6paket berisi6, terpakai36pensil. Kelebihan9diperoleh dengan menambah3pada setiap paket besar. Jadi ada3paket berisi9.')
h('Keranjang A berisi 86 bola dan B 54 bola. Bola dipindahkan dari A ke B sampai B memiliki 12 bola lebih banyak daripada A. Berapa bola dipindahkan?','(86-54+12)//2',[10,16,24],'Selisih awal32untukA. Agar berubah menjadi keunggulanB12, selisih harus berubah44. Satu bola berpindah mengubah selisih2; perlu22bola.')
h('Jumlah tiga bilangan 600. Bilangan pertama dan kedua berjumlah 375; bilangan kedua dan ketiga berjumlah 410. Berapa bilangan kedua?','375+410-600',[175,190,225],'Jumlah375+410menghitung bilangan kedua dua kali,sementara jumlah600menghitungnya sekali. Selisihnya185adalah bilangan kedua.')
h('Sebuah permainan dimulai dari 7. Pemain menggandakan angka, menambah 6, lalu membaginya dengan 4. Skor akhir ...','(7*2+6)//4',[4,6,8],'Urutannya7→14→20→5. Pembagian dilakukan setelah penambahan6.')
h('Naya memikirkan bilangan. Ia menguranginya 8, mengalikan hasilnya dengan 3, lalu menambah 6. Hasil akhirnya 75. Bilangan awal ...','(75-6)//3+8',[15,23,33],'Balik urutan:75−6=69,lalu69÷3=23,dan23+8=31.')
h('Empat kotak berisi sama banyak kancing. Dua kotak dibuka dan 7 kancing dari gabungannya dipakai, menyisakan 19. Berapa kancing semula dalam empat kotak?','(19+7)//2*4',[26,48,54],'Dua kotak semula berisi19+7=26,sehingga satu kotak13. Empat kotak memuat52kancing.')
h('Dua kelas meminjam total 180 buku. Kelas A mengembalikan 25 dan B mengembalikan 35; buku yang masih dipinjam kedua kelas kini sama. Berapa buku yang dipinjam A semula?','(180-25-35)//2+25',[75,90,95],'Setelah pengembalian tersisa120buku,masing-masing60. A semula meminjam60+25=85.')
h('Sebuah kantong berisi 83 manik. Panitia ingin membuat kantong hadiah masing-masing berisi 9 manik dan menyisakan tepat 2 manik. Berapa kantong hadiah penuh dibuat?','(83-2)//9',[8,10,11],'Manik untukhadiah83−2=81. Sebanyak81dibagi9memberi9kantong.')
h('Dua bilangan berjumlah 96. Jika bilangan besar dikurangi 12 dan bilangan kecil ditambah 8, hasilnya sama. Bilangan besarnya ...','(96+12+8)//2',[48,54,62],'Selisih awal20karena dikurangi12dan ditambah8menutup selisihnya. Pisahkan20dari96; sisa76dibagi2menjadi38. Bilanganbesar38+20=58.')
h('Enam kartu bertuliskan 7, 11, 15, 19, 23, dan 27 dibagi ke kotak merah, biru, dan kuning. Tiap kotak memuat dua kartu berjumlah 34. Berapa cara membagi kartu jika urutan kartu dalam kotak tidak dihitung?','6',[3,9,12],'Pasangan yang memenuhi ialah7–27,11–23,15–19. Pasangan untuk merah punya3pilihan,lalu biru2dan kuning1. Ada3×2=6cara.')
h('Dalam permainan, satu langkah menambah 3 atau 5 poin. Mulai dari 0, pemain tepat mencapai 8 poin dalam dua langkah. Berapa urutan langkah yang mungkin?','2',[1,3,4],'Dua urutan ialah3lalu5atau5lalu3. Dua langkah3hanya6;dua langkah5menjadi10.')
h('Tiga kotak masing-masing semula berisi 40 kartu. A memberi 7 kepada B; B memberi 12 kepada C; C memberi 5 kepada A. Berapa selisih isi kotak terbanyak dan tersedikit sekarang?','(40+12-5)-(40+7-12)',[5,10,14],'IsiakhirA38,B35,C47. Selisih terbanyak47dan tersedikit35adalah12.')
h('Satu regu mendapat 4 poin untuk jawaban benar dan kehilangan 1 poin untuk jawaban salah. Dari 10 jawaban, skornya 25. Berapa jawaban benar?','(25+10)//5',[5,6,8],'Jika semua benar,skor40. Setiap jawaban salah menurunkan skor5dari keadaan itu. Kekurangan40−25=15berarti3salahdan7benar. Cek7×4−3=25.')
h('Sejumlah kursi dapat disusun menjadi 7 baris sama banyak atau 9 baris sama banyak, tanpa sisa. Jumlah kursi kurang dari 100 dan lebih dari 50. Banyak kursi ...','63',[56,72,81],'Kelipatan7antara51dan99ialah56,63,70,77,84,91,98. Hanya63juga habis dibagi9.')
h('Kartu 1, 2, 3, dan 4 dipakai sekali untuk dua bilangan dua angka. Agar hasil pengurangan bilangan besar oleh kecil sebesar mungkin, susunan mana memberi hasil?','43-12',[19,27,29],'Perbedaan puluhan harus sebesar mungkin:4dan1. Sisa3dan2ditempatkan agar bilangan besar bertambah3dan bilangan kecil bertambah2. Hasil43−12=31.')
h('Kartu 2, 3, 5, dan 8 dipakai sekali untuk membuat dua bilangan dua angka. Berapa jumlah terkecil kedua bilangan?','(2+3)*10+5+8',[58,67,85],'Dua digit terkecil2dan3menempati puluhan. Digit5dan8menjadi satuan. Jumlah50+13=63,misalnya25+38.')
h('Sebuah kelas berisi 32 murid. Kursi diletakkan dalam beberapa meja berisi 4 kursi dan beberapa meja berisi 6 kursi. Semua 6 meja dipakai penuh. Ada berapa meja berisi 6 kursi?','(32-6*4)//2',[2,3,5],'Enam meja dengan4kursi menampung24. Kekurangan8diisi tambahan2kursi pada tiap meja besar. Jadi4meja berisi6kursi.')
h('Sebuah mesin menerima angka, menambah 15, lalu mengalikan 2. Mesin kedua menerima angka sama, mengalikan 3, lalu mengurangi 8. Berapa angka masukan agar hasil kedua mesin sama?','15*2+8',[23,30,46],'Mesinpertama menghasilkan dua kali masukan ditambah30;mesinkedua tiga kali masukan dikurangi8. Satu kali masukan harus38agar selisihnya tertutup. Cek(38+15)×2=106dan38×3−8=106.')
h('Dua mesin mengolah bilangan yang sama. Mesin A mengalikan 4 lalu menambah 8; mesin B menambah 2 lalu mengalikan 4. Selisih hasil kedua mesin untuk masukan 17 adalah ...','abs(17*4+8-(17+2)*4)',[2,6,8],'A memberi68+8=76. B memberi19×4=76. Hasil sama,sehingga selisih0; dua tambahan pada B ikut dikali4.')
h('Sebuah susunan 8 baris memiliki 7 kancing per baris. Raka menghitung 8 × 5 = 40 lalu menambah 2 saja. Berapa kekurangan hasil Raka dari jumlah sebenarnya?','8*7-(8*5+2)',[2,12,16],'Dua kolom tambahan masing-masing memuat8kancing,sehingga tambahannya16,bukan2. Kekurangannya16−2=14.')
h('Pada pengurangan 5□2 − 2□5, kedua kotak diisi digit sama. Ada berapa pilihan digit yang membuat hasilnya 297?','10',[1,8,9],'Bagian puluhan yang sama saling menghapus pada selisih. Nilai selalu502−205=297,apa pun digit0sampai9yang dipakai. Ada10pilihan.')
h('Dua bilangan semula berselisih 48. Bilangan besar dikurangi 15 dan bilangan kecil ditambah 9. Berapa selisih baru?','48-15-9',[42,54,72],'Dua perubahan mendekatkan bilangan:15dari sisi besar dan9dari sisi kecil. Selisih berkurang24menjadi24.')
h('Di papan tertulis 1 sampai 12, masing-masing sekali. Tiga bilangan berurutan dihapus dan jumlah yang tersisa 51. Bilangan tengah yang dihapus ...','(sum(range(1,13))-51)//3',[8,10,11],'Jumlah1sampai12adalah78. Tiga bilangan yang dihapus berjumlah27. Pada tiga bilangan berurutan,jumlahnya tiga kali bilangan tengah, sehingga tengahnya9;yang dihapus8,9,10.')
h('Keping permainan bernilai 5 dan 8 dapat ditukar. Sari ingin tepat 40 poin memakai sesedikit mungkin keping. Berapa keping yang diperlukan?','5',[4,6,8],'Empat keping maksimal32poin,belum40. Lima keping8memberi40, sehingga5keping adalah minimum.')
h('Setiap menang memperoleh 6 poin, setiap seri 2 poin, dan kalah 0. Tim bermain 8 kali, dengan tepat 2 seri dan total 28 poin. Berapa kekalahan tim?','8-2-(28-2*2)//6',[1,3,4],'Dua seri memberi4poin. Sisa24poin berasal dari4kemenangan. Dari8pertandingan dikurangi2seridan4menang,ada2kalah.')
h('Empat puluh murid masing-masing mengikuti sedikitnya satu kegiatan. Ada 24 murid dalam seni dan 22 dalam olahraga. Berapa murid mengikuti keduanya?','24+22-40',[4,8,12],'Jumlahcatatan24+22=46menghitung peserta ganda dua kali. Selisih dengan40murid berbeda ialah6peserta kedua kegiatan.')
h('Tersedia minibus dengan 8 kursi dan mobil dengan 4 kursi. Panitia memakai 5 kendaraan dan tepat menampung 32 orang tanpa kursi kosong. Berapa minibus dipakai?','(32-5*4)//4',[2,4,5],'Jika semuanya mobil,ada20kursi. Setiap mobil diganti minibus menambah4kursi. Tambahan12membutuhkan3minibus.')
h('Hasil membagi suatu bilangan cacah dengan 7 ialah 8 dengan sisa bukan nol. Ada berapa bilangan semula yang mungkin?','6',[5,7,8],'Bilangan semula56ditambah sisa1sampai6. Jadi kemungkinan57,58,59,60,61,62;ada6bilangan.')
h('Pada petak 2 × 2, jumlah baris atas 73, baris bawah 81, dan kolom kiri 69. Berapa jumlah kolom kanan?','73+81-69',[75,95,154],'Jumlahseluruhpetak73+81=154. Setelah mengeluarkan kolom kiri69,sisa kolom kanan85.')
h('Angka 3, 6, dan 9 dipakai sekali dalam perhitungan “□ × □ + □”. Berapa hasil terbesar yang dapat dibuat?','9*6+3',[45,57,63],'Pilih perkalian dua angka terbesar9dan6,lalu tambah3,sehingga57. Pilihanlain9×3+6=33dan6×3+9=27.')
h('Bilangan 95 dibagi suatu bilangan dari 2 sampai 9. Pembagi mana menghasilkan sisa 5 dan hasil bagi 10?','(95-5)//10',[6,7,8],'Nilaisemula=10kalipembagiditambah5. Kurangi5dari95menjadi90,lalu90÷10=9. Sisa5lebih kecil daripada9,jadi pembagian sah.')
h('Lani memberikan setengah kelerengnya kepada adik, lalu memberi 7 lagi. Kini ia menyimpan 18. Berapa kelerengnya semula?','(18+7)*2',[43,36,64],'Sebelum memberi7,Lani memegang25. Nilaiitu setengah dari jumlah semula,sehingga awalnya50kelereng.')
h('Sebuah bilangan dua angka dikurangi jumlah digitnya menghasilkan 63. Angka satuannya genap. Berapa bilangan awal yang mungkin?','5',[4,6,7],'Bilangan70sampai79selalu memberi63setelah dikurangi jumlahdigitnya. Yang satuannya genap ialah70,72,74,76,78;ada5.')
h('Kartu 2, 3, 4, 6, 8, dan 12 dipisah menjadi dua kartu per pasangan. Dua kartu dalam setiap pasangan harus memiliki hasil kali 24. Berapa pasangan berbeda dapat dibuat tanpa menggunakan kartu lagi?','3',[2,4,6],'Pasangan2dan12,3dan8,serta4dan6masing-masing berkali24. Ketiganya memakai seluruh kartu sekali.')
h('Suatu bilangan cacah dikali 3 lalu ditambah 7. Hasilnya lebih dari 40 dan kurang dari 60. Ada berapa bilangan awal yang mungkin?','6',[5,7,8],'Bilanganawal12sampai17memberi43,46,49,52,55,58. Angka11memberi40dan18memberi61,sehingga ada6pilihan.')
h('Empat keranjang memuat 10, 14, 18, dan 22 bola. Satu langkah memindahkan tepat satu bola ke keranjang lain. Berapa langkah paling sedikit agar isinya sama?','(10+14+18+22)//4-10+(10+14+18+22)//4-14',[6,10,12],'Jumlah64berarti16perkeranjang. Keranjangpertamakurang6dankedua kurang2,memerlukan8perpindahan. Pindahkan2darikeranjangketigadan6darikeempat;8langkah cukupdan tidakdapatdikurangi.')
h('Jumlah semua nomor 1 sampai 20 dihitung, lalu semua nomor genap dikurangkan lagi. Berapa hasil akhirnya?','sum(range(1,21))-sum(range(2,21,2))',[90,110,210],'Yangtersisahanyanomorganjil1,3,...,19. Pasangkan1+19,3+17,5+15,7+13,9+11. Limapasanganmasing-masing20memberi100.')
h('Rak A berisi 27 buku, B 18, dan C 15. Semua buku disusun ulang menjadi 8 tumpukan, masing-masing 7 buku. Berapa buku yang tidak masuk tumpukan?','27+18+15-8*7',[3,5,7],'Jumlahbuku60. Delapantumpukanmemakai56,sehingga4bukubelummasuk. Pembagianini tidakmengubahjumlahbukusemula.')
# Difficulty reading: replace direct hard drafts with nonroutine reasoning.
items[22]['prompt']='Pada penjumlahan 186 + 214, berapa puluhan baru yang diperoleh dari penjumlahan angka satuannya?'
items[65].update(prompt='Mulai dari 7, tiga perintah harus dipakai masing-masing sekali: tambah 3, kali 2, dan kurangi 4. Urutannya bebas. Berapa selisih hasil terbesar dan terkecil yang mungkin?',answer='7',wrong=['6','8','9'],explanation='Enam urutan menghasilkan16,12,13,13,12,9. Terbesar16dan terkecil9,sehingga selisih7. Mengalikan sebelum atau setelah tambahan mengubah hasilnya.')
items[69].update(prompt='Panitia menyiapkan beberapa kantong hadiah. Jika tiap kantong diisi 9 manik, tersisa 2. Jika tiap kantong diisi 10, persediaan kurang 7. Banyak kantong sama pada kedua rencana. Berapa kantong yang disiapkan?',answer='9',wrong=['8','10','11'],explanation='Menambah isi setiap kantong satu manik memerlukan9manik tambahan:2yang tersisa ditambah7yang masih kurang. Jadi ada9kantong. Persediaan semula9×9+2=83manik.')
items[72].update(prompt='Permainan dimulai dari 0. Setiap langkah menambah 3 atau 5 poin. Pemain harus tepat mencapai 16 poin dalam empat langkah. Berapa urutan langkah yang mungkin?',answer='6',wrong=['4','8','12'],explanation='Empat langkah3memberi12poin. Untuk mencapai16,diperlukan dua langkah5menggantikan dua langkah3. Urutannya3355,3535,3553,5335,5353,5533;ada6.')
items[80].update(prompt='Mesin A mengalikan masukan dengan 4 lalu menambah 8. Mesin B menambah 7 pada masukan yang sama lalu mengalikan 3. Berapa bilangan cacah terkecil agar hasil A lebih besar daripada B?',answer='14',wrong=['13','15','16'],explanation='B menghasilkan tiga kelompok masukan ditambah21,A empat kelompok ditambah8. Satu kelompok tambahan pada A harus melebihi selisih21−8=13. Masukan terkecil14;hasil A64dan B63. Masukan13memberi hasil sama60.')
items[83].update(prompt='Dua bilangan berjumlah 150 dan berselisih 48. Bilangan besar dikurangi 15, sedangkan yang kecil ditambah 9. Berapa hasil perubahan pada bilangan besar?',answer='84',wrong=['60','75','99'],explanation='Sisihkan selisih48dari150:sisanya102terbagi rata menjadi51. Bilangan besar semula51+48=99. Setelah dikurangi15,hasilnya84;bilangan kecil menjadi60.')
items[90].update(prompt='Petak 2 × 2 memiliki jumlah baris atas 73, baris bawah 81, dan kolom kiri 69. Petak kiri atas berisi 28. Berapa isi petak kanan bawah?',answer='40',wrong=['41','45','85'],explanation='Petak kiri bawah69−28=41. Jumlah baris bawah81,sehingga kanan bawah81−41=40. Baris atas juga memberi kanan atas45,sehingga seluruh petunjuk cocok.')
items[93].update(prompt='Lani memberikan setengah kelerengnya kepada adik. Adik mengembalikan 4 kelereng, lalu Lani memberikan 7 lagi. Kini Lani memegang 18. Berapa kelereng Lani semula?',answer='42',wrong=['46','50','58'],explanation='Telusuri mundur:sebelum memberi7,Lani memegang25. Sebelum menerima kembali4,ia memegang21. Itulah setengah jumlah semula,sehingga awalnya42kelereng.')
# Peer reading: clarify target and strengthen two remaining direct problems.
items[40]['prompt']='Tiga ruas lintasan berturut-turut panjangnya 125 m, 218 m, dan 157 m. Berapa panjang seluruh lintasan?'
items[43]['prompt']='Hasil 215 + 399 dapat dihitung dengan 215 + 400, lalu dikurangi ...'
items[76]['prompt']='Kartu 1, 2, 3, dan 4 dipakai sekali untuk membuat dua bilangan dua angka. Berapa hasil terbesar pengurangan bilangan besar oleh bilangan kecil?'
items[78]['prompt']='Sebuah kelas berisi 32 murid. Kursi diletakkan di sekeliling meja yang masing-masing menyediakan 4 atau 6 kursi. Semua 6 meja dipakai penuh. Ada berapa meja dengan 6 kursi?'
items[85].update(prompt='Keping permainan bernilai 5 dan 8 dipakai untuk membuat tepat 56 poin. Berapa selisih jumlah keping terbanyak dan tersedikit yang dapat dipakai?',answer='3',wrong=['2','4','5'],explanation='Jika keping8ada2,sisanya40dibuat dari8keping5;total10keping. Jika keping8ada7,tidak perlu keping5;total7keping. Banyak keping8lainnya dari0sampai7tidak menyisakan kelipatan5. Jadi selisih10−7=3.')
items[99].update(prompt='Kiriman buku berjumlah 27, 18, dan 15. Delapan kelompok sudah mendapat 7 buku per kelompok. Dua kelompok baru memerlukan 7 buku masing-masing dan boleh memakai buku sisa. Tambahan hanya tersedia dalam kotak berisi 9 atau 13 buku, paling banyak dua kotak. Berapa sisa akhir terkecil jika kebutuhan semua kelompok dipenuhi?',answer='3',wrong=['1','4','8'],explanation='Jumlah60buku,setelah56dibagikan tersisa4. Dua kelompok baru butuh14,sehingga perlu sedikitnya10buku tambahan. Satu kotak9tidak cukup;kotak13memberi sisa4+13−14=3. Dua kotak paling sedikit menambah18,sehingga sisanya lebih banyak. Jadi sisa minimum3.')
# Corrections found in option-reading before export.
items[64]['wrong']=['175','190','225']
items[91]['wrong']=['45','54','63']
import re
for r in items:
 t=r['explanation'];t=re.sub(r'(?<=\d)(?=[A-Za-z])|(?<=[A-Za-z])(?=\d)',' ',t);t=re.sub(r'([+×=−])',r' \1 ',t);t=re.sub(r'([,;])(?=\S)',r'\1 ',t);t=re.sub(r'\s+',' ',t)
 # Specific joined prose caught during manual reading.
 for a,b in [('Jumlahseluruhpetak','Jumlah seluruh petak'),('Bilanganawal','Bilangan awal'),('Nilaisemula','Nilai semula'),('kurang6dankedua','kurang 6 dan kedua'),('Yangtersisahanyanomorganjil','Yang tersisa hanya nomor ganjil'),('Jumlahbuku','Jumlah buku'),('Delapantumpukanmemakai','Delapan tumpukan memakai'),('bukubelummasuk','buku belum masuk'),('Pembagianini','Pembagian ini'),('tidakmengubahjumlahbukusemula','tidak mengubah jumlah buku semula'),('Bilanganbesar','Bilangan besar'),('Mesinpertama','Mesin pertama'),('mesinkedua','mesin kedua'),('Jumlahcatatan','Jumlah catatan'),('Limapasanganmasing-masing','Lima pasangan masing-masing'),('kali pembagiditambah','kali pembagi ditambah'),('bilanganawal','bilangan awal'),('jumlahdigitnya','jumlah digitnya')]:t=t.replace(a,b)
 for a,b in [('jaraknya:', 'jaraknya: '),('diberikan:', 'diberikan: '),('perkalian:', 'perkalian: '),('2:347','2: 347'),('diketahui:', 'diketahui: '),('RuangA','Ruang A'),('ruangB','ruang B'),('tidakdipakai','tidak dipakai'),('mundur:', 'mundur: '),('dariNisa','dari Nisa'),('untukA','untuk A'),('keunggulanB','keunggulan B'),('untukhadiah','untuk hadiah'),('IsiakhirA','Isi akhir A'),('salahdan','salah dan'),('seridan','seri dan'),('mungkin:', 'mungkin: '),('Cek(', 'Cek ('),('Pilihanlain','Pilihan lain'),('kalipembagiditambah','kali pembagi ditambah'),('Nilaiitu','Nilai itu'),('perkeranjang','per keranjang'),('Keranjangpertamakurang','Keranjang pertama kurang'),('dankedua','dan kedua'),('darikeranjangketigadan','dari keranjang ketiga dan'),('darikeempat','dari keempat'),('cukupdan','cukup dan'),('tidakdapatdikurangi','tidak dapat dikurangi'),('urutan:', 'urutan: '),('bilangan:', 'bilangan: '),('÷',' ÷ ')]:t=t.replace(a,b)
 t=re.sub(r'\s+',' ',t)
 r['explanation']=t
assert collections.Counter(r['level'] for r in items)=={'mudah':30,'sedang':30,'sulit':40}
assert len({r['prompt'].casefold() for r in items})==100
for i,r in enumerate(items,1):assert len(set([r['answer']]+r['wrong']))==4,(i,r)
positions=list(range(4))*25;random.Random(302001).shuffle(positions)
OUT.mkdir(parents=True,exist_ok=True)
with (OUT/'impor.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan'])
 for i,r in enumerate(items):
  options=r['wrong'][:];random.Random(3020+i).shuffle(options);options.insert(positions[i],r['answer']);w.writerow(['matematika','sd_3','advanced' if r['level']=='sulit' else 'basic',r['prompt'],*options,'ABCD'[positions[i]],r['explanation'],'',r['level']])
with (OUT/'soal-dan-pembahasan.md').open('w') as f:
 f.write('# Operasi bilangan cacah — Kelas 3 SD, semester 1\n\n')
 for i,r in enumerate(items,1):f.write(f"{i}. **{r['level'].capitalize()} — {r['prompt']}**\n\n   Jawaban: {r['answer']}.\n\n   Pembahasan: {r['explanation']}\n\n")
print('written',len(items),hashlib.sha256((OUT/'impor.csv').read_bytes()).hexdigest())
