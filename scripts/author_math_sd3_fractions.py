import pathlib,csv,json,random,hashlib,collections,itertools,re
from fractions import Fraction
OUT=pathlib.Path('/www/wwwroot/study/docs/kurikulum/kelas-03-sd/bank-soal/matematika/04-pecahan-satuan-dan-pecahan-senilai')
DATA='''mudah|Satu roti dibagi menjadi empat bagian sama besar. Satu bagiannya menyatakan ... dari roti utuh.|1/4|1/2|4/1|3/4|Satu dari empat bagian sama besar ditulis1/4.
mudah|Cokelat dibagi menjadi delapan petak sama besar. Dua petak dimakan. Pecahan bagian yang dimakan ialah ...|2/8|2/6|6/8|8/2|Pembilang2menyatakan petak yang dimakan;penyebut8menyatakan seluruh petak semula.
mudah|Pada pecahan 1/6, bilangan 6 menyatakan ...|banyak bagian sama besar dalam satu utuh|banyak bagian yang dipilih|ukuran benda dalam sentimeter|jumlah benda yang harus dibeli|Penyebut menyatakan satu utuh dibagi menjadi berapa bagian sama besar.
mudah|Pembilang pecahan 3/5 adalah ...|3|5|2|8|Pembilang terletak di atas garis pecahan;nilainya3.
mudah|Dua pita sama panjang. Satu diambil 1/3, yang lain 1/5. Bagian mana lebih panjang?|1/3|1/5|sama panjang|tidak dapat dibandingkan meski pita utuh sama panjang|Jika utuh sama panjang,pembagian menjadi3menghasilkan potongan lebih panjang daripada pembagian menjadi5.
mudah|Satu jeruk dibagi dua sama besar. Bagian yang diambil Sani disebut ...|setengah jeruk|sepertiga jeruk|seperempat jeruk|dua jeruk|Satu dari dua bagian sama besar adalah setengahatau1/2.
mudah|Raka memotong kertas menjadi tiga bagian yang tidak sama luas. Mengapa satu bagian belum tentu menyatakan 1/3?|bagian harus sama besar untuk menyatakan sepertiga|semua kertas harus berwarna sama|kertas harus dibagi lebih dari tiga|pecahan tidak boleh dipakai untuk kertas|Pecahan1/3mengacu pada satu dari tiga bagian sama besar,bukan sembarang tiga potongan.
mudah|Manakah pecahan satuan, yaitu pecahan dengan pembilang 1?|1/7|2/7|7/1|3/7|Pecahan satuan mempunyai satu bagian sebagai pembilang,sehingga1/7memenuhi.
mudah|Empat dari delapan petak yang sama luas diwarnai. Bagian berwarna senilai dengan ...|1/2|1/4|3/4|1/8|Empat petak dari delapan adalah separuh seluruh petak;4/8senilai1/2.
mudah|Pecahan mana senilai dengan 1/2?|3/6|1/3|1/6|4/6|Tiga dari enam bagian sama besar merupakan setengah dari satu utuh.
mudah|Dua belas apel dibagi menjadi empat kelompok sama banyak. Seperempat seluruh apel berisi ... apel.|3|2|4|8|12dibagi4menghasilkan3apel per kelompok;itulah1/4seluruh apel.
mudah|Pada dua lembar kertas sama luas, 3/7 lembar pertama dan 5/7 lembar kedua diwarnai. Bagian berwarna yang lebih kecil ialah ...|3/7|5/7|sama besar|tidak dapat dibandingkan karena warnanya berbeda|Ukuran bagian sama-sama sepertujuh. Tiga bagian lebih sedikit daripada lima.
mudah|Berapa bagian sebesar 1/8 utuh yang diperlukan untuk menyusun satu utuh?|8|4|7|9|Delapan bagian seperdelapan menyusun seluruh utuh.
mudah|Satu dari lima petak sama besar dibiarkan putih. Bagian yang diwarnai ...|4/5|1/5|3/5|5/4|Lima petak dikurangi satu menyisakan empat petak berwarna,dari total lima.
mudah|Roti dibagi tiga sama besar. Danu mengambil dua potong. Bagian Danu ...|2/3|1/3|3/2|2/1|Danu mengambil dua dari tiga bagian sama besar,sehingga2/3.
mudah|Dua bagian setengah dari kertas utuh yang sama digabung. Hasilnya ...|1 utuh|1/2 utuh|1/4 utuh|2 utuh|Kedua setengah melengkapi satu kertas utuh.
mudah|Penyebut pada pecahan 2/3 adalah ...|3|2|1|5|Bilangan di bawah garis pecahan menyatakan penyebut,yaitu3.
mudah|Satu pita dibagi menjadi sepuluh potongan sama panjang. Satu potongan menyatakan ...|1/10|10/1|1/5|9/10|Satu dari sepuluh bagian sama panjang ditulis1/10.
mudah|Dari dua pecahan satuan 1/6 dan 1/3 pada satu utuh yang sama, pecahan yang lebih kecil adalah ...|1/6|1/3|sama besar|keduanya satu utuh|Semakin banyak bagian sama besar yang membagi satu utuh,semakin kecil tiap bagiannya.
mudah|Manakah yang terbesar jika semua mengacu pada satu utuh yang sama?|1/2|1/3|1/4|1/5|Setengah terbentuk dari pembagian menjadi dua,sehingga bagiannya paling besar dibanding ketiga pembagian lain.
mudah|Luas kertas dan banyak bagian sama besar tidak berubah. Sebuah bagian dicat biru lalu diganti merah. Nilai pecahan luas bagian itu ...|tetap|menjadi dua kali|menjadi setengah|menjadi nol|Warna tidak mengubah luas atau hubungan bagian dengan utuh.
mudah|Pita sama panjang dibagi menjadi 4 atau 8 potongan sama panjang. Potongan mana lebih pendek?|potongan dari pembagian delapan|potongan dari pembagian empat|keduanya selalu sama panjang|potongan yang warnanya lebih gelap|Dengan utuh sama panjang,lebih banyak potongan membuat tiap potongan lebih pendek.
mudah|Seluruh enam petak sama besar diwarnai. Pecahan bagian berwarna ...|6/6|1/6|5/6|6/1|Enam bagian dari total enam adalah6/6atau satu utuh.
mudah|Dua dari empat potong sama besar setara dengan ... dari satu utuh.|1/2|1/4|3/4|1/8|2/4adalah dua dari empat bagian,yaitu setengah.
mudah|Urutan pecahan satuan dari kecil ke besar pada utuh yang sama ialah ...|1/8, 1/6, 1/4|1/4, 1/6, 1/8|1/6, 1/8, 1/4|1/8, 1/4, 1/6|Pada pecahan satuan,penyebut lebih besar berarti bagian lebih kecil. Jadi1/8<1/6<1/4.
mudah|Sebuah lingkaran dibagi menjadi lima sektor sama luas. Tiga sektor berwarna. Bagian berwarna dinyatakan oleh ...|3/5|5/3|2/5|3/2|Pembilang3menyatakan sektor berwarna;penyebut5menyatakan seluruh sektor sama luas.
mudah|Tidak ada bagian yang diwarnai pada lima petak sama besar. Pecahan bagian berwarna ...|0/5|1/5|5/5|5/1|Nol bagian terpilih dari lima bagian ditulis0/5.
mudah|Empat dari lima bagian sama besar sudah ditempel. Bagian yang belum ditempel ...|1/5|4/5|1/4|5/1|Satu utuh terdiri atas lima bagian. Setelah empat terpasang,tersisa satu bagian dari lima.
mudah|Satu potong sepertiga dibagi dua sama besar. Setiap potongan baru berukuran ... dari utuh semula.|1/6|1/3|1/2|2/3|Jika setiap sepertiga dibagi dua,seluruh utuh menjadi enam bagian sama besar. Tiap potongan baru1/6.
mudah|Dua pita utuh sama panjang. Bagian pertama 3/8, bagian kedua 5/8. Perbandingan yang tepat ialah ...|3/8 < 5/8|3/8 > 5/8|3/8 = 5/8|3/8 > 1 utuh|Kedua pecahan memiliki penyebut sama. Tiga bagian lebih kecil daripada lima bagian.
sedang|Delapan belas kelereng dibagi menjadi dua kelompok sama banyak. Setengah seluruh kelereng adalah ...|9|8|10|12|18dibagi2sama dengan9.
sedang|Dua belas petak dibagi menjadi empat kelompok sama banyak. Tiga kelompok diwarnai. Berapa petak yang diwarnai?|9|3|6|8|Satu kelompok berisi12÷4=3petak. Tiga kelompok memuat9petak,sehingga luas berwarna3/4utuh.
sedang|Pasangan mana yang senilai pada utuh sama besar?|3/6 dan 4/8|2/6 dan 4/8|1/3 dan 3/4|2/4 dan 3/8|3dari6dan4dari8sama-sama setengah utuh.
sedang|Pada dua papan sama luas, papan A diwarnai setengah dan papan B diwarnai dua dari enam petak sama besar. Bagian berwarna lebih besar pada ...|A, karena setengah sama dengan tiga dari enam|B, karena dua selalu lebih dari satu|keduanya sama karena memakai enam petak|tidak dapat dinilai meski luas utuh sama|Setengah dapat ditulis3/6. Jadi3/6lebih besar daripada2/6.
sedang|Seperempat dari24kartu dibandingkan dengan seperdelapan dari24kartu. Selisih banyak kartu kedua kelompok ...|3|2|4|6|Seperempat24ialah6;seperdelapan24ialah3. Selisih6−3=3kartu.
sedang|Selembar kertas dibagi tiga sama luas. Tiap bagian kemudian dibagi empat sama luas. Berapa pecahan tiap bagian kecil dari utuh semula?|1/12|1/7|1/4|1/3|Seluruh kertas sekarang mempunyai3×4=12bagian sama luas. Satu bagian kecil1/12.
sedang|Empat petak dari12petak sama luas diwarnai. Manakah pecahan satuan yang senilai dengan bagian berwarna?|1/3|1/4|1/6|1/2|12dapat dibagi menjadi tiga kelompok masing-masing4petak. Satu kelompok berwarna berarti1/3.
sedang|Urutkan1/6,1/2,1/4dari bagian terbesar ke terkecil untuk utuh yang sama.|1/2, 1/4, 1/6|1/6, 1/4, 1/2|1/4, 1/2, 1/6|1/2, 1/6, 1/4|Penyebut kecil pada pecahan satuan memberi bagian lebih besar. Urutannya setengah,seperempat,seperenam.
sedang|Dua dari tujuh petak sama besar dicat pagi hari. Tiga petak lain dicat sore hari tanpa menimpa yang lama. Pecahan yang sudah dicat ...|5/7|3/7|2/7|5/14|Total petak tetap7,sedangkan yang berwarna2+3=5. Bagian berwarna5/7.
sedang|Sebuah pita dibagi8sama panjang. Dua bagian dipotong, sisanya disimpan. Pecahan bagian yang disimpan senilai dengan ...|3/4|1/4|1/2|7/8|Sisa6dari8bagian,yaitu6/8. Gabungkan tiap dua bagian menjadi satu seperempat;6/8=3/4.
sedang|Adi membagi kertas menjadi6bagian sama luas dan mewarnai3. Beni membagi kertas sama luas menjadi4bagian. Berapa bagian Beni perlu diwarnai agar luasnya sama?|2|1|3|4|Adi mewarnai3/6atau setengah. Pada empat bagian,setengah adalah dua bagian.
sedang|Satu kue dibagi4sama besar,lalu setiap potong dibagi3sama besar. Berapa potong kecil yang mewakili seperempat kue?|3|1|4|12|Seluruh kue menjadi12bagian kecil. Seperempatnya berisi3bagian kecil,yaitu satu potongan awal.
sedang|Enam belas benda dibagi dalam empat kelompok sama banyak. Satu kelompok dipakai. Berapa benda yang belum dipakai?|12|4|8|15|Satu kelompok berisi4benda. Yang belum dipakai16−4=12atau3/4keseluruhan.
sedang|Kertas A dan B sama luas. A dibagi5sama besar dan satu bagian diwarnai;B dibagi10sama besar. Agar setara dengan A,berapa bagian B diwarnai?|2|1|3|5|Setiap bagian Asetara dengan dua bagian B,karena10bagian Bmembagi tiap seperlima menjadi dua.
sedang|Pecahan2/6senilai1/3. Jika1/3selembar kertas diwarnai pada kisi9petak sama luas,berapa petak berwarna?|3|2|4|6|Tiga kelompok sama besar dari9petak masing-masing berisi3petak. Sepertiga berarti satu kelompok,yaitu3petak.
sedang|Pada papan yang sama,warna merah menutup1/4dan biru menutup2/4tanpa tumpang tindih. Berapa bagian yang masih putih?|1/4|1/2|3/4|1/8|Merah dan biru menutup3dari4bagian. Tersisa1dari4bagian putih.
sedang|Setengah isi sebuah kotak adalah12pensil. Berapa pensil dalam kotak penuh?|24|6|12|36|Setengah merupakan satu dari dua bagian sama banyak. Kotak penuh berisi2×12=24pensil.
sedang|Dua wadah berukuran berbeda masing-masing terisi setengah. Dari informasi ini saja,dapatkah jumlah air keduanya dipastikan sama?|tidak, karena ukuran utuh berbeda dan volumenya belum diketahui|ya, karena kedua pecahannya1/2|ya, karena air selalu mengambil bentuk wadah|tidak, karena pecahan tidak dapat digunakan pada wadah|Pecahan sama menunjukkan hubungan dengan wadahnya sendiri. Banyak air memerlukan ukuran wadah utuh yang sebanding.
sedang|Satu dari tiga bagian pita sama panjang diberi warna. Jika satu utuh dijadikan6bagian sama panjang,tanpa mengubah luas berwarna,berapa bagian baru yang berwarna?|2|1|3|4|Setiap sepertiga menjadi dua seperenam. Bagian berwarna1/3=2/6.
sedang|Mana yang menunjukkan bahwa1/4dan2/8senilai?|keduanya menutup luas sama pada dua utuh sama luas|penyebut4lebih kecil daripada8sehingga nilainya pasti berbeda|pembilang2lebih besar sehingga2/8pasti lebih besar|setiap pecahan yang mengandung2mempunyai nilai sama|Untuk menilai kesenilaian,bandingkan luas bagian dari utuh yang sama besar. Seperempat sama dengan dua seperdelapan.
sedang|Bagian1/5dari seutas pita panjang20cm adalah ... cm.|4|2|5|10|20dibagi5bagian sama panjang menghasilkan4cm per bagian.
sedang|Satu kertas dibagi12petak sama luas. Tiga petak berwarna. Berapa petak perlu ditambah agar menjadi setengah kertas?|3|2|4|6|Setengah12ialah6petak. Sudah ada3,sehingga perlu3lagi.
sedang|Dari pecahan2/9,7/9,4/9,dan5/9,manakah yang berada di antara4/9dan7/9?|5/9|2/9|4/9|7/9|Penyebutnya sama. Di antara pembilang4dan7pada pilihan,hanya5yang memenuhi batas terbuka.
sedang|Dua kue sama besar dipotong berbeda. Kue A dibagi2sama besar,Kue Bdibagi6sama besar. Dua potong Asetara berapa potong B?|6|2|3|4|Dua potong Aadalah satu kue utuh. Enam potong Bmenyusun satu kue yang sama besar.
sedang|Sebuah kertas dibagi menjadi bagian sama luas. Tiga bagiannya sama dengan setengah kertas. Kertas penuh memiliki berapa bagian?|6|3|5|9|Jika3bagian menyatakan setengah,dua setengah memuat3+3=6bagian.
sedang|Papan persegi dibagi dua bagian sama luas,lalu tiap bagian dibagi dua sama luas lagi. Satu bagian terakhir menyatakan ...|1/4|1/2|1/3|2/3|Dua pembagian sama besar berturut-turut menghasilkan2×2=4bagian sama luas.
sedang|Tina mempunyai1/3pita,sedangkan Rara mempunyai2/6pita dari pita utuh sama panjang. Kesimpulan yang tepat ialah ...|keduanya sama panjang|pita Tina lebih panjang karena pembilang lebih kecil|pita Rara lebih panjang karena penyebut lebih besar|belum bisa dibandingkan meski utuh sama panjang|1/3senilai2/6,sehingga bagian keduanya sama panjang.
sedang|Ada20manik dalam satu kumpulan. Seperlima berwarna putih,selebihnya biru. Banyak manik biru ...|16|4|15|18|Manik putih20÷5=4. Sisanya20−4=16berwarna biru.
sedang|Sebuah kue dibagi8sama besar. Tiga potong dimakan,dua potong lain dibagikan. Pecahan kue yang masih ada ...|3/8|5/8|2/8|3/5|Lima potong sudah keluar,tersisa8−3−2=3dari8potong awal.
sedang|Kisi mempunyai12petak sama luas. Bagian yang diwarnai tepat1/4utuh. Pernyataan mana benar?|ada3petak berwarna dan9putih|ada4petak berwarna dan8putih|ada1petak berwarna dan11putih|ada6petak berwarna dan6putih|Seperempat12ialah3. Petak putih12−3=9.'''
items=[]
for line in DATA.splitlines():
 level,prompt,answer,w1,w2,w3,explanation=line.split('|');items.append(dict(level=level,prompt=prompt,answer=answer,wrong=[w1,w2,w3],explanation=explanation))
def h(prompt,answer,wrong,explanation):items.append(dict(level='sulit',prompt=prompt,answer=str(answer),wrong=list(map(str,wrong)),explanation=explanation))
v=Fraction(4+3-1,12);assert v==Fraction(1,2)
h('Papan dibagi menjadi3baris dan4kolom petak sama luas. Seluruh baris teratas dan kolom paling kiri diwarnai. Petak pertemuannya hanya dihitung sekali. Berapa pecahan papan yang berwarna?',v,['1/3','7/12','2/3'],'Baris teratas memuat4petak,kolom kiri3petak,dan1petak masuk keduanya. Total4+3−1=6dari12petak,sehingga1/2papan.')
v=Fraction(2*4+2*4-2*2,16);assert v==Fraction(3,4)
h('Kisi4×4memiliki16petak sama luas. Dua baris teratas dan dua kolom paling kanan diwarnai tanpa menghitung petak ganda. Berapa bagian papan yang berwarna?',v,['1/2','1','7/8'],'Dua baris menutup8petak dan dua kolom8petak. Empat petak termasuk keduanya. Luas gabungan8+8−4=12dari16,yaitu3/4.')
a=[n for n in range(1,101) if n%12==0 and n//4-n//6==2];assert a==[24]
h('Satu pita dibagi menjadi empat bagian sama panjang;percobaan lain membaginya menjadi enam bagian sama panjang. Satu potong seperempat lebih panjang2cm daripada satu potong seperenam. Berapa panjang pita utuh?',a[0],[12,18,36],'Bayangkan pita menjadi12bagian sama panjang. Seperempat memuat3bagian dan seperenam2bagian. Selisih satu bagian kecil2cm,sehingga panjang utuh12×2=24cm.')
a=[n for n in range(1,101) if n%15==0 and n//3+n//5==16];assert a==[30]
h('Sepertiga isi sebuah kotak adalah banyak kartu kelompok A,seperlima isinya adalah kelompok B. Keduanya tidak tumpang tindih dan jumlah kartu Aserta B16. Berapa isi kotak penuh?',a[0],[24,40,48],'Bagi isi penuh menjadi15kelompok sama. Sepertiga berarti5kelompok,seperlima3kelompok. Delapan kelompok memuat16kartu,sehingga satu kelompok2dan total30kartu.')
v=Fraction(36//3+36//4,36);assert v==Fraction(7,12)
h('Papan memiliki36petak sama luas. Sepertiganya dicat merah,lalu seperempat dari seluruh papan dicat biru pada petak yang masih putih. Berapa pecahan luas yang kini berwarna?',v,['5/12','1/2','3/4'],'Merah memuat12petak dan biru9petak tanpa tumpang tindih. Total21dari36petak. Setiap kelompok3petak memberi7dari12kelompok,yaitu7/12.')
v=Fraction(sum(i%3==0 for i in range(1,25)),24);assert v==Fraction(1,3)
h('Dua puluh empat petak sama luas diwarnai dengan pola dua petak merah,lalu satu putih,terus berulang dari petak pertama. Berapa pecahan seluruh papan yang putih?',v,['1/4','1/2','2/3'],'Setiap3petak mempunyai1putih. Dalam24petak ada8kelompok pola dan8petak putih. Delapan dari24senilai1/3.')
v=16//2-12//4;assert v==5
h('Kue besar dipotong16bagian sama besar dan kue kecil12bagian sama besar. Satu potongan besar dan satu potongan kecil kebetulan sama berat. Beni menerima setengah kue besar,Sari seperempat kue kecil. Selisih banyak potongan setara yang diterima mereka ...',v,[2,4,6],'Beni menerima8potong besar,Sari3potong kecil. Karena berat per potong disamakan dalam soal,selisihnya8−3=5potongan setara.')
a=[n for n in range(1,49) if n%2==n%3==n%4==0];assert a[0]==12
h('Satu papan ingin dibagi menjadi petak sama luas. Tanpa memotong petak lagi,warna harus dapat menutup tepat1/2,1/3,atau1/4papan. Berapa jumlah petak paling sedikit?',a[0],[6,8,10],'Jumlah petak harus dapat dibagi2,3,4tanpa sisa. Kelipatan bersama terkecil12;setengahnya6,sepertiganya4,seperempatnya3petak.')
v=Fraction(12-4,24-8);assert v==Fraction(1,2)
h('Kantong berisi12manik merah dan12biru. Empat merah serta empat biru dikeluarkan. Dari kumpulan yang masih ada,pecahan manik merah ialah ...',v,['1/3','2/5','2/3'],'Tersisa8merah dan8biru,total16. Bagian merah8/16senilai1/2;utuh yang dibandingkan ialah kumpulan sisa.')
v=Fraction(12-4,24-4);assert v==Fraction(2,5)
h('Kotak berisi12kartu merah dan12putih. Hanya4kartu merah diambil. Pecahan kartu merah dari semua kartu yang masih di kotak ...',v,['1/2','1/3','3/5'],'Tersisa8merah dan12putih,total20kartu. Bagian merah8/20=2/5,bukan8/24karena jumlah utuhnya berubah.')
v=9*3-8*2;assert v==11
h('Sepertiga panjang pita A9cm,sedangkan setengah panjang pita B8cm. Berapa selisih panjang kedua pita utuh?',v,[1,7,17],'Pita Autuh3×9=27cm. Pita Butuh2×8=16cm. Selisihnya27−16=11cm.')
v=Fraction(12+8-4,24);assert v==Fraction(2,3)
h('Pada24petak sama luas,setengah papan berwarna merah dan sepertiga papan berwarna biru. Empat petak termasuk kedua warna. Berapa pecahan papan yang mempunyai sedikitnya satu warna?',v,['5/6','1/2','1/3'],'Merah12petak,biru8petak. Empat petak dihitung pada keduanya,sehingga gabungan12+8−4=16. Bagian16/24senilai2/3.')
v=Fraction((24-24//4)//3,24);assert v==Fraction(1,4)
h('Dari24keping,seperempatnya disimpan. Sepertiga dari keping yang tidak disimpan diberikan kepada adik. Keping adik merupakan pecahan berapa dari24keping semula?',v,['1/3','1/6','3/4'],'Enam keping disimpan,sehingga18tidakdisimpan. Adik menerima18÷3=6keping. Dari kumpulan semula,6/24senilai1/4.')
h('Kertas dibagi9petak sama luas dan3petak diwarnai. Hanya tiga petak berwarna itu dipotong dua sama luas. Kini ada6potong berwarna dan6potong putih. Apakah luas berwarna menjadi setengah?','tidak, karena potongan baru tidak semuanya sama luas',['ya, karena jumlah potongan berwarna dan putih sama','ya, karena memotong selalu menambah luas berwarna','tidak, karena warna berubah menjadi seluruh kertas'],'Enam potong berwarna masing-masing setengah ukuran petak putih. Luas berwarna tetap3/9atau1/3;jumlah potongan tidak dapat dibandingkan langsung ketika ukurannya berbeda.')
v=6//3*2;assert v==4
h('Kertas memiliki6petak sama luas,tepat sepertiganya diwarnai. Setiap petak pada seluruh kertas kemudian dibagi dua sama luas. Berapa petak baru yang berwarna?',v,[2,3,6],'Awalnya2petak berwarna. Masing-masing menjadi dua,sehingga4petak kecil berwarna dari12petak baru. Nilai luas tetap1/3.')
a=[Fraction(1,n) for n in range(2,101) if Fraction(1,n)<Fraction(1,4)];assert max(a)==Fraction(1,5)
h('Pecahan satuan harus lebih kecil daripada1/4,namun nilainya sebesar mungkin. Penyebutnya bilangan positif. Pecahan yang tepat ...',max(a),['1/3','1/4','1/6'],'Agar lebih kecil dari1/4,penyebut harus lebih besar dari4. Yang paling kecil5memberi bagian terbesar yang masih memenuhi,yaitu1/5.')
a=[Fraction(1,n) for n in range(2,101) if Fraction(1,8)<Fraction(1,n)<Fraction(1,5)];assert min(a)==Fraction(1,7)
h('Pecahan satuan terletak di antara1/8dan1/5,kedua batas tidak boleh dipilih. Dari semua yang memenuhi,manakah yang terkecil?',min(a),['1/6','1/8','1/4'],'Penyebut yang mungkin6atau7. Nilai1/7lebih kecil daripada1/6,tetapi masih lebih besar daripada1/8.')
h('Pita utuh A,B,Csama panjang. Seperempat pita Adibagi dua sama panjang;setengah pita Bdibagi empat sama panjang;sepertiga pita Cdibagi tiga sama panjang. Potongan baru mana sama panjang?','potongan A dan B saja',['potongan A dan C saja','potongan B dan C saja','ketiganya sama panjang'],'Potongan Amenjadi1/8utuh;Bjugamenjadi1/8utuh. Potongan Cmenjadi1/9utuh,sehingga hanya Adan Bsama panjang.')
a=[n for n in range(2,11) if Fraction(1,6)<Fraction(1,n)<Fraction(1,2)];assert a==[3,4,5]
h('Penyebut pecahan satuan dipilih dari2sampai10. Pecahan harus lebih besar daripada1/6tetapi lebih kecil daripada1/2. Ada berapa pilihan penyebut?',len(a),[2,4,5],'Penyebut3,4,5memberi1/3,1/4,1/5yang memenuhi. Penyebut2dan6adalah batas yang dilarang;penyebut lebih besar dari6memberi nilai lebih kecil.')
values=[Fraction(1,2),Fraction(2,4),Fraction(3,6),Fraction(4,8),Fraction(2,3)];v=sum(a==b==Fraction(1,2) for a,b in itertools.combinations(values,2));assert v==6
h('Lima kartu diberi label A=1/2,B=2/4,C=3/6,D=4/8,E=2/3. Dua kartu berbeda dipilih;urutannya tidak dihitung. Ada berapa pasangan yang keduanya senilai dengan setengah?',v,[3,4,8],'Kartu A,B,C,Dsemuanya setengah,sedangkan Ebukan. Pasangan AB,AC,AD,BC,BD,CDmemenuhi;ada6pasangan.')
v=Fraction(24-24//2-24//3,24);assert v==Fraction(1,6)
h('Dua puluh empat kancing dikelompokkan menjadi tiga warna. Setengahnya merah,sepertiganya biru,dan sisanya hijau. Tidak ada kancing yang masuk dua kelompok warna. Bagian hijau ...',v,['1/4','1/3','5/6'],'Merah12dan biru8,total20kancing. Sisa4dari24berwarna hijau. Bagian4/24senilai1/6.')
v=Fraction((24-24//4)*2//3,24);assert v==Fraction(1,2)
h('Ibu memakai seperempat dari24potong kue. Adik lalu mendapat sepertiga dari sisa kue. Berapa pecahan kue semula yang masih tersisa setelah keduanya mengambil?',v,['5/12','1/3','3/4'],'Ibu memakai6,sehingga tersisa18. Adik mengambil6dari18itu,sehingga sisa akhir12dari24potong awal,yaitu1/2.')
v=(9+3)*2;assert v==24
h('Setengah koleksi stiker diberikan kepada teman,lalu3stiker lagi ditempel di buku. Kini tersisa9stiker. Berapa jumlah stiker sebelum dibagikan?',v,[12,18,30],'Sebelum menempel3,sisa setelah pembagian adalah12. Karena12merupakan setengah koleksi awal,jumlah awal24.')
v=Fraction(60-60//3-60//4,60);assert v==Fraction(5,12)
h('Enam puluh manik terbagi dalam warna merah,biru,dan putih. Sepertiganya merah,seperempatnya biru,dan tidak ada warna tumpang tindih. Berapa bagian kumpulan yang putih?',v,['1/3','7/12','1/4'],'Merah20dan biru15. Putih60−20−15=25manik. Pecahan25/60senilai5/12,setelah setiap kelompok5manik digabung.')
v=(Fraction(1,4)+Fraction(1,3))/2;assert v==Fraction(7,24)
h('Dua kue utuh sama besar masing-masing dapat dibagi12potong sama besar. Dari kue Atersisa seperempat,dari kue Bsepertiga. Jika dua kue utuh semula dianggap seluruh persediaan,berapa pecahan persediaan yang tersisa?',v,['7/12','1/6','1/4'],'Sisa A3potongdan B4potong,total7. Seluruh persediaan semula24potong,jadi yang tersisa7/24,bukan7/12dari satu kue.')
v=(Fraction(1)+Fraction(1,2)+Fraction(1,4))/3;assert v==Fraction(7,12)
h('Tiga kertas utuh sama luas tersedia. Kertas pertama diwarnai seluruhnya,kedua setengahnya,ketiga seperempatnya. Jika ketiga kertas dianggap satu kumpulan,bagian berwarna dari seluruh kumpulan ...',v,['7/4','3/4','1/2'],'Bayangkan tiap kertas4petak,sehingga kumpulan12petak. Yang berwarna4+2+1=7petak. Pecahannya7/12dari kumpulan tiga kertas.')
v=Fraction(24-24//2-24//4-24//8,24);assert v==Fraction(1,8)
h('Dari24petak sama luas,setengahnya diberi tanda A,seperempat tanda B,seperdelapan tanda C. Tiap petak paling banyak mendapat satu tanda. Berapa bagian tanpa tanda?',v,['1/4','1/6','3/8'],'A12petak,B6,C3;total bertanda21. Sisa3dari24tanpa tanda,yaitu1/8.')
a=[(x,36-x) for x in range(1,36) if Fraction(x,4)==Fraction(36-x,2)];assert a==[(24,12)]
h('Pita Adan Bpanjang total36cm. Seperempat pita Asama panjang dengan setengah pita B. Berapa panjang pita A?',a[0][0],[12,18,30],'Pita Aempat bagian sama,sedangkan Bdua bagian yang ukurannya sama dengan bagian A. Total6bagian panjangnya36cm,sehingga satu bagian6cm. Pita A4×6=24cm.')
v=Fraction(4*2,4*2+4*3);assert v==Fraction(2,5)
h('Setengah isi kotak Aadalah4kelereng. Sepertiga isi kotak Bjuga4kelereng. Semua isi digabung. Kelereng dari kotak Amerupakan pecahan berapa dari gabungan?',v,['1/2','1/3','3/5'],'Kotak A8dan kotak B12kelereng,total20. Bagian dari A8/20senilai2/5.')
v=Fraction(sum(n%3==0 or n%4==0 for n in range(1,19)),18);assert v==Fraction(1,2)
h('Delapan belas petak sama luas diberi nomor1sampai18. Petak bernomor kelipatan3atau4diwarnai;petak yang memenuhi keduanya tetap dihitung sekali. Berapa bagian papan berwarna?',v,['5/9','4/9','2/3'],'Kelipatan3ada6nomor,kelipatan4ada4,dan nomor12masuk kedua daftar. Jadi6+4−1=9petak berwarna,dari18petak:1/2.')
v=32//(2**4);assert v==2
h('Selembar kertas mempunyai luas32petak satuan. Kertas dilipat untuk menandai setengah,lalu salah satu setengah dibagi dua lagi,dan proses memilih satu bagian lalu membaginya dua diulangi sampai empat kali pembagian. Luas satu bagian terakhir ... petak satuan.',v,[1,4,8],'Urutan luas bagian yang dipilih32→16→8→4→2. Empat pembagian sama besar membuat satu bagian terakhir2petak satuan,atau1/16utuh.')
v=Fraction(20,20+20*2);assert v==Fraction(1,3)
h('Pita A20cm. Setengah pita Asama panjang dengan seperempat pita B. Jika pita Adan Bdisambung,bagian yang berasal dari Aialah ...',v,['1/2','1/4','2/3'],'Setengah A10cm,maka seperempat Bjuga10cm,sehingga B40cm. Gabungan60cm;bagian A20/60senilai1/3.')
v=Fraction(24//8*3-24//3,24);assert v==Fraction(1,24)
h('Dua papan sama luas masing-masing dibagi24petak sama luas. Papan Adiwarnai sepertiga. Papan Bdibagi lagi dalam8kelompok sama besar,dan3kelompok diwarnai. Selisih luas berwarna dinyatakan sebagai pecahan satu papan ...',v,['1/12','1/8','1/6'],'Aberwarna24÷3=8petak. Tiap kelompok Bberisi3petak,sehingga3kelompok9petak. Selisih1dari24petak,yaitu1/24.')
v=Fraction(12-12//2-(12-12//2)//3,12);assert v==Fraction(1,3)
h('Dua belas roti kecil dibagikan kepada tiga anak. Anak pertama menerima setengah semuanya. Anak kedua mendapat sepertiga dari sisa setelah anak pertama. Anak ketiga menerima sisanya. Bagian anak ketiga dari persediaan semula ...',v,['1/6','1/4','1/2'],'Anak pertama6roti,tersisa6. Anak kedua6÷3=2. Anak ketiga mendapat4dari12roti semula,yaitu1/3.')
v=Fraction(40//5+40//4+(40-40//5-40//4)//2,40);assert v==Fraction(29,40)
h('Buku40halaman dibaca tanpa mengulang. Hari pertama selesai seperlima buku,hari kedua seperempat buku utuh,hari ketiga setengah dari halaman yang belum dibaca. Bagian buku yang sudah dibaca ...',v,['9/20','11/40','3/4'],'Hari pertama8halaman,kedua10,sehingga tersisa22. Hari ketiga11halaman. Total8+10+11=29dari40halaman,yaitu29/40.')
v=Fraction(18//2-(18//2)//3,18);assert v==Fraction(1,3)
h('Setengah papan18petak diwarnai biru. Sepertiga dari petak biru kemudian dihapus warnanya. Berapa pecahan papan yang masih biru?',v,['1/6','1/2','2/3'],'Awalnya9petak biru. Tiga di antaranya dihapus,sehingga6masih biru. Bagian6/18senilai1/3dari papan semula.')
v=Fraction(1+1,1+1+2+2);assert v==Fraction(1,3)
h('Pita terdiri atas empat bagian berurutan dengan panjang1,1,2,dan2cm. Dua bagian pertama dicat. Mengapa pecahan panjang yang dicat1/3,bukan2/4?','karena panjang dicat 2 cm dari total 6 cm, dan empat bagian tidak sama panjang',['karena jumlah bagian selalu harus diabaikan walaupun sama panjang','karena dua bagian pertama membentuk setengah panjang6cm','karena bagian2cm tidak boleh dipakai dalam pecahan'],'Panjang dicat1+1=2cm,total6cm,sehingga2/6=1/3. Menghitung dua dari empat potongan tidak sah sebagai2/4karena panjang tiap potongan berbeda.')
v=Fraction(60//6//2-60//5//3,60);assert v==Fraction(1,60)
h('Dua pita utuh masing-masing60cm. Seperlima pita Adibagi tiga sama panjang,seperenam pita Bdibagi dua sama panjang. Selisih satu potongan baru Bdan satu potongan baru Asebagai pecahan pita utuh ...',v,['1/30','1/15','1/12'],'Potongan A:60÷5÷3=4cm. Potongan B:60÷6÷2=5cm. Selisih1cm dari utuh60cm adalah1/60.')
vals=[Fraction(1,2),Fraction(1,3),Fraction(1,4),Fraction(1,6)];pairs=[(a,b) for a,b in itertools.combinations(vals,2) if (a+b)*12==7];assert pairs==[(Fraction(1,3),Fraction(1,4))]
h('Papan12petak sama luas akan diwarnai dalam dua kelompok tanpa tumpang tindih. Pilihan ukuran kelompok ialah1/2,1/3,1/4,dan1/6papan;dua ukuran yang dipilih harus berbeda. Pasangan mana tepat menutup7petak?','1/3 dan 1/4',['1/2 dan 1/6','1/2 dan 1/4','1/4 dan 1/6'],'Ukuran pilihan setara6,4,3,2petak. Hanya4+3=7,sehingga pilih1/3dan1/4.')
a=[n for n in range(1,101) if n%6==0 and n//2-(n//2)//3==8];assert a==[24]
h('Setengah kumpulan kartu dipakai dalam lomba. Dari kartu sisa,sepertiganya diberikan kepada panitia. Kartu yang masih disimpan8lembar. Berapa jumlah kartu sebelum lomba?',a[0],[12,18,36],'Delapan kartu adalah dua dari tiga kelompok sisa setelah lomba. Satu kelompok4,sehingga sisa setelah lomba12. Karena12adalah setengah kumpulan awal,jumlah awal24.')
# Peer reading: make the whole and the requested action explicit; strengthen four hard drafts.
items[5]['prompt']='Satu jeruk dibagi dua sama besar. Sani mengambil satu bagiannya. Bagian Sani disebut ...'
items[48]['prompt']=items[48]['prompt'].replace('tanpa mengubah luas berwarna','tanpa mengubah panjang bagian berwarna')
items[51]['prompt']='Satu kertas dibagi12petak sama luas. Tiga petak berwarna. Berapa petak putih perlu diwarnai lagi agar bagian berwarna menjadi setengah kertas?'
items[90]['prompt']='Selembar kertas mempunyai luas32petak satuan. Pilih setengahnya,lalu pilih setengah dari bagian yang baru lagi. Lakukan sampai total empat kali pembagian sama besar,termasuk pembagian awal. Luas bagian terakhir ... petak satuan.'
items[65].update(prompt='Dua puluh lima petak sama luas diwarnai dari kiri dengan pola dua merah lalu satu putih,berulang mulai petak pertama. Berapa pecahan seluruh papan yang putih?',answer='8/25',wrong=['1/3','9/25','2/3'],explanation='Delapan kelompok pola memakai24petak dan menghasilkan8petak putih. Petak ke25memulai pola berikutnya sehingga merah. Jadi8dari25petak putih,bukan1/3dari seluruh papan.')
items[68].update(prompt='Kantong berisi12manik merah dan12biru. Empat merah dan empat biru dikeluarkan,lalu setengah dari manik merah yang masih ada dikeluarkan lagi. Dari kumpulan akhir,bagian merah ...',answer='1/3',wrong=['1/2','1/4','2/5'],explanation='Setelah pengambilan pertama tersisa8merah dan8biru. Setengah merah,yaitu4,dikeluarkan lagi. Tersisa4merahdan8biru,total12. Bagian merah4/12senilai1/3.')
items[74].update(prompt='Kertas memiliki6petak sama luas dan sepertiganya diwarnai. Satu petak berwarna serta satu petak putih masing-masing dipotong dua sama luas. Berapa banyak potongan berwarna sekarang dan berapa pecahan luas seluruh kertas yang berwarna?',answer='3 potong dan 1/3 utuh',wrong=['3 potong dan 3/8 utuh','4 potong dan 1/3 utuh','2 potong dan 1/4 utuh'],explanation='Awalnya2petak berwarna. Memotong satu di antaranya menjadi dua menambah satu potongan berwarna,sehingga3potong. Luas berwarna tidak berubah,tetap2/6atau1/3;potongan akhir tidak semuanya sama luas.')
items[75].update(prompt='Pita60cm dibagi sama panjang tanpa sisa. Panjang tiap potong harus bilangan bulat sentimeter,lebih dari4cm dan kurang dari7cm. Pecahan tiap potong yang paling besar adalah ...',answer='1/10',wrong=['1/12','1/6','1/8'],explanation='Panjang yang boleh5atau6cm;keduanya membagi60tanpa sisa. Potong6cm lebih besar dan merupakan6/60atau1/10pita. Potong5cm ialah1/12pita.')
# Readability and semantic checks; the final review is recorded separately.
fixes={'jugamenjadi':'juga menjadi','potongdan':'potong dan','merahdan':'merah dan','CDmemenuhi':'CD memenuhi','Aempat':'A empat','Bdua':'B dua','setengahatau':'setengah atau','Asetara':'A setara','Bmembagi':'B membagi','Bmenyusun':'B menyusun','Aadalah':'A adalah','Bjuga':'B juga','Autuh':'A utuh','Butuh':'B utuh','Aserta':'A serta','Adan':'A dan','Bpanjang':'B panjang','Asama':'A sama','Csama':'C sama','Adibagi':'A dibagi','Bdibagi':'B dibagi','Cdibagi':'C dibagi','Amenjadi':'A menjadi','Bjugamenjadi':'B juga menjadi','Cmenjadi':'C menjadi','Bsama':'B sama','Dsemuanya':'D semuanya','Ebukan':'E bukan','A4':'A 4','Bdan':'B dan','Aialah':'A ialah','Adiwarnai':'A diwarnai','Bberisi':'B berisi','Aberwarna':'A berwarna','penyebutlebihbesar':'penyebut lebih besar','tidakdisimpan':'tidak disimpan','A3':'A 3','B4':'B 4'}
for r in items:
 for field in ['prompt','answer','explanation']:
  t=r[field]
  for a,b in fixes.items():t=t.replace(a,b)
  t=re.sub(r'(?<=\d)(?=[A-Za-z])|(?<=[A-Za-z])(?=\d)',' ',t);t=re.sub(r'([,;:])(?=\S)',r'\1 ',t);t=re.sub(r'([+×=−÷])',r' \1 ',t);r[field]=re.sub(r'\s+',' ',t)
assert collections.Counter(r['level'] for r in items)=={'mudah':30,'sedang':30,'sulit':40}
assert len({r['prompt'].casefold() for r in items})==100
for i,r in enumerate(items,1):
 assert len(set([r['answer']]+r['wrong']))==4,(i,r)
 options=[r['answer']]+r['wrong']
 if all(re.fullmatch(r'\d+(?:/\d+)?',x) for x in options):assert len({Fraction(x) for x in options})==4,(i,options)
positions=list(range(4))*25;random.Random(304001).shuffle(positions)
OUT.mkdir(parents=True,exist_ok=True)
with (OUT/'impor.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan'])
 for i,r in enumerate(items):
  options=r['wrong'][:];random.Random(3040+i).shuffle(options);options.insert(positions[i],r['answer']);w.writerow(['matematika','sd_3','advanced' if r['level']=='sulit' else 'basic',r['prompt'],*options,'ABCD'[positions[i]],r['explanation'],'',r['level']])
with (OUT/'soal-dan-pembahasan.md').open('w') as f:
 f.write('# Pecahan satuan dan pecahan senilai — Kelas 3 SD, semester 1\n\n')
 for i,r in enumerate(items,1):f.write(f"{i}. **{r['level'].capitalize()} — {r['prompt']}**\n\n   Jawaban: {r['answer']}.\n\n   Pembahasan: {r['explanation']}\n\n")
print('written',len(items),hashlib.sha256((OUT/'impor.csv').read_bytes()).hexdigest())
