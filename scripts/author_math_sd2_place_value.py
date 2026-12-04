#!/usr/bin/env python3
"""Curated source for grade 2, semester 1, place value through 100."""

import csv
import hashlib
import json
import random
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/kurikulum/kelas-02-sd/bank-soal/matematika/01-nilai-tempat-sampai-100"

# level | question | correct | distractor 1 | distractor 2 | distractor 3 | explanation
DATA = """
mudah|Empat puluhan dan tujuh satuan membentuk bilangan berapa?|47|74|43|40|Empat puluhan bernilai 40 dan tujuh satuan bernilai 7, jadi bilangannya 47.
mudah|Pada bilangan 83, angka yang menempati puluhan adalah ...|8|3|80|83|Angka 8 berada di kiri angka satuan, sehingga menempati puluhan.
mudah|Berapa angka satuan pada bilangan 62?|2|6|60|62|Dalam 62, angka 6 menunjukkan puluhan dan angka 2 menunjukkan satuan.
mudah|Lima puluh delapan dapat diurai menjadi ...|50 + 8|5 + 8|50 + 80|5 + 80|Lima puluh delapan terdiri atas lima puluhan dan delapan satuan.
mudah|Sembilan puluhan sama dengan bilangan ...|90|9|19|99|Satu puluhan bernilai 10, maka sembilan puluhan bernilai 90.
mudah|Sepuluh ikat lidi, masing-masing berisi sepuluh lidi, berjumlah ... lidi.|100|10|20|90|Sepuluh kelompok berisi sepuluh sama dengan seratus lidi.
mudah|Tiga puluhan tanpa satuan ditulis sebagai ...|30|3|13|33|Tiga puluhan bernilai 30; tidak ada satuan tambahan.
mudah|Nama bilangan 96 yang tepat adalah ...|sembilan puluh enam|enam puluh sembilan|sembilan puluh lima|enam puluh enam|Angka 9 menyatakan sembilan puluhan dan angka 6 menyatakan enam satuan.
mudah|Bilangan “tiga puluh dua” ditulis dengan angka ...|32|23|33|30|Tiga puluh bernilai 30 dan dua satuan membuatnya 32.
mudah|Dari 67, 78, 86, dan 98, bilangan yang lebih kecil dari 68 adalah ...|67|78|86|98|Hanya 67 yang berada sebelum 68 pada urutan bilangan.
mudah|Bilangan 42 dibandingkan dengan 24 adalah ...|lebih besar|lebih kecil|sama besar|tidak dapat dibandingkan|Empat puluhan lebih banyak daripada dua puluhan, jadi 42 lebih besar.
mudah|Bilangan tepat sebelum 59 ialah ...|58|60|49|57|Bilangan sebelum 59 berbeda satu, yaitu 58.
mudah|Bilangan tepat sesudah 79 ialah ...|80|78|89|90|Sesudah sembilan satuan pada 79, satu puluhan baru terbentuk: 80.
mudah|Bilangan yang berada di antara 36 dan 38 ialah ...|37|35|39|40|Urutannya adalah 36, 37, 38.
mudah|Urutan dari yang terkecil untuk 23, 32, dan 30 adalah ...|23, 30, 32|23, 32, 30|30, 23, 32|32, 30, 23|Dua puluhan lebih kecil dari tiga puluhan; di antara 30 dan 32, angka satuan 0 lebih kecil.
mudah|Manakah yang terbesar: 41, 14, 40, atau 24?|41|14|40|24|Bilangan 41 dan 40 sama-sama empat puluhan; 41 memiliki satuan lebih besar.
mudah|Dari 63, 36, 60, dan 33, bilangan terkecil ialah ...|33|63|36|60|Bilangan 33 dan 36 sama-sama tiga puluhan; 33 memiliki satuan lebih kecil.
mudah|Pada garis bilangan, 27 berada di sebelah ... dari 72.|kiri|kanan|tepat di tempat yang sama|tidak tentu|Karena 27 lebih kecil daripada 72, posisinya di sebelah kiri.
mudah|Lima puluh ditambah enam satuan menjadi ...|56|65|55|50|Lima puluh dan enam satuan membentuk 56.
mudah|Delapan puluhan dan satu satuan ditulis ...|81|18|80|91|Delapan puluhan adalah 80; ditambah satu satuan menjadi 81.
mudah|Angka 6 pada bilangan 64 bernilai ...|60|6|4|64|Angka 6 berada pada tempat puluhan, sehingga nilainya enam puluh.
mudah|Angka 4 pada bilangan 64 bernilai ...|4|40|6|60|Angka 4 berada pada tempat satuan, sehingga nilainya empat.
mudah|Tujuh puluhan dan nol satuan adalah ...|70|7|17|77|Tujuh puluhan bernilai 70 dan tidak ada satuan tambahan.
mudah|Bilangan dengan angka puluhan 5 dan angka satuan 3 adalah ...|53|35|50|83|Tempat puluhan diisi 5 dan tempat satuan diisi 3, jadi 53.
mudah|Sesudah 89, bilangan berikutnya adalah ...|90|88|99|80|Setelah 89, satu satuan lagi melengkapi sepuluh satuan menjadi satu puluhan.
mudah|Dua puluhan dan sembilan satuan membentuk ...|29|92|20|39|Dua puluhan bernilai 20, lalu ditambah sembilan satuan menjadi 29.
mudah|Bilangan manakah yang lebih besar daripada 99?|100|98|90|89|Di antara pilihan, hanya 100 yang berada sesudah 99.
mudah|Lengkapi urutan 46, 47, ..., 49.|48|50|45|57|Urutan tersebut bertambah satu setiap langkah, sehingga yang hilang 48.
mudah|Seratus dapat ditulis sebagai ...|10 puluhan|1 puluhan|9 puluhan 9 satuan|9 puluhan|Sepuluh puluhan berarti 10 kelompok berisi 10, yaitu 100.
mudah|Angka satuan pada 100 adalah ...|0|1|10|100|Bilangan 100 memiliki satu ratusan, nol puluhan, dan nol satuan.

sedang|Sebuah kotak berisi 10 kelereng. Ada 6 kotak penuh dan 4 kelereng lepas. Berapa kelereng semuanya?|64|46|60|74|Enam kotak penuh berisi 60 kelereng; empat lepas membuat jumlahnya 64.
sedang|Nadia menulis 75 sebagai 7 puluhan dan 5 satuan. Jika satu puluhan ditukar menjadi sepuluh satuan, bentuk lain dari 75 adalah ...|6 puluhan 15 satuan|8 puluhan 5 satuan|6 puluhan 5 satuan|7 puluhan 4 satuan|Menukar satu puluhan mengurangi puluhan menjadi 6 dan menambah satuan menjadi 15; nilainya tetap 75.
sedang|Dua bilangan sama-sama memiliki angka puluhan 4. Bilangan pertama bersatuan 8 dan kedua bersatuan 3. Bilangan mana yang lebih besar?|48|43|keduanya sama|tidak dapat ditentukan|Puluhannya sama, sehingga bandingkan satuan: 8 lebih besar daripada 3.
sedang|Bilangan apa yang tepat berada di tengah 54 dan 56?|55|53|57|65|55 satu lebih besar dari 54 dan satu lebih kecil dari 56.
sedang|Rani menyusun 4 ikat stik, tiap ikat 10 stik, dan 12 stik lepas. Berapa seluruh stiknya?|52|42|45|62|Empat ikat memberi 40 stik dan 12 stik lepas, jadi 52.
sedang|Angka puluhan suatu bilangan adalah 6. Angka satuannya dua lebih kecil daripada angka puluhannya. Bilangannya ...|64|62|66|46|Satuannya 6 dikurangi 2, yaitu 4; dengan 6 puluhan diperoleh 64.
sedang|Dari 48, 84, 58, dan 85, bilangan yang puluhannya lima dan satuannya lebih besar dari tujuh ialah ...|58|48|84|85|Dari keempat pilihan, hanya 58 yang berpuluhan 5 sekaligus bersatuan lebih dari 7.
sedang|Sebuah bilangan lebih besar dari 71 tetapi lebih kecil dari 73. Bilangan itu ...|72|70|73|74|Satu-satunya bilangan cacah di antara 71 dan 73 adalah 72.
sedang|Tari mempunyai 5 puluhan dan 16 satuan. Nilainya sama dengan ...|66|56|61|76|Lima puluhan bernilai 50 dan enam belas satuan bernilai 16, total 66.
sedang|Di antara 39, 41, 40, dan 42, yang merupakan bilangan genap terkecil lebih besar dari 39 ialah ...|40|39|41|42|Bilangan genap setelah 39 adalah 40, lebih kecil daripada 42.
sedang|Jika angka puluhan dan satuan pada 27 ditukar, bilangan baru adalah ...|72|29|27|70|Tempat puluhan diisi 7 dan satuan diisi 2, sehingga menjadi 72.
sedang|Tiga bilangan berurutan berakhir pada 80. Bilangan pertama adalah ...|78|79|77|81|Tiga bilangan tersebut adalah 78, 79, dan 80.
sedang|Yang manakah bernilai sama dengan 83?|7 puluhan dan 13 satuan|8 puluhan dan 13 satuan|7 puluhan dan 3 satuan|6 puluhan dan 14 satuan|Tujuh puluhan adalah 70; ditambah 13 satuan menjadi 83.
sedang|Bilangan 68 lebih dekat ke 70 daripada ke 60 karena ...|selisihnya 2 dari 70|selisihnya 8 dari 70|puluhannya 7|satuannya 0|68 berjarak 2 langkah dari 70 dan 8 langkah dari 60.
sedang|Susun 56, 65, 55, dan 66 dari yang terbesar.|66, 65, 56, 55|65, 66, 55, 56|66, 56, 65, 55|55, 56, 65, 66|Dua bilangan enam puluhan didahulukan, lalu dua bilangan lima puluhan; bandingkan satuannya.
sedang|Beni menulis bilangan yang puluhannya 7 dan satuannya 0. Bilangan sesudahnya ialah ...|71|70|80|69|Bilangan Beni adalah 70, sehingga sesudahnya 71.
sedang|Dari empat kartu bertulis 29, 32, 28, dan 31, dua kartu yang berurutan adalah ...|28 dan 29|29 dan 31|28 dan 32|29 dan 32|Bilangan berurutan berbeda satu; hanya 28 dan 29 memenuhi.
sedang|Sebuah bilangan terdiri atas 8 puluhan dan 14 satuan. Bentuk puluhan-satuan biasa dari bilangan itu adalah ...|9 puluhan 4 satuan|8 puluhan 4 satuan|9 puluhan 14 satuan|7 puluhan 4 satuan|Empat belas satuan ditukar menjadi satu puluhan dan empat satuan; hasilnya 94.
sedang|Nomor rumah Dito berada di antara 40 dan 50. Nomornya ganjil, dan jumlah kedua angkanya 13. Berapa nomor rumah Dito?|49|47|48|50|Puluhannya 4, maka satuannya harus 9 agar jumlah kedua angka 13. Bilangannya 49 dan ganjil.
sedang|Dua angka pada 35 ditukar tempat. Berapa selisih bilangan baru dengan bilangan semula?|18|20|35|53|Bilangan baru 53; selisih 53 dan 35 adalah 18.
sedang|Sembilan puluhan dan sepuluh satuan membentuk ...|100|90|99|91|Sembilan puluhan bernilai 90 dan sepuluh satuan bernilai 10; jumlahnya 100.
sedang|Sebuah papan menunjukkan 64. Jika angka satuannya ditambah 3 tanpa mengubah puluhan, papan menunjukkan ...|67|94|61|73|Angka satuan berubah dari 4 menjadi 7; puluhan tetap 6.
sedang|Dalam urutan 47, 57, 67, ..., angka satuan bilangan berikutnya tetap ...|7|8|6|0|Urutan naik satu puluhan tiap langkah; angka satuannya tetap 7.
sedang|Tiga kotak bernomor 49, 59, dan 69 memiliki angka satuan yang sama. Angka itu ...|9|4|5|6|Semua bilangan berakhir dengan angka 9.
sedang|Dari 61, 16, 71, dan 17, pilih bilangan yang puluhannya paling besar dan satuannya 1.|71|61|16|17|Bilangan bersatuan 1 ialah 61 dan 71; puluhan 7 lebih besar daripada 6.
sedang|Nenek mengikat 80 bunga menjadi ikatan berisi 10 bunga. Berapa ikatan yang dibuat?|8|10|80|7|Delapan kelompok berisi sepuluh bunga membentuk 80 bunga.
sedang|Bilangan yang satuannya 6 dan lebih kecil dari 30 tetapi lebih besar dari 20 adalah ...|26|16|36|62|Di antara 20 dan 30, bilangan bersatuan 6 adalah 26.
sedang|Apabila 78 diurai menjadi 70 + 8, angka 7 menyatakan ...|7 puluhan|7 satuan|70 puluhan|8 puluhan|Angka 7 menempati puluhan, berarti tujuh kelompok sepuluh.
sedang|Bilangan 90 dapat diurai sebagai 8 puluhan dan ... satuan.|10|8|9|20|Delapan puluhan bernilai 80; diperlukan 10 satuan lagi untuk menjadi 90.
sedang|Jarak 49 ke 50 di garis bilangan sama dengan jarak 50 ke ...|51|52|49|60|49 ke 50 berjarak satu langkah; dari 50 maju satu langkah sampai 51.

sulit|Ada berapa bilangan dua angka yang jumlah kedua angkanya 9 dan angka puluhannya lebih besar daripada angka satuannya?|5|4|6|9|Bilangan yang memenuhi ialah 54, 63, 72, 81, dan 90. Jadi ada lima.
sulit|Jumlah angka puluhan dan satuan suatu bilangan dua angka adalah 8. Berapa banyak bilangan yang angka puluhannya lebih kecil daripada angka satuannya?|3|4|5|8|Pasangannya 1 dan 7, 2 dan 6, serta 3 dan 5. Bilangannya 17, 26, dan 35.
sulit|Pada suatu bilangan dua angka, angka puluhannya selalu tiga lebih besar daripada angka satuannya. Ada berapa bilangan yang mungkin?|7|6|8|9|Satuannya dapat 0 sampai 6. Hasilnya 30, 41, 52, 63, 74, 85, dan 96.
sulit|Sebuah bilangan dua angka mempunyai dua angka genap yang jumlahnya 10. Ada berapa bilangan berbeda yang dapat dibuat?|4|3|5|6|Pasangan angka genap yang mungkin memberi 28, 46, 64, dan 82.
sulit|Berapa banyak bilangan dua angka yang genap, lebih besar dari 20, lebih kecil dari 80, dan kedua angkanya sama?|3|2|4|5|Bilangan dengan dua angka sama yang memenuhi seluruh syarat adalah 22, 44, dan 66.
sulit|Dua angka pada suatu bilangan dua angka berselisih satu. Hitung banyak bilangan yang mungkin.|17|16|18|9|Untuk puluhan 1 sampai 9, satuan yang satu lebih kecil selalu mungkin: 9 bilangan. Satuan yang satu lebih besar mungkin untuk puluhan 1 sampai 8: 8 bilangan. Total 17.
sulit|Kartu angka 1, 3, dan 5 dipakai dua kartu sekaligus tanpa pengulangan. Bilangan dua angka terbesar ketiga yang dapat dibuat adalah ...|35|31|51|53|Urutan dari terbesar ialah 53, 51, 35, 31, 15, 13. Yang ketiga adalah 35.
sulit|Bayangkan semua bilangan dua angka yang dapat dibentuk dari kartu 0, 2, dan 7 tanpa angka kembar. Berapa jumlah bilangan terbesar dan terkecil dalam daftar itu?|92|72|90|99|Bilangan terbesar 72 dan terkecil 20; jumlahnya 92.
sulit|Dari angka 2, 4, dan 8 dibuat daftar bilangan dua angka tanpa mengulang angka dalam satu bilangan. Berapa selisih terbesar antara dua bilangan dalam daftar itu?|60|42|54|66|Bilangan terbesar 84 dan terkecil 24, sehingga selisihnya 60.
sulit|Bilangan dua angka memiliki jumlah angka 11, sedangkan angka puluhannya lebih kecil daripada angka satuannya. Bilangan terkecil yang mungkin ialah ...|29|38|47|56|Puluhan terkecil yang memungkinkan satuan paling besar 9 adalah 2; pasangannya 9, jadi 29.
sulit|Jumlah kedua angka suatu bilangan dua angka adalah 13. Jika satuannya lebih besar daripada puluhannya, bilangan terbesar yang mungkin ialah ...|67|58|49|76|Pasangannya 4 dan 9, 5 dan 8, serta 6 dan 7. Bilangan terbesar dengan satuan lebih besar ialah 67.
sulit|Berapa bilangan dua angka di bawah 60 yang angka puluhannya empat lebih besar daripada angka satuannya?|2|1|3|4|Yang mungkin 40 dan 51. Puluhan 6 atau lebih membuat bilangan tidak lagi di bawah 60.
sulit|Jumlah angka puluhan dan satuan adalah 7. Berapa bilangan dua angka yang lebih besar daripada 50 dapat dibuat?|3|2|4|5|Bilangan yang memenuhi ialah 52, 61, dan 70.
sulit|Periksa semua bilangan dari 41 sampai 59. Pada berapa bilangan angka satuan lebih besar daripada angka puluhan?|9|8|10|11|Pada 41–49 yang memenuhi 45–49, ada 5. Pada 50–59 yang memenuhi 56–59, ada 4. Total 9.
sulit|Dua angka ganjil berbeda dipakai membentuk bilangan dua angka. Berapa bilangan yang angka puluhannya lebih kecil daripada angka satuannya?|10|8|12|20|Dari angka 1, 3, 5, 7, dan 9, pilih dua angka dengan puluhan lebih kecil: ada 4 + 3 + 2 + 1 = 10 pasangan.
sulit|Di antara 30 dan 70, ada berapa bilangan yang satuannya 5 dan angka puluhannya ganjil?|2|1|3|4|Yang mungkin 35 dan 55; 75 sudah melewati 70.
sulit|Bilangan dua angka memiliki jumlah angka 6. Setelah kedua angkanya ditukar, nilainya menjadi lebih besar. Bilangan terkecil semula ialah ...|15|24|33|42|Agar nilai membesar, angka satuan semula harus lebih besar. Pilihan yang memenuhi 15 dan 24; yang terkecil 15.
sulit|Sebuah bilangan berada di antara 60 dan 80. Jumlah angka puluhan dan satuannya 11, dan bilangan itu ganjil. Bilangan itu ...|65|74|56|76|Kemungkinan dengan jumlah angka 11 adalah 65 atau 74. Hanya 65 yang ganjil.
sulit|Bilangan di antara 30 dan 50 memiliki jumlah angka 9 dan merupakan bilangan genap. Temukan bilangannya.|36|45|39|48|Pilihan dengan puluhan 3 atau 4 dan jumlah angka 9 adalah 36 serta 45. Yang genap ialah 36.
sulit|Setelah dua angka pada sebuah bilangan ditukar, nilainya bertambah 27. Jumlah kedua angkanya 11. Berapa bilangan semula?|47|74|38|56|Pertukaran menambah 27 berarti angka satuan semula tiga lebih besar daripada puluhan. Dengan jumlah 11, angkanya 4 dan 7; bilangan semula 47.
sulit|Sebuah bilangan dua angka menjadi 45 lebih kecil jika kedua angkanya ditukar. Jumlah kedua angkanya 9. Berapa bilangan semula?|72|27|81|63|Selisih setelah ditukar adalah sembilan kali selisih angka, jadi selisih angkanya 5. Dua angka yang jumlahnya 9 dan berselisih 5 ialah 7 dan 2; bilangan semula yang lebih besar 72.
sulit|Ada berapa bilangan dua angka sekurang-kurangnya 21 yang angka puluhannya tepat satu lebih besar daripada angka satuannya?|8|7|9|10|Bilangan itu 21, 32, 43, 54, 65, 76, 87, dan 98.
sulit|Kartu 2, 5, 7, dan 9 dibagi menjadi dua pasang. Setiap pasang membentuk bilangan dua angka. Berapa selisih paling besar kedua bilangan itu?|72|68|65|74|Tempat puluhan terbesar harus 9 dan terkecil 2. Untuk memperbesar selisih, satuan pada bilangan besar 7 dan pada bilangan kecil 5: 97 − 25 = 72.
sulit|Empat kartu 2, 5, 7, dan 9 masing-masing dipakai sekali untuk dua bilangan dua angka. Berapa selisih positif terkecil kedua bilangan itu?|13|12|17|23|Puluhan yang paling dekat adalah 5 dan 7. Susunan 72 dan 59 memberi selisih 13; pasangan puluhan lain berselisih lebih jauh dan tidak memberi selisih lebih kecil.
sulit|Dari kartu 0, 4, 6, dan 9, dua kartu berbeda membentuk bilangan dua angka yang lebih besar dari 60 dan lebih kecil dari 90. Berapa banyak hasilnya?|2|3|4|5|Puluhannya harus 6. Satuannya dapat 4 atau 9; 0 menghasilkan 60 yang tidak lebih besar dari 60.
sulit|Berapa bilangan dari 20 sampai 80 yang angka satuannya 3 atau 8?|12|10|11|14|Pada tiap puluhan 2, 3, 4, 5, 6, dan 7 ada dua pilihan satuan. Jadi 6 × 2 = 12 bilangan.
sulit|Jumlah angka suatu bilangan dua angka adalah 9. Jika angka puluhannya genap, berapa banyak bilangan yang mungkin?|4|3|5|6|Puluhan genap yang mungkin 2, 4, 6, dan 8; satuannya berturut-turut 7, 5, 3, dan 1.
sulit|Di antara bilangan dua angka yang berakhir dengan 0, ada berapa yang lebih dekat ke 50 daripada ke 10 maupun ke 90?|3|2|4|5|Bilangan 40, 50, dan 60 lebih dekat ke 50 daripada ke 10 atau 90. Pada 30 dan 70, salah satu jaraknya sama, bukan lebih dekat.
sulit|Bilangan dua angka memiliki jumlah angka 7, angka puluhannya lebih besar daripada satuannya, dan satuannya genap. Ada berapa bilangan demikian?|2|1|3|4|Pasangan yang cocok adalah 5 dan 2 serta 7 dan 0, menghasilkan 52 dan 70.
sulit|Dari kartu 1, 4, dan 7 dibuat bilangan dua angka tanpa mengulang kartu. Bilangan terkecil kedua adalah ...|17|14|41|47|Urutan dari kecil ialah 14, 17, 41, 47, 71, 74. Yang kedua adalah 17.
sulit|Bilangan di antara 50 dan 70 memiliki jumlah angka 8 dan angka satuan genap. Bilangan itu ...|62|53|71|64|Puluhan 5 memerlukan satuan 3, sedangkan puluhan 6 memerlukan satuan 2. Hanya 62 memiliki satuan genap.
sulit|Dua angka sebuah bilangan ditukar sehingga nilainya turun 36. Jumlah kedua angkanya 10. Bilangan semula adalah ...|73|37|82|64|Selisih 36 berarti angka puluhan semula empat lebih besar dari satuan. Dua angka berjumlah 10 dengan selisih 4 adalah 7 dan 3.
sulit|Bilangan di antara 70 dan 90 memiliki angka puluhan lima lebih besar daripada angka satuannya. Bilangan itu ganjil. Bilangan tersebut ...|83|72|74|85|Dengan puluhan 7 didapat 72, sedangkan puluhan 8 menghasilkan 83. Yang ganjil adalah 83.
sulit|Dua kotak berisi sedotan. Kotak pertama memiliki 2 ikat sepuluh dan 17 sedotan lepas; kotak kedua 3 ikat sepuluh dan 6 sedotan lepas. Jika isinya digabung lalu semua sedotan lepas diikat per sepuluh, berapa ikat penuh dan sedotan lepas yang tersisa?|7 ikat dan 3 lepas|6 ikat dan 3 lepas|7 ikat dan 4 lepas|8 ikat dan 3 lepas|Lima ikat awal berisi 50. Sedotan lepas berjumlah 23, menjadi dua ikat baru dan 3 lepas. Hasil akhirnya 7 ikat dan 3 lepas.
sulit|Lina mempunyai 3 ikat sepuluh manik dan 18 manik lepas. Seno mempunyai 4 ikat sepuluh manik dan 7 manik lepas. Berapa manik tambahan paling sedikit yang diperlukan Seno agar jumlahnya melebihi Lina?|2|1|3|11|Lina memiliki 48 manik dan Seno 47. Tambahan satu membuatnya sama; tambahan dua membuat Seno unggul.
sulit|Setelah memberikan 2 pensil kepada teman, Damar memiliki 7 ikat sepuluh dan 1 pensil lepas. Sebelumnya ia punya 6 ikat sepuluh dan beberapa pensil lepas. Berapa pensil lepas yang ia punya semula?|13|11|12|14|Sesudah memberi dua pensil, Damar memiliki 71; sebelumnya 73. Enam ikat berisi 60, sehingga semula ada 13 pensil lepas.
sulit|Kartu 2, 4, dan 6 dipakai dua sekaligus tanpa pengulangan. Berapa bilangan genap lebih besar dari 40 yang dapat dibentuk?|4|3|5|6|Bilangan itu 42, 46, 62, dan 64. Puluhan 2 terlalu kecil; semua satuan yang dipakai genap.
sulit|Angka puluhan suatu bilangan dua kali angka satuannya. Jumlah kedua angkanya 9. Bilangan itu ...|63|36|72|54|Jika satuannya 3, puluhannya 6. Jumlahnya 9 dan 6 memang dua kali 3.
sulit|Kedua angka bilangan dua angka berselisih 3. Jika setelah ditukar nilainya membesar, ada berapa bilangan semula yang lebih kecil dari 50?|4|3|5|6|Yang memenuhi adalah 14, 25, 36, dan 47. Setelah ditukar semuanya membesar.
sulit|Dari 20 sampai 39, berapa bilangan yang angka puluhannya lebih kecil daripada angka satuannya?|13|12|14|15|Pada 20–29 yang memenuhi 23–29 ada 7; pada 30–39 yang memenuhi 34–39 ada 6. Total 13.
"""

def rows():
    parsed = []
    for raw in DATA.strip().splitlines():
        if not raw.strip():
            continue
        cells = [cell.strip() for cell in raw.split("|")]
        if len(cells) != 7:
            raise ValueError(f"Expected seven fields: {raw}")
        level, question, answer, *rest = cells
        wrongs, explanation = rest[:3], rest[3]
        if len({answer, *wrongs}) != 4:
            raise ValueError(f"Duplicate options: {question}")
        parsed.append((level, question, answer, wrongs, explanation))
    return parsed

def main():
    items = rows()
    counts = Counter(item[0] for item in items)
    if counts != {"mudah": 30, "sedang": 30, "sulit": 40}:
        raise ValueError(f"Incomplete distribution: {counts}")
    normalized = [" ".join(item[1].casefold().split()) for item in items]
    if len(set(normalized)) != len(items):
        raise ValueError("Repeated question text")
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "impor.csv").open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["mapel", "kelas", "tingkat", "soal", "a", "b", "c", "d", "kunci", "bahasan", "gambar", "kesulitan"])
        for index, (level, question, answer, wrongs, explanation) in enumerate(items):
            options = [answer, *wrongs]
            random.Random(index + 20261109).shuffle(options)
            key = "ABCD"[options.index(answer)]
            writer.writerow(["matematika", "sd_2", "advanced" if level == "sulit" else "basic", question, *options, key, explanation, "", level])
    digest = hashlib.sha256((OUT / "impor.csv").read_bytes()).hexdigest()
    (OUT / "audit.json").write_text(json.dumps({"materi": "Nilai tempat sampai 100", "semester": 1, "jumlah": len(items), "kesulitan": dict(counts), "sha256_csv": digest, "review_file": "review.json"}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
