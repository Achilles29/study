# Pemrograman berbasis data — kelas 9 SMP

Bacaan bersama ditampilkan sekali untuk pertanyaan di bawahnya. Di CSV dan aplikasi, setiap soal tetap menyertakan bacaan lengkap.

---

**Bacaan 1**

Pseudocode mengolah daftar stok D=[3,0,−1,5,2]. Atur total=0 dan banyak=0. Baca tiap x dari kiri ke kanan. Jika x minimal 0, tambahkan x ke total dan tambahkan 1 ke banyak. Jika x negatif, lewati tanpa perubahan. Nilai negatif adalah penanda catatan tidak sah, sedangkan nol merupakan stok sah.

## 1. Mudah

Nilai yang dinyatakan sebagai catatan tidak sah ialah ...

- **A.** 3
- **B.** −1
- **C.** 0
- **D.** 2

**Kunci: B.** Aturan menyatakan nilai negatif tidak sah; dalam daftar ini hanya minus satu yang negatif.

## 2. Mudah

Fungsi variabel banyak pada alur itu ialah ...

- **A.** Menyimpan nilai stok terbesar
- **B.** Menghitung catatan stok yang sah
- **C.** Menghitung semua angka negatif saja
- **D.** Mengurutkan daftar stok

**Kunci: B.** banyak ditambah satu pada setiap nilai yang memenuhi syarat minimal nol, sehingga menghitung catatan sah.

## 3. Mudah

Bagaimana nol diperlakukan?

- **A.** Dihitung sebagai catatan sah dengan kontribusi nol pada total
- **B.** Diubah menjadi satu unit stok
- **C.** Menghentikan seluruh pengolahan
- **D.** Dibuang sebagai data hilang

**Kunci: A.** Syarat minimal nol mencakup nol; total tidak bertambah nilainya tetapi banyak tetap bertambah satu.

## 4. Sedang

Nilai akhir total ialah ...

- **A.** 11
- **B.** 9
- **C.** 15
- **D.** 10

**Kunci: D.** Nilai sah tiga, nol, lima, dan dua dijumlahkan menjadi sepuluh; minus satu dilewati.

## 5. Sedang

Nilai akhir banyak ialah ...

- **A.** 4
- **B.** 10
- **C.** 3
- **D.** 5

**Kunci: A.** Empat catatan sah meliputi nol. Penghitungan catatan berbeda dari jumlah unit stok.

## 6. Sedang

Rata-rata stok pada catatan sah, total/banyak, ialah ...

- **A.** 2
- **B.** 2,5
- **C.** 5
- **D.** 3

**Kunci: B.** Total sepuluh dibagi empat catatan sah menghasilkan dua koma lima.

## 7. Sulit

Pengembang mengganti syarat menjadi x lebih dari 0. Bagaimana pasangan total dan banyak pada data itu berubah?

- **A.** Total tetap 10, banyak menjadi 3
- **B.** Total menjadi 9, banyak tetap 4
- **C.** Total tetap 10, banyak tetap 4
- **D.** Total menjadi 11, banyak menjadi 5

**Kunci: A.** Nol tidak menambah total sehingga jumlah tetap sepuluh, tetapi penghapusan nol mengurangi banyak catatan sah yang dihitung menjadi tiga.

## 8. Sulit

Data diganti menjadi [−2,−1]. Langkah tambahan yang diperlukan sebelum menghitung rata-rata ialah ...

- **A.** Periksa apakah banyak nol dan kembalikan status tidak ada data sah
- **B.** Bagi total dengan nol lalu sebut hasilnya nol
- **C.** Tetapkan banyak selalu sama dengan panjang daftar
- **D.** Ubah setiap negatif menjadi stok positif tanpa aturan

**Kunci: A.** Tidak ada catatan lolos sehingga total dan banyak nol. Kasus tidak ada penyebut harus ditangani secara eksplisit.

## 9. Sulit

Tim membagi D menjadi dua bagian dan menyimpan pasangan total,banyak setiap bagian. Cara menggabungkan yang mempertahankan rata-rata ialah ...

- **A.** Jumlahkan total kedua bagian dan banyak kedua bagian, lalu bagi jika banyak gabungan tidak nol
- **B.** Jumlahkan total tetapi pertahankan banyak salah satu bagian
- **C.** Rata-ratakan dua rata-rata bagian tanpa bobot pada semua pembagian
- **D.** Pilih hanya bagian dengan total terbesar

**Kunci: A.** Pasangan jumlah dan hitungan dapat digabung secara aditif. Rata-rata bagian tanpa bobot belum tentu sesuai ketika ukurannya berbeda.

## 10. Sulit

Daftar stok boleh berubah selama proses dan elemen baru masuk ke bagian yang sedang dibaca. Mengapa rancangan awal perlu penjelasan tambahan?

- **A.** Belum jelas apakah hasil harus mewakili potret awal atau juga memasukkan perubahan selama pengolahan
- **B.** Nilai negatif otomatis menjadi sah
- **C.** Semua daftar yang berubah pasti terurut
- **D.** Rata-rata tidak memerlukan batas data

**Kunci: A.** Cakupan pembacaan merupakan bagian definisi. Data yang bergerak dapat membuat hasil berbeda jika waktu dan aturan penyertaannya tidak ditetapkan.

---

**Bacaan 2**

Transaksi disimpan sebagai pasangan (ID, nilai): (A,4), (B,3), (A,4), (C,2), (B,5). Satu ID seharusnya mewakili satu transaksi. Program sementara memakai aturan “kemunculan pertama menang”: mulai hasil kosong dan ID_terlihat kosong; baca dari kiri, tambahkan pasangan hanya jika ID belum terlihat, lalu tandai ID itu. Nilai berbeda untuk ID sama harus dilaporkan sebagai konflik, bukan diam-diam dianggap transaksi baru.

## 11. Mudah

Atribut yang dipakai untuk menentukan transaksi yang sama ialah ...

- **A.** Jumlah huruf pada judul
- **B.** Nilai saja
- **C.** ID
- **D.** Posisi baris saja

**Kunci: C.** Kontrak menetapkan satu ID untuk satu transaksi, sehingga pemeriksaan pengulangan berdasarkan ID.

## 12. Mudah

ID yang muncul lebih dari sekali ialah ...

- **A.** A dan C
- **B.** Hanya C
- **C.** A dan B
- **D.** B dan C

**Kunci: C.** A ada pada baris pertama dan ketiga, sedangkan B pada baris kedua dan kelima.

## 13. Mudah

Kemunculan A kedua memiliki nilai ...

- **A.** 3
- **B.** 5
- **C.** 4
- **D.** 2

**Kunci: C.** Pasangan ketiga adalah A dengan nilai empat, sama seperti kemunculan pertama A.

## 14. Sedang

Hasil aturan kemunculan pertama ialah ...

- **A.** [(A,4),(B,3),(C,2)]
- **B.** [(A,4),(B,3),(A,4),(C,2),(B,5)]
- **C.** [(A,4),(B,5),(C,2)]
- **D.** [(A,8),(B,8),(C,2)]

**Kunci: A.** Program mempertahankan pertama kali A, B, dan C muncul, lalu melewati kemunculan ID yang sudah dilihat.

## 15. Sedang

Total nilai pada hasil sementara itu ialah ...

- **A.** 14
- **B.** 9
- **C.** 18
- **D.** 11

**Kunci: B.** Hasil pertama memuat empat, tiga, dan dua sehingga total sembilan; konflik B tetap perlu ditangani terpisah.

## 16. Sedang

Konflik nilai terdapat pada ID ...

- **A.** B
- **B.** A
- **C.** C
- **D.** Tidak ada

**Kunci: A.** B memiliki nilai tiga dan lima, sementara pengulangan A tetap bernilai empat.

## 17. Sulit

Mengapa hanya mencatat himpunan ID belum cukup untuk mendeteksi konflik nilai?

- **A.** Himpunan ID otomatis memuat seluruh nilai
- **B.** Konflik dapat diketahui hanya dari banyak huruf ID
- **C.** Program juga perlu menyimpan atau membandingkan nilai sebelumnya untuk ID tersebut
- **D.** Setiap ID berulang pasti memiliki nilai sama

**Kunci: C.** Informasi keanggotaan menunjukkan pengulangan, tetapi tidak membedakan pengulangan identik dari nilai yang bertentangan.

## 18. Sulit

Aturan diganti menjadi “kemunculan terakhir menang” tanpa mengurutkan ulang ID pertama. Hasil nilai A,B,C menjadi ...

- **A.** 4, 5, 5
- **B.** 8, 8, 2
- **C.** 4, 3, 2
- **D.** 4, 5, 2

**Kunci: D.** A terakhir tetap empat, B terakhir lima, dan C dua. Mengganti nilai berbeda dari menjumlahkan seluruh pengulangan.

## 19. Sulit

Menghapus duplikat berdasarkan pasangan lengkap, bukan ID, akan menyisakan ...

- **A.** Empat pasangan dan konflik B masih ada
- **B.** Lima pasangan tanpa perubahan
- **C.** Tiga pasangan tanpa konflik
- **D.** Dua pasangan saja

**Kunci: A.** Pasangan A,4 yang identik dihitung sekali, tetapi B,3 dan B,5 berbeda sebagai pasangan sehingga keduanya masih tersisa.

## 20. Sulit

Apa tindakan paling tepat sebelum hasil konflik digunakan untuk pembayaran?

- **A.** Bayar kedua nilai sebagai dua transaksi baru
- **B.** Ubah semua nilai konflik menjadi nol diam-diam
- **C.** Tandai konflik dan periksa sumber yang berwenang sesuai aturan penyelesaian, jangan menebak nilai final
- **D.** Selalu pilih nilai terbesar tanpa kewenangan

**Kunci: C.** Aturan sementara bukan pembuktian nilai yang benar. Konflik yang memengaruhi tindakan nyata perlu penyelesaian berdasar sumber dan kontrak.

---

**Bacaan 3**

Data jumlah pengunjung per jam adalah D=[2,5,1,4,3]. Program membuat jumlah dua jam berurutan: untuk i dari 1 sampai 4, masukkan D[i]+D[i+1] ke hasil. Penomoran elemen mulai 1. Tidak ada penggabungan jam pertama dengan jam terakhir.


![Ilustrasi data](gambar/jendela-dua-data.png)



## 21. Mudah

Banyak nilai data awal ialah ...

- **A.** 15
- **B.** 2
- **C.** 4
- **D.** 5

**Kunci: D.** Daftar awal memuat lima catatan jam, bukan empat hasil jendela yang akan dibentuk.

## 22. Mudah

Dua elemen yang dipakai pada i=1 ialah ...

- **A.** 5 dan 1
- **B.** 4 dan 3
- **C.** 2 dan 3
- **D.** 2 dan 5

**Kunci: D.** Penomoran mulai satu, sehingga D[1] bernilai dua dan D[2] lima.

## 23. Mudah

Apa makna satu hasil pada program itu?

- **A.** Nilai terbesar seluruh daftar
- **B.** Jumlah orang unik seluruh bulan
- **C.** Selisih semua jam terhadap rata-rata
- **D.** Jumlah pengunjung dalam sepasang jam berurutan

**Kunci: D.** Setiap langkah menjumlahkan dua catatan yang bersebelahan, bukan menentukan identitas pengunjung.

## 24. Sedang

Daftar hasil lengkap ialah ...

- **A.** [7,5,7]
- **B.** [7,6,5,7,5]
- **C.** [2,7,8,12,15]
- **D.** [7,6,5,7]

**Kunci: D.** Dua tambah lima tujuh, lima tambah satu enam, satu tambah empat lima, dan empat tambah tiga tujuh.

## 25. Sedang

Banyak jendela dua elemen pada lima data ialah ...

- **A.** 4
- **B.** 5
- **C.** 10
- **D.** 2

**Kunci: A.** Jendela sah dimulai pada posisi satu hingga empat agar elemen berikutnya masih berada di dalam daftar.

## 26. Sedang

Jendela bernilai paling kecil memakai jam pada posisi ...

- **A.** 4 dan 5
- **B.** 1 dan 2
- **C.** 2 dan 3
- **D.** 3 dan 4

**Kunci: D.** Jumlah pada posisi tiga dan empat adalah satu tambah empat sama dengan lima, lebih kecil dari hasil lainnya.

## 27. Sulit

Jika pengulangan keliru dilanjutkan sampai i=5, apa masalahnya?

- **A.** Program mencoba membaca D[6] yang tidak ada
- **B.** Hasil kelima pasti nol
- **C.** Semua hasil sebelumnya menjadi negatif
- **D.** Program otomatis mengulang jam pertama sesuai kontrak

**Kunci: A.** Batas pengulangan harus mempertimbangkan indeks i+1. Tidak ada aturan kembali ke awal pada stimulus.

## 28. Sulit

Mengapa jumlah semua hasil jendela, yaitu 25, lebih besar daripada jumlah data awal 15?

- **A.** Program pasti menjumlahkan nilai tidak sah
- **B.** Jumlah data awal sebenarnya 25
- **C.** Setiap elemen selalu dihitung tepat sekali
- **D.** Tiga elemen bagian tengah masuk ke dua jendela masing-masing

**Kunci: D.** Nilai lima, satu, dan empat masing-masing muncul dua kali, sedangkan dua nilai ujung hanya sekali; jendela saling tumpang tindih.

## 29. Sulit

Jika data pertama berubah dari 2 menjadi 8 sementara lainnya tetap, hasil mana yang berubah?

- **A.** Semua empat hasil bertambah enam
- **B.** Hanya hasil terakhir menjadi 13
- **C.** Hanya hasil jendela pertama, dari 7 menjadi 13
- **D.** Tidak ada karena program mengabaikan ujung

**Kunci: C.** Elemen pertama hanya menjadi anggota jendela posisi satu–dua. Nilai ujung tidak muncul dalam jendela lainnya.

## 30. Sulit

Untuk daftar sepanjang n minimal 2, cara memperbarui jumlah jendela saat bergeser satu posisi ialah ...

- **A.** Selalu salin hasil pertama untuk semua posisi
- **B.** Kurangi kedua elemen lama lalu pertahankan nol
- **C.** Kurangi elemen yang keluar lalu tambahkan elemen baru yang masuk
- **D.** Tambahkan seluruh data lagi tanpa mengurangi apa pun

**Kunci: C.** Dua jendela bertetangga berbagi satu elemen. Pembaruan menjaga elemen bersama dan menukar elemen yang keluar dengan yang masuk.

---

**Bacaan 4**

Sebuah penghitung menampilkan jumlah kunjungan kumulatif setelah setiap jam. Data kunjungan per jam [3,0,4,2]. Program memulai total=0, lalu untuk tiap x menambah x ke total dan menambahkan total ke daftar hasil. Nilai per jam merupakan jumlah kunjungan, bukan individu unik lintas jam.

## 31. Mudah

Nilai awal total ialah ...

- **A.** 0
- **B.** 4
- **C.** 3
- **D.** 1

**Kunci: A.** Inisialisasi total nol dinyatakan sebelum elemen pertama dibaca.

## 32. Mudah

Nilai data pada jam kedua ialah ...

- **A.** 4
- **B.** 2
- **C.** 3
- **D.** 0

**Kunci: D.** Elemen kedua daftar per jam bernilai nol, berarti jam itu tidak menambah kunjungan pada model.

## 33. Mudah

Keluaran program berupa ...

- **A.** Hanya kunjungan jam terakhir
- **B.** Daftar jumlah kumulatif setelah tiap jam
- **C.** Daftar nama semua pengunjung
- **D.** Daftar data yang diurutkan

**Kunci: B.** Program menyimpan total yang terus diperbarui, sehingga setiap keluaran merangkum awalan data sampai jam tersebut.

## 34. Sedang

Daftar hasil yang benar ialah ...

- **A.** [3,4,6,9]
- **B.** [0,3,3,7]
- **C.** [3,3,7,9]
- **D.** [3,0,4,2]

**Kunci: C.** Sesudah tiga kunjungan total tiga; nol mempertahankan tiga; tambah empat menjadi tujuh; tambah dua menjadi sembilan.

## 35. Sedang

Jumlah kunjungan pada dua jam terakhir ialah ...

- **A.** 6
- **B.** 2
- **C.** 4
- **D.** 9

**Kunci: A.** Data jam ketiga dan keempat adalah empat dan dua, sehingga enam. Ini dapat pula dihitung 9−3 dari kumulatif.

## 36. Sedang

Mengapa dua nilai kumulatif awal sama-sama 3?

- **A.** Nilai kedua selalu harus dihapus
- **B.** Program tidak membaca jam kedua
- **C.** Kumulatif wajib selalu naik ketat
- **D.** Jam kedua tidak menambah kunjungan

**Kunci: D.** Tambahan nol membuat total tetap. Tidak berubah bukan berarti catatan jam tersebut hilang.

## 37. Sulit

Jika program menyimpan total sebelum menambahkan x, bukan sesudahnya, hasil menjadi ...

- **A.** [3,3,7,9]
- **B.** [0,3,3,7]
- **C.** [3,0,4,2]
- **D.** [0,0,4,6]

**Kunci: B.** Urutan operasi berubah: simpan keadaan sebelum masing-masing data, yaitu nol, tiga, tiga, tujuh; total akhir sembilan belum masuk hasil.

## 38. Sulit

Program ingin memperoleh kunjungan jam keempat hanya dari daftar kumulatif yang benar. Operasi yang tepat ialah ...

- **A.** Nilai keempat dibagi empat
- **B.** Nilai keempat ditambah nilai ketiga
- **C.** Nilai ketiga dikurangi nilai pertama
- **D.** Nilai keempat dikurangi nilai ketiga, yaitu 9−7

**Kunci: D.** Selisih dua kumulatif berturut-turut menghilangkan kontribusi jam sebelumnya, menyisakan tambahan pada jam terakhir.

## 39. Sulit

Kumulatif turun pada data kunjungan tak negatif setelah impor. Apa yang patut ditelusuri?

- **A.** Anggapan penurunan selalu benar tanpa pemeriksaan
- **B.** Kesalahan urutan, reset penghitung, koreksi data, atau proses impor sesuai konteks
- **C.** Kesimpulan bahwa semua kunjungan pasti negatif
- **D.** Warna grafik sebagai satu-satunya penentu

**Kunci: B.** Pada definisi penjumlahan tak negatif tanpa reset, kumulatif tidak turun. Penurunan menandakan asumsi atau proses perlu diperiksa, bukan langsung ditebak penyebabnya.

## 40. Sulit

Mengapa total akhir 9 tidak menjamin sembilan orang berbeda datang?

- **A.** Orang yang sama dapat melakukan kunjungan pada beberapa jam
- **B.** Satu jam hanya boleh memiliki satu orang
- **C.** Penjumlahan selalu salah
- **D.** Kumulatif tidak dapat dihitung

**Kunci: A.** Program menghitung kunjungan. Identitas unik lintas jam merupakan kebutuhan data dan algoritma yang berbeda.

---

**Bacaan 5**

Tabel pesanan [(P1,B1,2),(P2,B2,1),(P3,B1,3)] berisi ID pesanan, kode barang, jumlah. Tabel harga B1=4 dan B2=7, dengan satu harga per kode. Program memulai total=0; untuk setiap pesanan, cari harga kodenya lalu tambahkan jumlah×harga ke total. Tidak ada pajak atau potongan.

## 41. Mudah

Atribut yang menghubungkan pesanan ke tabel harga ialah ...

- **A.** ID pesanan
- **B.** Kode barang
- **C.** Posisi dalam daftar
- **D.** Jumlah barang

**Kunci: B.** Harga didefinisikan untuk kode B1 atau B2; ID pesanan mengidentifikasi transaksi, bukan jenis barang.

## 42. Mudah

Jumlah barang pada P1 ialah ...

- **A.** 4
- **B.** 2
- **C.** 3
- **D.** 1

**Kunci: B.** Pesanan pertama berisi jumlah dua untuk barang B1.

## 43. Mudah

Harga satu unit B2 ialah ...

- **A.** 7
- **B.** 1
- **C.** 2
- **D.** 4

**Kunci: A.** Tabel harga menetapkan B2 bernilai tujuh per unit pada model ini.

## 44. Sedang

Nilai pesanan P1 ialah ...

- **A.** 4
- **B.** 2
- **C.** 8
- **D.** 6

**Kunci: C.** Dua unit B1 dengan harga empat menghasilkan delapan satuan biaya.

## 45. Sedang

Nilai total ketiga pesanan ialah ...

- **A.** 34
- **B.** 19
- **C.** 15
- **D.** 27

**Kunci: D.** P1 bernilai delapan, P2 tujuh, dan P3 dua belas; total dua puluh tujuh.

## 46. Sedang

Jumlah unit B1 dari semua pesanan ialah ...

- **A.** 6
- **B.** 5
- **C.** 2
- **D.** 3

**Kunci: B.** B1 dipesan dua unit pada P1 dan tiga unit pada P3, sehingga lima unit.

## 47. Sulit

Harga B1 berubah menjadi 5 sebelum laporan dihitung ulang, B2 tetap 7. Dengan aturan memakai tabel harga saat penghitungan, total baru ialah ...

- **A.** 35
- **B.** 32
- **C.** 30
- **D.** 28

**Kunci: B.** B1 berjumlah lima unit sehingga naik lima satuan biaya. Total baru lima kali lima ditambah tujuh, yaitu tiga puluh dua.

## 48. Sulit

Jika kebutuhan sebenarnya laporan harga saat transaksi terjadi, rancangan awal belum cukup karena ...

- **A.** Tabel harga kini tidak menyimpan harga historis tiap transaksi
- **B.** ID pesanan harus sama dengan kode barang
- **C.** Jumlah barang tidak pernah boleh dicatat
- **D.** Semua harga lama otomatis dapat ditebak

**Kunci: A.** Menghitung ulang dengan harga terkini dapat mengubah makna laporan historis. Perlu menyimpan harga transaksi atau riwayat yang dapat ditelusuri.

## 49. Sulit

Tabel harga ternyata memiliki dua baris B1 yang berbeda. Respons program yang lebih tepat ialah ...

- **A.** Menganggap dua baris berarti dua pesanan baru
- **B.** Menjumlahkan kedua harga untuk setiap unit tanpa aturan
- **C.** Mendeteksi pelanggaran keunikan dan menangani konflik sebelum menghitung total final
- **D.** Memilih harga acak tanpa catatan

**Kunci: C.** Kontrak menjanjikan satu harga per kode. Konflik pada referensi tidak boleh diterjemahkan diam-diam menjadi perhitungan yang berbeda.

## 50. Sulit

Pesanan baru memakai kode B3 yang tidak ada pada tabel. Mengapa harga nol tidak boleh dipakai diam-diam?

- **A.** Nol tidak boleh menjadi harga pada program apa pun
- **B.** Kode tak dikenal berbeda dari barang sah yang memang gratis
- **C.** Tidak ada harga berarti tidak ada pesanan
- **D.** Semua barang tidak dikenal pasti gratis

**Kunci: B.** Status tidak ditemukan memerlukan penanganan tersendiri; substitusi nol dapat menghasilkan total seolah sah tetapi salah makna.

---

**Bacaan 6**

Program mencari pembacaan sensor pertama yang mencapai ambang 8. Data [3,7,8,10,6] dibaca dari kiri. Penomoran posisi mulai 1. Awalnya hasil=0. Saat menemukan x minimal 8, simpan nomor posisinya lalu berhenti. Hasil nol berarti tidak ditemukan.

## 51. Mudah

Ambang yang dipakai ialah ...

- **A.** 10
- **B.** 3
- **C.** 6
- **D.** 8

**Kunci: D.** Delapan adalah batas minimal yang disebut dalam syarat pencarian.

## 52. Mudah

Apa makna hasil nol?

- **A.** Semua posisi mulai nol
- **B.** Sensor pasti rusak
- **C.** Pembacaan pertama pasti bernilai nol
- **D.** Tidak ditemukan pembacaan yang memenuhi syarat

**Kunci: D.** Nol merupakan penanda tidak ditemukan pada kontrak yang memakai posisi sah mulai satu.

## 53. Mudah

Arah pembacaan data ialah ...

- **A.** Dari kanan ke kiri
- **B.** Secara acak setiap kali
- **C.** Dari kiri ke kanan
- **D.** Dari nilai terbesar ke terkecil

**Kunci: C.** Program mencari kejadian pertama menurut urutan data yang diberikan, bukan berdasarkan pengurutan nilai.

## 54. Sedang

Nilai hasil pada data tersebut ialah ...

- **A.** 2
- **B.** 8
- **C.** 3
- **D.** 4

**Kunci: C.** Posisi satu bernilai tiga dan dua tujuh belum lolos; posisi tiga bernilai delapan memenuhi minimal delapan.

## 55. Sedang

Banyak elemen yang diperiksa sampai berhenti ialah ...

- **A.** 4
- **B.** 2
- **C.** 3
- **D.** 5

**Kunci: C.** Program berhenti pada elemen ketiga sehingga tiga pembacaan telah diperiksa.

## 56. Sedang

Jika syarat diubah menjadi lebih dari 8, hasil menjadi ...

- **A.** 0
- **B.** 3
- **C.** 4
- **D.** 5

**Kunci: C.** Delapan tidak memenuhi syarat ketat, sedangkan sepuluh pada posisi empat memenuhi.

## 57. Sulit

Perintah berhenti dihapus dan hasil diganti pada setiap kecocokan. Pada syarat awal, hasil akhirnya ialah ...

- **A.** 0
- **B.** 4
- **C.** 5
- **D.** 3

**Kunci: B.** Kecocokan ada di posisi tiga dan empat. Tanpa berhenti, penyimpanan terakhir menimpa posisi tiga menjadi empat.

## 58. Sulit

Apa perbedaan tujuan versi tanpa berhenti tersebut dengan kontrak awal?

- **A.** Menghitung banyak kecocokan
- **B.** Menentukan nilai maksimum seluruh data
- **C.** Menyimpan posisi kecocokan terakhir, bukan pertama
- **D.** Mengurutkan semua pembacaan

**Kunci: C.** Mengganti hasil di setiap kecocokan mempertahankan yang terakhir. Ini bukan hitungan jumlah maupun pencarian maksimum.

## 59. Sulit

Masukan [9,1,10] membedakan versi pertama dan terakhir karena ...

- **A.** Keduanya menghasilkan 3
- **B.** Versi pertama menghasilkan 9 dan terakhir 10
- **C.** Keduanya menghasilkan 1
- **D.** Versi pertama menghasilkan 1 dan versi terakhir 3

**Kunci: D.** Posisi pertama dan ketiga memenuhi ambang. Program mengembalikan posisi, bukan nilai pembacaannya.

## 60. Sulit

Jika laporan memerlukan seluruh waktu kejadian, perubahan yang sesuai ialah ...

- **A.** Simpan setiap posisi yang lolos ke daftar dan lanjutkan hingga akhir
- **B.** Ganti semua pembacaan menjadi ambang delapan
- **C.** Kembalikan nilai nol untuk semua data
- **D.** Simpan satu posisi lalu tetap berhenti pertama kali

**Kunci: A.** Kebutuhan semua kejadian memerlukan pengumpulan seluruh kecocokan, sehingga struktur hasil dan kondisi berhenti harus disesuaikan.

---

**Bacaan 7**

Log kode ruang adalah [A,B,A,C,B,A]. Program membuat tabel hitung kosong. Untuk tiap kode: jika belum ada, isi hitung[kode]=0; kemudian tambahkan 1 ke hitung[kode]. Urutan keluaran tabel tidak menjadi bagian kontrak. Setiap catatan merupakan satu kejadian sah.

## 61. Mudah

Banyak catatan log ialah ...

- **A.** 6
- **B.** 3
- **C.** 4
- **D.** 5

**Kunci: A.** Daftar memiliki enam elemen kejadian, meskipun hanya tiga kode berbeda.

## 62. Mudah

Banyak kode berbeda ialah ...

- **A.** 3
- **B.** 2
- **C.** 6
- **D.** 4

**Kunci: A.** Kode yang muncul ialah A, B, dan C, sehingga terdapat tiga jenis kode.

## 63. Mudah

Nilai awal penghitung untuk kode yang baru pertama ditemukan ialah ...

- **A.** 3
- **B.** 0
- **C.** 1
- **D.** 6

**Kunci: B.** Program mengisi nol terlebih dahulu, lalu menambah satu untuk kejadian yang sedang dibaca.

## 64. Sedang

Hasil akhir untuk A, B, C berturut-turut ialah ...

- **A.** 6, 6, 6
- **B.** 3, 2, 1
- **C.** 2, 2, 2
- **D.** 1, 2, 3

**Kunci: B.** A muncul tiga kali, B dua kali, dan C sekali. Jumlah hitungan sama dengan enam kejadian.

## 65. Sedang

Jumlah seluruh nilai pada tabel hitung ialah ...

- **A.** 6
- **B.** 3
- **C.** 12
- **D.** 4

**Kunci: A.** Setiap kejadian menambah tepat satu nilai hitung, sehingga jumlah akhir sama dengan banyak catatan.

## 66. Sedang

Kode dengan frekuensi terbesar ialah ...

- **A.** C
- **B.** B
- **C.** A
- **D.** Semua sama

**Kunci: C.** Frekuensi A tiga, lebih besar daripada B dua dan C satu.

## 67. Sulit

Pengembang keliru mengisi hitung[kode]=0 pada setiap kejadian, bukan hanya saat kode baru. Hasil akhirnya ialah ...

- **A.** A=0, B=0, C=0
- **B.** A=3, B=2, C=1
- **C.** A=6, B=6, C=6
- **D.** A=1, B=1, C=1

**Kunci: D.** Setiap kemunculan menghapus hitungan terdahulu lalu menambah satu, sehingga semua kode yang ada berakhir bernilai satu.

## 68. Sulit

Log dibagi dua menjadi [A,B,A] dan [C,B,A]. Tabel bagian dihitung terpisah. Cara gabung yang tepat ialah ...

- **A.** Jumlahkan hitungan untuk kode yang sama, anggap kode absen pada satu bagian berkontribusi nol
- **B.** Ganti semua nilai dengan banyak kode unik
- **C.** Pertahankan hanya tabel bagian kedua
- **D.** Kalikan hitungan kedua bagian untuk setiap kode

**Kunci: A.** Frekuensi kejadian bersifat aditif antarbagian yang tidak tumpang tindih, termasuk kode yang hanya muncul pada satu bagian.

## 69. Sulit

Mengapa memilih kode pertama dalam tabel belum menjamin frekuensi terbesar?

- **A.** Seluruh frekuensi pasti sama
- **B.** Urutan keluaran tidak dijanjikan berdasarkan frekuensi sehingga nilainya tetap perlu dibandingkan
- **C.** Tabel hitung tidak boleh dibaca
- **D.** Kode pertama selalu yang paling jarang

**Kunci: B.** Struktur keluaran tidak memiliki kontrak pengurutan; program perlu secara eksplisit memilih nilai maksimum dan mengatur seri bila perlu.

## 70. Sulit

Jika satu orang dapat menghasilkan beberapa catatan ruang A, apakah hitung[A]=3 berarti tiga orang berbeda?

- **A.** Tidak, karena ruang A tidak boleh memiliki pengunjung
- **B.** Ya, satu kode ruang selalu mewakili satu orang
- **C.** Ya, karena jumlahnya bilangan bulat
- **D.** Tidak, program menghitung kejadian tanpa pengenal individu

**Kunci: D.** Makna hitungan mengikuti unit catatan. Individu unik membutuhkan data tambahan dan pengelompokan berdasarkan identitas yang sesuai.

---

**Bacaan 8**

Data peserta ialah [(R,8,3),(S,9,5),(T,9,2),(U,8,1)], berisi kode, skor, dan waktu menit. Program harus mengurutkan skor dari besar ke kecil, lalu waktu dari kecil ke besar jika skor sama; jika keduanya sama, kode alfabetis dari kecil ke besar. Setiap kode unik.

## 71. Mudah

Kriteria utama urutan ialah ...

- **A.** Urutan masukan tidak boleh berubah
- **B.** Skor lebih tinggi lebih dahulu
- **C.** Kode terpanjang lebih dahulu
- **D.** Waktu lebih lama lebih dahulu

**Kunci: B.** Aturan secara eksplisit menempatkan skor menurun sebagai kriteria pertama.

## 72. Mudah

Kriteria kedua dipakai ketika ...

- **A.** Hanya satu peserta ada
- **B.** Semua waktu hilang
- **C.** Kode selalu sama
- **D.** Skor dua peserta sama

**Kunci: D.** Waktu menjadi pemecah seri skor, bukan menggantikan prioritas utama untuk semua peserta.

## 73. Mudah

Peserta berskor 9 ialah ...

- **A.** R dan S
- **B.** T dan U
- **C.** R dan U
- **D.** S dan T

**Kunci: D.** Data mencatat S sembilan dan T sembilan, sedangkan R serta U delapan.

## 74. Sedang

Urutan keluaran yang benar ialah ...

- **A.** T, S, U, R
- **B.** U, T, R, S
- **C.** S, T, R, U
- **D.** R, S, T, U

**Kunci: A.** Kelompok skor sembilan lebih dahulu dan T lebih cepat dari S. Kelompok skor delapan kemudian, U lebih cepat dari R.

## 75. Sedang

Mengapa U tidak ditempatkan pertama meskipun waktunya paling singkat?

- **A.** Kode U tidak termasuk peserta
- **B.** Waktu tidak pernah boleh dicatat
- **C.** Semua skor seharusnya sama
- **D.** Skor merupakan kriteria utama dan U hanya mendapat 8

**Kunci: D.** Pemecah seri waktu hanya bekerja di dalam kelompok skor yang sama, bukan mengalahkan skor lebih tinggi.

## 76. Sedang

Jika T dan S sama-sama memiliki waktu 2, siapa lebih dahulu?

- **A.** Keduanya wajib dihapus
- **B.** R
- **C.** S
- **D.** T

**Kunci: C.** Skor dan waktu S serta T lalu sama, sehingga kriteria kode alfabetis memilih S sebelum T.

## 77. Sulit

Pengembang mengurutkan hanya waktu menaik. Apa urutan yang dihasilkan pada data awal?

- **A.** U, T, R, S
- **B.** R, U, S, T
- **C.** S, R, T, U
- **D.** T, S, U, R

**Kunci: A.** Waktu satu milik U, dua T, tiga R, dan lima S. Hasil ini berbeda dari prioritas skor yang diminta.

## 78. Sulit

Peserta V dengan skor 9 waktu 2 ditambahkan. Urutan kelompok skor 9 menjadi ...

- **A.** S, T, V
- **B.** T, V, S
- **C.** T, S, V
- **D.** V, T, S

**Kunci: B.** T dan V sama skor serta waktu sehingga T mendahului V menurut kode. S tetap di belakang keduanya karena waktunya lima.

## 79. Sulit

Mengapa memakai skor dan waktu saja belum memberi urutan tunggal untuk T dan V?

- **A.** Waktu dua tidak sah
- **B.** Keduanya sama pada dua kriteria itu sehingga memerlukan pemecah seri tambahan
- **C.** Skor sembilan tidak dapat diurutkan
- **D.** Kode unik tidak boleh digunakan dalam aturan

**Kunci: B.** Dua nilai yang setara pada seluruh kriteria yang dipakai belum dapat dibedakan urutannya tanpa aturan tambahan yang relevan.

## 80. Sulit

Jika tujuan sebenarnya memilih semua peserta dengan skor tertinggi, apakah mengambil satu elemen pertama sudah memenuhi?

- **A.** Belum, karena urutan skor pasti salah
- **B.** Sudah, karena waktu menentukan semua yang boleh dipilih
- **C.** Belum, karena beberapa peserta dapat berbagi skor tertinggi
- **D.** Sudah, karena keluaran terurut tidak boleh memiliki seri

**Kunci: C.** Pemeringkatan tunggal dan pemilihan seluruh nilai maksimum merupakan kebutuhan berbeda; hasil terurut masih perlu ditelusuri selama skor tertinggi sama.

---

**Bacaan 9**

Program membaca bilangan bulat dari kiri dan berhenti saat menemukan −1. Penanda −1 tidak dihitung. Angka lain, termasuk negatif selain −1, adalah data sah. Program memulai jumlah=0, lalu menjumlahkan setiap data sebelum penanda. Jika penanda tidak ada, seluruh daftar dibaca. Contoh masukan [4,−2,3,−1,9].

## 81. Mudah

Nilai yang menjadi penanda berhenti ialah ...

- **A.** 9
- **B.** −2
- **C.** −1
- **D.** 0

**Kunci: C.** Hanya minus satu didefinisikan sebagai penanda, bukan semua bilangan negatif.

## 82. Mudah

Apakah −2 pada daftar merupakan data sah?

- **A.** Tidak, karena terletak pada posisi kedua
- **B.** Tidak, karena semua negatif otomatis dilarang
- **C.** Ya, karena hanya −1 menjadi penanda
- **D.** Ya, tetapi harus diubah menjadi 2

**Kunci: C.** Kontrak secara eksplisit membolehkan negatif lain, sehingga minus dua ikut diproses sesuai nilainya.

## 83. Mudah

Apa yang dilakukan terhadap angka 9 pada contoh?

- **A.** Diubah menjadi penanda baru
- **B.** Dipakai mengganti minus dua
- **C.** Tidak dibaca sebagai data karena terletak sesudah penanda
- **D.** Selalu ditambahkan sebelum berhenti

**Kunci: C.** Proses berhenti ketika minus satu ditemukan, sehingga elemen sesudahnya tidak masuk pengolahan normal.

## 84. Sedang

Jumlah yang benar untuk contoh ialah ...

- **A.** 6
- **B.** 14
- **C.** 5
- **D.** 4

**Kunci: C.** Data sebelum penanda adalah empat, minus dua, dan tiga: total lima. Penanda dan sembilan tidak dihitung.

## 85. Sedang

Banyak data sah yang dijumlahkan ialah ...

- **A.** 2
- **B.** 5
- **C.** 4
- **D.** 3

**Kunci: D.** Tiga elemen mendahului penanda dan semuanya sah menurut definisi, termasuk minus dua.

## 86. Sedang

Jika masukan [−1,4,5], jumlah akhir ialah ...

- **A.** 9
- **B.** 8
- **C.** −1
- **D.** 0

**Kunci: D.** Penanda muncul pertama sehingga tidak ada angka yang dijumlahkan dan keadaan awal nol tetap.

## 87. Sulit

Program salah memeriksa “jika x negatif, berhenti”. Hasilnya pada contoh awal ialah ...

- **A.** 0
- **B.** 14
- **C.** 5
- **D.** 4

**Kunci: D.** Program berhenti keliru pada minus dua, sehingga hanya empat yang sudah ditambahkan. Ini berbeda dari penanda khusus minus satu.

## 88. Sulit

Program lain menambah x dahulu baru memeriksa apakah x penanda. Hasilnya pada contoh awal ialah ...

- **A.** 4
- **B.** 5
- **C.** 14
- **D.** −1

**Kunci: A.** Jumlah sebelum penanda lima, lalu minus satu terlanjur ditambahkan menjadi empat sebelum proses berhenti.

## 89. Sulit

Mengapa dua versi salah itu kebetulan sama-sama menghasilkan 4 belum membuktikan sumber kesalahannya sama?

- **A.** Minus dua dan minus satu sama maknanya
- **B.** Semua program berhenti harus salah
- **C.** Hasil sama selalu berarti kode identik
- **D.** Yang satu berhenti terlalu awal pada −2, yang lain memasukkan −1; jejak prosesnya berbeda

**Kunci: D.** Kesamaan satu keluaran tidak menjelaskan alur. Penelusuran dan kasus uji lain diperlukan untuk membedakan kesalahan yang berbeda.

## 90. Sulit

Masukan [2,−1,7] paling langsung membedakan dua kesalahan itu karena ...

- **A.** Versi pertama memberi 1, versi kedua 2
- **B.** Kedua versi memberi 9
- **C.** Versi berhenti pada negatif memberi 2, versi menambah penanda dahulu memberi 1
- **D.** Kedua versi memberi 2

**Kunci: C.** Tanpa negatif sah sebelum penanda, versi pertama kebetulan benar dan berhenti dengan dua. Versi kedua tetap memasukkan minus satu sehingga menjadi satu.

---

**Bacaan 10**

Data pembacaan adalah [(A,3),(B,“hilang”),(C,0),(D,6)], berupa ID dan nilai. Nilai sah adalah bilangan bulat tak negatif; “hilang” menandakan pembacaan tidak tersedia. Program perlu menghasilkan daftar nilai sah berurutan, jumlahnya, serta daftar ID yang gagal. Data sumber tidak boleh diubah.

## 91. Mudah

ID yang pembacaannya tidak tersedia ialah ...

- **A.** D
- **B.** B
- **C.** C
- **D.** A

**Kunci: B.** B memiliki penanda hilang, sedangkan ketiga ID lain memiliki bilangan sah.

## 92. Mudah

Nilai nol pada C ialah ...

- **A.** Data sah
- **B.** Kesalahan yang wajib dihapus
- **C.** Penanda kegagalan
- **D.** Nilai enam yang belum diubah

**Kunci: A.** Kontrak membolehkan bilangan bulat tak negatif termasuk nol; nol berbeda makna dari pembacaan tidak tersedia.

## 93. Mudah

Mengapa data sumber tidak diubah?

- **A.** Semua daftar tidak dapat diubah oleh program
- **B.** Kontrak meminta hasil baru sambil mempertahankan catatan asli
- **C.** Data asli tidak pernah berguna
- **D.** Hasil harus selalu sama dengan sumber

**Kunci: B.** Keutuhan sumber merupakan syarat eksplisit yang membantu penelusuran dan pengolahan ulang sesuai kebutuhan.

## 94. Sedang

Daftar nilai sah yang dihasilkan ialah ...

- **A.** [3,0,0,6]
- **B.** [3,0,6]
- **C.** [0,3,6]
- **D.** [3,6]

**Kunci: B.** Urutan A, C, D dipertahankan dan nol tetap sah; penanda hilang tidak diubah menjadi angka.

## 95. Sedang

Jumlah nilai sah ialah ...

- **A.** 10
- **B.** 9
- **C.** 3
- **D.** 6

**Kunci: B.** Tiga ditambah nol ditambah enam menghasilkan sembilan; nilai yang hilang tidak dijumlahkan.

## 96. Sedang

Daftar ID gagal ialah ...

- **A.** [C]
- **B.** [B]
- **C.** []
- **D.** [B,C]

**Kunci: B.** Hanya B tidak memiliki nilai sah pada contoh tersebut, sehingga satu ID masuk daftar gagal.

## 97. Sulit

Pengembang membuang semua nilai yang “kosong atau nol”. Apa akibat pada hasil yang diminta?

- **A.** Semua data tersisa pasti tidak sah
- **B.** Jumlah pasti naik menjadi sepuluh
- **C.** C salah dikeluarkan meskipun datanya sah, sehingga daftar nilai tidak sesuai kontrak
- **D.** B menjadi nilai sah otomatis

**Kunci: C.** Pemeriksaan yang menyamakan nol dan ketiadaan menghilangkan data sah. Jumlah tetap sembilan dapat menyamarkan kesalahan daftar dan hitungan.

## 98. Sulit

Jika program juga melaporkan banyak nilai sah, versi yang keliru membuang nol akan memberi ...

- **A.** 3, sama seperti benar
- **B.** 0, karena seluruh data kosong
- **C.** 4, padahal seharusnya 3
- **D.** 2, padahal seharusnya 3

**Kunci: D.** Nilai tiga dan enam tersisa dua catatan, sedangkan kontrak benar juga memasukkan nol sehingga tiga catatan.

## 99. Sulit

Pengembang mengganti “hilang” dengan nol langsung dalam sumber, lalu menghasilkan jumlah benar 9. Mengapa tetap melanggar kebutuhan?

- **A.** Sumber tidak disebut dalam kebutuhan
- **B.** Jumlah sembilan membuktikan seluruh kontrak terpenuhi
- **C.** Mengubah sumber dan menghilangkan perbedaan pembacaan gagal dengan nilai nol sah
- **D.** Penanda hilang wajib selalu dianggap pengukuran nol

**Kunci: C.** Kebenaran total bukan satu-satunya syarat. Makna kegagalan dan keutuhan sumber harus tetap terjaga untuk daftar gagal serta penelusuran.

## 100. Sulit

Himpunan uji yang paling berguna untuk melengkapi contoh ini ialah ...

- **A.** Hanya warna tampilan daftar hasil
- **B.** Daftar kosong, semua gagal, nol sah, dan campuran dengan pemeriksaan sumber tetap utuh
- **C.** Hanya satu daftar yang sama diulang tanpa perubahan
- **D.** Hanya banyak daftar positif tanpa penanda hilang

**Kunci: B.** Kasus batas dan makna data yang berbeda perlu diuji, termasuk efek terhadap sumber, agar kesalahan yang tertutup oleh total tidak terlewat.
