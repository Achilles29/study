import csv,json,hashlib,random,itertools,collections,pathlib
OUT=pathlib.Path(__file__).resolve().parents[1] / 'docs/kurikulum/kelas-03-sd/bank-soal/matematika/01-bilangan-cacah-sampai-10-000'
DATA='''mudah|Pada bilangan 7.482, angka 4 bernilai ...|400|4|40|4.000|Angka 4 berada di tempat ratusan, sehingga nilainya 4 × 100 = 400.
mudah|Nomor lemari ditulis 3.056. Angka nol menempati tempat ...|ratusan|ribuan|puluhan|satuan|Urutan tempatnya ribuan, ratusan, puluhan, satuan. Pada 3.056 tidak ada ratusan.
mudah|Empat ribu sembilan belas ditulis ...|4.019|4.190|4.109|4.901|Empat ribuan, nol ratusan, satu puluhan, dan sembilan satuan membentuk 4.019.
mudah|Bentuk panjang 6.307 adalah ...|6.000 + 300 + 7|6.000 + 30 + 7|600 + 300 + 7|6.000 + 300 + 70|Angka 6 bernilai 6.000, angka 3 bernilai 300, angka 0 tidak menambah nilai, dan angka 7 bernilai 7.
mudah|Manakah bilangan yang lebih besar daripada 5.600?|5.601|5.599|5.060|5.006|5.601 satu lebih banyak daripada 5.600. Ketiga pilihan lain lebih kecil.
mudah|Di antara 2.418, 2.184, 2.481, dan 2.148, bilangan terkecil adalah ...|2.148|2.418|2.184|2.481|Ribuan sama. Ratusan terkecil 1; antara 2.148 dan 2.184, puluhan 4 lebih kecil daripada 8.
mudah|Satu bilangan sebelum 8.000 adalah ...|7.999|7.990|8.001|7.900|8.000 dikurangi satu menjadi 7.999.
mudah|Sesudah 9.099 pada urutan bilangan cacah adalah ...|9.100|9.090|9.199|9.098|Satu ditambahkan pada 9.099; sembilan puluhan dan sembilan satuan berubah menjadi satu ratusan.
mudah|Bilangan yang memiliki 5 ribuan, 2 ratusan, 0 puluhan, dan 8 satuan adalah ...|5.208|5.280|5.028|5.802|Jumlah nilai tempatnya 5.000 + 200 + 8 = 5.208.
mudah|Tanda yang tepat untuk 4.090 ... 4.900 adalah ...|<|>|=|tidak dapat ditentukan|Ribuan sama, tetapi 4.090 mempunyai nol ratusan sedangkan 4.900 mempunyai sembilan ratusan.
mudah|Dari 6.070, berapa lompatan seratus menghasilkan ...|6.170|6.071|7.070|6.080|Satu lompatan seratus berarti menambah 100: 6.070 + 100 = 6.170.
mudah|Nilai angka 8 pada 8.216 adalah ...|8.000|800|80|8|Angka 8 menempati ribuan, sehingga nilainya delapan ribu.
mudah|Tujuh ribu dua ratus lima puluh dibaca dari lambang ...|7.250|7.205|7.025|7.520|Nilainya 7.000 + 200 + 50, yaitu 7.250.
mudah|Bilangan empat angka terkecil adalah ...|1.000|100|9.999|1.001|Bilangan empat angka pertama setelah 999 ialah 1.000.
mudah|Bilangan empat angka terbesar adalah ...|9.999|10.000|9.990|9.909|Keempat tempat dapat diisi angka 9, menghasilkan 9.999. 10.000 sudah mempunyai lima angka.
mudah|Pada 2.222, angka 2 paling kiri bernilai berapa kali angka 2 tepat di kanannya?|10|2|100|1|Angka paling kiri bernilai 2.000 dan angka berikutnya 200. Sepuluh kelompok 200 menjadi 2.000.
mudah|Nomor yang terdiri atas 9 ribuan dan 6 satuan adalah ...|9.006|9.060|9.600|906|Tempat ratusan dan puluhan harus diisi nol: 9.006.
mudah|Urutan naik yang benar adalah ...|3.405; 3.450; 3.504|3.450; 3.405; 3.504|3.504; 3.450; 3.405|3.405; 3.504; 3.450|Ribuan sama. Setelah membandingkan ratusan dan puluhan, diperoleh 3.405 < 3.450 < 3.504.
mudah|Angka satuan pada nomor 6.790 adalah ...|0|9|7|6|Angka paling kanan adalah satuan, yaitu 0.
mudah|Dua ribuan dan lima belas puluhan membentuk bilangan ...|2.150|2.015|2.500|2.105|Lima belas puluhan bernilai 150. Tambahkan 2.000 sehingga menjadi 2.150.
mudah|Jika 4.300 dibulatkan ke ribuan terdekat, hasilnya ...|4.000|5.000|4.500|4.300|4.300 berjarak 300 dari 4.000 dan 700 dari 5.000, jadi lebih dekat ke 4.000.
mudah|Bulatkan 2.740 ke ratusan terdekat.|2.700|2.800|2.000|2.750|2.740 berjarak 40 dari 2.700 dan 60 dari 2.800, sehingga menjadi 2.700.
mudah|Dengan aturan tepat di tengah dibulatkan naik, 6.850 ke ratusan terdekat menjadi ...|6.900|6.800|7.000|6.850|6.850 berada tepat di tengah 6.800 dan 6.900. Aturan pada soal memilih 6.900.
mudah|Bilangan mana yang mempunyai nol pada tempat puluhan?|4.608|4.680|4.860|4.068|Pada 4.608, urutan angkanya 4 ribuan, 6 ratusan, 0 puluhan, 8 satuan.
mudah|Perbandingan yang benar adalah ...|7.009 < 7.090|7.900 < 7.090|7.090 = 7.009|7.009 > 7.900|Ribuan dan ratusan 7.009 serta 7.090 sama, tetapi puluhan 0 lebih kecil daripada 9.
mudah|Lima kartu ratusan dan dua kartu ribuan seluruhnya bernilai ...|2.500|5.200|2.050|7.000|Lima ratusan bernilai 500 dan dua ribuan bernilai 2.000. Gabungannya 2.500.
mudah|Bilangan 10.000 mempunyai berapa angka nol?|4|3|5|2|Lambangnya adalah 1 diikuti empat angka nol.
mudah|Nama bilangan 5.080 adalah ...|lima ribu delapan puluh|lima ribu delapan|lima ribu delapan ratus|lima ratus delapan puluh|Angka 8 berada pada puluhan, jadi bagian setelah lima ribu dibaca delapan puluh.
mudah|Jika angka satuan 7.426 diganti 9, bilangan baru adalah ...|7.429|7.496|9.426|7.926|Hanya angka paling kanan diganti; ribuan, ratusan, dan puluhan tetap.
mudah|Nomor 3.999 bertambah satu menjadi ...|4.000|3.990|4.999|3.998|Satu satuan melengkapi 3.999 menjadi empat ribuan.
sedang|Mila menulis 4 ribuan, 13 ratusan, dan 2 satuan. Lambang nilainya adalah ...|5.302|4.132|5.032|4.302|Tiga belas ratusan bernilai 1.300. Gabungkan dengan 4.000 dan 2 menjadi 5.302.
sedang|Bilangan 6.240 ditukar menjadi kartu ratusan tanpa sisa satuan selain yang ada. Bentuk yang senilai adalah ...|62 ratusan dan 4 puluhan|6 ratusan dan 24 puluhan|624 ratusan|62 ratusan dan 4 satuan|62 ratusan bernilai 6.200 dan 4 puluhan bernilai 40; total 6.240.
sedang|Susun 8.015, 8.150, 8.105, dan 8.051 dari terbesar. Bilangan kedua adalah ...|8.105|8.150|8.051|8.015|Urutan turun ialah 8.150, 8.105, 8.051, 8.015. Jadi bilangan kedua 8.105.
sedang|Lambang 5.□72 harus lebih besar daripada 5.672. Angka terkecil yang dapat mengisi kotak adalah ...|7|6|5|8|Ribuan sama. Agar lebih besar, angka ratusan harus melebihi 6; angka terkecilnya 7.
sedang|Ada berapa bilangan cacah yang lebih besar dari 3.997 dan lebih kecil dari 4.003?|5|4|6|7|Bilangan itu 3.998, 3.999, 4.000, 4.001, 4.002; ada lima.
sedang|Papan menunjukkan 8.506. Jika tempat ratusan dan puluhan bertukar, nomor baru ...|8.056|8.560|8.605|8.065|Angka ratusan 5 dan puluhan 0 bertukar tempat, sedangkan 8 serta 6 tetap.
sedang|Kartu 0, 3, 5, dan 8 masing-masing dipakai sekali. Bilangan empat angka terkecil yang dapat dibuat adalah ...|3.058|3.085|0.358|3.508|Tempat ribuan harus memakai angka bukan nol terkecil, yaitu 3. Sisanya disusun naik 0, 5, 8.
sedang|Kartu 1, 4, 6, dan 9 masing-masing digunakan sekali. Bilangan terbesar yang kurang dari 7.000 adalah ...|6.941|6.914|9.641|4.961|Ribuan terbesar yang masih di bawah 7 adalah 6. Angka sisanya disusun turun 9, 4, 1.
sedang|Nomor antrean bergerak dari 2.998 menuju 3.002, satu nomor setiap panggilan. Berapa panggilan berikutnya sampai nomor 3.002 jika 2.998 sudah dipanggil?|4|3|5|6|Nomor berikutnya 2.999, 3.000, 3.001, 3.002. Ada empat panggilan.
sedang|Jika bilangan dibulatkan ke ratusan terdekat dengan aturan tengah naik, mana yang menjadi 4.600?|4.551|4.549|4.650|4.699|Bilangan dari 4.550 sampai 4.649 dibulatkan menjadi 4.600. Hanya 4.551 ada dalam rentang itu.
sedang|Angka 6 pada 6.065 mempunyai dua nilai berbeda. Selisih nilai angka 6 paling kiri dan angka 6 lainnya adalah ...|5.940|6.000|5.400|5.994|Nilai keduanya 6.000 dan 60, sehingga selisihnya 5.940.
sedang|Bilangan 7.080 dapat ditulis sebagai ...|70 ratusan dan 8 puluhan|7 ratusan dan 8 puluhan|708 puluhan dan 8 satuan|70 ratusan dan 8 satuan|70 ratusan sama dengan 7.000 dan 8 puluhan sama dengan 80; gabungannya 7.080.
sedang|Nomor 4.502, 4.520, dan 4.205 diurutkan naik. Berapa nomor yang berada di tengah?|4.502|4.520|4.205|4.250|4.205 < 4.502 < 4.520, jadi nomor tengah 4.502.
sedang|Sebuah bilangan empat angka mempunyai 8 pada ribuan, 5 pada satuan, dan nol pada kedua tempat lain. Selisihnya dari 8.050 adalah ...|45|5|50|55|Bilangannya 8.005. Selisih 8.050 − 8.005 = 45.
sedang|Bilangan cacah terkecil yang dibulatkan ke ribuan terdekat menjadi 6.000 adalah ... Gunakan aturan tengah naik.|5.500|5.499|6.000|5.050|Rentang yang dibulatkan menjadi 6.000 ialah 5.500 sampai 6.499, sehingga batas terkecil 5.500.
sedang|Dengan pembulatan tengah naik, bilangan terbesar yang menjadi 3.200 saat dibulatkan ke ratusan terdekat ialah ...|3.249|3.250|3.299|3.199|3.249 masih lebih dekat ke 3.200; 3.250 sudah dibulatkan naik ke 3.300.
sedang|Jarak 4.760 ke 5.000 lebih kecil atau lebih besar daripada jaraknya ke 4.000?|lebih kecil, karena 240 < 760|lebih besar, karena 760 > 240|sama, karena keduanya ratusan|tidak bisa dibandingkan tanpa garis bilangan|4.760 ke 5.000 berjarak 240, sedangkan ke 4.000 berjarak 760. Jadi lebih dekat ke 5.000.
sedang|Tiga bilangan 5.089, 5.809, dan 5.980 semuanya memakai angka 5, 0, 8, 9. Mana yang memiliki angka 8 dengan nilai paling kecil?|5.089|5.809|5.980|nilainya sama pada ketiganya|Pada 5.089, angka 8 bernilai 80; pada 5.809 bernilai 800; pada 5.980 bernilai 80. Jadi kedua 5.089 dan 5.980 memiliki nilai sama paling kecil.
sedang|Rina ingin menulis 9.304 tetapi menulis 9.034. Tempat mana yang tertukar?|ratusan dan puluhan|ribuan dan ratusan|puluhan dan satuan|ribuan dan satuan|Angka 3 yang seharusnya di ratusan pindah ke puluhan, sedangkan 0 berpindah sebaliknya.
sedang|Bilangan 6.4□8 harus kurang dari 6.458. Angka terbesar untuk kotak ialah ...|4|5|6|3|Ribuan dan ratusan sama; puluhan harus di bawah 5 karena satuan sama-sama 8. Pilihan terbesar 4.
sedang|Bulatkan 7.950 ke ratusan terdekat, lalu sebutkan jumlah ribuannya. Gunakan aturan tengah naik.|8 ribuan|7 ribuan|9 ribuan|79 ribuan|7.950 dibulatkan naik menjadi 8.000, yaitu delapan ribuan.
sedang|Buku inventaris mencatat 8.007 benda, tetapi dibaca delapan ribu tujuh puluh. Lambang untuk bacaan yang keliru itu adalah ...|8.070|8.700|8.007|8.077|Tujuh puluh bernilai 70, sehingga bacaan itu menghasilkan 8.070; selisihnya dari catatan 63.
sedang|Bilangan mana tepat di antara 6.400 dan 6.600, dengan jarak sama ke kedua ujung?|6.500|6.450|6.550|6.050|Rentang kedua ujung 200; titik tengah berjarak 100 dari masing-masing, yaitu 6.500.
sedang|Satu kartu ribuan ditukar menjadi kartu ratusan. Berapa kartu ratusan yang harus diterima agar nilainya tetap?|10|100|1|20|Satu ribuan bernilai 1.000 dan satu ratusan 100. Sepuluh ratusan sama dengan satu ribuan.
sedang|Ada 37 ratusan, 12 puluhan, dan 6 satuan. Bilangannya ...|3.826|3.726|3.716|4.906|37 ratusan = 3.700 dan 12 puluhan = 120; ditambah 6 menjadi 3.826.
sedang|Empat kartu 0, 2, 7, dan 9 disusun menjadi bilangan empat angka terbesar yang berakhir 0. Nomornya ...|9.720|9.270|7.920|9.702|Satuan dipatok 0. Agar terbesar, angka lainnya disusun turun: 9, 7, 2.
sedang|Bilangan 4.999 ditambah satu puluhan menjadi ...|5.009|5.000|4.909|5.099|Tambah 10 pada 4.999: satu mencapai 5.000 lalu sembilan sisanya mencapai 5.009.
sedang|Terdapat 8 kartu ratusan lebih dari 3 ribuan. Jika semuanya digabung, hasilnya ...|3.800|3.008|8.300|3.080|Delapan ratusan bernilai 800. Tiga ribuan ditambah 800 menjadi 3.800.
sedang|Nomor mana yang dibulatkan menjadi 9.000 ke ribuan terdekat tetapi tetap lebih kecil dari 9.000?|8.750|9.250|8.450|9.050|8.750 kurang dari 9.000 dan berada pada rentang 8.500–9.499 yang dibulatkan menjadi 9.000.
sedang|Dari 1.000 sampai 1.009 termasuk kedua batas, ada berapa nomor?|10|9|11|8|Nomor satuannya 0 sampai 9, sehingga terdapat sepuluh nomor.'''
items=[]
for line in DATA.splitlines():
 level,prompt,answer,w1,w2,w3,explanation=line.split('|');items.append(dict(level=level,prompt=prompt,answer=answer,wrong=[w1,w2,w3],explanation=explanation))
# Anomaly caught during first semantic reading: two numbers have the same 8-value.
r=items[47];assert r['prompt'].startswith('Tiga bilangan 5.089')
r.update(answer='5.089 dan 5.980',wrong=['hanya 5.089','hanya 5.809','ketiganya sama'],explanation='Pada 5.089 dan 5.980, angka 8 menempati puluhan dan bernilai 80. Pada 5.809 nilainya 800. Jadi ada dua bilangan dengan nilai 8 terkecil.')
# Fix an incomplete opening caught on reading.
items[10]['prompt']='Dari 6.070, satu lompatan seratus menghasilkan ...'
def add(prompt,answer,wrongs,explanation):
 items.append(dict(level='sulit',prompt=prompt,answer=str(answer),wrong=list(map(str,wrongs)),explanation=explanation))
def numbers(digits):return sorted({int(''.join(p)) for p in itertools.permutations(digits) if p[0]!='0'})
def unique(values):
 assert len(values)==1,values
 return values[0]
def rounded(n,step):return ((n+step//2)//step)*step
v=min(n for n in numbers('0258') if n>5000);assert v==5028
add('Kartu 0, 2, 5, dan 8 dipakai masing-masing sekali. Nomor lomba harus empat angka, lebih dari 5.000, dan sekecil mungkin. Nomornya ...',v,[5082,5208,2508],'Ribuan terkecil yang memenuhi batas ialah 5. Tiga angka tersisa disusun naik, 0–2–8, sehingga didapat 5.028.')
v=max(n for n in numbers('1469') if n<7000 and n%2==0);assert v==6914
add('Empat kartu 1, 4, 6, 9 harus membentuk nomor genap di bawah 7.000. Jika ingin nomor terbesar, susunannya ...',v,[6941,6491,6419],'Ribuan terbesar di bawah 7 ialah 6. Satuan harus genap; karena 6 sudah dipakai, satuan 4. Dua tempat tengah diisi 9 lalu 1, menghasilkan 6.914.')
v=len([n for n in numbers('0123') if n<2000]);assert v==6
add('Dengan kartu 0, 1, 2, dan 3 masing-masing sekali, ada berapa nomor empat angka yang kurang dari 2.000?',v,[4,12,24],'Ribuan harus 1. Tiga angka 0, 2, 3 dapat diurutkan menjadi 023, 032, 203, 230, 302, 320; jadi ada enam nomor.')
v=max(numbers('0369'))-min(numbers('0369'));assert v==6561
add('Nina memakai kartu 0, 3, 6, 9 untuk membuat bilangan empat angka terbesar dan terkecil, tanpa mengulang kartu pada setiap susunan. Berapa selisih kedua bilangan?',v,[963,6597,9627],'Terbesar 9.630. Terkecil harus diawali 3, lalu 0–6–9, yaitu 3.069. Selisih 9.630 − 3.069 = 6.561.')
v=len(numbers('0037'));assert v==6
add('Dua kartu 0, satu kartu 3, dan satu kartu 7 dipakai seluruhnya. Berapa bilangan empat angka berbeda dapat dibuat? Dua kartu nol tidak dibedakan.',v,[4,8,12],'Jika ribuan 3, kartu 7 dapat di ratusan, puluhan, atau satuan: tiga pilihan. Jika ribuan 7, posisi 3 juga tiga pilihan. Total enam.')
v=len([n for n in range(10001) if rounded(n,100)==3500 and rounded(n,1000)==3000]);assert v==50
add('Suatu bilangan cacah dibulatkan ke ratusan menjadi 3.500, tetapi ke ribuan menjadi 3.000. Jika nilai tepat di tengah dibulatkan naik, ada berapa bilangan yang mungkin?',v,[49,100,51],'Pembulatan ke 3.500 memberi rentang 3.450–3.549. Agar ke ribuan menjadi 3.000, batas atasnya 3.499. Irisannya 3.450–3.499, berisi 50 bilangan.')
v=len([n for n in range(5000) if rounded(n,10)==5000 and rounded(n,100)==5000]);assert v==5
add('Nomor kurang dari 5.000 dibulatkan ke puluhan dan ke ratusan; keduanya menjadi 5.000. Berapa nomor cacah memenuhi syarat? Gunakan aturan tengah naik.',v,[4,10,50],'Ke puluhan menjadi 5.000 memerlukan 4.995–5.004. Di bawah 5.000 tersisa 4.995 sampai 4.999; kelimanya juga dibulatkan ke ratusan menjadi 5.000.')
vals=[n for n in range(5500,6500) if sum(map(int,str(n)))==6];assert vals==[6000]
add('Bilangan empat angka dibulatkan ke ribuan menjadi 6.000 dengan aturan tengah naik. Jumlah keempat digitnya 6. Bilangan itu ...',unique(vals),[5100,6006,6100],'Rentang pembulatannya 5.500–6.499. Bilangan yang diawali 5 dalam rentang itu sudah berjumlah digit minimal 10. Jika diawali 6, jumlah digit 6 memaksa tiga digit lain nol: 6.000.')
vals=sorted({int('312'[:i]+'0'+'312'[i:]) for i in range(4) if i!=0});v=min(n for n in vals if n>3100);assert v==3102
add('Satu angka 0 disisipkan ke dalam 312 tanpa menukar urutan 3, 1, dan 2. Hasil harus empat angka dan lebih dari 3.100. Nomor terkecil yang mungkin ...',v,[3012,3120,3021],'Susunan empat angka yang sah ialah 3.012, 3.102, dan 3.120. Yang melebihi 3.100 adalah dua terakhir; terkecil 3.102.')
vals=[n for n in range(4000,5000) if n%10==1 and sum(map(int,str(n)[1:3]))==9 and n-int(str(n)[::-1])==3267];assert vals==[4631]
add('Sebuah nomor diawali 4 dan diakhiri 1. Jumlah angka ratusan dan puluhannya 9. Nomor itu lebih besar 3.267 daripada nomor hasil membalik keempat digitnya. Nomor semula ...',unique(vals),[4361,4721,4541],'Selisih akibat ribuan dan satuan ialah 4.000 − 1.000 + 1 − 4 = 2.997. Sisanya 270 berasal dari pertukaran ratusan dan puluhan, sehingga selisih kedua digit 3. Dengan jumlah 9, digitnya 6 dan 3. Nomor 4.631; kebalikannya 1.364.')
vals=[n for n in range(4000,5000) if n//10%10==3 and sum(map(int,str(n)))==14 and n%10==n//100%10+1];assert vals==[4334]
add('Pada nomor 4.□3□, jumlah semua digit 14. Angka satuan satu lebih besar daripada angka ratusan. Nomor yang dimaksud ...',unique(vals),[4235,4433,4532],'Angka ribuan dan puluhan berjumlah 7, jadi dua kotak berjumlah 7. Dua digit yang berselisih satu itu 3 dan 4. Nomornya 4.334.')
v=len([n for n in range(1000,10000) if str(n)==str(n)[::-1] and sum(map(int,str(n)))==10]);assert v==5
add('Nomor empat angka dibaca sama dari kiri dan kanan. Jumlah digitnya 10. Ada berapa nomor yang mungkin?',v,[4,6,10],'Bentuknya abba, sehingga a + b = 5. Ribuan a dapat 1, 2, 3, 4, atau 5; b berturut-turut 4, 3, 2, 1, 0. Ada lima nomor.')
v=len([n for n in numbers('1234') if 2000<n<4000]);assert v==12
add('Dari kartu 1, 2, 3, dan 4 yang masing-masing dipakai sekali, berapa bilangan terletak di antara 2.000 dan 4.000?',v,[6,8,18],'Ribuan boleh 2 atau 3. Untuk setiap ribuan, tiga kartu lain punya enam susunan. Total 6 + 6 = 12.')
v=sorted(numbers('0247'))[7];assert v==4072
add('Semua nomor empat angka dari kartu 0, 2, 4, 7 ditulis naik tanpa pengulangan kartu. Nomor kedelapan adalah ...',v,[4027,4207,2470],'Enam nomor pertama diawali 2. Berikutnya diawali 4; dua terkecilnya 4.027 lalu 4.072. Maka nomor kedelapan 4.072.')
v=min(abs(a-b) for a,b in itertools.combinations(numbers('0123'),2));assert v==9
add('Dua nomor empat angka berbeda dibuat dari kartu 0, 1, 2, dan 3, dengan setiap kartu dipakai sekali di tiap nomor. Selisih terkecil yang mungkin ialah ...',v,[1,10,18],'Jika dua nomor hanya berbeda pada dua tempat terakhir, selisih terkecil didapat menukar dua digit berurutan di puluhan/satuan, misalnya 1.023 dan 1.032. Selisihnya 9. Perubahan tempat yang lebih besar tidak dapat memberi selisih di bawah 9; seluruh nomor tersusun dari digit berjumlah sama sehingga selisihnya kelipatan 9.')
v=len([n for n in range(2000,3000) if len(set(str(n)))==4 and set(str(n))<=set('0123')]);assert v==6
add('Kode loker hanya boleh memakai 0, 1, 2, dan 3, setiap angka paling banyak sekali. Kode harus empat angka dan berada di antara 2.000 dan 3.000. Ada berapa kode?',v,[3,4,12],'Ribuan harus 2; tiga tempat lainnya memakai 0, 1, 3. Ada enam urutan berbeda untuk tiga kartu itu.')
# This counting problem overlaps hard 3 in structure; replace it with an odd-digit constraint.
items.pop()
v=len([n for n in numbers('0247') if n%2==1]);assert v==4
add('Kartu 0, 2, 4, 7 digunakan sekali-sekali untuk membentuk bilangan ganjil empat angka. Ada berapa bilangan yang dapat dibuat?',v,[3,6,12],'Satuan harus 7. Ribuan dapat 2 atau 4; masing-masing menyisakan dua urutan untuk dua kartu tengah. Ada empat bilangan: 2.047, 2.407, 4.027, 4.207.')
v=len([n for n in range(1950,2050) if n%10==0]);assert v==10
add('Nomor terdiri atas ribuan, ratusan, puluhan, dan satuan. Jika dibulatkan ke ratusan menjadi 2.000 dan satuannya 0, berapa nomor yang mungkin? Gunakan aturan tengah naik.',v,[9,11,20],'Rentang pembulatan 1.950–2.049. Nomor berakhiran nol adalah 1.950, 1.960, ..., 2.040. Terdapat sepuluh nomor.')
v=10_000-min(n for n in numbers('0358') if 5000<n<6000 and n%10==8);assert v==4962
add('Nomor peti memakai kartu 0, 3, 5, 8 masing-masing sekali. Nomor di atas 5.000, di bawah 6.000, dan berakhir 8. Berapa kekurangannya dari 10.000 jika dipilih nomor terkecil?',v,[4692,4612,4642],'Ribuan 5 dan satuan 8. Susunan tengah terkecil 0 lalu 3 memberi 5.038, bukan 5.308. Kekurangannya 10.000 − 5.038 = 4.962.')
# First independent recomputation catches the wrong expectation in the previous line.
v=min(n for n in range(1000,10000) if n>6000 and sum(map(int,str(n)))==7);assert v==6001
add('Jumlah semua digit suatu bilangan empat angka ialah 7. Bilangan itu lebih dari 6.000. Nilai terkecil yang mungkin ...',v,[6010,6100,7000],'Ribuan terkecil yang dapat dipakai 6, sehingga tiga digit lain harus berjumlah 1. Menaruh 1 pada satuan membuat nilai paling kecil, yaitu 6.001.')
v=max(n for n in range(1000,10000) if n<5000 and sum(map(int,str(n)))==20);assert v==4970
add('Nomor empat angka kurang dari 5.000 mempunyai jumlah digit 20. Berapa nomor terbesar yang memenuhi syarat?',v,[4990,4890,4961],'Ribuan terbesar 4. Sisa jumlah digit 16; agar nilai besar, ratusan 9 lalu puluhan 7 dan satuan 0. Nomornya 4.970; 4.990 tidak memenuhi jumlah digit.')
v=len([n for n in range(1000,10000) if str(n)[0]=='3' and str(n)[1]=='0' and int(str(n)[2])+int(str(n)[3])==5]);assert v==6
add('Kode 3.0□□ mempunyai jumlah keempat digit 8. Berapa kode berbeda yang mungkin jika digit boleh berulang?',v,[5,8,10],'Dua digit terakhir harus berjumlah 5: 05, 14, 23, 32, 41, 50. Jadi terdapat enam kode.')
v=len([n for n in range(1000,10000) if str(n)[0]=='4' and all(int(c)%2==0 for c in str(n)) and len(set(str(n)))==4]);assert v==24
add('Kode empat angka dimulai dengan 4. Semua digit harus genap dan tidak boleh berulang. Berapa kode yang mungkin?',v,[12,18,64],'Setelah memakai 4, tersedia 0, 2, 6, 8 untuk tiga tempat lain. Ratusan punya 4 pilihan, puluhan 3, satuan 2. Kelompoknya 4 × 3 × 2 = 24.')
v=unique([n for n in range(1000,10000) if n//1000==5 and n%10==2 and n//100%10==n//10%10+2 and sum(map(int,str(n)))==17]);assert v==5642
add('Nomor diawali 5 dan berakhir 2. Angka ratusan dua lebih besar daripada angka puluhan; jumlah semua digit 17. Nomor tersebut ...',v,[5462,5552,5732],'Dua digit tengah berjumlah 10 dan selisihnya 2, sehingga ratusan 6 dan puluhan 4. Nomornya 5.642.')
v=len([n for n in range(10001) if rounded(n,1000)==8000 and rounded(n,100)==7600]);assert v==100
add('Sebuah alat memperlihatkan 8.000 setelah nomor dibulatkan ke ribuan. Alat lain memperlihatkan 7.600 setelah nomor yang sama dibulatkan ke ratusan. Berapa bilangan cacah semula yang mungkin? Gunakan aturan tengah naik.',v,[50,99,101],'Ke ribuan menjadi 8.000 berarti 7.500–8.499; ke ratusan menjadi 7.600 berarti 7.550–7.649. Seluruh rentang kedua ada pada rentang pertama, sehingga ada 100 bilangan.')
v=unique([n for n in range(1000,10000) if n//1000==3 and n%10==6 and n//100%10==n//10%10 and sum(map(int,str(n)))==19]);assert v==3556
add('Nomor empat angka lebih dari 3.000 tetapi kurang dari 4.000. Ratusan dan puluhannya sama, satuannya 6, dan jumlah digit 19. Nomornya ...',v,[3446,3666,3566],'Ribuan 3 dan satuan 6 menyumbang jumlah 9. Dua digit yang sama harus berjumlah 10, jadi masing-masing 5. Nomornya 3.556.')
vals=[n for n in numbers('1235') if n%10==5];v=min(vals);assert v==1235
add('Setiap kartu 1, 2, 3, dan 5 dipakai sekali. Nomor harus berakhir 5 dan lebih dekat ke 1.000 daripada 2.000. Nomor terbesar yang memenuhi semua syarat ...',max(n for n in vals if abs(n-1000)<abs(n-2000)),[1325,2135,1235],'Agar lebih dekat ke 1.000 daripada 2.000, nomor harus di bawah 1.500. Ribuan harus 1. Dengan satuan 5, dua susunan tengah 23 dan 32 memberi 1.235 dan 1.325. Terbesar 1.325.')
# Correct distractors must exclude the computed answer 1.325.
items[-1]['wrong']=['1235','2135','3125']
v=len([n for n in range(1000,10000) if n//1000==2 and n%10==n//100%10 and n//10%10==0]);assert v==10
add('Kode berbentuk 2.□0□ dengan kedua kotak berisi angka yang sama. Digit nol boleh dipakai di kotak. Ada berapa kode berbeda yang dapat dibentuk?',v,[9,8,20],'Angka pada kedua kotak dapat dipilih dari 0 sampai 9. Setiap pilihan menghasilkan tepat satu kode, dari 2.000 sampai 2.909; ada sepuluh kode.')
v=len([n for n in range(4980,5021) if n%2==1]);assert v==20
add('Nomor peserta dari 4.980 sampai 5.020 ditulis lengkap, termasuk kedua batas. Nomor genap dipindahkan ke daftar lain. Berapa nomor yang tetap ada?',v,[19,21,40],'Yang tersisa adalah nomor ganjil 4.981, 4.983, ..., 5.019. Terdapat 20 pasangan berurutan genap-ganjil sebelum nomor terakhir 5.020, sehingga ada 20 nomor ganjil.')
v=unique([n for n in range(1000,10000) if n%100==27 and n//1000==n//100%10+2 and n//1000+n//100%10==10]);assert v==6427
add('Dua angka terakhir nomor loker ialah 27. Jumlah angka ribuan dan ratusan 10, sedangkan ribuan dua lebih besar. Berapa nomor lokernya?',v,[4627,5527,7327],'Dua digit depan berjumlah 10 dan berselisih 2: 6 dan 4. Karena ribuan lebih besar, urutannya 64, sehingga nomornya 6.427.')
v=len([n for n in range(1000,10000) if n<6000 and set(str(n))<=set('08')]);assert v==0
# A four-digit number using only 0 and 8 cannot be below 6.000; repair the impossible task.
add('Sebuah mesin hanya dapat mencetak digit 0 dan 8. Kode harus empat angka, tidak diawali nol, dan kurang dari 6.000. Berapa kode yang dapat dicetak?',v,[4,8,16],'Empat angka tanpa nol di depan mengharuskan ribuan 8. Setiap nomor demikian minimal 8.000, sehingga tidak ada yang kurang dari 6.000.')
v=unique([n for n in range(1000,10000) if n//1000==7 and n//10%10==0 and n//100%10+n%10==8 and n-int(str(n)[0]+str(n)[3]+str(n)[2]+str(n)[1])==396]);assert v==7602
add('Nomor 7.□0□ memiliki dua kotak berjumlah 8. Setelah angka ratusan dan satuan bertukar, nomor berkurang 396. Nomor semula ...',v,[7206,7503,7305],'Pertukaran ratusan dan satuan mengubah selisih sebesar 99 kali selisih kedua digit. Karena 396 = 4 × 99, kedua digit berselisih 4. Dengan jumlah 8, digitnya 6 dan 2. Nomor semula 7.602.')
v=len([n for n in numbers('0357') if 3000<n<6000 and n%10==0]);assert v==4
add('Kartu 0, 3, 5, 7 masing-masing dipakai sekali. Nomor harus lebih dari 3.000, kurang dari 6.000, dan satuannya nol. Berapa susunan yang memenuhi?',v,[2,6,8],'Satuan 0. Ribuan boleh 3 atau 5; masing-masing menyisakan dua urutan kartu tengah. Nomornya 3.570, 3.750, 5.370, 5.730; ada empat.')
v=min(n for n in range(1000,10000) if rounded(n,100)==4200 and n%10==7);assert v==4157
add('Nomor diakhiri 7 dan dibulatkan ke ratusan menjadi 4.200. Nomor terkecil yang mungkin berapa? Gunakan aturan tengah naik.',v,[4147,4207,4247],'Rentang pembulatan adalah 4.150–4.249. Nomor pertama dalam rentang itu yang berakhir 7 ialah 4.157.')
v=unique([n for n in range(1000,10000) if rounded(n,1000)==9000 and n%1000==999]);assert v==8999
add('Tiga digit terakhir nomor adalah 999. Setelah dibulatkan ke ribuan dengan aturan tengah naik, nilainya 9.000. Nomor semula ...',v,[9999,9009,7999],'Nomor berakhir 999 selalu dibulatkan ke ribuan berikutnya. Agar hasilnya 9.000, ribuan semula 8; nomornya 8.999.')
vals=[n for n in range(3000,4000) if all(int(c)%2==1 for c in str(n)) and str(n)==str(n)[::-1]];v=len(vals);assert v==5
add('Nomor empat angka diawali 3, semua digitnya ganjil, dan dibaca sama dari kedua arah. Berapa nomor yang mungkin jika digit boleh berulang?',v,[4,10,25],'Bentuknya 3aa3. Angka a boleh salah satu dari 1, 3, 5, 7, 9. Lima pilihan memberi lima nomor.')
v=unique([n for n in range(1000,10000) if n//1000==2 and n%10==8 and n//100%10==n//10%10+1 and sum(map(int,str(n)))==19]);assert v==2548
add('Seorang petugas lupa dua digit tengah nomor 2.□□8. Digit ratusan satu lebih besar daripada puluhan dan jumlah semua digit 19. Nomornya ...',v,[2458,2638,2368],'Dua digit tengah berjumlah 9. Jika ratusan satu lebih besar, pasangan yang tepat 5 dan 4. Nomornya 2.548.')
v=min(abs(n-5000) for n in numbers('0469'));assert v==40
add('Empat kartu 0, 4, 6, 9 dipakai sekali untuk membuat nomor yang jaraknya ke 5.000 sekecil mungkin. Berapa jarak terkecil itu?',v,[340,690,904],'Nomor di bawah 5.000 harus diawali 4; yang terdekat ialah yang terbesar, 4.960, berjarak 40. Nomor di atas 5.000 paling kecil ialah 6.049, berjarak 1.049. Jadi jarak terkecil 40.')
# Independent extremum reasoning corrects the numerical assertion/options below before serialization.
v=sum(map(int,str(4*1000+17*100+23*10+15)));assert v==23
add('Tersedia 4 kartu ribuan, 17 kartu ratusan, 23 kartu puluhan, dan 15 kartu satuan. Setiap sepuluh kartu sejenis ditukar menjadi satu kartu setingkat lebih tinggi sampai tidak dapat ditukar lagi. Berapa jumlah seluruh kartu akhirnya?',v,[19,24,59],'Nilai keseluruhan 5.945. Setelah semua penukaran, ada 5 kartu ribuan, 9 ratusan, 4 puluhan, 5 satuan. Jumlah kartu 5 + 9 + 4 + 5 = 23.')
v=sum(map(int,str(2995+11-1)));assert v==8
add('Sebelas nomor berurutan ditulis mulai dari 2.995, termasuk nomor awal. Berapa jumlah digit pada nomor terakhir?',v,[7,9,10],'Nomor terakhir 10 langkah setelah 2.995, yaitu 3.005. Jumlah digitnya 3 + 0 + 0 + 5 = 8.')
v=unique([n for n in range(2000,3000) if n%100==75 and n-275==2700]);assert v==2975
add('Nomor empat angka dimulai dengan 2 dan berakhir dengan 75. Saat digit ratusannya tidak tercetak, terbaca 275. Selisih nomor asli dan hasil cetakan 2.700. Nomor aslinya ...',v,[2075,2875,2675],'Nomor asli = 275 + 2.700 = 2.975. Jika digit ratusan 9 dihilangkan dari 2.975, tersisa 275, sesuai petunjuk.')
# Second semantic reading: clarify wording and strengthen direct hard drafts.
items[11]['prompt']='Rafa mengatakan angka 8 pada 8.216 bernilai 800. Berapa nilai yang benar?'
items[12]['prompt']='Lambang untuk tujuh ribu dua ratus lima puluh adalah ...'
items[31]['prompt']='Sebuah kumpulan bernilai 6.240 akan dinyatakan dalam ratusan dan puluhan. Bentuk yang senilai adalah ...'
items[57]['prompt']='Ada 3 kartu ribuan dan 8 kartu ratusan. Jika semuanya digabung, hasilnya ...'
items[75]['prompt']='Kartu 0, 2, 4, 7 masing-masing digunakan sekali untuk membentuk bilangan ganjil empat angka. Ada berapa bilangan yang dapat dibuat?'
items[78].update(prompt='Bilangan empat angka lebih dari 6.500 mempunyai jumlah digit 16, dan semua digitnya berbeda. Berapa nilai terkecil yang mungkin?',answer='6514',wrong=['6505','6515','6523'],explanation='Ribuan terkecil 6 dan ratusan terkecil 5. Jika puluhan 0, satuan harus 5 tetapi mengulang angka. Dengan puluhan 1, satuannya 4; diperoleh 6.514 dengan semua digit berbeda.')
assert min(n for n in range(6501,10000) if sum(map(int,str(n)))==16 and len(set(str(n)))==4)==6514
items[86].update(prompt='Kode 2.□0□ memakai dua digit berbeda pada kotak. Keduanya genap dan kotak kanan dua lebih besar daripada kotak kiri. Berapa kode yang mungkin?',answer='4',wrong=['3','5','8'],explanation='Pasangan digit kotak kiri dan kanan ialah 0–2, 2–4, 4–6, atau 6–8. Semuanya genap dan berselisih dua, jadi ada empat kode.')
assert len([n for n in range(2000,3000) if n//10%10==0 and n%10==n//100%10+2 and n%2==0 and n//100%10%2==0])==4
items[98].update(prompt='Semua nomor dari 2.995 sampai 3.005 ditulis lengkap, termasuk kedua batas. Berapa kali digit 0 tercetak?',answer='13',wrong=['12','14','15'],explanation='Nomor 2.995–2.999 tidak memiliki nol. Pada 3.000 ada tiga nol, lalu setiap nomor 3.001–3.005 memiliki dua nol. Total 3 + 5 × 2 = 13.')
assert sum(str(n).count('0') for n in range(2995,3006))==13
# Third reading and peer review corrections.
items[10]['prompt']='Dari 6.070, satu lompatan seratus ke kanan pada garis bilangan menghasilkan ...'
items[14]['prompt']='Papan nomor hanya menyediakan empat tempat digit. Berapa nilai terbesar yang dapat ditampilkan jika setiap tempat boleh berisi angka 0 sampai 9?'
items[57].update(prompt='Tersedia 3 kartu ribuan dan 18 kartu ratusan. Kartu ratusan ditukar agar kartu ribuan sebanyak mungkin. Berapa kartu ratusan yang tersisa?',answer='8',wrong=['18','48','4'],explanation='Sepuluh dari 18 kartu ratusan ditukar menjadi satu kartu ribuan. Hasilnya 4 kartu ribuan dan 8 kartu ratusan; nilai total tetap 4.800.')
reports=[(8400,9000),(8500,8000),(8500,9000),(9000,9000)]
impossible=sum(not any(rounded(n,100)==a and rounded(n,1000)==b for n in range(10001)) for a,b in reports)
assert impossible==1
items[93].update(prompt='Empat catatan memuat hasil pembulatan nomor yang sama ke ratusan lalu ke ribuan: (1) 8.400 dan 9.000; (2) 8.500 dan 8.000; (3) 8.500 dan 9.000; (4) 9.000 dan 9.000. Dengan aturan tengah naik, berapa catatan yang tidak mungkin benar?',answer='1',wrong=['0','2','3'],explanation='Catatan pertama mustahil: rentang 8.350–8.449 semuanya menjadi 8.000 jika dibulatkan ke ribuan. Tiga lainnya mungkin, misalnya masing-masing memakai 8.450, 8.500, dan 9.000. Jadi hanya satu catatan yang mustahil.')
for r in items:
 def fmt(x):return format(int(x),',').replace(',','.') if str(x).isdigit() and int(x)>=1000 else str(x)
 r['answer']=fmt(r['answer']);r['wrong']=[fmt(x) for x in r['wrong']]
assert collections.Counter(x['level'] for x in items)=={'mudah':30,'sedang':30,'sulit':40}
assert len(set(' '.join(x['prompt'].casefold().split()) for x in items))==100
for i,r in enumerate(items,1):
 assert len(set([r['answer']]+r['wrong']))==4,(i,r)
 assert len(r['explanation'])>30
OUT.mkdir(parents=True,exist_ok=True)
with (OUT/'impor.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan'])
 positions=list(range(4))*25;random.Random(301001).shuffle(positions)
 for i,r in enumerate(items):
  wrong=r['wrong'][:];random.Random(300100+i).shuffle(wrong);options=wrong[:];options.insert(positions[i],r['answer'])
  w.writerow(['matematika','sd_3','advanced' if r['level']=='sulit' else 'basic',r['prompt'],*options,'ABCD'[positions[i]],r['explanation'],'',r['level']])
digest=hashlib.sha256((OUT/'impor.csv').read_bytes()).hexdigest()
with (OUT/'soal-dan-pembahasan.md').open('w') as f:
 f.write('# Bilangan cacah sampai 10.000 — Kelas 3, Semester 1\n\n')
 for i,r in enumerate(items,1):
  f.write(f"{i}. **{r['level'].capitalize()} — {r['prompt']}**\n\n   Jawaban: {r['answer']}.\n\n   Pembahasan: {r['explanation']}\n\n")
(OUT/'audit.json').write_text(json.dumps({'jumlah':100,'distribusi':dict(collections.Counter(x['level'] for x in items)),'sha256_csv':digest,'status':'menunggu_kurasi_final'},ensure_ascii=False,indent=2)+'\n')
print('written',len(items),digest)
