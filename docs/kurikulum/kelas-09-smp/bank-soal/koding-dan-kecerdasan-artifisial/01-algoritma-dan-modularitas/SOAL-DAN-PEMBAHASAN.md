# Algoritma dan modularitas — kelas 9 SMP

Bacaan bersama ditampilkan sekali untuk pertanyaan di bawahnya. Di CSV dan aplikasi, setiap soal tetap menyertakan bacaan lengkap.

## 1. Mudah

Bagian program yang menghitung ongkir dipakai oleh halaman keranjang dan pembayaran. Mengapa layak dijadikan modul tersendiri?

- **A.** Agar semua data pribadi disalin ke modul
- **B.** Aturannya dapat dipakai ulang tanpa menyalin logika yang sama
- **C.** Agar setiap halaman memakai tarif berbeda tanpa diketahui
- **D.** Agar modul tidak pernah perlu diuji

**Kunci: B.** Modul bersama mengurangi penggandaan logika dan memusatkan perubahan aturan pada satu bagian yang bertanggung jawab.

## 2. Mudah

Fungsi luas menerima panjang dan lebar lalu mengembalikan hasil perkaliannya. Mana yang merupakan masukan fungsi?

- **A.** Panjang dan lebar
- **B.** Nama pembuat fungsi
- **C.** Warna tampilan hasil
- **D.** Hanya hasil perkalian

**Kunci: A.** Parameter panjang dan lebar menyediakan data yang dipakai fungsi untuk menghasilkan luas.

## 3. Mudah

Apa yang dimaksud nilai kembalian suatu fungsi?

- **A.** Semua tulisan yang pernah muncul di layar
- **B.** Hasil yang diberikan fungsi kepada pemanggilnya
- **C.** Nama berkas tempat program disimpan
- **D.** Jumlah komentar dalam kode

**Kunci: B.** Nilai kembalian dapat digunakan oleh bagian pemanggil; menampilkan teks di layar merupakan tindakan yang berbeda.

## 4. Mudah

Tim memisahkan proses menjadi baca data, validasi, dan hitung ringkasan. Modul validasi terutama bertugas ...

- **A.** Memeriksa apakah data memenuhi aturan yang ditentukan
- **B.** Mengganti semua data dengan angka nol
- **C.** Mencetak ringkasan sebelum data dibaca
- **D.** Menentukan warna poster

**Kunci: A.** Validasi menilai kelayakan masukan berdasarkan syarat yang disepakati sebelum pemrosesan berikutnya.

## 5. Mudah

Modul pengubah satuan menerima meter dan mengembalikan sentimeter. Kontrak masukannya perlu menjelaskan ...

- **A.** Nama panggilan pembuat modul saja
- **B.** Jenis dan makna nilai yang diterima, termasuk satuannya
- **C.** Jumlah tombol keyboard
- **D.** Warna meja pemakai

**Kunci: B.** Kontrak fungsi membuat pemanggil mengetahui data apa yang sah dan bagaimana hasil harus ditafsirkan.

## 6. Mudah

Sebuah variabel dibuat di dalam fungsi dan hanya digunakan di sana. Pengaturan ini membantu ...

- **A.** Membatasi perubahan yang dapat memengaruhi bagian program lain
- **B.** Menjamin fungsi tidak memerlukan parameter
- **C.** Menghilangkan semua kebutuhan pengujian
- **D.** Membuat variabel tersedia di semua program di dunia

**Kunci: A.** Pembatasan cakupan mengurangi ketergantungan yang tidak diperlukan dan mempermudah penalaran tentang fungsi.

## 7. Mudah

Dua salinan kode tarif diubah pada halaman pertama tetapi tidak pada halaman kedua. Masalah yang mungkin muncul ialah ...

- **A.** Perhitungan tarif tidak konsisten antarlayanan
- **B.** Nama variabel hilang dari seluruh berkas
- **C.** Program tidak lagi memiliki masukan
- **D.** Semua hasil otomatis menjadi sama

**Kunci: A.** Logika yang digandakan dapat menyimpang ketika perubahannya tidak diterapkan secara konsisten pada semua salinan.

## 8. Mudah

Fungsi genap(n) mengembalikan benar jika n habis dibagi dua. Keluaran genap(8) ialah ...

- **A.** Benar
- **B.** 2
- **C.** Salah
- **D.** 8

**Kunci: A.** Delapan habis dibagi dua tanpa sisa, sehingga kondisi fungsi terpenuhi dan hasilnya benar.

## 9. Mudah

Dalam pseudocode, perintah “kembalikan hasil” berbeda dari “tampilkan hasil” karena ...

- **A.** Yang pertama menghapus semua parameter
- **B.** Yang kedua menjamin fungsi memiliki nilai kembalian
- **C.** Yang pertama memberi nilai ke pemanggil, yang kedua menuliskannya pada keluaran tampilan
- **D.** Keduanya selalu identik pada semua program

**Kunci: C.** Program lain dapat memakai nilai yang dikembalikan; teks yang ditampilkan tidak otomatis menjadi nilai kembalian fungsi.

## 10. Mudah

Nama fungsi hitung_total lebih membantu daripada fungsi1 terutama karena ...

- **A.** Nama itu menggantikan seluruh dokumentasi
- **B.** Nama itu menghapus kesalahan masukan
- **C.** Nama itu memberi petunjuk tentang tanggung jawabnya
- **D.** Nama itu menjamin rumus selalu benar

**Kunci: C.** Penamaan bermakna membantu pembaca memahami tujuan, tetapi kebenaran tetap perlu diperiksa dari kontrak dan perilakunya.

## 11. Mudah

Satu modul membaca sensor dan modul lain menafsirkan datanya. Agar keduanya dapat dihubungkan, perlu disepakati ...

- **A.** Jumlah huruf pada judul proyek
- **B.** Nama kelas programmer saja
- **C.** Format, satuan, dan penanganan data yang tidak tersedia
- **D.** Warna casing sensor saja

**Kunci: C.** Antarmuka data menentukan bagaimana keluaran satu bagian dipahami bagian berikutnya, termasuk kasus kegagalan pembacaan.

## 12. Mudah

Mengapa modul kecil dengan tugas jelas lebih mudah diuji?

- **A.** Karena semua modul kecil pasti benar
- **B.** Karena pengujian hanya boleh satu kali
- **C.** Karena modul kecil tidak memiliki syarat
- **D.** Masukan dan hasil yang diharapkan dapat diperiksa lebih terarah

**Kunci: D.** Tanggung jawab terfokus membantu merancang kasus uji yang secara khusus memeriksa perilaku bagian tersebut.

## 13. Mudah

Aturan diskon berubah. Jika perhitungan diskon berada di satu modul yang dipakai bersama, manfaat utamanya ialah ...

- **A.** Data lama otomatis berubah makna tanpa migrasi
- **B.** Perubahan logika dapat dilakukan terpusat lalu diuji pada para pemanggilnya
- **C.** Tidak ada bagian program yang perlu diperiksa lagi
- **D.** Semua halaman boleh memakai antarmuka acak

**Kunci: B.** Pemusatan aturan mengurangi tempat perubahan, tetapi kompatibilitas dan hasil di tempat pemanggilan tetap perlu diuji.

## 14. Mudah

Modul urutkan menerima daftar dan mengembalikan daftar terurut. Informasi tambahan yang penting dalam kontrak ialah ...

- **A.** Apakah daftar masukan ikut diubah atau hasil berupa daftar baru
- **B.** Jenis meja tempat laptop
- **C.** Warna tombol mulai saja
- **D.** Urutan nama anggota tim

**Kunci: A.** Perubahan terhadap masukan dapat memengaruhi pemanggil sehingga perilaku ini perlu dinyatakan secara eksplisit.

## 15. Mudah

Fungsi yang sama dipanggil beberapa kali dengan masukan berbeda. Parameter memungkinkan ...

- **A.** Semua variabel lokal otomatis menjadi global
- **B.** Logika dipakai kembali untuk nilai yang berbeda
- **C.** Hasil selalu sama tanpa melihat masukan
- **D.** Fungsi hanya berjalan pada panggilan pertama

**Kunci: B.** Parameter memisahkan aturan pemrosesan dari nilai tertentu sehingga fungsi tidak perlu ditulis ulang untuk setiap masukan.

## 16. Mudah

Mengapa kode yang tidak saling berkaitan sebaiknya tidak dimasukkan ke satu fungsi hanya karena ditulis oleh orang yang sama?

- **A.** Satu penulis hanya boleh membuat satu baris kode
- **B.** Pembagian modul sebaiknya mengikuti tanggung jawab, bukan identitas penulis
- **C.** Semua modul wajib dibuat orang berbeda
- **D.** Setiap fungsi harus memiliki jumlah baris sama

**Kunci: B.** Keterkaitan tugas memudahkan pemahaman dan perubahan. Penulis yang sama tidak membuat dua tugas otomatis berkaitan.

## 17. Mudah

Satu fungsi memerlukan tanggal jatuh tempo tetapi membaca variabel global yang tidak dijelaskan. Kelemahan utamanya ialah ...

- **A.** Tanggal tidak dapat dijadikan parameter
- **B.** Ketergantungan masukan menjadi tersembunyi bagi pemanggil
- **C.** Variabel global selalu menambah satu hari
- **D.** Semua fungsi bertanggal pasti salah

**Kunci: B.** Ketergantungan yang tidak dinyatakan menyulitkan pembaca menentukan data apa yang memengaruhi hasil dan merancang pengujian.

## 18. Mudah

Apa tujuan pengujian integrasi setelah modul-modul lolos uji tersendiri?

- **A.** Membuktikan tidak mungkin ada kesalahan di masa depan
- **B.** Mengganti semua uji modul yang sudah dilakukan
- **C.** Menghapus kontrak antarmuka
- **D.** Memeriksa apakah pertukaran data dan kerja sama antarmodul sesuai

**Kunci: D.** Dua modul dapat benar sendiri tetapi gagal dihubungkan karena format, satuan, urutan, atau pemahaman antarmuka berbeda.

## 19. Mudah

Pseudocode “jika stok lebih dari 0, kembalikan tersedia; selain itu, kembalikan habis” untuk stok=0 menghasilkan ...

- **A.** Tidak ada cabang yang dipilih
- **B.** Habis
- **C.** Tersedia
- **D.** Nol unit terjual

**Kunci: B.** Nol tidak memenuhi syarat lebih dari nol sehingga cabang selain itu dijalankan.

## 20. Mudah

Fungsi tambah(a,b) didefinisikan mengembalikan a+b. Nilai tambah(4,7) ialah ...

- **A.** 3
- **B.** 11
- **C.** 28
- **D.** 47

**Kunci: B.** Definisi menggunakan penjumlahan bilangan, sehingga empat ditambah tujuh menghasilkan sebelas, bukan penggabungan teks.

## 21. Mudah

Dokumentasi fungsi perlu menyatakan hasil saat masukan tidak sah agar ...

- **A.** Pengguna tidak perlu diberi tahu kesalahan
- **B.** Kesalahan dapat diabaikan dalam pengujian
- **C.** Pemanggil dapat merespons kegagalan secara konsisten
- **D.** Semua masukan salah diubah diam-diam menjadi benar

**Kunci: C.** Perilaku kesalahan merupakan bagian antarmuka yang perlu diketahui, misalnya status gagal atau pesan yang disepakati.

## 22. Mudah

Tim memecah proyek menjadi satu fungsi untuk setiap baris tanpa mempertimbangkan tugasnya. Mengapa itu belum tentu baik?

- **A.** Terlalu banyak batas yang tidak bermakna dapat menyulitkan alur tanpa memperjelas tanggung jawab
- **B.** Semua fungsi harus memuat seluruh proyek
- **C.** Modularitas berarti jumlah fungsi harus selalu satu
- **D.** Program hanya boleh memiliki dua fungsi

**Kunci: A.** Modularitas bertujuan memperjelas tugas dan hubungan, bukan sekadar memperbanyak fungsi secara mekanis.

## 23. Mudah

Saat membaca pemanggilan kirim(pesan,tujuan), pembaca perlu mengetahui ...

- **A.** Hanya panjang nama fungsi
- **B.** Warna monitor pengirim
- **C.** Makna dan urutan kedua parameter
- **D.** Jumlah pemanggilan dalam proyek lain

**Kunci: C.** Parameter yang tertukar dapat menghasilkan tindakan berbeda; kontrak menjelaskan peran dan urutannya.

## 24. Mudah

Fungsi periksa_data tidak seharusnya sekaligus menghapus berkas pengguna tanpa disebutkan karena ...

- **A.** Tindakan tambahan itu merupakan efek yang tidak diharapkan dari tanggung jawab dan kontraknya
- **B.** Semua fungsi validasi wajib menghapus berkas
- **C.** Penghapusan berkas tidak pernah dapat diprogram
- **D.** Nama fungsi dapat menggantikan semua izin

**Kunci: A.** Perilaku yang memengaruhi keadaan di luar fungsi perlu jelas dan relevan agar pemanggil dapat memperkirakan akibatnya.

## 25. Mudah

Dua modul saling membutuhkan hasil final satu sama lain sebelum mulai. Risiko rancangannya ialah ...

- **A.** Tidak ada yang dapat memulai tanpa mengubah ketergantungan
- **B.** Keduanya otomatis selesai bersamaan
- **C.** Keduanya pasti tidak perlu masukan
- **D.** Semua data menjadi terurut

**Kunci: A.** Ketergantungan melingkar yang mewajibkan hasil final terlebih dahulu dapat menghalangi proses dimulai.

## 26. Mudah

Fungsi ambang(x,batas) membandingkan x dengan batas yang diberikan pemanggil. Ini lebih luwes daripada menulis batas 10 di banyak tempat karena ...

- **A.** Angka sepuluh dilarang dalam program
- **B.** Semua nilai batas pasti menghasilkan hasil sama
- **C.** Parameter meniadakan semua kesalahan
- **D.** Batas dapat diubah melalui parameter tanpa menyalin logika perbandingan

**Kunci: D.** Parameter memungkinkan aturan umum dipakai pada kebutuhan batas yang berbeda dengan cara yang dapat terlihat oleh pemanggil.

## 27. Mudah

Seorang siswa menjelaskan fungsi hanya dari satu contoh hasil. Apa yang masih perlu diperjelas?

- **A.** Urutan pengumpulan tugas kelas lain
- **B.** Nama kursi yang digunakan
- **C.** Warna tulisan contoh saja
- **D.** Aturan umum beserta syarat masukannya

**Kunci: D.** Satu contoh tidak menjelaskan seluruh ruang masukan. Kontrak dan aturan umum diperlukan untuk menafsirkan panggilan lain.

## 28. Mudah

Dalam penelusuran pseudocode, mengapa nilai awal variabel harus diketahui?

- **A.** Nilai berikutnya dapat bergantung pada keadaan awal
- **B.** Urutan perintah tidak pernah memengaruhi nilai
- **C.** Semua variabel pasti memiliki nilai sama
- **D.** Nilai awal selalu boleh ditebak nol

**Kunci: A.** Penelusuran mengikuti perubahan keadaan; tanpa nilai awal yang diperlukan, hasil tidak selalu dapat ditentukan.

## 29. Mudah

Modul pencetak laporan menerima ringkasan yang sudah dihitung. Pembagian tanggung jawab yang jelas ialah ...

- **A.** Modul laporan diam-diam mengubah data sumber
- **B.** Kedua modul menghitung dengan aturan berbeda tanpa kontrak
- **C.** Tidak ada modul yang menghasilkan keluaran
- **D.** Modul ringkasan menghitung, modul laporan menyajikan hasil sesuai format

**Kunci: D.** Pemisahan pemrosesan dan penyajian memperjelas tempat aturan perhitungan dan format tampilan diperbaiki.

## 30. Mudah

Apa makna kontrak fungsi yang mengatakan “daftar berisi sedikitnya satu bilangan”?

- **A.** Fungsi hanya menerima satu bilangan tepat
- **B.** Daftar kosong berada di luar masukan yang dijanjikan fungsi
- **C.** Daftar kosong wajib menghasilkan elemen pertama
- **D.** Daftar boleh berisi apa saja tanpa batas

**Kunci: B.** Syarat sedikitnya satu menentukan batas minimal panjang masukan yang didukung oleh kontrak.

## 31. Sedang

Fungsi dua(x) mengembalikan 2×x. Fungsi berikutnya tambah_tiga(y) mengembalikan y+3. Nilai tambah_tiga(dua(4)) ialah ...

- **A.** 11
- **B.** 8
- **C.** 7
- **D.** 14

**Kunci: A.** Pemanggilan dalam dua(4) menghasilkan delapan, kemudian ditambah tiga menjadi sebelas.

## 32. Sedang

Fungsi potong(n) menerima bilangan bulat tak negatif dan mengembalikan n−1. Kontrak hasil harus tetap tak negatif. Masukan batas yang menunjukkan masalah ialah ...

- **A.** 10
- **B.** 1
- **C.** 0
- **D.** 2

**Kunci: C.** Untuk nol, fungsi menghasilkan minus satu yang melanggar kontrak hasil. Pengujian batas mengungkap kasus yang tidak terlihat pada nilai positif besar.

## 33. Sedang

Fungsi bayar(total,diskon) mengembalikan total−diskon. Jika dipanggil bayar(10000,2000), nilainya ...

- **A.** 8000
- **B.** −8000
- **C.** 2000
- **D.** 12000

**Kunci: A.** Parameter pertama adalah total dan kedua potongan; sepuluh ribu dikurangi dua ribu menghasilkan delapan ribu.

## 34. Sedang

Fungsi bayar(total,diskon) mengembalikan total−diskon. Pemanggilan bayar(2000,10000) menghasilkan −8000. Apa akar masalah jika pemanggil bermaksud membayar total 10000 dengan diskon 2000?

- **A.** Angka tidak boleh menjadi argumen
- **B.** Rumus pengurangan selalu salah
- **C.** Urutan argumen tertukar
- **D.** Fungsi pasti membaca data dari internet

**Kunci: C.** Makna parameter harus diikuti: nilai total ditempatkan pertama dan diskon kedua. Penukaran mengubah hasil meski fungsi menjalankan definisinya.

## 35. Sedang

Fungsi jumlah(data) mengisi s=0, lalu menambah setiap elemen ke s dan mengembalikan s. Pada data 3, −1, 4 hasilnya ...

- **A.** 8
- **B.** 6
- **C.** 4
- **D.** 7

**Kunci: B.** Penjumlahan berurutan memberi 0+3−1+4=6; tanda negatif merupakan bagian nilai masukan.

## 36. Sedang

Fungsi hitung_lolos menghitung nilai yang lebih besar dari 5. Untuk 5, 6, 4, 7, hasilnya ...

- **A.** 4
- **B.** 1
- **C.** 3
- **D.** 2

**Kunci: D.** Hanya enam dan tujuh lebih besar dari lima. Nilai lima tidak termasuk karena syaratnya ketat.

## 37. Sedang

Fungsi meter_ke_cm(x) mengembalikan 100×x. Modul berikutnya mengharapkan sentimeter. Untuk x=1,5 meter, data yang diteruskan ialah ...

- **A.** 15 sentimeter
- **B.** 1,5 sentimeter
- **C.** 150 meter
- **D.** 150 sentimeter

**Kunci: D.** Perkalian seratus mengubah meter menjadi sentimeter; hasilnya seratus lima puluh dengan satuan keluaran yang benar.

## 38. Sedang

Modul A mengembalikan waktu dalam detik, tetapi modul B membacanya sebagai menit. Kedua modul lolos uji sendiri. Jenis masalah ini paling tepat diperiksa melalui ...

- **A.** Penghapusan parameter waktu
- **B.** Uji warna tombol saja
- **C.** Penggantian nama seluruh siswa
- **D.** Uji integrasi dengan kontrak satuan yang jelas

**Kunci: D.** Kesalahan terjadi pada kesepakatan antarmodul, bukan harus pada rumus masing-masing; pengujian integrasi menguji hubungan tersebut.

## 39. Sedang

Fungsi maksimum mensyaratkan daftar tidak kosong. Pemanggil menerima daftar kosong dari pengguna. Tindakan yang selaras kontrak ialah ...

- **A.** Menambah angka sembarang tanpa memberi tahu
- **B.** Menganggap kontrak tidak berlaku untuk pemanggil
- **C.** Menangani daftar kosong sebelum memanggil atau menggunakan perilaku khusus yang disepakati
- **D.** Membaca elemen pertama yang tidak ada

**Kunci: C.** Pemanggil bertanggung jawab memenuhi prasyarat atau memakai penanganan kasus kosong yang memang didefinisikan.

## 40. Sedang

Fungsi diskon mengembalikan potongan, bukan harga akhir. Potongan yang dikembalikan adalah 1500 untuk harga 10000. Nilai harga akhir yang dihitung pemanggil ialah ...

- **A.** 8500
- **B.** 11500
- **C.** 10000
- **D.** 1500

**Kunci: A.** Pemanggil mengurangkan nilai potongan dari harga asal; menyamakan keluaran modul dengan harga akhir merupakan salah tafsir kontrak.

## 41. Sedang

Modul sensor mengembalikan “tidak tersedia” ketika pembacaan gagal. Mengapa pemanggil tidak boleh langsung menggantinya dengan suhu nol?

- **A.** Teks selalu dapat dijumlahkan sebagai nol
- **B.** Semua kegagalan sensor berarti suhu panas
- **C.** Tidak tersedianya pengukuran berbeda dari pengukuran sah bernilai nol
- **D.** Suhu nol tidak pernah mungkin terjadi

**Kunci: C.** Penanda kegagalan menyatakan ketiadaan data. Mengubahnya menjadi nol mencampurkan dua makna yang berbeda.

## 42. Sedang

Prosedur cetak_total menampilkan angka 12 tetapi tidak mengembalikan nilai. Modul lain memerlukan angka untuk operasi berikutnya. Perbaikan antarmuka yang sesuai ialah ...

- **A.** Menyembunyikan layar setelah mencetak
- **B.** Menganggap tulisan layar otomatis menjadi bilangan masukan
- **C.** Menyediakan fungsi yang mengembalikan angka total, lalu pemanggil memutuskan cara menampilkannya
- **D.** Mengganti warna angka menjadi merah

**Kunci: C.** Kebutuhan pemanggil berupa nilai yang dapat diolah, sehingga antarmuka perlu mengembalikan nilai tersebut secara jelas.

## 43. Sedang

Fungsi ambil_pertama mengembalikan elemen pertama daftar dan tidak mengubah daftar. Masukan K3, K1, K2 menghasilkan ...

- **A.** K1
- **B.** Daftar kosong
- **C.** K2
- **D.** K3

**Kunci: D.** Urutan masukan dipertahankan dan tidak ada pengurutan dalam definisi; elemen pertama adalah K3.

## 44. Sedang

Modul A mengembalikan kode status 1 untuk berhasil, sedangkan B mengartikan 1 sebagai gagal. Perbaikan yang paling mendasar ialah ...

- **A.** Mengabaikan status karena berupa angka
- **B.** Menyepakati representasi status yang sama atau membuat pemetaan yang terdokumentasi
- **C.** Memastikan nama kedua modul sama panjang
- **D.** Menjalankan modul berkali-kali sampai artinya sama

**Kunci: B.** Nilai kode harus memiliki makna yang selaras di batas antarmodul; pengulangan tidak memperbaiki perbedaan definisi.

## 45. Sedang

Fungsi tampil_nama diubah menjadi mengurutkan daftar asli sebelum menampilkan. Pemanggil lain masih memerlukan urutan kedatangan. Apa risiko perubahan itu?

- **A.** Jumlah nama pasti bertambah
- **B.** Semua nama otomatis unik
- **C.** Urutan yang dibutuhkan pemanggil lain ikut berubah tanpa disadari
- **D.** Urutan kedatangan pasti sama dengan abjad

**Kunci: C.** Efek pada daftar asli dapat memengaruhi bagian lain. Perubahan semacam itu perlu kontrak jelas atau penggunaan salinan yang sesuai.

## 46. Sedang

Satu modul menghitung rata-rata daftar tidak kosong. Untuk 2, 4, 9, rata-ratanya ...

- **A.** 3
- **B.** 5
- **C.** 4
- **D.** 15

**Kunci: B.** Jumlah lima belas dibagi tiga data menghasilkan lima. Jumlah data, bukan nilai terakhir, menjadi pembagi.

## 47. Sedang

Aturan fungsi lolos(x) ialah benar jika x minimal 70. Pasangan uji batas yang paling langsung ialah ...

- **A.** 69 dan 70
- **B.** 10 dan 20
- **C.** 100 dan 110
- **D.** 80 dan 90

**Kunci: A.** Nilai tepat di bawah dan tepat pada ambang memeriksa apakah batas inklusif diterapkan dengan benar.

## 48. Sedang

Dalam pseudocode, n=3; jalankan “tambah n dengan 2” dua kali. Nilai akhir n ialah ...

- **A.** 10
- **B.** 7
- **C.** 6
- **D.** 5

**Kunci: B.** Mulai dari tiga, penambahan pertama menjadi lima dan kedua tujuh. Pengulangan berlaku pada perintah yang sama.

## 49. Sedang

Fungsi f(x) mengembalikan x+1. Nilai f(f(5)) ialah ...

- **A.** 7
- **B.** 12
- **C.** 6
- **D.** 10

**Kunci: A.** Pemanggilan dalam menghasilkan enam, lalu fungsi luar menambah satu sehingga tujuh.

## 50. Sedang

Modul A memerlukan keluaran B; B hanya memerlukan masukan pengguna. Urutan yang benar ialah ...

- **A.** A harus selesai sebelum B mendapat masukan
- **B.** Urutan selalu bebas tanpa memperhatikan data
- **C.** A dan B harus saling menunggu hasil final
- **D.** B dijalankan lebih dahulu, lalu hasilnya diberikan ke A

**Kunci: D.** Ketergantungan menentukan urutan pemanggilan: hasil B perlu tersedia sebelum A menggunakannya.

## 51. Sedang

Fungsi cek_kode menerima teks, tetapi pemanggil mengirim daftar. Kontrak tidak mengizinkan daftar. Respons pengembangan yang tepat ialah ...

- **A.** Membuang kontrak tanpa memeriksa hasil
- **B.** Menganggap semua jenis data otomatis bermakna sama
- **C.** Memperbaiki pemanggilan atau menambah dukungan daftar dengan kontrak dan uji yang jelas
- **D.** Mengulang pemanggilan dengan daftar yang sama tanpa perubahan

**Kunci: C.** Ketidaksesuaian jenis masukan harus diselesaikan secara eksplisit, bukan disamarkan dengan asumsi bahwa semua representasi setara.

## 52. Sedang

Dua fungsi menghitung total yang sama, tetapi salah satunya juga mengubah saldo global. Mengapa kedua fungsi belum dapat dianggap saling menggantikan?

- **A.** Efek terhadap keadaan program berbeda walaupun nilai kembalian sama
- **B.** Nilai total tidak boleh dikembalikan
- **C.** Saldo global tidak dapat berubah oleh program
- **D.** Nama fungsi berbeda berarti hasil pasti salah

**Kunci: A.** Kesetaraan fungsi mencakup efek yang dijanjikan, bukan hanya angka yang dikembalikan pada satu panggilan.

## 53. Sedang

Tim mengubah nama parameter tetapi mempertahankan makna, urutan, dan perilakunya. Untuk pemanggilan berdasarkan posisi saja, perubahan yang paling mungkin ialah ...

- **A.** Fungsi pasti berhenti mengembalikan nilai
- **B.** Semua nilai otomatis bertambah satu
- **C.** Tidak ada perubahan hasil jika seluruh implementasi konsisten
- **D.** Urutan argumen otomatis berbalik

**Kunci: C.** Nama internal yang diubah konsisten tidak mengubah arti argumen berbasis posisi. Asumsi ini tidak membahas pemanggilan berdasarkan nama.

## 54. Sedang

Fungsi aman_bagi(a,b) mengembalikan “gagal” jika b=0, selain itu a/b. Hasil aman_bagi(12,0) menurut kontrak ialah ...

- **A.** Gagal
- **B.** 0
- **C.** Tidak terbatas sebagai hasil yang dijanjikan
- **D.** 12

**Kunci: A.** Cabang penyebut nol secara eksplisit mengembalikan penanda gagal, sehingga pembagian tidak dilakukan.

## 55. Sedang

Mengapa “semua uji modul lolos” belum cukup untuk menghapus uji proyek utuh?

- **A.** Modul yang diuji selalu menjadi salah saat digabung
- **B.** Urutan, format, dan hubungan antarmodul masih dapat salah saat digabungkan
- **C.** Pengujian utuh hanya memeriksa warna
- **D.** Setiap proyek pasti berisi satu modul saja

**Kunci: B.** Kebenaran lokal tidak otomatis memastikan kesesuaian hubungan antarbagian; integrasi perlu diperiksa pada alur nyata.

## 56. Sedang

Modul filter mengembalikan daftar baru berisi nilai positif dari masukan −2, 0, 5, 3. Hasilnya ...

- **A.** 0, 5, 3
- **B.** 5, 3
- **C.** −2, 0
- **D.** 3, 5, −2, 0

**Kunci: B.** Syarat positif berarti lebih dari nol. Hanya lima dan tiga lolos, dan definisi tidak menyebut mengubah urutan.

## 57. Sedang

Fungsi tambah_satu tidak memiliki efek samping dan mengembalikan x+1. Dipanggil dengan x=4 dua kali terpisah. Kedua hasilnya ialah ...

- **A.** 5 dan 6
- **B.** 6 dan 6
- **C.** 4 dan 5
- **D.** 5 dan 5

**Kunci: D.** Tanpa perubahan keadaan di luar fungsi, pemanggilan terpisah dengan masukan empat menghasilkan lima pada masing-masing panggilan.

## 58. Sedang

Sebuah modul validasi mengembalikan benar untuk usia 0–17, termasuk batas. Pengujian mana menilai batas atasnya secara langsung?

- **A.** 17 dan 18
- **B.** 1 dan 2
- **C.** 10 dan 11
- **D.** 5 dan 6

**Kunci: A.** Tujuh belas seharusnya sah, sedangkan delapan belas tidak; pasangan itu menguji titik perubahan di batas atas.

## 59. Sedang

Dalam daftar 4, 4, 7, modul banyak_data menghasilkan 3 dan modul banyak_unik menghasilkan 2. Mengapa hasil berbeda itu tidak otomatis kesalahan?

- **A.** Semua fungsi daftar wajib mengembalikan sama
- **B.** Salah satu modul pasti salah tanpa melihat kontrak
- **C.** Angka empat tidak boleh muncul dua kali
- **D.** Kedua modul menjawab pertanyaan yang berbeda

**Kunci: D.** Banyak catatan menghitung seluruh elemen, sedangkan banyak unik menghitung nilai berbeda. Kebenaran dibaca berdasarkan tanggung jawabnya.

## 60. Sedang

Fungsi ubah_huruf menerima teks dan mengembalikan teks, sedangkan hitung_panjang menerima teks dan mengembalikan bilangan. Susunan yang sesuai jenis ialah ...

- **A.** ubah_huruf(hitung_panjang(teks))
- **B.** ubah_huruf(7) tanpa aturan perubahan jenis
- **C.** hitung_panjang(hitung_panjang(teks))
- **D.** hitung_panjang(ubah_huruf(teks))

**Kunci: D.** Keluaran ubah_huruf tetap teks sehingga dapat menjadi masukan hitung_panjang. Pilihan lain memberi bilangan ke fungsi yang mensyaratkan teks.

---

**Bacaan 1**

Pseudocode memakai bilangan bulat. Fungsi naik(x) mengembalikan x+2; fungsi ganda(x) mengembalikan 2×x; fungsi olah(x) mengembalikan ganda(naik(x)). Ketiganya tidak mengubah keadaan lain. Pemanggilan di dalam dikerjakan terlebih dahulu.

## 61. Sulit

Nilai olah(3) ialah ...

- **A.** 12
- **B.** 8
- **C.** 10
- **D.** 7

**Kunci: C.** naik(3) menghasilkan lima lalu ganda(5) menghasilkan sepuluh; urutan komposisi penting.

## 62. Sulit

Tim menukar urutan sehingga fungsi baru mengembalikan naik(ganda(x)). Hubungan hasil baru terhadap olah(x) untuk semua x ialah ...

- **A.** Selalu sama
- **B.** Selalu dua kali lebih besar
- **C.** Selalu 2 lebih besar
- **D.** Selalu 2 lebih kecil

**Kunci: D.** Hasil awal 2(x+2)=2x+4; hasil baru 2x+2, sehingga baru selalu dua lebih kecil.

## 63. Sulit

Masukan bilangan bulat yang menghasilkan olah(x)=18 ialah ...

- **A.** 16
- **B.** 9
- **C.** 8
- **D.** 7

**Kunci: D.** Persamaan 2(x+2)=18 memberi x+2=9 sehingga x=7. Memeriksa kembali menghasilkan delapan belas.

## 64. Sulit

Perubahan implementasi mana mempertahankan hasil olah untuk semua x?

- **A.** Kembalikan 4×x
- **B.** Kembalikan 2×x+2
- **C.** Kembalikan x+4
- **D.** Kembalikan 2×x+4

**Kunci: D.** Mendistribusikan perkalian memberi 2(x+2)=2x+4. Kesamaan ini berlaku untuk seluruh bilangan bulat, bukan hanya satu contoh.

---

**Bacaan 2**

Fungsi pilih(data,batas) membuat daftar hasil kosong, membaca elemen data dari kiri ke kanan, dan menambahkan elemen ke hasil jika nilainya minimal batas. Urutan dan pengulangan nilai dipertahankan. Masukan asli tidak diubah. Contoh data D adalah [4,7,4,9,7].

## 65. Sulit

Nilai pilih(D,7) ialah ...

- **A.** [7,9]
- **B.** [4,4]
- **C.** [9,7,7]
- **D.** [7,9,7]

**Kunci: D.** Nilai tujuh pertama, sembilan, dan tujuh terakhir memenuhi minimal tujuh. Duplikat serta urutan tetap dipertahankan.

## 66. Sulit

Pemanggilan pilih(pilih(D,5),8) memberikan ...

- **A.** [9]
- **B.** [7,9,7]
- **C.** [8,9]
- **D.** [4,4]

**Kunci: A.** Penyaringan pertama memberi [7,9,7]; penyaringan kedua menahan yang minimal delapan, yaitu hanya sembilan.

## 67. Sulit

Untuk batas bilangan a dan b, dua penyaringan pilih(pilih(data,a),b) setara dengan ...

- **A.** Menghapus semua elemen berulang
- **B.** Satu penyaringan dengan batas a+b
- **C.** Satu penyaringan dengan batas terkecil dari a dan b
- **D.** Satu penyaringan dengan batas terbesar dari a dan b

**Kunci: D.** Elemen lolos jika nilainya minimal a dan minimal b sekaligus, yang setara minimal maksimum kedua batas; urutan tetap sama.

## 68. Sulit

Tim mengubah hasil menjadi nilai unik terurut. Mengapa perubahan itu melanggar kontrak walaupun nilai terpilih tetap memenuhi batas?

- **A.** Kontrak juga menjanjikan urutan dan pengulangan dipertahankan
- **B.** Daftar tidak pernah boleh diurutkan dalam program apa pun
- **C.** Kontrak hanya menyebut nilai maksimum
- **D.** Semua nilai terurut pasti di bawah batas

**Kunci: A.** Kebenaran tidak hanya mencakup syarat nilai. Menghapus pengulangan dan mengurutkan mengubah sifat keluaran yang dijanjikan.

---

**Bacaan 3**

Fungsi hitung(data) seharusnya menghitung banyak nilai genap. Versi salah mengisi n=0 di dalam pengulangan sebelum menguji setiap nilai, lalu menambah n satu jika nilai itu genap. Setelah semua elemen dibaca, n dikembalikan. Data yang dibahas tidak kosong.

## 69. Sulit

Untuk masukan [2,4,5,8], versi salah mengembalikan ...

- **A.** 3
- **B.** 4
- **C.** 2
- **D.** 1

**Kunci: D.** Pada setiap elemen n diatur ulang menjadi nol. Elemen terakhir delapan genap sehingga n menjadi satu; hasil sebelumnya hilang.

## 70. Sulit

Perbaikan yang mempertahankan hasil seluruh hitungan ialah ...

- **A.** Letakkan n=0 sesudah setiap penambahan
- **B.** Jangan periksa elemen pertama
- **C.** Tambahkan n dua kali untuk nilai terakhir
- **D.** Letakkan n=0 sekali sebelum pengulangan

**Kunci: D.** Pencacah harus mempertahankan jumlah parsial antarelemen. Inisialisasi satu kali sebelum pengulangan memungkinkan akumulasi.

## 71. Sulit

Masukan mana dapat membuat versi salah tampak benar meskipun kesalahannya belum diperbaiki?

- **A.** [2,4,6,7]
- **B.** [3,5,8]
- **C.** [2,3,5]
- **D.** [2,4,8]

**Kunci: B.** Pada [3,5,8] terdapat tepat satu genap dan elemen terakhir genap, sehingga hasil salah secara kebetulan sama dengan jawaban benar.

## 72. Sulit

Pernyataan yang menjelaskan keadaan n pada versi yang sudah benar ialah ...

- **A.** n kembali nol sebelum membaca elemen berikutnya
- **B.** n harus selalu sama dengan panjang seluruh data sejak awal
- **C.** Setelah setiap elemen, n sama dengan banyak nilai genap pada bagian yang sudah dibaca
- **D.** Setelah setiap elemen, n selalu sama dengan nilai elemen terakhir

**Kunci: C.** Pernyataan jumlah parsial menjelaskan mengapa akumulasi yang tidak diatur ulang menghasilkan hitungan benar saat seluruh data selesai.

---

**Bacaan 4**

Modul tarif(berat) menerima berat bilangan bulat 1–5 kg. Jika berat paling banyak 2, hasilnya 10; selain itu 10+3×(berat−2). Di luar rentang itu modul mengembalikan status “tidak didukung”, bukan angka. Semua tarif memakai satuan biaya yang sama.

## 73. Sulit

Hasil tarif(5) ialah ...

- **A.** 16
- **B.** 25
- **C.** 19
- **D.** 15

**Kunci: C.** Berat lima masuk cabang kedua: 10+3×(5−2)=19. Tambahan dikenakan pada berat di atas dua, bukan seluruh berat.

## 74. Sulit

Himpunan uji yang paling langsung mencakup kedua sisi perubahan rumus dan dua batas rentang ialah ...

- **A.** 2, 2, 2, 2, 2, 2
- **B.** 3, 3, 4, 4, 4, 4
- **C.** 0, 1, 2, 3, 5, 6
- **D.** 1, 1, 1, 1, 1, 1

**Kunci: C.** Nol dan enam menguji luar rentang, satu dan lima batas sah, serta dua dan tiga dua sisi perubahan rumus.

## 75. Sulit

Pemanggil ingin menjumlahkan tarif(2) dan tarif(6). Penanganan yang tepat ialah ...

- **A.** Menjumlahkan teks status sebagai bilangan enam
- **B.** Menganggap status adalah biaya sepuluh
- **C.** Mengganti status dengan nol tanpa memberi tahu
- **D.** Mendeteksi status tidak didukung dari berat enam sebelum melakukan penjumlahan biaya

**Kunci: D.** tarif(6) bukan angka biaya. Pemanggil perlu menangani kegagalan, bukan mencampurkan status dengan hasil numerik.

## 76. Sulit

Versi baru menaikkan dukungan sampai 8 kg dengan rumus sama, tanpa mengubah hasil 1–5. Pengujian tambahan yang diperlukan terutama ...

- **A.** Hanya berat dua lagi
- **B.** Menghapus uji nilai lama karena rumus terlihat sama
- **C.** Batas 5–6 dan 8–9 serta regresi nilai lama
- **D.** Hanya mengganti judul modul

**Kunci: C.** Perlu memeriksa perluasan rentang dan batas barunya, serta memastikan perilaku lama tetap sesuai kontrak yang dipertahankan.

---

**Bacaan 5**

Fungsi langkah(total,x) mengembalikan total+x jika x positif; jika x nol atau negatif, mengembalikan total tanpa perubahan. Fungsi ringkas(data) memulai t=0 lalu mengganti t dengan langkah(t,x) untuk setiap x dari kiri ke kanan, dan akhirnya mengembalikan t.

## 77. Sulit

Hasil ringkas([3,−2,0,5,−1]) ialah ...

- **A.** 5
- **B.** 6
- **C.** 8
- **D.** 11

**Kunci: C.** Hanya nilai positif tiga dan lima ditambahkan. Nilai negatif serta nol tidak mengurangi atau menambah total.

## 78. Sulit

Tim membagi data menjadi dua bagian, memanggil ringkas pada masing-masing lalu menjumlahkan hasil. Apakah hasil selalu setara pemrosesan utuh?

- **A.** Ya, karena angka negatif berubah positif
- **B.** Ya, karena setiap nilai positif berkontribusi sekali tanpa bergantung posisi bagian
- **C.** Tidak, karena fungsi hanya menerima tepat lima data
- **D.** Tidak, karena setiap pembagian menggandakan semua angka

**Kunci: B.** Ringkasan merupakan jumlah kontribusi positif yang bersifat aditif. Pemisahan tanpa kehilangan atau penggandaan elemen mempertahankan total.

## 79. Sulit

Langkah diganti menjadi “tambahkan x hanya jika total+x tidak melebihi 6”. Pada [4,3,2], hasil urutan awal dan urutan [3,2,4] masing-masing ...

- **A.** 4 dan 3
- **B.** 6 dan 6
- **C.** 9 dan 9
- **D.** 6 dan 5

**Kunci: D.** Pada [4,3,2], empat masuk, tiga ditolak, dua masuk: enam. Pada [3,2,4], tiga dan dua masuk, empat ditolak: lima.

## 80. Sulit

Mengapa cara membagi data lalu menjumlahkan ringkasan belum tentu berlaku untuk aturan baru?

- **A.** Penerimaan nilai bergantung pada total yang sudah terkumpul sehingga keadaan awal tiap bagian berpengaruh
- **B.** Penjumlahan bilangan tidak pernah sah
- **C.** Urutan data tidak mungkin berubah
- **D.** Setiap nilai wajib diterima pada aturan baru

**Kunci: A.** Aturan batas enam membuat kontribusi elemen bergantung keadaan sebelumnya. Ringkasan bagian yang mulai nol tidak memuat seluruh pengaruh keadaan.

---

**Bacaan 6**

Alur proyek: baca menghasilkan daftar teks; ubah mengubah daftar teks angka menjadi daftar bilangan atau status gagal; jumlah menerima daftar bilangan dan mengembalikan bilangan; format menerima bilangan dan mengembalikan teks laporan. jumlah tidak menerima status gagal, dan format tidak mengubah teks menjadi bilangan.


![Ilustrasi data](gambar/alur-modul.png)



## 81. Sulit

Alur yang sesuai antarmuka untuk data sah ialah ...

- **A.** baca → ubah → format → jumlah
- **B.** baca → ubah → jumlah → format
- **C.** baca → jumlah → ubah → format
- **D.** baca → format → jumlah → ubah

**Kunci: B.** Jenis keluaran tiap modul cocok dengan masukan berikutnya: daftar teks, daftar bilangan, bilangan, lalu teks laporan.

## 82. Sulit

Modul ubah menemui teks “tiga” yang tidak didukung dan mengembalikan gagal. Tindakan pemanggil yang tepat ialah ...

- **A.** Memformat gagal sebagai hasil total nol tanpa penjelasan
- **B.** Melewati validasi lalu menyebut laporan pasti benar
- **C.** Menghentikan alur hitung normal dan menangani masukan yang gagal diubah
- **D.** Tetap memberikan status gagal ke jumlah

**Kunci: C.** Alur normal memiliki prasyarat keluaran bilangan dari ubah. Status gagal harus ditangani sebelum fungsi berikutnya dipanggil.

## 83. Sulit

Semua modul lulus uji sendiri, tetapi tim menukar jumlah dan format. Kesalahan ini terutama menunjukkan perlunya ...

- **A.** Mengganti nama pengguna
- **B.** Uji integrasi terhadap urutan dan jenis data antarmodul
- **C.** Menggandakan jumlah data uji tanpa menjalankan alur
- **D.** Menghapus modul ubah

**Kunci: B.** Modul dapat benar secara lokal sementara susunan hubungan salah. Integrasi memeriksa kecocokan alur, bukan hanya perilaku tiap bagian.

## 84. Sulit

Perubahan yang paling memisahkan perhitungan dari penyajian tanpa mengubah antarmuka inti ialah ...

- **A.** Mengganti format laporan di modul format sambil mempertahankan masukan bilangan
- **B.** Menghapus nilai kembalian jumlah dan hanya mencetaknya
- **C.** Mengubah jumlah menjadi teks berdekorasi tanpa memperbarui pemanggil
- **D.** Memasukkan semua warna tampilan ke modul jumlah

**Kunci: A.** Modul format memang bertanggung jawab atas penyajian. Perubahan tampilan tidak perlu mengubah kontrak perhitungan bila batasnya dijaga.

---

**Bacaan 7**

Dua halaman memakai fungsi harga(n)=100×n untuk jumlah barang bulat tak negatif. Halaman A dan B semula memiliki salinan rumus sendiri. Aturan baru mengenakan biaya tetap 50 jika n lebih besar dari nol; n=0 tetap berharga nol. Tim ingin satu modul bersama dengan aturan baru.

## 85. Sulit

Rumus modul baru yang tepat ialah ...

- **A.** Jika n=0, kembalikan 50; selain itu 100×n
- **B.** Selalu kembalikan 100×n+50
- **C.** Jika n=0, kembalikan 0; selain itu kembalikan 100×n+50
- **D.** Selalu kembalikan 150×n

**Kunci: C.** Biaya tetap hanya muncul pada pembelian tidak kosong dan dikenakan sekali, bukan per barang.

## 86. Sulit

Pasangan masukan yang membedakan rumus benar dari “150×n” sekaligus memeriksa pembelian kosong ialah ...

- **A.** 0 dan 1
- **B.** 0 dan 0
- **C.** 0 dan 2
- **D.** 1 dan 1

**Kunci: C.** Pada nol keduanya nol; pada satu keduanya seratus lima puluh, sehingga perlu dua untuk membedakan: benar 250, rumus salah 300.

## 87. Sulit

A memakai modul baru, B masih memakai salinan lama. Untuk n=3, selisih harga A dan B ialah ...

- **A.** 0
- **B.** 50
- **C.** 100
- **D.** 150

**Kunci: B.** A menghitung 300+50=350, B tetap 300. Selisih lima puluh menunjukkan ketidakkonsistenan pemakaian aturan.

## 88. Sulit

Langkah penyelesaian yang lebih kuat daripada sekadar memperbaiki salinan B ialah ...

- **A.** Menambah salinan ketiga sebagai pembanding permanen
- **B.** Menghubungkan kedua halaman ke modul bersama dan menguji batas serta pemanggilan kedua halaman
- **C.** Menghapus seluruh pengujian A
- **D.** Menyamarkan selisih hanya pada tampilan

**Kunci: B.** Sumber aturan tunggal mengurangi penyimpangan di masa depan; uji pemanggilan memastikan kedua halaman benar-benar menggunakan antarmuka baru.

---

**Bacaan 8**

Pseudocode memakai fungsi murni tambah(total,x) yang mengembalikan total+x tanpa mengubah variabel pemanggil. Pemanggil memulai saldo=10. Baris “tambah(saldo,3)” dipanggil sekali tanpa menyimpan hasil. Setelah itu dijalankan “saldo=tambah(saldo,2)”.

## 89. Sulit

Nilai saldo akhirnya ialah ...

- **A.** 10
- **B.** 13
- **C.** 12
- **D.** 15

**Kunci: C.** Panggilan pertama menghasilkan tiga belas tetapi diabaikan, sehingga saldo tetap sepuluh. Panggilan kedua menyimpan sepuluh tambah dua menjadi dua belas.

## 90. Sulit

Perubahan yang membuat kedua penambahan tersimpan ialah ...

- **A.** Panggil tambah(saldo,3) dua kali tanpa menyimpan
- **B.** Ubah nama saldo tanpa mengubah penugasan
- **C.** Cetak angka tiga belas sebelum panggilan kedua
- **D.** Ganti panggilan pertama menjadi saldo=tambah(saldo,3)

**Kunci: D.** Nilai kembalian perlu ditugaskan kepada saldo. Setelah itu saldo tiga belas dan panggilan berikutnya menghasilkan lima belas.

## 91. Sulit

Mengapa hasil tiga belas dari panggilan pertama tidak otomatis mengubah saldo?

- **A.** Semua fungsi pasti tidak bisa menghasilkan nilai
- **B.** Tiga tidak termasuk bilangan sah
- **C.** Nama total dan saldo harus sama agar penjumlahan berlaku
- **D.** Kontrak menyatakan fungsi tidak mengubah variabel pemanggil; ia hanya mengembalikan nilai

**Kunci: D.** Parameter lokal dan nilai kembalian tidak sama dengan penugasan ke variabel pemanggil. Kontrak fungsi murni menentukan perilakunya.

## 92. Sulit

Jika seorang pengembang mengganti fungsi agar juga mengubah saldo global, pengujian lama perlu diperbarui karena ...

- **A.** Semua nama fungsi harus ditulis ulang dengan huruf kapital
- **B.** Penjumlahan tidak lagi dapat dihitung
- **C.** Semua pemanggilan pasti menjadi lebih cepat
- **D.** Efek samping baru mengubah kontrak yang sebelumnya hanya mengembalikan nilai

**Kunci: D.** Perubahan efek terhadap keadaan program dapat mengubah hasil seluruh alur. Ini perubahan perilaku, bukan sekadar penyederhanaan penulisan.

---

**Bacaan 9**

Fungsi posisi(data,target) memeriksa elemen dari kiri ke kanan dan mengembalikan nomor posisi kecocokan pertama, dihitung mulai 1. Jika tidak ada, hasilnya 0. Daftar dapat kosong dan boleh memiliki nilai berulang. Data L=[5,8,5,9].

## 93. Sulit

Hasil posisi(L,5) dan posisi(L,7) berturut-turut ialah ...

- **A.** 1 dan 4
- **B.** 1 dan 0
- **C.** 3 dan 4
- **D.** 3 dan 0

**Kunci: B.** Kecocokan pertama lima berada di posisi satu, bukan posisi tiga; tujuh tidak ada sehingga penanda tidak ditemukan ialah nol.

## 94. Sulit

Versi yang terus mengganti hasil setiap kali cocok hingga akhir akan menghasilkan apa untuk posisi(L,5)?

- **A.** 2, karena menghitung banyak kecocokan
- **B.** 3, sehingga melanggar janji kecocokan pertama
- **C.** 0, karena ada dua kecocokan
- **D.** 1, sehingga pasti setara pada semua daftar

**Kunci: B.** Pembaruan terus-menerus menyimpan posisi kecocokan terakhir, yaitu tiga. Ini berbeda dari kontrak yang meminta posisi pertama.

## 95. Sulit

Mengapa memakai posisi 0 sebagai penanda tidak ditemukan tidak bertabrakan dengan posisi sah pada kontrak ini?

- **A.** Nilai target tidak pernah nol
- **B.** Daftar selalu memiliki elemen nol
- **C.** Posisi sah mulai 1, sehingga 0 berada di luar rentang posisi elemen
- **D.** Semua posisi harus genap

**Kunci: C.** Penanda dipilih di luar ruang posisi yang sah. Yang dibedakan ialah nomor posisi, bukan nilai elemen yang dapat saja nol.

## 96. Sulit

Apa hasil posisi([],5) yang sesuai kontrak?

- **A.** 0
- **B.** 1
- **C.** 5
- **D.** Tidak boleh dipanggil karena daftar kosong dilarang

**Kunci: A.** Kontrak secara eksplisit mengizinkan daftar kosong dan tidak ada kecocokan di dalamnya, sehingga hasil penanda nol.

---

**Bacaan 10**

Fungsi gabung_unik(A,B) seharusnya membaca A lalu B, menambahkan nilai hanya pada kemunculan pertamanya, dan mengembalikan daftar baru. A serta B tidak diubah. Contoh A=[2,1,2], B=[1,3]. Tidak ada pengurutan dalam kontrak.

## 97. Sulit

Keluaran yang benar untuk contoh ialah ...

- **A.** [2,1,3]
- **B.** [1,2,3]
- **C.** [2,3]
- **D.** [2,1,2,1,3]

**Kunci: A.** Pembacaan berurutan menemukan nilai baru dua, lalu satu, lalu tiga. Pengulangan dilewati tanpa mengurutkan.

## 98. Sulit

Masukan mana paling langsung menunjukkan perbedaan kontrak itu dari implementasi yang mengurutkan nilai unik?

- **A.** A=[], B=[]
- **B.** A=[1,2], B=[3]
- **C.** A=[3,1], B=[]
- **D.** A=[1], B=[1]

**Kunci: C.** Kontrak mempertahankan [3,1], sedangkan pengurutan memberi [1,3]. Pilihan lain tetap dapat menghasilkan urutan sama pada kedua cara.

## 99. Sulit

Pengembang memakai A sebagai daftar hasil lalu menambah nilai baru dari B ke A. Mengapa itu tetap bermasalah meski hasil akhirnya tampak benar?

- **A.** Keluaran unik selalu harus diurutkan
- **B.** Daftar masukan A berubah padahal kontrak menjanjikan tidak mengubahnya
- **C.** Daftar B pasti otomatis terhapus
- **D.** Nilai baru tidak pernah boleh ditambahkan ke daftar mana pun

**Kunci: B.** Efek terhadap masukan merupakan bagian kontrak. Hasil yang tampak sama tidak meniadakan pelanggaran keadaan yang dijanjikan.

## 100. Sulit

Rangkaian uji yang paling lengkap untuk kontrak ini perlu memeriksa ...

- **A.** Nilai keluaran, urutan, pengulangan, kasus kosong, dan keutuhan kedua masukan
- **B.** Hanya panjang nama kedua parameter
- **C.** Hanya banyak elemen hasil pada satu contoh
- **D.** Hanya apakah program menampilkan sesuatu

**Kunci: A.** Kontrak mencakup beberapa sifat yang independen; pengujian satu jumlah tidak dapat memastikan urutan dan efek terhadap masukan benar.
