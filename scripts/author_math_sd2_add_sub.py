#!/usr/bin/env python3
"""Original grade 2, semester 1 questions for addition and subtraction to 100."""

import csv
import hashlib
import json
import random
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/kurikulum/kelas-02-sd/bank-soal/matematika/02-penjumlahan-dan-pengurangan-sampai-100"

# level | question | answer | three distractors | explanation
DATA = """
mudah|Di rak ada 24 buku cerita dan 13 buku pengetahuan. Berapa buku di rak itu?|37|35|27|47|Dua puluhan ditambah satu puluhan menjadi tiga puluhan; 4 + 3 = 7 satuan. Totalnya 37.
mudah|Sebuah kelas menyiapkan 67 pensil. Dua puluh pensil dibagikan. Berapa pensil yang tersisa?|47|57|37|87|Kurangi dua puluhan dari enam puluhan: 67 − 20 = 47.
mudah|Lima kelereng ditambahkan ke kumpulan 45 kelereng. Kini ada ... kelereng.|50|40|49|55|45 + 5 melengkapi puluhan berikutnya, yaitu 50.
mudah|Dari 80 bibit, 7 bibit ditanam pagi hari. Berapa yang belum ditanam?|73|77|83|70|80 − 7 = 73; tujuh puluh tiga bibit masih tersedia.
mudah|Bilangan 38 bertambah satu puluhan. Hasilnya ...|48|39|58|28|Menambah satu puluhan berarti menambah 10: 38 + 10 = 48.
mudah|Papan skor menunjukkan 92 poin. Setelah dikurangi 30 poin, skor menjadi ...|62|72|52|65|Sembilan puluhan dikurangi tiga puluhan menjadi enam puluhan; satuannya tetap 2.
mudah|Satu langkah setelah 19 pada garis bilangan adalah ...|20|18|29|21|Menambah satu pada 19 menghasilkan 20.
mudah|Kebun sekolah memiliki 56 bunga. Dua puluh bunga lagi mekar. Jumlahnya ...|76|66|74|86|Lima puluhan ditambah dua puluhan menjadi tujuh puluhan; 6 satuan tetap.
mudah|Dari 64 balok, empat balok dipakai. Sisanya ...|60|68|54|61|Empat satuan pada 64 habis diambil, sehingga tersisa 60.
mudah|Berapa yang perlu ditambahkan ke 41 agar menjadi 50?|9|8|10|19|Dari 41 ke 50 ada sembilan langkah.
mudah|Tiga manik ditambahkan ke 27 manik. Jumlah baru ...|30|24|29|31|27 + 3 melengkapi satu puluhan, sehingga menjadi 30.
mudah|Nana membawa 75 stiker, lalu memberikan 5 kepada adiknya. Nana menyimpan ... stiker.|70|80|65|72|Lima satuan pada 75 diberikan, jadi tersisa 70.
mudah|Tiga puluh lima ditambah dua belas sama dengan ...|47|37|45|57|35 + 10 = 45, lalu tambah 2 menjadi 47.
mudah|Empat puluhan diambil dari 90. Bilangan yang tersisa ialah ...|50|40|60|94|Sembilan puluhan dikurangi empat puluhan adalah lima puluhan.
mudah|Ada 52 kursi terisi. Enam anak datang dan duduk. Jumlah kursi terisi menjadi ...|58|56|62|48|52 + 6 = 58 karena dua satuan ditambah enam satuan menjadi delapan.
mudah|Dari 63 kartu, satu ikat berisi 10 kartu dipisahkan. Kartu yang belum dipisahkan ada ...|53|73|62|43|63 − 10 = 53; puluhannya berkurang satu.
mudah|Empat ditambahkan ke 46. Bilangan hasilnya ...|50|42|48|60|46 + 4 mencapai puluhan berikutnya, yaitu 50.
mudah|Delapan puluh delapan dikurangi delapan ialah ...|80|86|78|88|Delapan satuannya habis, sehingga tinggal delapan puluhan.
mudah|Dara memperoleh 18 poin, lalu 7 poin lagi. Totalnya ... poin.|25|24|26|35|18 + 2 = 20; sisa 5 dari 7 membuat total 25.
mudah|Satu ikat berisi 10 sedotan dilepas dari 100 sedotan. Berapa sedotan yang belum dilepas?|90|99|80|10|Seratus sedotan dikurangi satu ikat berisi sepuluh sedotan menyisakan 90 sedotan.
mudah|Satu kotak berisi 21 krayon dan kotak lain 15 krayon. Jika digabung, ada ... krayon.|36|35|26|46|21 + 15 = 20 + 10 + 1 + 5 = 36.
mudah|Papan angka menunjukkan 72. Setelah dikurangi 11, angka yang muncul ...|61|63|71|51|72 − 10 = 62, lalu kurangi 1 menjadi 61.
mudah|Enam puluh ditambah lima belas menghasilkan ...|75|65|70|85|60 + 10 = 70 dan 70 + 5 = 75.
mudah|Pada angka 49, berapa yang harus ditambahkan agar menjadi 50?|1|2|9|10|49 satu langkah sebelum 50, jadi cukup ditambah 1.
mudah|Sepuluh dari 78 anak berpindah ke barisan lain. Barisan semula kini berisi ... anak.|68|88|77|58|Tujuh puluhan dikurangi satu puluhan menjadi enam puluhan; delapan satuan tetap, jadi 68 anak.
mudah|Delapan poin ditambahkan pada 31 poin. Skor baru ...|39|38|41|49|Tiga puluh satu ditambah delapan menjadi tiga puluh sembilan poin.
mudah|Sembilan benda diambil dari 99 benda. Sisanya ...|90|89|91|98|Sembilan satuan pada 99 habis diambil, sehingga yang tersisa sembilan puluhan atau 90 benda.
mudah|Hasil 13 + 6 ialah ...|19|18|20|16|Tiga belas ditambah enam menjadi sembilan belas.
mudah|Empat puluhan ditambah tiga puluhan menjadi ...|70|60|80|43|Empat puluhan dan tiga puluhan adalah tujuh puluhan, yaitu 70.
mudah|Dari 55 lembar kertas, 12 dipakai. Lembar yang masih ada ...|43|33|44|67|55 − 10 = 45, lalu kurangi 2 menjadi 43.

sedang|Pak Arif membawa 38 bibit, lalu menerima 27 bibit lagi. Berapa bibit yang ia miliki?|65|55|75|64|38 + 2 = 40 dan 27 tersisa 25; 40 + 25 = 65.
sedang|Ada 74 tiket. Dua puluh delapan tiket terjual. Berapa tiket tersisa?|46|56|52|48|74 − 20 = 54, lalu kurangi 8 menjadi 46.
sedang|Kotak berisi 47 kancing. Berapa kancing perlu ditambahkan agar isinya tepat 80?|33|23|37|43|80 − 47 = 33; 47 + 33 = 80.
sedang|Sebuah bilangan setelah dikurangi 19 menjadi 42. Bilangan semula ...|61|51|60|63|Operasi kebalikannya adalah 42 + 19 = 61.
sedang|Pada pagi hari terkumpul 13 botol, siang 25 botol, dan sore 12 botol. Totalnya ... botol.|50|40|49|60|13 + 12 = 25, kemudian 25 + 25 = 50.
sedang|Dari 90 kursi, 35 terisi pagi hari dan 15 lagi siang hari. Berapa kursi kosong?|40|50|45|30|Kursi terisi 35 + 15 = 50, sehingga kosong 90 − 50 = 40.
sedang|Tujuh puluh tiga adalah hasil 47 ditambah sebuah bilangan. Bilangan itu ...|26|24|36|27|73 − 47 = 26, jadi 47 + 26 = 73.
sedang|Sebuah toko menyiapkan 61 roti dan menjual 24. Roti yang belum terjual ...|37|47|35|39|61 − 20 = 41, kemudian 41 − 4 = 37.
sedang|Risa mempunyai 35 kartu. Bima memiliki 12 kartu lebih banyak. Berapa jumlah kartu mereka berdua?|82|47|70|72|Bima memiliki 35 + 12 = 47 kartu; bersama Risa jumlahnya 35 + 47 = 82.
sedang|Dua pohon dihias dengan pita. Pohon pertama memakai 27 pita dan pohon kedua 18 pita. Berapa pita yang dipakai semuanya?|45|35|44|55|27 + 3 = 30; sisa 15 dari 18 membuat 45.
sedang|Dari 86 biji, beberapa ditanam hingga tersisa 39 biji. Berapa yang ditanam?|47|57|45|48|86 − 39 = 47; cek 39 + 47 = 86.
sedang|Dua kantong masing-masing berisi 29 manik. Berapa manik seluruhnya?|58|48|56|68|29 + 29 = 30 + 30 − 2 = 58.
sedang|Pustaka kelas memiliki 72 buku. Empat puluh enam buku dipinjam. Yang masih di rak ...|26|36|24|28|72 − 40 = 32; 32 − 6 = 26.
sedang|Lia menghitung 56 + 18. Hasil yang tepat ialah ...|74|64|76|84|56 + 20 = 76, lalu kurangi 2 menjadi 74.
sedang|Berapa selisih 100 dan 37?|63|73|67|53|100 − 30 = 70; 70 − 7 = 63.
sedang|Sebuah bilangan ditambahkan ke 67 dan hasilnya 100. Bilangan tersebut ...|33|23|43|37|Dari 67 ke 70 perlu 3, lalu dari 70 ke 100 perlu 30. Jumlah tambahannya 33.
sedang|Santi punya 45 kerang, menemukan 18 lagi, lalu memberikan 10. Berapa kerang tersisa?|53|43|63|55|45 + 18 = 63, kemudian 63 − 10 = 53.
sedang|Papan menunjukkan 83. Angkanya dikurangi 19, kemudian ditambah 6. Hasil akhir ...|70|60|68|72|83 − 19 = 64; ditambah 6 menjadi 70.
sedang|Nisa menghitung 38 + 27 dengan mengubahnya menjadi 40 + 25. Mengapa cara itu memberi hasil yang sama?|Satu bilangan naik 2 dan yang lain turun 2|Kedua bilangan naik 2|Kedua bilangan turun 2|Satu bilangan naik 5 dan yang lain turun 2|Menambah 2 pada 38 dan mengurangi 2 dari 27 mempertahankan jumlah kedua bilangan.
sedang|Jumlah 46 dan 27 adalah ...|73|63|72|83|46 + 20 = 66; tambah 7 menjadi 73.
sedang|Enam puluh delapan dikurangi dua puluh sembilan adalah ...|39|49|38|41|68 − 30 = 38; karena terlalu banyak mengurangi satu, tambahkan satu menjadi 39.
sedang|Ada 57 kartu merah dan 24 kartu biru. Total kartu ...|81|71|80|83|57 + 20 = 77, lalu tambah 4 menjadi 81.
sedang|Dari pita sepanjang 95 sentimeter, 47 sentimeter dipotong. Sisa pita ... sentimeter.|48|58|42|52|95 − 45 = 50 dan kurangi 2 lagi menjadi 48.
sedang|Berapa hasil 31 + 39?|70|60|69|80|31 + 39 = 30 + 40 = 70 karena satuan 1 dan 9 melengkapi 10.
sedang|Tujuh puluh dikurangi 28, lalu ditambah 9. Hasilnya ...|51|41|49|61|70 − 28 = 42, lalu tambah 9 menjadi 51.
sedang|Tiga kelompok mengumpulkan 24, 36, dan 15 tutup botol. Jumlahnya ...|75|65|74|85|24 + 36 = 60; 60 + 15 = 75.
sedang|Sebuah bilangan 33 lebih kecil daripada 82. Bilangan itu ...|49|59|51|39|Kurangi 30 dari 82 sehingga menjadi 52, lalu kurangi 3 lagi; hasilnya 49.
sedang|Dedi menulis 38 + 27 = 55. Bagian mana yang terlewat dari hitungannya?|Satu puluhan dari 8 + 7|Dua puluhan dari 3 + 2|Lima satuan dari 8 + 7|Satu satuan dari 8 + 7|8 + 7 = 15 satuan, yaitu 1 puluhan dan 5 satuan. Dedi mencatat 5 tetapi melupakan tambahan 1 puluhan.
sedang|Cara cepat untuk 49 + 18 ialah 50 + ... . Angka yang tepat ...|17|18|19|16|49 dinaikkan 1 menjadi 50, maka 18 diturunkan 1 menjadi 17 agar jumlah tetap.
sedang|Ruang baca memiliki 100 kursi dan 65 telah terisi. Kursi kosong ...|35|45|25|30|100 − 65 = 35; cek 65 + 35 = 100.

sulit|Dua kotak berisi 78 kartu. Kotak merah memiliki 14 kartu lebih banyak daripada kotak biru. Berapa kartu di kotak merah?|46|44|48|50|Jika 14 kartu kelebihan disisihkan, sisanya 64 terbagi sama: masing-masing 32. Kotak merah berisi 32 + 14 = 46.
sulit|Ada 100 biji dalam dua mangkuk. Dua belas biji dipindahkan dari mangkuk pertama ke mangkuk kedua sehingga isinya sama banyak. Berapa biji semula di mangkuk pertama?|62|50|56|74|Sesudah dipindah, masing-masing 50. Sebelum dipindah, mangkuk pertama berisi 50 + 12 = 62.
sulit|Nomor peserta lomba ditulis berurutan dari 1 sampai 13. Berapa jumlah seluruh nomor itu?|91|78|84|92|Pasangkan 1 dengan 13, 2 dengan 12, dan seterusnya sampai 6 dengan 8. Ada enam pasangan berjumlah 14; nomor 7 tersisa. Jadi jumlahnya 14 + 14 + 14 + 14 + 14 + 14 + 7 = 91.
sulit|Empat bilangan genap berurutan jumlahnya 68. Bilangan terbesar ialah ...|20|18|22|24|Pasangan luar berjumlah 34: 14 + 20; pasangan dalam 16 + 18 juga 34. Bilangan terbesar 20.
sulit|Rafa memiliki 12 kartu lebih banyak daripada Sita. Berapa kartu harus diberikan Rafa kepada Sita agar Sita justru memiliki 2 kartu lebih banyak?|7|5|6|14|Setiap kartu yang berpindah mengurangi selisih dua kartu. Dari keunggulan Rafa 12 menjadi keunggulan Sita 2 perlu perubahan 14, jadi 7 kartu berpindah.
sulit|Selisih isi dua kotak adalah 18 kancing. Kotak yang lebih sedikit menerima 4 kancing baru. Setelah itu, berapa kancing perlu dipindahkan dari kotak yang lebih penuh agar keduanya sama?|7|6|8|9|Empat kancing baru memperkecil selisih menjadi 14. Setiap kancing yang dipindahkan menutup selisih dua, jadi perlu 7 perpindahan.
sulit|Dua rak berisi 94 buku. Setelah 8 buku dari rak pertama dipindah ke rak kedua, rak kedua berisi 6 buku lebih banyak. Berapa buku mula-mula di rak pertama?|52|47|48|58|Perpindahan delapan buku mengubah selisih sebesar 16. Sebelumnya rak pertama unggul 10 buku. Pisahkan sepuluh buku itu; 84 buku sisanya terbagi sama, 42 per rak. Jadi rak pertama semula berisi 52.
sulit|Tiga keranjang berisi 96 bola. Keranjang kedua memiliki 12 bola lebih banyak daripada yang pertama, dan keranjang ketiga 18 bola lebih banyak daripada yang kedua. Berapa bola di keranjang ketiga?|48|42|36|30|Jika isi pertama 18, isi kedua 30 dan isi ketiga 48. Ketiganya berjumlah 96; selisihnya sesuai petunjuk.
sulit|Kartu angka 1, 2, 3, dan 4 masing-masing dipakai sekali untuk membentuk dua bilangan dua angka. Jumlah terbesar yang mungkin adalah ...|73|64|72|75|Tempat puluhan harus diisi dua angka terbesar, 4 dan 3; satuannya 2 dan 1. Salah satu susunan 42 + 31 = 73.
sulit|Empat kartu 0, 2, 4, dan 6 dipakai seluruhnya untuk dua bilangan dua angka; kartu 0 tidak boleh di depan. Jumlah terkecil yang mungkin ialah ...|66|62|68|72|Dua puluhan terkecil yang tidak nol adalah 2 dan 4. Sisa satuan 0 dan 6, sehingga jumlah terkecil 20 + 46 = 66.
sulit|Berapa pasangan bilangan bulat dari 10 sampai 50 yang jumlahnya 60 jika urutan dalam pasangan diabaikan dan bilangan yang sama boleh dipasangkan?|21|20|19|22|Pasangan pertama 10 + 50, lalu 11 + 49, terus sampai 30 + 30. Bilangan pertama dapat 10 sampai 30, jadi 21 pasangan.
sulit|Dua kartu berbeda dipilih dari 10, 20, 30, ..., 90. Berapa pasangan yang jumlahnya 100 jika urutan pilihan tidak dihitung?|4|5|3|8|Pasangannya 10 + 90, 20 + 80, 30 + 70, dan 40 + 60. Pasangan 50 + 50 dilarang karena kartunya harus berbeda.
sulit|Dua bilangan genap dari 10, 12, 14, 16, 18, dan 20 dipilih secara berurutan sehingga jumlahnya 30. Berapa urutan yang mungkin?|6|3|5|8|Urutannya 10–20, 12–18, 14–16, 16–14, 18–12, dan 20–10. Membalik urutan dihitung berbeda.
sulit|Bilangan berapa harus ditambahkan ke 34 dan sekaligus dikurangkan dari 72 agar kedua hasil sama?|19|18|20|38|Selisih awal 72 − 34 = 38. Dua perubahan yang sama besar menutup dua bagian selisih, jadi masing-masing 19.
sulit|Suatu bilangan cacah ditambahkan ke 37 dan dikurangkan dari 83. Kedua hasil harus berada dari 55 sampai 65, termasuk batasnya. Ada berapa pilihan bilangan yang dapat dipakai?|11|9|10|12|Agar 37 bertambah menjadi 55–65, bilangannya 18–28. Agar 83 berkurang menjadi 55–65, bilangannya juga 18–28. Ada 11 pilihan.
sulit|Dua bilangan berselisih 24. Bilangan kecil ditambah 5, sedangkan bilangan besar dikurangi 7. Selisih baru menjadi ...|12|10|14|36|Jarak kedua bilangan menyusut 5 + 7 = 12 dari 24, sehingga tinggal 12.
sulit|Kotak A memuat 56 kelereng dan kotak B 34. Berapa kelereng perlu dipindahkan dari A ke B agar B memiliki 6 lebih banyak daripada A?|14|8|11|17|Selisih awal A unggul 22. Agar B unggul 6, selisih harus berubah 28; setiap pindah mengubahnya 2, jadi perlu 14.
sulit|Sebuah bilangan dua angka dikurangi jumlah kedua angkanya. Jika hasilnya 54, ada berapa bilangan awal yang mungkin?|10|6|9|11|Untuk bilangan 60 sampai 69, pengurangan jumlah angkanya selalu memberi 54: misalnya 60 − 6 dan 69 − 15. Puluhan selain 6 memberi hasil selain 54. Jadi ada 10 bilangan.
sulit|Dua bilangan dua angka yang saling bertukar posisi digit berjumlah 99. Berapa pasangan berbeda yang mungkin jika urutannya tidak dihitung?|4|3|5|8|Jumlah digitnya harus 9. Pasangan yang memenuhi ialah 18 + 81, 27 + 72, 36 + 63, dan 45 + 54. Susunan yang dibalik dihitung sebagai pasangan yang sama.
sulit|Kartu angka 1, 2, 3, 4, dan 5 dipakai untuk membuat bilangan dua angka tanpa mengulang kartu. Berapa bilangan genap yang lebih besar dari 30 tetapi lebih kecil dari 50?|3|2|4|5|Puluhannya hanya boleh 3 atau 4. Dengan puluhan 3 diperoleh 32 dan 34; dengan puluhan 4 hanya 42, karena 44 mengulang kartu. Jadi ada tiga bilangan.
sulit|Pada petak 2 × 2, jumlah dua bilangan di baris atas 50 dan di kolom kiri 42. Petak kiri atas berisi 17, sedangkan jumlah baris bawah 60. Berapa jumlah dua bilangan di kolom kanan?|68|58|67|77|Petak kanan atas 50 − 17 = 33, kiri bawah 42 − 17 = 25, dan kanan bawah 60 − 25 = 35. Jadi kolom kanan berjumlah 33 + 35 = 68.
sulit|Empat anak masing-masing membawa 10, 20, 30, dan 40 kelereng. Jika setiap dua anak membentuk satu tim, ada berapa nilai jumlah kelereng tim yang berbeda?|5|4|6|7|Enam pilihan tim menghasilkan jumlah 30, 40, 50, 50, 60, dan 70. Jumlah 50 muncul dua kali tetapi dihitung sebagai satu nilai. Jadi ada lima jumlah berbeda.
sulit|Jumlah empat bilangan cacah berurutan adalah 82. Yang terkecil ialah ...|19|18|20|21|Empat bilangan 19, 20, 21, dan 22 berjumlah 82; nomor awalnya 19.
sulit|Dua rak berisi 80 buku. Setelah 10 buku dipindah dari rak A ke B, rak A berisi 12 buku lebih sedikit daripada B. Mula-mula rak A berisi ... buku.|44|34|46|54|Sebelum pindah, A unggul 8 karena perpindahan 10 mengubah selisih 20. Dari total 80, A semula berisi 44 dan B 36.
sulit|Siti dan Beni memiliki 100 stiker seluruhnya. Siti memberi 9 stiker kepada Beni, lalu Beni mengembalikan 14 stiker kepada Siti. Sekarang Siti memiliki 58 stiker. Berapa stiker Beni semula?|47|42|53|58|Siti bertambah bersih 5 stiker, jadi semula ia memiliki 58 − 5 = 53. Dari total 100, stiker Beni semula 100 − 53 = 47.
sulit|Dari bilangan genap 20, 22, 24, ..., 40, berapa pasangan dua bilangan berbeda yang jumlahnya 60 jika urutan tidak dihitung?|5|4|6|10|Pasangannya 20 + 40, 22 + 38, 24 + 36, 26 + 34, dan 28 + 32. 30 + 30 tidak boleh karena harus berbeda.
sulit|Bilangan 12, 18, 24, 30, 36, dan 42 ditulis di enam kartu. Berapa pasangan kartu yang jumlahnya 54?|3|2|4|6|Pasangannya 12 + 42, 18 + 36, dan 24 + 30.
sulit|Tiga kartu berbeda dipilih dari 10, 20, 30, 40, dan 50. Berapa pilihan tiga kartu yang jumlahnya 90 jika urutannya diabaikan?|2|1|3|4|Hanya 10 + 30 + 50 dan 20 + 30 + 40 yang berjumlah 90.
sulit|Dari 0, seseorang bisa maju 10 atau 20 langkah tiap giliran. Berapa urutan langkah berbeda untuk tepat mencapai 30 tanpa melewati 30?|3|2|4|5|Urutannya 10–10–10, 10–20, dan 20–10. Langkah 20–20 melewati 30.
sulit|Uang mainan 50 dapat dibuat dari keping bernilai 10 dan 20. Berapa kombinasi banyak keping jika urutan keping tidak diperhatikan?|3|2|4|5|Kemungkinannya 5 keping 10; 3 keping 10 dan 1 keping 20; atau 1 keping 10 dan 2 keping 20.
sulit|Sebuah bilangan dua angka ditambah bilangan hasil pertukaran kedua angkanya menjadi 88. Bilangan semula lebih besar 18 daripada bilangan hasil pertukaran. Bilangan semula ...|53|35|62|44|Keduanya berjumlah 88 dan berselisih 18; bilangan besar 53 dan kecil 35. Angkanya memang saling tertukar.
sulit|Dua kotak berisi total 90 kartu dan kotak pertama memiliki 18 kartu lebih banyak. Enam kartu dipindahkan dari kotak pertama ke kotak kedua; sesudah itu kotak kedua mendapat 7 kartu baru. Berapa kartu di kotak kedua sekarang?|49|42|43|56|Semula kotak kedua berisi 36 karena sisihkan kelebihan 18 dan bagi rata sisa 72. Sesudah menerima 6 kartu dari kotak pertama dan 7 kartu baru, isinya 36 + 6 + 7 = 49.
sulit|Dua bilangan dua angka yang berbeda berjumlah 100 dan memiliki angka satuan yang sama. Berapa pasangan mungkin jika urutannya diabaikan?|8|4|5|9|Satuannya harus sama-sama 0 atau sama-sama 5. Pasangan bersatuan 0 ada empat: 10 + 90 sampai 40 + 60; 50 + 50 dilarang. Pasangan bersatuan 5 ada empat: 15 + 85 sampai 45 + 55. Totalnya delapan.
sulit|Sebuah toko memiliki 48 lampu. Setelah menerima beberapa lampu dan menjual 17, jumlahnya 65. Berapa lampu yang diterima?|34|24|17|82|Sebelum menjual 17, toko memiliki 82 lampu. Dari semula 48, berarti menerima 82 − 48 = 34.
sulit|Tiga anak memiliki total 90 kelereng. Anak pertama memberi 3 kepada anak kedua, lalu anak kedua memberi 5 kepada anak ketiga. Sekarang ketiganya memiliki sama banyak. Berapa kelereng anak pertama semula?|33|30|32|35|Sekarang masing-masing memiliki 30. Anak pertama semula memiliki 30 + 3 = 33. Anak kedua semula 32 dan ketiga 25; semua perubahan serta jumlahnya cocok.
sulit|Dua kotak berisi 82 kartu. Setelah 9 kartu dari kotak pertama pindah ke kotak kedua, kotak kedua unggul 4 kartu. Berapa isi semula kotak pertama?|48|41|45|57|Sebelum dipindah, kotak pertama unggul 14 karena perpindahan 9 mengubah selisih 18. Sisihkan kelebihan 14 dari total 82; sisa 68 terbagi sama menjadi 34 per kotak. Semula kotak pertama berisi 34 + 14 = 48.
sulit|Sebuah bilangan ditambah 22, sementara 80 dikurangi bilangan yang sama. Jika kedua hasil sama, bilangannya ...|29|28|30|58|Misalkan bilangannya 29: 29 + 22 = 51 dan 80 − 29 = 51. Selisih 80 dan 22 adalah 58, terbagi dua menjadi 29.
sulit|Jumlah tiga bilangan 90. Bilangan pertama ditambah kedua 50, sedangkan kedua ditambah ketiga 60. Bilangan kedua ...|20|30|40|50|Bilangan ketiga 90 − 50 = 40. Karena bilangan kedua bersama ketiga berjumlah 60, bilangan kedua adalah 60 − 40 = 20.
sulit|Bilangan 1 sampai 9 ditulis masing-masing sekali di papan. Dua bilangan berbeda dihapus, lalu jumlah bilangan yang tersisa menjadi 35. Ada berapa pasangan bilangan yang mungkin dihapus jika urutannya tidak dihitung?|4|3|5|6|Jumlah 1 sampai 9 ialah 45, jadi dua bilangan yang dihapus berjumlah 10. Pasangannya 1 + 9, 2 + 8, 3 + 7, dan 4 + 6. Ada empat pasangan.
sulit|Cari bilangan cacah terkecil yang jika ditambah 18 melebihi 70, tetapi jika dikurangi 12 masih di bawah 45.|53|52|54|57|Syarat pertama mengharuskan bilangan lebih besar dari 52; syarat kedua membuatnya lebih kecil dari 57. Yang terkecil adalah 53.
"""

def main():
    items=[]
    for line in DATA.strip().splitlines():
        if not line.strip(): continue
        parts=[part.strip() for part in line.split('|')]
        if len(parts)!=7: raise ValueError(f'Bad row: {line}')
        level,question,answer,wrong1,wrong2,wrong3,explanation=parts
        if len({answer,wrong1,wrong2,wrong3})!=4: raise ValueError(f'Duplicate options: {question}')
        items.append((level,question,answer,[wrong1,wrong2,wrong3],explanation))
    counts=Counter(item[0] for item in items)
    if counts!={'mudah':30,'sedang':30,'sulit':40}:raise ValueError(f'Incomplete distribution: {counts}')
    if len({' '.join(item[1].casefold().split()) for item in items})!=100:raise ValueError('Repeated prompt')
    OUT.mkdir(parents=True,exist_ok=True)
    with (OUT/'impor.csv').open('w',encoding='utf-8-sig',newline='') as file:
        writer=csv.writer(file)
        writer.writerow(['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan'])
        for i,(level,question,answer,wrongs,explanation) in enumerate(items):
            options=[answer,*wrongs];random.Random(20261109+i).shuffle(options)
            writer.writerow(['matematika','sd_2','advanced' if level=='sulit' else 'basic',question,*options,'ABCD'[options.index(answer)],explanation,'',level])
    digest=hashlib.sha256((OUT/'impor.csv').read_bytes()).hexdigest()
    (OUT/'audit.json').write_text(json.dumps({'materi':'Penjumlahan dan pengurangan sampai 100','semester':1,'jumlah':len(items),'kesulitan':dict(counts),'sha256_csv':digest,'review_file':'review.json'},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

if __name__=='__main__':main()
