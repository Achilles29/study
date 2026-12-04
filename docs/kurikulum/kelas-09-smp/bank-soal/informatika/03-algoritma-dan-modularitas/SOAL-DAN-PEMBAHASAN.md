# Algoritma dan modularitas — kelas 9 SMP

Bacaan bersama ditampilkan sekali untuk pertanyaan di bawahnya. Di CSV dan aplikasi, setiap soal tetap menyertakan bacaan lengkap.

## 1. Mudah

Petunjuk menata buku dimulai dengan “pilih yang cocok”, tanpa menjelaskan cocok berdasarkan apa. Kekurangan utamanya ialah ...

- **A.** Kriteria tindakan belum dapat diperiksa secara jelas
- **B.** Urutan langkah tidak pernah diperlukan
- **C.** Petunjuk terlalu banyak menggunakan bilangan
- **D.** Semua buku harus memiliki warna sama

**Kunci: A.** Algoritma memerlukan aturan yang dapat dilaksanakan dan diperiksa, bukan pilihan yang maknanya belum disepakati.

## 2. Mudah

Mengapa tugas aplikasi perlu dibagi menurut tanggung jawab yang jelas?

- **A.** Agar semua bagian memiliki panjang kode sama
- **B.** Agar hubungan masukan, proses, dan hasil tiap bagian dapat dipahami
- **C.** Agar setiap bagian harus dibuat orang berbeda
- **D.** Agar pengujian tidak diperlukan

**Kunci: B.** Pembagian bermakna membantu memahami dan menguji bagian tanpa sekadar memperbanyak potongan kode.

## 3. Mudah

Dalam algoritma, percabangan digunakan ketika ...

- **A.** Semua nilai harus diurutkan
- **B.** Tindakan bergantung pada suatu kondisi
- **C.** Program hanya boleh menerima satu masukan
- **D.** Setiap langkah harus selalu diulang dua kali

**Kunci: B.** Percabangan memilih tindakan berdasarkan hasil pemeriksaan kondisi yang dinyatakan.

## 4. Mudah

Perintah “ulangi untuk setiap kartu” terutama menyatakan ...

- **A.** Pengulangan terhadap kumpulan masukan
- **B.** Pencetakan hasil tanpa proses
- **C.** Pemilihan satu kartu acak saja
- **D.** Penghapusan semua kartu sebelum dibaca

**Kunci: A.** Setiap kartu menjadi bagian pemrosesan sesuai langkah yang diulang; syarat pengecualian perlu dituliskan bila ada.

## 5. Mudah

Sebuah modul menerima kode ruang dan mengembalikan kapasitasnya. Kontrak yang perlu diketahui pemanggil meliputi ...

- **A.** Warna tombol simpan saja
- **B.** Jumlah komentar programmer
- **C.** Kode yang didukung dan hasil ketika kode tidak ditemukan
- **D.** Nama pemilik meja

**Kunci: C.** Antarmuka perlu menjelaskan ruang masukan dan perilaku gagal, selain hasil pada kasus biasa.

## 6. Mudah

Tanda panah pada diagram alir paling sering menunjukkan ...

- **A.** Urutan perpindahan pelaksanaan
- **B.** Nilai skor yang selalu bertambah
- **C.** Banyak siswa di kelas
- **D.** Kapasitas memori pasti

**Kunci: A.** Panah menghubungkan langkah sesuai arah alur; jumlah data tidak dapat disimpulkan hanya dari panah.

## 7. Mudah

Jika langkah B memakai hasil A, apa ketergantungan dasarnya?

- **A.** B wajib selesai sebelum A dimulai
- **B.** A harus membaca hasil final B terlebih dahulu
- **C.** Kedua langkah tidak mungkin berkaitan
- **D.** Hasil A harus tersedia sebelum B menggunakannya

**Kunci: D.** Urutan perlu memenuhi kebutuhan data, bukan ditentukan hanya oleh posisi nama langkah dalam daftar.

## 8. Mudah

Mengapa perintah awal variabel tidak boleh dibiarkan sebagai tebakan?

- **A.** Hasil penelusuran dapat bergantung pada keadaan awal
- **B.** Nama variabel menentukan nilainya
- **C.** Nilai awal tidak pernah memengaruhi hasil
- **D.** Semua variabel selalu otomatis nol pada semua notasi

**Kunci: A.** Pseudocode perlu menyatakan keadaan yang dibutuhkan agar pelaksana tidak menafsirkan nilai awal secara berbeda.

## 9. Mudah

Fungsi hitung_denda dipakai dua halaman dengan aturan sama. Rancangan yang mengurangi duplikasi ialah ...

- **A.** Mengubah rumus di setiap halaman secara diam-diam
- **B.** Dua salinan yang tidak pernah diuji bersama
- **C.** Menghapus hasil perhitungan dari kedua halaman
- **D.** Satu implementasi yang dihubungkan melalui antarmuka yang disepakati

**Kunci: D.** Pemakaian bersama mengurangi penyimpangan aturan, tetapi hubungan pemanggil dan fungsi tetap perlu diuji.

## 10. Mudah

Apa arti syarat “masukan berupa daftar terurut naik”?

- **A.** Pemanggil harus memenuhi urutan itu sebelum memakai algoritma yang bergantung padanya
- **B.** Semua nilai harus sama
- **C.** Algoritma boleh menganggap semua daftar acak sudah terurut
- **D.** Daftar harus selalu berisi tepat sepuluh elemen

**Kunci: A.** Prasyarat merupakan kondisi penggunaan yang perlu dipenuhi agar penalaran algoritma berlaku.

## 11. Mudah

Instruksi “simpan hasil” harus memperjelas ...

- **A.** Nilai yang disimpan dan tempat penyimpanannya
- **B.** Nama seluruh pengguna internet
- **C.** Jumlah lembar buku catatan
- **D.** Merek perangkat yang paling mahal

**Kunci: A.** Tindakan menyimpan belum operasional jika nilai dan tujuan penyimpanannya tidak ditentukan.

## 12. Mudah

Mengapa langkah validasi ditempatkan sebelum perhitungan yang mensyaratkan masukan sah?

- **A.** Agar perhitungan tidak memakai data yang melanggar syaratnya
- **B.** Agar hasil ditentukan sebelum masukan
- **C.** Agar pengguna tidak boleh memperbaiki kesalahan
- **D.** Agar semua data harus dibuang

**Kunci: A.** Validasi mendukung pemenuhan prasyarat. Jika gagal, alur perlu memakai penanganan yang sesuai, bukan langsung menghitung.

## 13. Mudah

Sebuah algoritma memeriksa semua pasangan peserta untuk mencari jadwal bentrok. Tindakan yang tidak cukup menggantikannya ialah ...

- **A.** Memeriksa pasangan pertama saja tanpa alasan bahwa lainnya terwakili
- **B.** Menyimpan hasil pemeriksaan
- **C.** Mencatat aturan bentrok yang jelas
- **D.** Menguji jadwal yang sama waktunya

**Kunci: A.** Tujuan seluruh pasangan memerlukan cakupan yang sesuai; satu pasangan tidak mewakili semua kombinasi tanpa dasar khusus.

## 14. Mudah

Apa kegunaan menelusuri algoritma dengan tabel nilai variabel?

- **A.** Menjamin program tidak pernah salah pada masukan lain
- **B.** Melihat perubahan keadaan pada setiap langkah
- **C.** Menentukan hasil tanpa menjalankan langkah
- **D.** Menggantikan definisi kebutuhan

**Kunci: B.** Penelusuran memperjelas alur pada masukan tertentu, tetapi cakupannya tetap berbeda dari pembuktian untuk seluruh masukan.

## 15. Mudah

Perulangan “selama ada tugas tersisa” membutuhkan ...

- **A.** Nama tugas harus berurutan abjad
- **B.** Cara menentukan dan memperbarui tugas yang belum selesai
- **C.** Setiap tugas wajib dikerjakan dua kali
- **D.** Jumlah tugas harus selalu genap

**Kunci: B.** Kondisi berhenti harus dapat diperiksa dan keadaan perlu berubah agar penyelesaian dapat dicapai.

## 16. Mudah

Dua modul memiliki nama sama tetapi kontrak hasil berbeda. Sebelum menggantikan yang satu dengan lainnya, tim perlu ...

- **A.** Memilih yang namanya dicetak lebih besar
- **B.** Memeriksa kesesuaian perilaku dengan kebutuhan pemanggil
- **C.** Menganggap nama sama menjamin dapat ditukar
- **D.** Menghapus semua uji lama

**Kunci: B.** Kesamaan nama tidak menyatakan kesamaan hasil, jenis data, penanganan gagal, atau efek terhadap keadaan.

## 17. Mudah

Alur yang benar ketika validasi gagal adalah ...

- **A.** Menangani kegagalan sesuai kontrak sebelum melanjutkan proses yang membutuhkan data sah
- **B.** Mengganti kegagalan dengan angka acak
- **C.** Mengabaikan pengguna tanpa status
- **D.** Tetap menghitung seolah validasi berhasil

**Kunci: A.** Percabangan kegagalan merupakan bagian algoritma yang perlu didefinisikan, bukan hasil yang boleh disamarkan.

## 18. Mudah

Mengapa satu contoh berhasil belum membuktikan semua kasus benar?

- **A.** Contoh berhasil selalu tidak berguna
- **B.** Algoritma tidak dapat diuji
- **C.** Masukan lain dapat melewati cabang atau batas yang belum diuji
- **D.** Semua masukan pasti identik

**Kunci: C.** Pengujian perlu mencakup jenis dan batas masukan yang relevan. Satu contoh memberi bukti terbatas, bukan jaminan universal.

## 19. Mudah

Modul yang hanya menyajikan laporan sebaiknya menerima ...

- **A.** Seluruh data rahasia meskipun tidak diperlukan
- **B.** Nilai yang maknanya berubah tanpa pemberitahuan
- **C.** Hasil yang diperlukan dalam format yang jelas
- **D.** Urutan parameter yang selalu diacak

**Kunci: C.** Antarmuka disesuaikan tanggung jawab sehingga penyajian dapat dipisahkan dari perhitungan dan penggunaan data yang tidak perlu.

## 20. Mudah

Algoritma mencari nilai terkecil, tetapi langkah perbandingannya selalu mempertahankan yang lebih besar. Ketidaksesuaian terdapat antara ...

- **A.** Bahasa pengantar dan merek meja
- **B.** Nama berkas dan warna layar
- **C.** Ukuran tombol dan jumlah penonton
- **D.** Tujuan dan aturan pemilihan nilai

**Kunci: D.** Aturan perbandingan harus mempertahankan kandidat yang sesuai tujuan, bukan kebalikannya.

## 21. Mudah

Apa manfaat uji integrasi setelah tiap bagian diuji sendiri?

- **A.** Menjamin nama semua fungsi sama
- **B.** Memeriksa apakah hasil satu bagian dapat dipakai bagian berikutnya sesuai kesepakatan
- **C.** Membuktikan semua pengguna pasti puas
- **D.** Menghapus kebutuhan uji batas

**Kunci: B.** Kesalahan format, satuan, atau urutan dapat muncul pada hubungan bagian walaupun masing-masing lolos uji terpisah.

## 22. Mudah

Mengapa penanda “tidak ditemukan” sebaiknya tidak bertabrakan dengan hasil sah?

- **A.** Agar semua angka nol dilarang dalam program
- **B.** Agar daftar wajib diurutkan menurun
- **C.** Agar pemanggil dapat membedakan kegagalan dari nilai yang benar
- **D.** Agar setiap pencarian pasti berhasil

**Kunci: C.** Representasi status yang jelas mencegah satu nilai ditafsirkan sebagai dua keadaan berbeda tanpa pembeda.

## 23. Mudah

Aturan seri diperlukan pada pemilihan “dua nilai tertinggi” terutama ketika ...

- **A.** Semua calon berbeda nilainya
- **B.** Tidak ada nilai yang dibaca
- **C.** Beberapa calon memiliki nilai utama yang sama pada batas pilihan
- **D.** Masukan hanya satu calon dan dua pilihan wajib

**Kunci: C.** Pemecah seri membuat hasil dapat ditentukan konsisten ketika nilai utama belum membedakan calon yang bersaing pada batas.

## 24. Mudah

Satu proses mengubah daftar yang juga dipakai modul lain. Informasi ini perlu ...

- **A.** Diganti dengan komentar tentang warna
- **B.** Dianggap tidak mungkin terjadi
- **C.** Disembunyikan agar antarmuka singkat
- **D.** Dinyatakan dalam kontrak karena dapat memengaruhi pemanggil lain

**Kunci: D.** Efek terhadap masukan atau keadaan bersama merupakan bagian perilaku yang perlu diketahui dan diuji.

## 25. Mudah

Modul A menunggu hasil final B, sementara B menunggu hasil final A sebelum mulai. Masalahnya ialah ...

- **A.** Ketergantungan melingkar yang menghalangi langkah awal
- **B.** Kedua hasil pasti nol
- **C.** Semua tugas dapat langsung selesai
- **D.** Jumlah parameter selalu terlalu sedikit

**Kunci: A.** Tidak ada hasil awal yang tersedia untuk memulai sesuai syarat tersebut, sehingga hubungan perlu dirancang ulang.

## 26. Mudah

Jika tujuan mencari semua buku terlambat, keluaran yang sesuai ialah ...

- **A.** Daftar seluruh buku yang memenuhi definisi keterlambatan
- **B.** Hanya jumlah rak perpustakaan
- **C.** Hanya buku pertama yang kebetulan dibaca
- **D.** Satu nama acak tanpa pemeriksaan

**Kunci: A.** Keluaran harus mengikuti kebutuhan semua kecocokan, berbeda dari tugas mencari satu contoh.

## 27. Mudah

Mengapa algoritma perlu menjelaskan apakah batas akhir pengulangan ikut diproses?

- **A.** Batas hanya berlaku pada nama variabel
- **B.** Setiap batas akhir pasti tidak pernah termasuk
- **C.** Perbedaan itu dapat mengubah jumlah langkah dan hasil
- **D.** Semua pengulangan selalu tepat sepuluh kali

**Kunci: C.** Notasi yang berbeda dapat memakai konvensi berbeda; penjelasan eksplisit mencegah kesalahan pada titik batas.

## 28. Mudah

Sebuah langkah disebut dapat dipakai ulang jika ...

- **A.** Kode harus disalin ke setiap tempat
- **B.** Aturannya dapat diterapkan pada masukan lain yang memenuhi kontraknya
- **C.** Hasilnya wajib sama untuk semua masukan
- **D.** Modul tidak pernah memerlukan pemeliharaan

**Kunci: B.** Pemakaian ulang mempertahankan aturan umum melalui antarmuka, bukan memaksa hasil identik untuk kebutuhan berbeda.

## 29. Mudah

Dalam peninjauan algoritma, contoh tandingan berguna untuk ...

- **A.** Menentukan nama fungsi paling menarik
- **B.** Mengganti tujuan dengan tebakan
- **C.** Menunjukkan klaim umum yang gagal pada satu masukan sah
- **D.** Membuktikan setiap masukan selalu benar dari satu hasil

**Kunci: C.** Satu kasus sah yang bertentangan cukup membantah klaim “selalu”, meskipun belum menentukan seluruh perbaikan.

## 30. Mudah

Petunjuk untuk komputer dan untuk teman memiliki kebutuhan bersama, yaitu ...

- **A.** Selalu ditulis memakai satu bahasa pemrograman tertentu
- **B.** Harus bergantung pada tebakan pembaca
- **C.** Tidak boleh memiliki percabangan
- **D.** Langkah dan kondisi cukup jelas bagi pelaksananya

**Kunci: D.** Algoritma dapat direpresentasikan dengan beragam cara, tetapi ketepatan makna dan urutan tetap penting.

## 31. Sedang

Atur s=2. Untuk setiap x pada [1,3,2], ganti s dengan s+x. Nilai akhir s ialah ...

- **A.** 8
- **B.** 7
- **C.** 12
- **D.** 6

**Kunci: A.** Keadaan awal dua ditambah satu, tiga, dan dua menghasilkan delapan.

## 32. Sedang

Atur n=0. Baca [4,7,8,3], tambah n satu jika x genap. Nilai akhirnya ...

- **A.** 2
- **B.** 4
- **C.** 3
- **D.** 1

**Kunci: A.** Empat dan delapan genap; tujuh serta tiga tidak menambah pencacah.

## 33. Sedang

Fungsi potong(x,b) mengembalikan b jika x lebih besar dari b, selain itu x. Hasil potong(9,6) ialah ...

- **A.** 15
- **B.** 6
- **C.** 9
- **D.** 3

**Kunci: B.** Sembilan melebihi batas enam sehingga nilai yang dikembalikan adalah batas enam.

## 34. Sedang

Atur a=3 dan b=5. Jalankan a=b, lalu b=a. Hasilnya ...

- **A.** a=5 dan b=5
- **B.** a=3 dan b=5
- **C.** a=3 dan b=3
- **D.** a=5 dan b=3

**Kunci: A.** Penugasan pertama mengubah a menjadi lima. Penugasan kedua membaca a yang baru, sehingga kedua nilai lima; ini bukan pertukaran.

## 35. Sedang

Cara menukar a dan b tanpa kehilangan nilai awal ialah ...

- **A.** Isi a dengan a lalu b dengan b
- **B.** Hapus a sebelum nilainya disimpan
- **C.** Isi a dengan b lalu isi b dengan a
- **D.** Simpan a ke variabel sementara, isi a dengan b, lalu b dengan nilai sementara

**Kunci: D.** Variabel sementara mempertahankan nilai lama a ketika a diisi nilai b.

## 36. Sedang

Daftar posisi mulai 1 ialah [6,2,9]. Perulangan mencetak posisi 1 sampai 3, termasuk kedua batas. Nilai yang dicetak berurutan ialah ...

- **A.** 6,2
- **B.** 1,2,3
- **C.** 2,9
- **D.** 6,2,9

**Kunci: D.** Batas inklusif memproses seluruh tiga posisi; yang dicetak adalah nilai pada posisi, bukan nomor posisinya.

## 37. Sedang

Fungsi sah(x) mengembalikan benar jika 1≤x≤4. Pasangan uji batas luar dan dalam bagian atas ialah ...

- **A.** 2 dan 3
- **B.** 0 dan 1
- **C.** 4 dan 5
- **D.** 1 dan 2

**Kunci: C.** Empat tepat pada batas sah atas, sedangkan lima tepat di luarnya; pasangan ini menguji perubahan status di sisi atas.

## 38. Sedang

Dalam antrean [A,B,C], satu elemen depan dilayani lalu D ditambahkan ke belakang. Keadaan antrean baru ialah ...

- **A.** [A,B,D]
- **B.** [D,B,C]
- **C.** [B,C,D]
- **D.** [C,B,D]

**Kunci: C.** A keluar dari depan; B dan C tetap berurutan, lalu D masuk di belakang.

## 39. Sedang

Fungsi kali_dua(x) mengembalikan 2x. Fungsi kurang_satu(x) mengembalikan x−1. Nilai kali_dua(kurang_satu(5)) ialah ...

- **A.** 10
- **B.** 9
- **C.** 8
- **D.** 6

**Kunci: C.** Fungsi dalam menghasilkan empat, kemudian dikalikan dua menjadi delapan.

## 40. Sedang

Program memeriksa semua data meskipun hanya membutuhkan satu kecocokan. Jika tujuannya diubah menjadi seluruh kecocokan, apa yang harus disediakan?

- **A.** Penghentian pada hasil pertama
- **B.** Penghapusan semua hasil sebelum akhir
- **C.** Tempat menyimpan setiap hasil yang lolos dan pemrosesan sampai semua selesai
- **D.** Hanya satu nilai yang terus ditimpa tanpa daftar

**Kunci: C.** Tujuan semua hasil memerlukan pengumpulan, bukan hanya melanjutkan pemeriksaan sambil kehilangan kecocokan sebelumnya.

## 41. Sedang

Atur total=0; baca [2,−1,5]. Jika x negatif, lewati; jika tidak, tambahkan x. Hasilnya ...

- **A.** 6
- **B.** 8
- **C.** 7
- **D.** 5

**Kunci: C.** Minus satu dilewati sehingga hanya dua dan lima dijumlahkan menjadi tujuh.

## 42. Sedang

Satu pengulangan menjalankan tiga langkah tetap, masing-masing sekali, untuk empat data. Banyak pelaksanaan langkah tetap itu seluruhnya ialah ...

- **A.** 12
- **B.** 4
- **C.** 3
- **D.** 7

**Kunci: A.** Tiga langkah per data dikalikan empat data menghasilkan dua belas pelaksanaan.

## 43. Sedang

Program memilih maksimum dengan nilai awal elemen pertama pada daftar tidak kosong. Mengapa ini dapat menangani daftar seluruhnya negatif?

- **A.** Elemen pertama pasti maksimum
- **B.** Kandidat awal benar-benar anggota data, bukan angka nol yang mungkin lebih besar dari semuanya
- **C.** Daftar negatif tidak pernah memerlukan perbandingan
- **D.** Semua nilai negatif otomatis diubah positif

**Kunci: B.** Awal yang berasal dari data memberi kandidat sah, lalu perbandingan dengan elemen lain menentukan maksimum sebenarnya.

## 44. Sedang

Atur x=1. Ulangi tiga kali: x=2×x. Hasil akhirnya ...

- **A.** 6
- **B.** 9
- **C.** 8
- **D.** 7

**Kunci: C.** Nilai berubah satu menjadi dua, empat, lalu delapan; penggandaan berulang bukan penambahan dua tiga kali.

## 45. Sedang

Jika dua modul memakai kilometer dan meter, penghubung perlu ...

- **A.** Menyamakan satuan atau melakukan konversi yang jelas sebelum nilai digunakan
- **B.** Menghapus satuan dari kedua hasil
- **C.** Menganggap angka sama berarti jarak sama
- **D.** Mengganti nama fungsi saja

**Kunci: A.** Kesamaan jenis bilangan tidak menjamin kesamaan makna besaran. Konversi harus sesuai antarmuka.

## 46. Sedang

Pencarian pertama pada [5,8,5] mengembalikan posisi 1. Pencarian terakhir mengembalikan posisi ...

- **A.** 5
- **B.** 3
- **C.** 2
- **D.** 1

**Kunci: B.** Nilai lima muncul pada posisi pertama dan ketiga; tugas terakhir mempertahankan posisi tiga.

## 47. Sedang

Pada perulangan, s=0 ditempatkan di dalam setiap langkah sebelum menambah x. Untuk [2,4,7], s terakhir ialah ...

- **A.** 13
- **B.** 7
- **C.** 6
- **D.** 0

**Kunci: B.** Setiap awal langkah menghapus hasil sebelumnya, sehingga akhir hanya menyimpan elemen terakhir tujuh.

## 48. Sedang

Fungsi dapat mengembalikan angka atau status gagal. Pemanggil hendak mengalikan hasil dengan dua. Langkah yang diperlukan ialah ...

- **A.** Lakukan perkalian pada semua jenis hasil tanpa pemeriksaan
- **B.** Anggap gagal selalu sama dengan nol tanpa aturan
- **C.** Ubah status gagal menjadi dua secara diam-diam
- **D.** Periksa keberhasilan sebelum melakukan operasi numerik

**Kunci: D.** Operasi numerik memerlukan hasil angka. Cabang gagal harus ditangani sesuai kontrak yang telah disepakati.

## 49. Sedang

Data [3,3,5] disaring dengan syarat x minimal 3 dan urutan serta pengulangan dipertahankan. Hasilnya ...

- **A.** [5,3,3]
- **B.** [3,5]
- **C.** [5]
- **D.** [3,3,5]

**Kunci: D.** Ketiga elemen lolos, termasuk kedua kemunculan tiga; penyaringan tidak sama dengan penghapusan duplikat atau pengurutan.

## 50. Sedang

Jika fungsi pencetak hanya menampilkan total tanpa mengembalikan nilai, bagian lain yang perlu memakai total sebaiknya ...

- **A.** Menganggap tulisan layar otomatis menjadi angka di variabel
- **B.** Menghapus semua perhitungan
- **C.** Mengganti warna angka agar dapat dikalikan
- **D.** Memakai antarmuka yang mengembalikan nilai total dengan jelas

**Kunci: D.** Tindakan menampilkan berbeda dari pemberian nilai kepada pemanggil. Antarmuka perlu sesuai kebutuhan pengolahan berikutnya.

## 51. Sedang

Syarat lulus ialah skor minimal 70 dan tugas lengkap. Skor 90 tetapi tugas belum lengkap menghasilkan ...

- **A.** Belum lulus menurut syarat itu
- **B.** Tidak dapat ditentukan meskipun kedua keadaan diketahui
- **C.** Lulus karena skor menggantikan semua syarat
- **D.** Lulus jika nama peserta lebih pendek

**Kunci: A.** Kata dan mensyaratkan kedua kondisi. Skor tinggi tidak menghapus kewajiban tugas lengkap.

## 52. Sedang

Sebuah alur menyimpan hasil lalu menghapus masukan asli. Kebutuhan menyatakan masukan harus tetap utuh. Apa masalahnya?

- **A.** Hasil benar selalu mengizinkan seluruh perubahan
- **B.** Masukan tidak pernah bisa dibaca lagi oleh program apa pun
- **C.** Efek tindakan melanggar kontrak meskipun hasil mungkin benar
- **D.** Penghapusan membuat semua hasil otomatis lebih tepat

**Kunci: C.** Kebenaran perilaku mencakup syarat keadaan data, bukan hanya nilai keluaran pada satu contoh.

## 53. Sedang

Untuk daftar panjang n, algoritma membaca setiap elemen tepat sekali dan tidak mengulang pemeriksaan. Banyak pembacaan ialah ...

- **A.** n
- **B.** n×n pada semua kasus
- **C.** Selalu 1
- **D.** n+1 pada semua kasus

**Kunci: A.** Definisi tepat sekali per elemen memberi satu pembacaan untuk masing-masing dari n elemen.

## 54. Sedang

Atur k=0. Selama k<3, tambahkan k satu lalu catat k. Daftar catatannya ialah ...

- **A.** [0,1,2]
- **B.** [0,1,2,3]
- **C.** [3]
- **D.** [1,2,3]

**Kunci: D.** Penambahan mendahului pencatatan, dan kondisi diperiksa kembali sebelum langkah berikutnya; hasilnya satu, dua, tiga.

## 55. Sedang

Algoritma mencari semua jadwal berbenturan. Contoh uji dua kegiatan yang mulai bersamaan berguna untuk ...

- **A.** Menentukan warna kalender
- **B.** Menggantikan definisi benturan
- **C.** Memeriksa penanganan kasus waktu yang sama
- **D.** Menjamin seluruh kemungkinan jadwal sudah terbukti benar

**Kunci: C.** Kasus waktu sama menguji batas yang relevan, tetapi tidak otomatis mencakup semua pola pertemuan jadwal.

## 56. Sedang

Nama parameter diubah konsisten tanpa mengubah makna, posisi, dan operasi. Untuk pemanggilan berdasarkan posisi, hasil seharusnya ...

- **A.** Selalu bertambah satu
- **B.** Selalu berbalik tanda
- **C.** Tetap sama
- **D.** Selalu menjadi teks

**Kunci: C.** Pergantian nama internal yang konsisten tidak mengubah operasi. Asumsi ini tidak membahas pemanggilan menggunakan nama parameter.

## 57. Sedang

Modul baca menghasilkan teks angka “12”. Modul hitung mengharapkan bilangan 12. Bagian penghubung yang sesuai ialah ...

- **A.** Menghapus data sebelum mengonversi
- **B.** Menganggap semua teks otomatis sama dengan bilangan
- **C.** Konversi dan validasi teks ke bilangan sesuai aturan
- **D.** Menambahkan angka satu ke panjang teks sebagai pengganti

**Kunci: C.** Representasi teks dan bilangan perlu dihubungkan melalui proses yang jelas, termasuk penanganan teks yang tidak dapat diubah.

## 58. Sedang

Atur daftar hasil kosong. Untuk tiap x pada [1,2,3], jika x ganjil tambahkan x×x. Hasilnya ...

- **A.** [1,4,9]
- **B.** [4]
- **C.** [1,3]
- **D.** [1,9]

**Kunci: D.** Elemen satu dan tiga memenuhi ganjil, lalu kuadratnya satu dan sembilan ditambahkan sesuai urutan.

## 59. Sedang

Pengujian perubahan modul perlu memeriksa perilaku lama yang tetap dijanjikan karena ...

- **A.** Nama modul membuktikan kompatibilitas
- **B.** Semua perubahan selalu memperbaiki seluruh hasil
- **C.** Perbaikan baru dapat tanpa sengaja merusak kasus yang sebelumnya benar
- **D.** Kasus lama tidak pernah dipakai lagi

**Kunci: C.** Pemeriksaan regresi membantu menjaga bagian kontrak yang tidak dimaksudkan berubah.

## 60. Sedang

Proses mengurangi banyak tugas tersisa satu pada tiap langkah dan tidak menambah tugas. Jika awalnya lima tugas, proses memerlukan ...

- **A.** 6 langkah pengurangan wajib
- **B.** 5 langkah pengurangan hingga tidak ada tugas
- **C.** 4 langkah karena tugas pertama tidak dihitung
- **D.** Tidak mungkin berhenti

**Kunci: B.** Banyak tugas bergerak lima, empat, tiga, dua, satu, nol; lima pengurangan mencapai keadaan selesai.

---

**Bacaan 1**

Daftar bilangan D=[2,4,7,9] memiliki posisi mulai 1. Program memeriksa pasangan posisi (i,j) dengan i lebih kecil dari j, masing-masing sekali. Pasangan dicatat jika D[i]+D[j]=11. Urutan hasil tidak menjadi syarat. Tidak ada pemakaian posisi yang sama dua kali dalam satu pasangan.

## 61. Sulit

Pasangan nilai yang dicatat ialah ...

- **A.** Hanya 2 dengan 9
- **B.** 2 dengan 2, serta 7 dengan 4
- **C.** 2 dengan 7, serta 4 dengan 9
- **D.** 2 dengan 9, serta 4 dengan 7

**Kunci: D.** Enam pasangan posisi berbeda diperiksa; hanya dua tambah sembilan dan empat tambah tujuh menghasilkan sebelas.

## 62. Sulit

Jika kondisi i<j dihilangkan dan semua i serta j termasuk i=j diperiksa, banyak pasangan posisi yang lolos menjadi ...

- **A.** 6
- **B.** 4
- **C.** 16
- **D.** 2

**Kunci: B.** Setiap pasangan sah muncul dalam dua arah: posisi 1–4 dan 4–1, serta 2–3 dan 3–2. Tidak ada nilai yang dengan dirinya sendiri berjumlah sebelas.

## 63. Sulit

D diganti [2,2,9]. Dengan aturan awal, banyak pasangan posisi yang dicatat ialah ...

- **A.** 0
- **B.** 3
- **C.** 1
- **D.** 2

**Kunci: D.** Posisi satu dan dua sama-sama bernilai dua dan masing-masing dapat dipasangkan dengan posisi tiga. Tujuannya pasangan posisi, bukan pasangan nilai unik.

## 64. Sulit

Mengapa mengganti daftar dengan himpunan nilai unik dapat mengubah jawaban pada contoh terakhir?

- **A.** Nilai dua tidak pernah boleh berulang
- **B.** Pengulangan pada posisi berbeda merupakan informasi yang diperlukan untuk menghitung pasangan posisi
- **C.** Himpunan selalu menambah nilai baru
- **D.** Pasangan posisi selalu sama dengan pasangan nilai unik

**Kunci: B.** Menghapus pengulangan menghilangkan satu posisi bernilai dua, sehingga dua pasangan posisi dapat menyusut menjadi satu pasangan nilai.

---

**Bacaan 2**

Alur laporan memakai modul baca yang menghasilkan daftar teks, ubah yang menghasilkan daftar bilangan atau status gagal, ringkas yang menerima daftar bilangan dan menghasilkan pasangan (jumlah,banyak), serta rata yang menerima pasangan itu. rata hanya boleh membagi jika banyak lebih besar dari nol. Daftar kosong adalah masukan sah bagi ringkas.

## 65. Sulit

Pada daftar teks [“2”,“4”], nilai yang diteruskan ringkas ke rata ialah ...

- **A.** (6,2)
- **B.** (6,0)
- **C.** (3,2)
- **D.** (2,6)

**Kunci: A.** Dua nilai sah dijumlahkan menjadi enam dan dihitung sebagai dua elemen. Urutan pasangan jumlah lalu banyak harus diikuti.

## 66. Sulit

Pada daftar kosong, penanganan yang sesuai sebelum hasil angka ditampilkan ialah ...

- **A.** Anggap banyak satu tanpa catatan
- **B.** Bagi nol dengan nol lalu sebut hasilnya nol
- **C.** Tandai tidak ada data untuk rata-rata karena ringkas menghasilkan (0,0)
- **D.** Kembalikan angka terakhir dari uji terdahulu

**Kunci: C.** Kosong sah untuk ringkas tetapi tidak memberi penyebut positif bagi rata. Syarat pada hubungan modul tetap perlu diperiksa.

## 67. Sulit

Jika ubah mengembalikan gagal untuk satu teks, apa yang salah bila status itu langsung dikirim ke ringkas?

- **A.** ringkas pasti dapat mengubah teks apa pun
- **B.** Semua status gagal otomatis daftar kosong
- **C.** Jenis hasil gagal tidak memenuhi masukan daftar bilangan yang dijanjikan ringkas
- **D.** Pasangan hasil rata selalu tidak relevan

**Kunci: C.** Alur normal hanya boleh dilanjutkan ketika hasil ubah memenuhi prasyarat modul berikutnya; kegagalan memerlukan cabang tersendiri.

## 68. Sulit

Tim mengganti ringkas agar hanya mengembalikan jumlah, tanpa memperbarui rata. Mengapa ini bukan perubahan internal yang bebas dampak?

- **A.** Nama ringkas menjamin hasil tetap pasangan
- **B.** Jumlah sama selalu membuat semua pemanggil tetap benar
- **C.** Semua data selalu panjang dua
- **D.** Bentuk keluaran antarmuka berubah sehingga rata kehilangan informasi banyak data

**Kunci: D.** Informasi pembagi merupakan bagian kontrak. Menghilangkannya memengaruhi pemanggil meskipun penjumlahan masih benar.

---

**Bacaan 3**

Simpul A terhubung ke B dan C; B ke D; C ke D dan E; D ke F; E ke F. Jalur satu arah hanya seperti yang disebut. Program mulai antrean [A] dan himpunan terlihat yang semula hanya berisi A. Ambil simpul depan, catat namanya, lalu masukkan tetangga yang belum terlihat ke belakang menurut abjad dan langsung tandai terlihat. Ulangi sampai antrean kosong.


![Ilustrasi data](gambar/antrean-simpul.png)



## 69. Sulit

Urutan simpul yang dicatat ialah ...

- **A.** A,C,E,F,B,D
- **B.** A,B,D,F,C,E
- **C.** A,B,C,D,D,E,F,F
- **D.** A,B,C,D,E,F

**Kunci: D.** Antrean menjaga urutan penemuan. D sudah ditandai saat dimasukkan dari B, sehingga tidak dimasukkan ulang ketika C diproses.

## 70. Sulit

Sesudah C selesai diproses, isi antrean ialah ...

- **A.** [D,D,E]
- **B.** [F]
- **C.** [D,E]
- **D.** [E,D]

**Kunci: C.** Setelah A antrean B,C; setelah B menjadi C,D; saat C diproses D sudah terlihat dan hanya E ditambahkan, sehingga D,E.

## 71. Sulit

Mengapa penandaan dilakukan saat memasukkan tetangga, bukan menunggu ia keluar antrean?

- **A.** Agar jalur satu arah berubah dua arah
- **B.** Agar antrean selalu berisi satu elemen
- **C.** Mencegah simpul yang sama dimasukkan beberapa kali oleh pendahulu berbeda sebelum sempat diproses
- **D.** Agar semua simpul diproses dua kali

**Kunci: C.** D dapat dijangkau dari B dan C. Penandaan ketika masuk memastikan penemuan berikutnya tidak membuat antrean duplikat.

## 72. Sulit

Dengan semua jalur memerlukan satu langkah, banyak langkah minimum A ke F ialah ...

- **A.** 3
- **B.** 4
- **C.** 5
- **D.** 2

**Kunci: A.** Rute A–B–D–F atau A–C–D–F atau A–C–E–F memakai tiga jalur. Tidak ada jalur dari B atau C langsung ke F.

---

**Bacaan 4**

Dua variabel mulai x=1 dan y=2. Satu putaran menjalankan berurutan: t=x; x=y; y=t+y. Program melakukan tiga putaran. Nilai t menyimpan x lama pada tiap putaran; tidak ada perubahan lain.

## 73. Sulit

Pasangan x,y setelah tiga putaran ialah ...

- **A.** (5,8)
- **B.** (3,5)
- **C.** (2,8)
- **D.** (8,13)

**Kunci: A.** Pasangan berubah (1,2) menjadi (2,3), lalu (3,5), lalu (5,8). Nilai sementara menjaga x lama untuk penjumlahan.

## 74. Sulit

Jika t dihapus dan baris terakhir menjadi y=x+y setelah x=y, pasangan sesudah satu putaran ialah ...

- **A.** (3,2)
- **B.** (2,4)
- **C.** (1,3)
- **D.** (2,3)

**Kunci: B.** Setelah x=y, x sudah bernilai dua. Penjumlahan x+y lalu menghasilkan empat, bukan memakai x lama satu.

## 75. Sulit

Sifat hubungan yang benar sesudah setiap putaran versi asli ialah ...

- **A.** y baru selalu dua kali x lama
- **B.** Kedua nilai baru selalu sama
- **C.** x baru selalu tetap satu
- **D.** x baru sama dengan y lama, dan y baru sama dengan jumlah kedua nilai lama

**Kunci: D.** Urutan penugasan dengan variabel sementara mempertahankan dua nilai lama yang diperlukan untuk hubungan tersebut.

## 76. Sulit

Mengapa menguji hanya keadaan awal x=0,y=0 tidak dapat membedakan versi asli dari versi tanpa t itu?

- **A.** Semua uji yang berbeda pasti identik
- **B.** Nol bukan bilangan sah dalam algoritma apa pun
- **C.** Variabel sementara tidak pernah berpengaruh
- **D.** Kedua versi tetap menghasilkan nol sehingga kesalahan penggunaan nilai lama tidak terlihat pada kasus tersebut

**Kunci: D.** Masukan yang tidak membedakan perilaku dapat kebetulan lolos. Pasangan awal tidak nol diperlukan untuk menyingkap perbedaan ini.

---

**Bacaan 5**

Algoritma merangkum deretan huruf dengan pasangan (huruf,banyak kemunculan berurutan). Contoh masukan A,A,B,B,B,A dibaca dari kiri. Kelompok baru dimulai ketika huruf berubah; kelompok terakhir juga harus disimpan setelah pembacaan selesai. Urutan kelompok dipertahankan.

## 77. Sulit

Hasil ringkasan yang benar ialah ...

- **A.** [(A,3),(B,3)]
- **B.** [(A,2),(B,3),(A,1)]
- **C.** [(B,3),(A,3)]
- **D.** [(A,2),(B,3)]

**Kunci: B.** Kemunculan A terakhir terpisah dari dua A awal karena diselingi B. Ringkasan ini kelompok berurutan, bukan frekuensi seluruh nilai.

## 78. Sulit

Program hanya menyimpan kelompok ketika menemui huruf berbeda dan lupa langkah akhir. Hasilnya pada contoh ialah ...

- **A.** []
- **B.** [(A,2),(B,3)]
- **C.** [(A,3),(B,3)]
- **D.** [(A,2),(B,3),(A,1)]

**Kunci: B.** Perubahan A ke B menyimpan kelompok A awal; B ke A menyimpan B. Kelompok A terakhir tidak diikuti perubahan sehingga hilang tanpa penyimpanan akhir.

## 79. Sulit

Masukan mana membuat versi salah tidak menyimpan satu kelompok pun meskipun masukannya tidak kosong?

- **A.** A,B,C,D
- **B.** Daftar kosong
- **C.** A,B,A,B
- **D.** C,C,C

**Kunci: D.** Pada C,C,C tidak ada perubahan huruf sepanjang pembacaan. Versi salah menyimpan kosong, padahal seharusnya satu kelompok C berjumlah tiga.

## 80. Sulit

Tim mengganti ringkasan dengan tabel frekuensi lalu mencoba membangun ulang urutan awal. Mengapa itu belum cukup?

- **A.** Frekuensi selalu memiliki data lebih banyak daripada masukan
- **B.** Tabel frekuensi tidak dapat memuat angka
- **C.** Frekuensi total tidak menyimpan urutan dan batas kelompok yang dipisahkan huruf lain
- **D.** Semua urutan dengan huruf sama pasti identik

**Kunci: C.** Deret A,A,B,B,B,A dan A,A,A,B,B,B memiliki frekuensi sama tetapi urutan berbeda. Informasi yang hilang tidak bisa dipulihkan hanya dari total.

---

**Bacaan 6**

Dua daftar telah terurut naik: L=[1,4,4] dan R=[2,4,5]. Program membandingkan nilai terdepan yang belum dipakai, memilih yang lebih kecil; jika sama pilih dari L dahulu. Nilai terpilih ditambahkan ke hasil dan posisi hanya daftar asalnya maju satu. Ketika satu daftar habis, salin sisa daftar lain. Semua pengulangan dipertahankan.

## 81. Sulit

Daftar hasil akhirnya ialah ...

- **A.** [1,2,4,4,5]
- **B.** [1,2,4,4,4,5]
- **C.** [1,4,4,2,4,5]
- **D.** [1,2,4,5]

**Kunci: B.** Penggabungan memilih minimum terdepan sambil mempertahankan seluruh enam elemen, termasuk tiga kemunculan nilai empat.

## 82. Sulit

Sesudah dua nilai pertama dipilih, kedua nilai terdepan adalah 4 dan 4. Pada aturan ini, dua pemilihan berikut berasal dari ...

- **A.** L lalu R
- **B.** L lalu L
- **C.** R lalu R
- **D.** R lalu L

**Kunci: B.** Kedua nilai empat di L dipilih lebih dahulu pada seri; setelah satu dipakai, terdepan L masih empat dan tetap menang seri berikutnya.

## 83. Sulit

Jika saat nilai sama kedua posisi sekaligus dimajukan tetapi hasil hanya ditambah satu nilai, apa akibatnya?

- **A.** Jumlah elemen pasti bertambah
- **B.** Semua nilai pasti menjadi terbalik
- **C.** Sebagian pengulangan hilang meskipun hasil yang tersisa mungkin masih terurut
- **D.** Daftar R tidak pernah dibaca

**Kunci: C.** Satu langkah itu mengonsumsi dua elemen tetapi hanya menyimpan satu. Keterurutan saja belum memastikan seluruh data dipertahankan.

## 84. Sulit

Mengapa prasyarat kedua daftar terurut penting untuk cara memilih nilai terdepan?

- **A.** Urutan hanya memengaruhi warna tampilan
- **B.** Nilai yang belum terbaca di belakang tidak boleh lebih kecil daripada bagian depan yang sedang mewakilinya
- **C.** Nilai sama dilarang dalam daftar
- **D.** Semua daftar terurut wajib memiliki panjang sama

**Kunci: B.** Bagian depan merupakan kandidat minimum sisa daftar karena urut. Tanpa sifat ini, nilai kecil di belakang dapat muncul terlambat sehingga hasil tidak terurut.

---

**Bacaan 7**

Daftar tugas awal [A,B,C]. Pada setiap putaran, ambil elemen depan. Jika A, tandai selesai tanpa dikembalikan. Jika B, ubah namanya menjadi A lalu letakkan di belakang. Jika C, ubah menjadi B lalu letakkan di belakang. Tidak ada tugas baru dari luar dan setiap putaran memproses tepat satu elemen.

## 85. Sulit

Isi antrean setelah dua putaran ialah ...

- **A.** [C,A]
- **B.** [C,B]
- **C.** [A,B,C]
- **D.** [A,C]

**Kunci: A.** Putaran satu menyelesaikan A sehingga tersisa B,C. Putaran dua mengambil B, mengubahnya ke A, dan menaruh belakang, menghasilkan C,A.

## 86. Sulit

Banyak putaran sampai antrean kosong ialah ...

- **A.** 3
- **B.** 6
- **C.** 5
- **D.** 4

**Kunci: B.** A membutuhkan satu pemrosesan, B dua, dan C tiga. Total enam; antrean mengatur giliran tanpa mengubah jumlah proses yang diperlukan tiap tugas.

## 87. Sulit

Penjelasan penghentian yang sesuai ialah ...

- **A.** Setiap tugas langsung selesai sekali diproses
- **B.** Antrean wajib berhenti karena namanya hanya satu huruf
- **C.** Panjang antrean selalu turun satu setiap putaran
- **D.** Jumlah bobot tugas dengan A=1,B=2,C=3 turun satu setiap putaran hingga nol

**Kunci: D.** Panjang antrean kadang tetap, tetapi ukuran bobot menurun pada perubahan C ke B, B ke A, maupun penghapusan A, sehingga ada dasar penghentian.

## 88. Sulit

Aturan B keliru diubah menjadi “kembalikan B tanpa perubahan”. Jika masih ada B, apa risikonya?

- **A.** Proses dapat tidak selesai karena B terus masuk kembali tanpa kemajuan
- **B.** Antrean langsung kosong
- **C.** B pasti hilang setelah dua putaran
- **D.** Semua tugas otomatis menjadi C

**Kunci: A.** Tugas B tidak pernah mendekati keadaan selesai pada aturan keliru. Pengurangan ukuran kemajuan yang mendasari penghentian tidak lagi berlaku.

---

**Bacaan 8**

Fungsi batas(x) menerima bilangan bulat dan mengembalikan 0 jika x<0, mengembalikan 10 jika x>10, selain itu x. Fungsi bonus(x) mengembalikan x+3. Rencana awal ialah batas(bonus(x)); rencana baru bonus(batas(x)). Kedua fungsi hanya mengembalikan nilai, tanpa efek samping.

## 89. Sulit

Untuk x=9, hasil rencana awal dan baru berturut-turut ialah ...

- **A.** 10 dan 12
- **B.** 10 dan 10
- **C.** 12 dan 10
- **D.** 12 dan 12

**Kunci: A.** Awal menambah menjadi dua belas lalu membatasi menjadi sepuluh. Baru membatasi sembilan tetap sembilan, lalu menambah menjadi dua belas.

## 90. Sulit

Masukan mana membedakan kedua rencana di sisi batas bawah?

- **A.** 2
- **B.** −5
- **C.** 0
- **D.** 5

**Kunci: B.** Awal mengubah minus lima menjadi minus dua lalu nol. Baru membatasi minus lima menjadi nol lalu menambah menjadi tiga.

## 91. Sulit

Jika keluaran akhir wajib berada antara 0 dan 10, termasuk batas, rencana yang menjaminnya ialah ...

- **A.** Rencana awal karena pembatasan dilakukan terakhir
- **B.** Tidak ada karena bonus selalu membuat negatif
- **C.** Keduanya karena memiliki fungsi yang sama
- **D.** Rencana baru karena pembatasan pertama tidak dapat diubah

**Kunci: A.** Fungsi batas paling luar menentukan rentang hasil akhir. Bonus setelah pembatasan dapat menaikkan hasil melewati sepuluh.

## 92. Sulit

Apa prinsip yang ditunjukkan perbedaan ini?

- **A.** Semua fungsi penambahan harus dihapus
- **B.** Hasil hanya ditentukan nama parameter
- **C.** Modul murni selalu dapat ditukar urutannya
- **D.** Memakai modul yang sama dalam urutan berbeda belum tentu menghasilkan perilaku yang sama

**Kunci: D.** Komposisi mengikuti aliran nilai. Ketiadaan efek samping tidak membuat dua operasi otomatis saling dapat ditukar.

---

**Bacaan 9**

Satu ruang memiliki jadwal A=[08.00,09.00), B=[09.00,10.00), C=[08.30,09.30). Tanda kurung menyatakan waktu mulai termasuk, waktu selesai tidak termasuk. Dua jadwal bentrok jika ada waktu yang tercakup keduanya. Fungsi bentrok memeriksa setiap pasangan sekali, bukan pasangan dengan dirinya sendiri.

## 93. Sulit

Pasangan yang bentrok ialah ...

- **A.** Semua pasangan
- **B.** A–B dan A–C
- **C.** A–B saja
- **D.** A–C dan B–C

**Kunci: D.** A dan B bertemu tepat di batas tanpa waktu bersama. C mencakup sebagian waktu A serta sebagian waktu B.

## 94. Sulit

Syarat yang sesuai untuk dua interval [s1,e1) dan [s2,e2) yang masing-masing memiliki s<e ialah ...

- **A.** s1=e1 dan s2=e2
- **B.** s1<e2 dan s2<e1
- **C.** e1<s1 dan e2<s2
- **D.** s1≤e2 dan s2≤e1

**Kunci: B.** Pertindihan berdurasi positif memerlukan kedua perbandingan ketat. Tanda sama akan keliru memasukkan pertemuan tepat di batas.

## 95. Sulit

Kasus uji paling langsung membedakan perbandingan ketat dari tidak ketat ialah ...

- **A.** Dua jadwal sama persis dengan durasi positif
- **B.** Satu jadwal yang terletak penuh di dalam jadwal lain
- **C.** Dua jadwal yang terpisah satu jam
- **D.** Dua jadwal dengan akhir pertama tepat sama dengan awal kedua

**Kunci: D.** Kasus pertemuan tepat batas tidak bentrok menurut definisi, tetapi dapat salah ditandai jika perbandingan menggunakan kurang dari atau sama dengan.

## 96. Sulit

Modul antarmuka menerima pukul “9:00” sebagai teks. Sebelum memakai perbandingan numerik interval, penghubung perlu ...

- **A.** Menganggap semua format teks otomatis sepadan
- **B.** Mengubah waktu ke representasi bilangan yang konsisten dan memvalidasi batasnya
- **C.** Membandingkan panjang teks sebagai pengganti waktu
- **D.** Menghapus titik dua tanpa aturan lalu menebak satuan

**Kunci: B.** Representasi seperti menit sejak awal hari memudahkan perbandingan yang jelas. Format dan validitas waktu perlu ditetapkan, bukan diasumsikan dari tampilan.

---

**Bacaan 10**

Modul pilih(data,k) mengembalikan k kode dengan skor tertinggi, skor menurun dan kode alfabetis menaik jika seri. Data [(C,8),(A,9),(B,9),(D,7)], k=2. Masukan tidak boleh diubah. k sah antara 0 dan panjang data; di luar itu menghasilkan status gagal. Kode unik.

## 97. Sulit

Hasil yang sesuai ialah ...

- **A.** [B,A]
- **B.** [C,A]
- **C.** [A,B]
- **D.** [A,C]

**Kunci: C.** Skor sembilan milik A dan B tertinggi; seri dipecahkan menurut kode, sehingga A kemudian B.

## 98. Sulit

Implementasi mengurutkan daftar asli di tempat lalu mengambil dua kode. Mengapa hasil [A,B] belum membuktikan kontrak terpenuhi?

- **A.** k=2 berada di luar batas
- **B.** Urutan A,B pasti salah pada skor sembilan
- **C.** Kode tidak pernah boleh diurutkan
- **D.** Masukan berubah padahal kontrak melarang perubahan terhadapnya

**Kunci: D.** Nilai hasil dan efek terhadap masukan merupakan dua syarat berbeda. Keluaran benar dapat menyertai pelanggaran keadaan data.

## 99. Sulit

Untuk k=0, perilaku yang tepat ialah ...

- **A.** Menghasilkan status gagal karena nol selalu dilarang
- **B.** Mengembalikan seluruh kode
- **C.** Memilih kode pertama sebagai pengganti
- **D.** Mengembalikan daftar kosong tanpa mengubah masukan

**Kunci: D.** Kontrak secara eksplisit mengizinkan nol, berarti tidak ada kode yang diminta. Ini berbeda dari k negatif atau melampaui panjang data.

## 100. Sulit

Uji perubahan yang paling lengkap memeriksa ...

- **A.** Hanya apakah judul fungsi tetap sama
- **B.** Isi dan urutan hasil, seri, k nol, k di luar batas, dan keutuhan data sumber
- **C.** Hanya dua kode hasil pada contoh awal
- **D.** Hanya waktu eksekusi satu kali

**Kunci: B.** Kontrak memiliki beberapa dimensi yang dapat gagal terpisah; satu contoh hasil tidak mencakup batas dan efek samping.
