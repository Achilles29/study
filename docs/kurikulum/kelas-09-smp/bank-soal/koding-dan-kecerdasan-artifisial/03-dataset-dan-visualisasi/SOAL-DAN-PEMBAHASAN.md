# Dataset dan visualisasi — kelas 9 SMP

Bacaan bersama ditampilkan sekali untuk pertanyaan di bawahnya. Di CSV dan aplikasi, setiap soal tetap menyertakan bacaan lengkap.

---

**Bacaan 1**

Tim membuat dataset untuk membantu mengenali wadah yang perlu diperiksa. Setiap baris memuat kode wadah, kelembapan dalam persen, dan label yang ditetapkan petugas. Aturan pelabelan latihan: kelembapan minimal 70 diberi label “periksa”, di bawah 70 “biasa”. Data: W1=65/biasa, W2=70/periksa, W3=82/periksa, W4=68/periksa. Angka setelah kode adalah kelembapan, bukan peluang kebenaran model.

## 1. Mudah

Kolom yang menjadi hasil kategori acuan ialah ...

- **A.** Jumlah huruf kode
- **B.** Label petugas
- **C.** Urutan pengetikan
- **D.** Kode wadah saja

**Kunci: B.** Label menyatakan kategori yang dijadikan acuan pada dataset; kode berfungsi sebagai pengenal catatan.

## 2. Mudah

Satuan kelembapan pada data ialah ...

- **A.** Meter
- **B.** Derajat Celsius
- **C.** Persen
- **D.** Detik

**Kunci: C.** Metadata stimulus menyatakan persen, sehingga angka perlu dibaca sebagai kelembapan, bukan besaran lain.

## 3. Mudah

Menurut aturan latihan, nilai tepat 70 masuk kategori ...

- **A.** Selalu data hilang
- **B.** Periksa
- **C.** Tidak memiliki kategori
- **D.** Biasa

**Kunci: B.** Kata minimal mencakup nilai yang sama dengan batas, sehingga tujuh puluh diberi label periksa.

## 4. Sedang

Catatan yang tidak konsisten dengan aturan ialah ...

- **A.** W1
- **B.** W2
- **C.** W3
- **D.** W4

**Kunci: D.** W4 bernilai enam puluh delapan, kurang dari tujuh puluh, sehingga seharusnya biasa menurut aturan yang diberikan.

## 5. Sedang

Jika angka kelembapan terverifikasi benar dan aturan tetap, koreksi label W4 ialah ...

- **A.** Periksa dengan kode baru
- **B.** Ubah semua label menjadi sama
- **C.** Hapus W1
- **D.** Biasa

**Kunci: D.** Perbaikan mengikuti bukti yang sudah dipastikan: nilai W4 berada di bawah ambang, sehingga labelnya biasa.

## 6. Sedang

Sesudah koreksi, banyak label periksa ialah ...

- **A.** 2
- **B.** 4
- **C.** 3
- **D.** 1

**Kunci: A.** W2 dan W3 memenuhi minimal tujuh puluh. W1 serta W4 berada di bawah batas.

## 7. Sulit

Mengapa mengganti kelembapan W4 menjadi 75 hanya agar sesuai label bukan koreksi yang dapat dibenarkan?

- **A.** Anggap label selalu lebih benar daripada pengukuran tanpa memeriksa aturan
- **B.** Nilai terukur sudah dinyatakan benar; mengubahnya tanpa bukti akan memalsukan masukan
- **C.** Hapus semua nilai di bawah 70 agar ketidaksesuaian label tidak terlihat
- **D.** Ubah nilai ke 75 karena menjaga label lama lebih utama daripada pengukuran terverifikasi

**Kunci: B.** Konsistensi harus dicapai dengan mempertahankan fakta yang terverifikasi dan aturan, bukan mengarang nilai yang cocok dengan label lama.

## 8. Sulit

Tim menjadikan kode W1–W4 sebagai satu-satunya masukan untuk mengenali kebutuhan periksa. Kelemahannya ialah ...

- **A.** Menghapus kelembapan memperbaiki tujuan karena kode sudah cukup membedakan baris
- **B.** Kode mengidentifikasi wadah, tetapi tidak dengan sendirinya menyatakan kelembapan atau aturan kondisi
- **C.** Urutan nomor kode selalu menyatakan urutan kelembapan meskipun tidak didefinisikan
- **D.** Kode yang unik sudah menjamin pola kondisi wadah baru dapat diketahui

**Kunci: B.** Pengenal dapat berguna untuk penelusuran, tetapi maknanya berbeda dari ciri kondisi yang mendasari kategori.

## 9. Sulit

Jika aturan ambang resmi latihan diubah menjadi minimal 80, label mana yang perlu berubah dibanding data yang sudah dikoreksi?

- **A.** W3 saja
- **B.** W1 dan W4
- **C.** W2 saja
- **D.** W2 dan W3

**Kunci: C.** W2 tujuh puluh semula periksa lalu menjadi biasa. W3 delapan puluh dua tetap periksa; W1 dan W4 tetap di bawah ambang.

## 10. Sulit

Apa yang harus ikut disimpan ketika aturan berubah?

- **A.** Pertahankan angka ambang lama tetapi tidak mencatat kapan perubahan berlaku
- **B.** Versi aturan dan waktu pelabelan agar kategori lama serta baru dapat ditafsirkan
- **C.** Gabungkan label lama dan baru tanpa membedakan versi karena nama kategorinya sama
- **D.** Simpan label terbaru saja lalu anggap seluruh riwayat memakai aturan baru

**Kunci: B.** Label bergantung pada definisi yang berlaku. Metadata versi menjaga perbedaan sah akibat perubahan aturan tidak tertukar dengan salah input.

---

**Bacaan 2**

Dataset foto daun berisi 80 foto di luar ruang dengan latar terang dan 20 foto di dalam ruang dengan latar gelap. Dari 80 foto luar ruang, 60 berlabel sehat dan 20 rusak. Seluruh 20 foto dalam ruang berlabel rusak. Tujuan sistem adalah mengenali kondisi daun pada kedua lingkungan, bukan mengenali latar foto. Foto berasal dari daun berbeda.


![Ilustrasi data](gambar/cakupan-dataset-daun.png)



## 11. Mudah

Jumlah foto seluruhnya ialah ...

- **A.** 60
- **B.** 80
- **C.** 120
- **D.** 100

**Kunci: D.** Delapan puluh foto luar ruang dan dua puluh dalam ruang menghasilkan seratus foto.

## 12. Mudah

Kategori sasaran sistem ialah ...

- **A.** Nama pengambil foto
- **B.** Terang atau gelapnya latar saja
- **C.** Kondisi daun
- **D.** Urutan penyimpanan

**Kunci: C.** Tujuan menyatakan kondisi daun, sehingga latar merupakan keadaan pengambilan yang perlu dibedakan dari sasaran.

## 13. Mudah

Kondisi yang belum memiliki contoh dalam dataset ialah ...

- **A.** Daun rusak di luar ruang
- **B.** Daun sehat di luar ruang
- **C.** Daun sehat di dalam ruang
- **D.** Daun rusak di dalam ruang

**Kunci: C.** Seluruh foto dalam ruang berlabel rusak, sehingga contoh sehat di dalam ruang belum tersedia.

## 14. Sedang

Banyak foto berlabel rusak ialah ...

- **A.** 80
- **B.** 40
- **C.** 60
- **D.** 20

**Kunci: B.** Dua puluh rusak di luar ruang ditambah dua puluh di dalam ruang menghasilkan empat puluh.

## 15. Sedang

Proporsi foto luar ruang ialah ...

- **A.** 20 persen
- **B.** 80 persen
- **C.** 40 persen
- **D.** 60 persen

**Kunci: B.** Delapan puluh dari seratus foto berasal dari luar ruang, sehingga delapan puluh persen.

## 16. Sedang

Penambahan data yang paling langsung mengisi kombinasi yang hilang ialah ...

- **A.** Memotong metadata tanpa foto baru
- **B.** Foto daun sehat di dalam ruang dengan label terverifikasi
- **C.** Mengganti nama berkas luar ruang
- **D.** Salinan foto rusak dalam ruang yang sama

**Kunci: B.** Kombinasi sehat dan dalam ruang belum ada. Pengisian memerlukan contoh relevan, bukan penggandaan pola yang sudah tersedia.

## 17. Sulit

Apa risiko hubungan latar dengan label pada dataset itu?

- **A.** Hubungan latar dan label membuktikan latar adalah penyebab kondisi daun
- **B.** Jumlah foto cukup besar sehingga petunjuk latar tidak perlu diperiksa
- **C.** Sistem dapat memakai petunjuk latar yang kebetulan terkait label, bukan ciri kondisi daun yang diinginkan
- **D.** Kehadiran dua lingkungan sudah menjamin semua kombinasi kondisi terwakili

**Kunci: C.** Ketiadaan sehat dalam ruang menciptakan hubungan yang tidak diinginkan antara lingkungan dan label; perlu pengujian, bukan asumsi sistem sudah memakai ciri tepat.

## 18. Sulit

Tim menambah 100 salinan foto rusak dalam ruang yang sudah ada. Mengapa jumlah besar belum memperbaiki kekosongan?

- **A.** Jumlah salinan baru mengisi kategori sehat karena total foto sudah bertambah
- **B.** Tidak ada contoh sehat dalam ruang atau keragaman daun baru yang ditambahkan
- **C.** Penambahan itu membuat seluruh kombinasi label-lingkungan terwakili otomatis
- **D.** Salinan memenuhi keragaman benda baru selama nama berkas berbeda

**Kunci: B.** Banyak berkas berbeda dari banyak contoh independen. Penggandaan tidak mengisi kombinasi kondisi yang hilang.

## 19. Sulit

Grafik hanya menunjukkan 60 sehat dan 40 rusak tanpa lingkungan. Informasi penting yang tersembunyi ialah ...

- **A.** Keterkaitan label dengan lingkungan dan kombinasi sehat dalam ruang yang kosong
- **B.** Agregat membuktikan kedua label memiliki proporsi sama pada setiap lingkungan
- **C.** Jumlah sehat lebih besar berarti semua foto dalam ruang juga memiliki contoh sehat
- **D.** Jika total seratus diketahui, komposisi lingkungan tidak lagi memengaruhi cakupan

**Kunci: A.** Agregat keseluruhan dapat menutupi distribusi per kelompok, sehingga tabulasi label dan lingkungan membantu menilai cakupan.

## 20. Sulit

Rancangan pemeriksaan data yang lebih kuat ialah ...

- **A.** Periksa jumlah dan keragaman contoh untuk tiap kombinasi label-lingkungan serta uji pada konteks tujuan
- **B.** Cukup periksa total sehat dan rusak tanpa lingkungan karena kategorinya sudah dua
- **C.** Hilangkan informasi lingkungan dahulu lalu simpulkan contoh sudah seimbang
- **D.** Utamakan penambahan latar yang paling mudah difoto meskipun kombinasi kosong tetap kosong

**Kunci: A.** Kualitas representasi memerlukan kaitan dengan penggunaan nyata dan kelompok kondisi, bukan hanya besar total atau kerapian nama.

---

**Bacaan 3**

Dua sensor mengukur tinggi tanaman yang sama jenisnya. Berkas A memakai sentimeter: A1=12, A2=15. Berkas B memakai meter: B1=0,14, B2=0,16. Dataset gabungan ingin memakai sentimeter. Setiap kode adalah tanaman berbeda. Satu meter sama dengan seratus sentimeter, dan nilai sudah diverifikasi sesuai satuan sumber.

## 21. Mudah

Satuan sasaran berkas gabungan ialah ...

- **A.** Sentimeter
- **B.** Menit
- **C.** Persen
- **D.** Meter

**Kunci: A.** Tujuan penggabungan menetapkan sentimeter, sehingga sumber lain perlu dikonversi secara jelas.

## 22. Mudah

B1 dalam sentimeter ialah ...

- **A.** 14
- **B.** 0,14
- **C.** 140
- **D.** 1,4

**Kunci: A.** Nol koma empat belas meter dikalikan seratus menghasilkan empat belas sentimeter.

## 23. Mudah

B2 dalam sentimeter ialah ...

- **A.** 16
- **B.** 0,16
- **C.** 160
- **D.** 1,6

**Kunci: A.** Nol koma enam belas meter setara enam belas sentimeter setelah konversi meter ke sentimeter.

## 24. Sedang

Daftar nilai gabungan dalam satuan sasaran ialah ...

- **A.** [12,15,14,16]
- **B.** [12,15,1,4,1,6]
- **C.** [1200,1500,14,16]
- **D.** [12,15,0,14,0,16]

**Kunci: A.** A sudah memakai sentimeter dan tidak perlu dikalikan lagi; B diubah menjadi empat belas serta enam belas.

## 25. Sedang

Rata-rata tinggi keempat tanaman dalam sentimeter ialah ...

- **A.** 15,5
- **B.** 14,25
- **C.** 13,5
- **D.** 7,575

**Kunci: B.** Jumlah dua belas, lima belas, empat belas, enam belas ialah lima puluh tujuh, dibagi empat menghasilkan empat belas koma dua lima.

## 26. Sedang

Metadata yang penting dipertahankan selama konversi ialah ...

- **A.** Hanya warna berkas
- **B.** Hanya urutan unduhan
- **C.** Hanya nama folder terpendek
- **D.** Satuan asal, aturan konversi, dan satuan hasil

**Kunci: D.** Penelusuran transformasi memerlukan informasi makna nilai sebelum dan sesudah proses, bukan angka tanpa satuan.

## 27. Sulit

Mengapa menyalin 0,14 dan 0,16 lalu mengganti judul kolom menjadi sentimeter adalah salah?

- **A.** Nilai tidak dikonversi sehingga label satuan baru tidak sesuai besaran yang diwakili
- **B.** Semua angka sumber harus dikalikan seratus termasuk yang sudah dalam sentimeter
- **C.** Nilai di bawah satu harus dianggap hilang agar unitnya tampak sebanding
- **D.** Judul kolom baru cukup karena penggabungan otomatis menyamakan semua skala

**Kunci: A.** Perubahan metadata tanpa transformasi yang diperlukan membuat nilai tampak sebanding padahal maknanya berubah keliru.

## 28. Sulit

Pengembang menjalankan konversi meter ke sentimeter dua kali pada data B. Apa akibat untuk B1?

- **A.** Menjadi 140 cm, sepuluh kali nilai benar
- **B.** Menjadi 1400 cm, seratus kali nilai sentimeter yang benar
- **C.** Tetap 14 cm
- **D.** Menjadi 0,0014 cm

**Kunci: B.** Konversi pertama memberi empat belas. Perkalian seratus kedua memberi seribu empat ratus, sehingga perlu menjaga status transformasi.

## 29. Sulit

Cara yang paling membantu mencegah konversi ganda ialah ...

- **A.** Ganti satuan pada judul lalu anggap seluruh tahap sebelumnya sudah benar
- **B.** Ulangi perkalian seratus setiap ekspor supaya seluruh nilai pasti seragam
- **C.** Tentukan satuan dari besar angkanya saja tanpa metadata sumber
- **D.** Pisahkan data sumber dan hasil, catat satuan serta tahap transformasinya, dan uji contoh acuan

**Kunci: D.** Penandaan tahap dan penelusuran sumber membantu menentukan apakah nilai sudah berada pada satuan sasaran sebelum diproses lagi.

## 30. Sulit

Rata-rata tanpa konversi sekitar 6,825. Mengapa angka yang dapat dihitung itu tetap tidak layak disebut rata-rata sentimeter?

- **A.** Nilai yang lebih kecil harus dibuang sebagai pencilan tanpa melihat satuan
- **B.** Rata-rata sudah sah dalam sentimeter karena judul kolom akhir menyebut sentimeter
- **C.** Campuran satuan hanya memengaruhi grafik, bukan ringkasan numerik
- **D.** Perhitungan mencampur nilai bersatuan berbeda sehingga satuan hasil yang diklaim tidak sah

**Kunci: D.** Operasi aritmetika dapat berjalan pada representasi yang salah. Kesamaan jenis angka tidak menggantikan kesepadanan satuan.

---

**Bacaan 4**

Pembacaan cahaya pada empat menit berturut-turut ialah 10, “hilang”, 0, 14 dalam satuan sensor yang sama. Nol telah diverifikasi berarti pembacaan sah saat sangat gelap; “hilang” berarti sensor tidak mengirim nilai. Tujuan ringkasan awal adalah rata-rata dari pembacaan yang benar-benar tersedia, tanpa mengisi nilai yang hilang.

## 31. Mudah

Jumlah pembacaan yang tersedia ialah ...

- **A.** 4
- **B.** 10
- **C.** 2
- **D.** 3

**Kunci: D.** Sepuluh, nol, dan empat belas merupakan tiga nilai sah; satu penanda hilang tidak termasuk pengamatan numerik.

## 32. Mudah

Makna nol berbeda dari hilang karena ...

- **A.** Hilang berarti kondisi lebih gelap daripada nol
- **B.** Nol wajib diganti rata-rata
- **C.** Nol merupakan hasil pengukuran, sedangkan hilang menyatakan nilai tidak tersedia
- **D.** Keduanya selalu angka yang sama

**Kunci: C.** Perbedaan makna ini memengaruhi penghitungan dan penafsiran data, sehingga tidak boleh disatukan tanpa aturan.

## 33. Mudah

Informasi yang diperlukan agar urutan pembacaan dapat ditelusuri ialah ...

- **A.** Ukuran huruf judul
- **B.** Nama julukan operator
- **C.** Warna perangkat saja
- **D.** Penanda waktu setiap catatan

**Kunci: D.** Waktu membantu mempertahankan urutan dan lokasi nilai yang hilang dalam deret pengamatan.

## 34. Sedang

Rata-rata pembacaan tersedia ialah ...

- **A.** 12
- **B.** 24
- **C.** 8
- **D.** 6

**Kunci: C.** Jumlah sepuluh, nol, dan empat belas ialah dua puluh empat, dibagi tiga pengamatan menjadi delapan.

## 35. Sedang

Jika nilai hilang diam-diam diubah menjadi nol, rata-rata empat catatan menjadi ...

- **A.** 10
- **B.** 12
- **C.** 6
- **D.** 8

**Kunci: C.** Jumlah tetap dua puluh empat tetapi pembagi menjadi empat, sehingga enam. Perubahan itu bukan lagi ringkasan pengamatan tersedia.

## 36. Sedang

Jika nol sah justru dibuang, rata-rata nilai yang tersisa menjadi ...

- **A.** 8
- **B.** 14
- **C.** 12
- **D.** 6

**Kunci: C.** Hanya sepuluh dan empat belas tersisa, rata-ratanya dua belas. Penghapusan nol sah menaikkan ringkasan secara keliru untuk tujuan awal.

## 37. Sulit

Tiga ringkasan 6, 8, dan 12 menunjukkan bahwa ...

- **A.** Semua ringkasan setara karena jumlah angka bukan nol tetap dua
- **B.** Nilai terbesar harus dipilih sebagai ringkasan paling teliti
- **C.** Aturan menangani hilang dan nol dapat mengubah hasil meskipun sebagian besar angka sumber sama
- **D.** Semua cara hanya berbeda pembulatan sehingga maknanya tidak perlu dijelaskan

**Kunci: C.** Angka ringkasan bergantung pada pemilihan data dan penyebut. Prosedur perlu ditetapkan mengikuti makna dan tujuan, bukan memilih hasil yang disukai.

## 38. Sulit

Tim ingin mengisi data hilang dengan perkiraan untuk kebutuhan lain. Apa yang harus dilakukan?

- **A.** Jelaskan metode, tandai nilai perkiraan, dan evaluasi dampaknya terpisah dari pengukuran asli
- **B.** Isi dari nilai tetangga lalu hapus penanda bahwa angka itu perkiraan
- **C.** Pilih angka yang mempertahankan rerata yang diinginkan tanpa memeriksa asumsi
- **D.** Ganti dengan nol dan simpan sebagai pengukuran asli agar format konsisten

**Kunci: A.** Pengisian dapat menjadi tahap analisis yang berbeda, tetapi asal nilai dan asumsi harus tetap dapat ditelusuri.

## 39. Sulit

Grafik menghubungkan 10 langsung ke 0 tanpa menunjukkan satu menit hilang di antaranya. Risiko tafsirnya ialah ...

- **A.** Menghubungkan nilai berarti perubahan di antaranya sudah terukur tepat
- **B.** Pembaca dapat mengira kedua pengukuran berurutan tanpa jeda data
- **C.** Jeda tidak penting selama urutan tiga angka tersedia tetap sama
- **D.** Garis itu membuktikan sensor menghasilkan nilai pada menit yang hilang

**Kunci: B.** Posisi waktu dan penanda ketiadaan membantu pembaca membedakan perubahan yang teramati dari bagian yang tidak diketahui.

## 40. Sulit

Untuk memakai deret ini sebagai data masukan sistem, dokumentasi perlu menyatakan ...

- **A.** Simpan hanya rerata karena seluruh urutan dapat dipulihkan dari angka itu
- **B.** Hilangkan penanda transformasi setelah grafik berhasil dibuat
- **C.** Satuan, interval waktu, penanda hilang, serta transformasi yang diterapkan
- **D.** Simpan nama berkas tanpa waktu karena satuan sudah cukup menjelaskan deret

**Kunci: C.** Makna dan pemrosesan data menentukan bagaimana sistem menafsirkan angka, bukan sekadar tampilannya.

---

**Bacaan 5**

Untuk proyek pengenalan benda, tim memiliki 12 foto asli dari 12 benda berbeda. Setiap foto dibuat satu versi potongan sehingga ada 24 berkas. Tim ingin memisahkan contoh belajar dan contoh evaluasi; contoh evaluasi dimaksudkan mewakili benda yang belum dipakai belajar. Foto asli dan potongannya tetap berasal dari benda yang sama.

## 41. Mudah

Banyak benda berbeda dalam koleksi ialah ...

- **A.** 48
- **B.** 24
- **C.** 12
- **D.** 6

**Kunci: C.** Versi potongan menambah berkas tetapi tidak menambah benda asal yang independen.

## 42. Mudah

Banyak berkas foto setelah dibuat potongan ialah ...

- **A.** 48
- **B.** 24
- **C.** 12
- **D.** 36

**Kunci: B.** Setiap dua belas foto asli memiliki satu potongan tambahan, menghasilkan dua puluh empat berkas.

## 43. Mudah

Tujuan pemisahan evaluasi yang dinyatakan ialah ...

- **A.** Menghapus seluruh label
- **B.** Mengulang semua berkas yang sama untuk memastikan hafal
- **C.** Menambah ukuran gambar
- **D.** Mengamati hasil pada benda yang tidak dipakai belajar

**Kunci: D.** Definisi evaluasi dalam stimulus mengutamakan pemisahan benda asal, bukan sekadar nama berkas berbeda.

## 44. Sedang

Jika benda dibagi 8 untuk belajar dan 4 untuk evaluasi, dengan kedua versi tetap bersama, banyak berkas masing-masing ialah ...

- **A.** 20 belajar dan 4 evaluasi
- **B.** 16 belajar dan 8 evaluasi
- **C.** 12 belajar dan 12 evaluasi
- **D.** 8 belajar dan 16 evaluasi

**Kunci: B.** Setiap benda menyumbang dua versi. Delapan benda memberi enam belas berkas dan empat benda delapan.

## 45. Sedang

Pengenal yang membantu menjaga kedua versi tetap satu kelompok ialah ...

- **A.** Ukuran huruf judul
- **B.** Nomor urut unggahan saja tanpa sumber
- **C.** ID benda atau asal foto yang sama
- **D.** Nama berkas acak tanpa kaitan

**Kunci: C.** Pengelompokan perlu mengikuti asal yang ingin dipisahkan. Nama berbeda belum menunjukkan benda yang berbeda.

## 46. Sedang

Foto asli benda X masuk belajar dan potongannya masuk evaluasi. Ketidaksesuaian dengan tujuan ialah ...

- **A.** Seluruh label harus dihapus
- **B.** Jumlah berkas otomatis menjadi dua puluh lima
- **C.** Evaluasi tidak memiliki gambar apa pun
- **D.** Benda X sudah muncul pada kedua bagian

**Kunci: D.** Pemisahan berdasarkan berkas saja tidak memenuhi sasaran benda baru jika dua versi dari asal yang sama terbagi lintas bagian.

## 47. Sulit

Mengapa evaluasi dengan potongan dari foto belajar dapat memberi kesan terlalu baik?

- **A.** Nama berkas berbeda membuat keterkaitan sumber tidak perlu diperiksa
- **B.** Contoh evaluasi sangat berkaitan dengan contoh yang telah dipakai sehingga tidak benar-benar menguji benda baru sesuai tujuan
- **C.** Potongan dari benda sama selalu lebih representatif daripada benda baru untuk tujuan ini
- **D.** Perbedaan ukuran berkas cukup membuktikan benda evaluasi belum pernah ditemui

**Kunci: B.** Kaitan asal dapat membocorkan pola yang sudah ditemui. Besarnya dampak tetap perlu diuji, tetapi rancangan sudah tidak selaras dengan definisi evaluasi.

## 48. Sulit

Cara pembagian yang lebih sesuai ialah ...

- **A.** Salin beberapa foto belajar ke evaluasi agar kategori tampak serupa
- **B.** Acak semua 24 berkas satu per satu tanpa mempertahankan hubungan asal
- **C.** Pisahkan foto asli untuk belajar dan seluruh potongan untuk evaluasi
- **D.** Kelompokkan menurut benda asal lebih dahulu, lalu tempatkan seluruh versinya pada satu bagian

**Kunci: D.** Unit pemisahan harus mengikuti kebutuhan independensi benda. Pemisahan per kelompok mencegah satu asal muncul pada dua bagian.

## 49. Sulit

Tim menambah sepuluh salinan setiap berkas tanpa benda baru. Apa yang berubah dan tetap?

- **A.** Sumber yang sama berubah menjadi sumber baru setelah kode berkas diganti
- **B.** Keragaman lingkungan pasti meningkat karena ukuran koleksi lebih besar
- **C.** Banyak berkas meningkat, banyak benda independen tetap 12
- **D.** Banyak benda independen bertambah sebanding dengan setiap salinan baru

**Kunci: C.** Penggandaan data tidak menciptakan contoh benda baru, sehingga ukuran koleksi perlu dibedakan dari keragaman sumber independen.

## 50. Sulit

Apakah empat benda evaluasi cukup membuktikan sistem unggul pada semua benda dan lingkungan?

- **A.** Tidak; pemisahan yang lebih baik tidak menghilangkan batas cakupan dan ukuran evaluasi
- **B.** Ya, karena bebas sumber ganda berarti seluruh lingkungan sudah terwakili
- **C.** Ya, selama jumlah berkas evaluasi genap
- **D.** Tidak, karena foto evaluasi harus selalu sama dengan foto belajar

**Kunci: A.** Desain pemisahan dan kecukupan cakupan merupakan dua persoalan. Hasil masih perlu dibaca sesuai variasi benda serta konteks yang diuji.

---

**Bacaan 6**

Dataset latihan pengelompokan kemasan berisi 90 contoh kertas dan 10 contoh plastik. Grafik batang menampilkan banyak contoh per kategori, dengan sumbu dari nol dan satuan contoh. Dalam penggunaan yang direncanakan, kedua kategori sama-sama penting. Tim belum mengetahui proporsi kategori di lingkungan penggunaan nyata.

## 51. Mudah

Kategori dengan contoh paling banyak ialah ...

- **A.** Keduanya sama
- **B.** Plastik
- **C.** Kertas
- **D.** Tidak ada kategori

**Kunci: C.** Dataset memuat sembilan puluh kertas dan sepuluh plastik, sehingga kertas lebih banyak.

## 52. Mudah

Jumlah contoh seluruhnya ialah ...

- **A.** 80
- **B.** 90
- **C.** 100
- **D.** 10

**Kunci: C.** Dua kategori dijumlahkan menjadi seratus contoh.

## 53. Mudah

Sumbu nilai pada grafik batang sebaiknya menunjukkan ...

- **A.** Banyak contoh dengan garis dasar nol dan label yang jelas
- **B.** Hanya nama kategori tanpa nilai
- **C.** Satuan detik untuk semua batang
- **D.** Nilai mulai delapan puluh agar plastik tidak tampak

**Kunci: A.** Batang membandingkan besar nilai sehingga garis dasar dan satuan perlu sesuai jumlah contoh yang ditampilkan.

## 54. Sedang

Proporsi plastik dalam dataset ialah ...

- **A.** 10 persen
- **B.** 1 persen
- **C.** 50 persen
- **D.** 90 persen

**Kunci: A.** Sepuluh dari seratus contoh adalah sepuluh persen, bukan penilaian kinerja sistem.

## 55. Sedang

Jika ditambah 20 contoh plastik baru yang berbeda, proporsi plastik menjadi ...

- **A.** 20 persen
- **B.** 30 persen
- **C.** 25 persen
- **D.** 50 persen

**Kunci: C.** Plastik menjadi tiga puluh dari total seratus dua puluh, sehingga seperempat atau dua puluh lima persen.

## 56. Sedang

Jumlah contoh plastik baru yang diperlukan agar kedua kategori masing-masing 90 ialah ...

- **A.** 90
- **B.** 80
- **C.** 100
- **D.** 10

**Kunci: B.** Plastik awal sepuluh perlu ditambah delapan puluh agar mencapai sembilan puluh seperti kertas.

## 57. Sulit

Mengapa menyamakan dua jumlah kategori belum otomatis menjamin dataset mewakili penggunaan nyata?

- **A.** Kesamaan jumlah menghilangkan seluruh perbedaan keragaman kondisi
- **B.** Rasio awal sembilan banding satu pasti sudah mewakili penggunaan tanpa data tambahan
- **C.** Jumlah seimbang selalu sama dengan proporsi penggunaan nyata
- **D.** Proporsi dan keragaman kondisi penggunaan belum diketahui; seimbang jumlah adalah sifat berbeda dari keterwakilan

**Kunci: D.** Keputusan sampling mengikuti tujuan dan lingkungan, bukan satu rasio yang dianggap ideal untuk semua keadaan.

## 58. Sulit

Tim memperbanyak satu foto plastik yang sama delapan puluh kali. Dibanding delapan puluh contoh plastik baru yang relevan, keterbatasannya ialah ...

- **A.** Keragaman objek dan kondisi tidak bertambah setara dengan jumlah salinan
- **B.** Pengulangan satu foto menambah kombinasi kondisi yang belum pernah difoto
- **C.** Salinan memberi keragaman objek yang sama dengan foto benda baru jika ukurannya diubah
- **D.** Nama yang berbeda sudah cukup membuktikan sumber independen

**Kunci: A.** Besar kelas pada grafik tidak menjelaskan variasi sumber. Salinan dapat menaikkan hitungan tanpa memperluas cakupan contoh.

## 59. Sulit

Laporan hanya menampilkan persentase keseluruhan keluaran benar tanpa memisahkan kategori. Mengapa perlu pemeriksaan per kategori?

- **A.** Kategori besar dapat mendominasi ringkasan sehingga kelemahan pada kategori kecil tertutup
- **B.** Jika total persen sudah dihitung, rincian kategori hanya mengulang informasi identik
- **C.** Banyak contoh kategori kecil otomatis membuat hasil kategori itu sama dengan ringkasan
- **D.** Kategori besar harus selalu dihapus sebelum evaluasi apa pun

**Kunci: A.** Ringkasan berbobot contoh dapat tampak baik walaupun kelompok kecil tertangani buruk. Rincian kategori membantu menilai tujuan yang sama-sama penting.

## 60. Sulit

Grafik jumlah contoh diberi judul “Akurasi sistem 90 persen” karena kertas berjumlah 90. Apa masalahnya?

- **A.** Sepuluh contoh plastik membuktikan sistem salah tepat sepuluh kali
- **B.** Sembilan puluh contoh otomatis berarti sembilan puluh prediksi benar
- **C.** Komposisi label sama dengan akurasi jika kategori terbesar ditulis pertama
- **D.** Jumlah contoh kategori tidak mengukur kebenaran keluaran sistem

**Kunci: D.** Komposisi dataset dan ukuran hasil prediksi merupakan variabel berbeda. Tidak ada data prediksi pada grafik komposisi ini.

---

**Bacaan 7**

Proyek ingin memperkirakan kebutuhan air tanaman pada pagi hari menggunakan informasi yang tersedia saat itu. Dataset satu hari mencatat kelembapan pukul 07.00, suhu pukul 07.00, jumlah air yang diputuskan petugas pukul 07.15, serta kondisi tanaman pukul 17.00. Sistem direncanakan memberi saran sebelum keputusan pukul 07.15 dibuat.

## 61. Mudah

Waktu penggunaan sistem yang dituju ialah ...

- **A.** Sesudah seluruh hari selesai saja
- **B.** Setelah laporan tahunan dicetak
- **C.** Selalu pukul 17.00
- **D.** Sebelum keputusan air pukul 07.15

**Kunci: D.** Rancangan menyatakan saran diperlukan sebelum keputusan pagi dibuat, sehingga batas ketersediaan data mengikuti waktu itu.

## 62. Mudah

Dua informasi yang jelas sudah tersedia pada pagi itu ialah ...

- **A.** Kondisi tanaman pukul 17.00 dan hasil esok hari
- **B.** Kelembapan dan suhu pukul 07.00
- **C.** Jumlah air masa depan dan laporan akhir
- **D.** Seluruh kondisi tanaman pada bulan berikutnya

**Kunci: B.** Kedua pengukuran pagi mendahului saat saran diperlukan, berbeda dari informasi sore.

## 63. Mudah

Kolom yang terjadi paling akhir pada hari itu ialah ...

- **A.** Suhu pukul 07.00
- **B.** Kelembapan pukul 07.00
- **C.** Keputusan air pukul 07.15
- **D.** Kondisi tanaman pukul 17.00

**Kunci: D.** Waktu tujuh belas lebih lambat daripada ketiga catatan pagi yang disebut.

## 64. Sedang

Mengapa kondisi pukul 17.00 tidak boleh dijadikan masukan yang seolah tersedia sebelum 07.15 pada hari sama?

- **A.** Informasi itu baru diketahui setelah waktu keputusan
- **B.** Angka tujuh belas bukan waktu sah
- **C.** Kondisi tanaman tidak pernah dapat dicatat
- **D.** Data sore selalu pasti salah ukur

**Kunci: A.** Rancangan masukan harus sesuai informasi yang benar-benar tersedia saat sistem digunakan, bukan hanya tersedia dalam tabel historis lengkap.

## 65. Sedang

Kolom jumlah air keputusan petugas dapat dipakai sebagai ...

- **A.** Masukan pagi yang sudah ada sebelum keputusan dibuat
- **B.** Pengganti otomatis semua informasi lingkungan
- **C.** Catatan keputusan acuan jika tujuan dan kualitas acuannya dijelaskan
- **D.** Bukti setiap keputusan petugas selalu optimal

**Kunci: C.** Keputusan historis bisa menjadi acuan tertentu, tetapi makna dan kualitasnya perlu dinilai; keberadaannya tidak berarti tersedia sebelum dibuat.

## 66. Sedang

Metadata yang penting untuk membedakan waktu kejadian dan waktu data masuk ialah ...

- **A.** Hanya kode warna kolom
- **B.** Stempel waktu pengukuran dan pencatatan
- **C.** Nama font yang dipakai petugas
- **D.** Jumlah halaman laporan

**Kunci: B.** Data dapat baru tercatat setelah diukur. Dua waktu itu membantu menentukan apa yang benar-benar tersedia pada saat penggunaan.

## 67. Sulit

Evaluasi historis tampak sangat baik ketika memakai kondisi sore. Mengapa hasil itu belum mencerminkan rancangan pagi?

- **A.** Waktu sore dapat dipakai sebagai masukan pagi tanpa perubahan tujuan jika kolomnya diurutkan
- **B.** Evaluasi memakai informasi yang tidak tersedia saat keputusan harus dibuat
- **C.** Hasil evaluasi tinggi sudah cukup menggantikan syarat waktu ketersediaan
- **D.** Semua kolom historis dianggap tersedia sejak pagi karena berada dalam satu baris

**Kunci: B.** Kesesuaian waktu informasi merupakan syarat validitas penggunaan. Data masa depan pada evaluasi dapat memberi gambaran yang tidak dapat direalisasikan.

## 68. Sulit

Jika kondisi sore hendak dipakai untuk sistem berbeda yang menganalisis kejadian setelah hari selesai, apa yang berubah?

- **A.** Semua kolom yang pernah tidak sesuai untuk pagi harus dihapus untuk setiap tujuan
- **B.** Tujuan dan waktu penggunaan berbeda sehingga kelayakan kolom perlu dinilai ulang untuk rancangan baru
- **C.** Waktu penggunaan boleh diubah tanpa meninjau ulang arti hasil yang dilaporkan
- **D.** Tujuan baru otomatis membuat semua kolom berkualitas tanpa pemeriksaan

**Kunci: B.** Kelayakan atribut bergantung konteks. Masukan yang tidak sah untuk keputusan pagi dapat relevan untuk analisis setelah kejadian bila tujuannya jelas.

## 69. Sulit

Jumlah air keputusan petugas tidak boleh langsung disebut kebutuhan biologis paling tepat karena ...

- **A.** Keputusan petugas selalu dapat dianggap hasil pengukuran langsung kondisi biologis
- **B.** Itu catatan keputusan manusia, belum bukti bahwa kebutuhan sebenarnya selalu terpenuhi optimal
- **C.** Catatan keputusan sama dengan kebutuhan optimal karena sudah berupa angka
- **D.** Seluruh keputusan lama harus dibuang tanpa menilai kualitas maupun tujuan

**Kunci: B.** Makna label atau acuan harus dibedakan dari kondisi ideal yang ingin diperkirakan. Validitas acuan memerlukan penilaian tersendiri.

## 70. Sulit

Pemeriksaan dataset yang paling sesuai sebelum pemakaian ialah ...

- **A.** Untuk tiap kolom, cek asal, makna, kualitas, dan ketersediaannya pada waktu saran dibutuhkan
- **B.** Pilih kolom dengan hasil historis tertinggi tanpa memeriksa waktu tersedianya
- **C.** Cek format angka saja karena asal dan makna tidak memengaruhi penggunaan
- **D.** Anggap kolom lengkap pasti tersedia sebelum keputusan karena barisnya utuh

**Kunci: A.** Pemilihan ciri perlu sesuai proses nyata. Kelengkapan tabel historis tidak menjamin kesesuaian informasi pada saat sistem akan digunakan.

---

**Bacaan 8**

Dua cara pengambilan gambar, P dan Q, diuji pada benda terang dan gelap. Hasil foto yang lolos pemeriksaan kualitas: benda terang P=18 dari 20, Q=8 dari 10; benda gelap P=2 dari 10, Q=3 dari 20. Lolos berarti foto cukup jelas untuk dilabeli, bukan berarti prediksi sistem benar. Setiap foto masuk tepat satu kelompok benda.

## 71. Mudah

Ukuran hasil yang dicatat ialah ...

- **A.** Harga kamera
- **B.** Akurasi semua prediksi model
- **C.** Jumlah pengguna internet
- **D.** Kelayakan kualitas foto untuk pelabelan

**Kunci: D.** Definisi lolos merujuk kualitas foto sebagai bahan dataset, bukan hasil sistem yang belum dinyatakan diuji.

## 72. Mudah

Banyak percobaan P seluruhnya ialah ...

- **A.** 10
- **B.** 30
- **C.** 20
- **D.** 40

**Kunci: B.** P memiliki dua puluh foto benda terang dan sepuluh benda gelap, sehingga tiga puluh.

## 73. Mudah

Banyak foto lolos Q seluruhnya ialah ...

- **A.** 3
- **B.** 30
- **C.** 11
- **D.** 8

**Kunci: C.** Delapan lolos pada benda terang dan tiga pada benda gelap dijumlahkan menjadi sebelas.

## 74. Sedang

Proporsi lolos P pada benda terang ialah ...

- **A.** 90 persen
- **B.** 18 persen
- **C.** 80 persen
- **D.** 20 persen

**Kunci: A.** Delapan belas dari dua puluh setara sembilan puluh persen.

## 75. Sedang

Proporsi lolos Q pada benda gelap ialah ...

- **A.** 20 persen
- **B.** 3 persen
- **C.** 15 persen
- **D.** 30 persen

**Kunci: C.** Tiga dibagi dua puluh sama dengan lima belas persen, menggunakan penyebut kelompok gelap Q.

## 76. Sedang

Pada kelompok benda gelap, cara dengan proporsi lolos lebih tinggi ialah ...

- **A.** P, yaitu 20 persen dibanding Q 15 persen
- **B.** Q, karena tiga lebih besar dari dua
- **C.** Q, yaitu 30 persen dibanding P 20 persen
- **D.** Keduanya sama karena jumlah kelompok berbeda

**Kunci: A.** P dua dari sepuluh berarti dua puluh persen; Q tiga dari dua puluh lima belas persen. Jumlah berhasil mentah tidak cukup.

## 77. Sulit

Jika tujuan membandingkan rata-rata proporsi dua kelompok dengan bobot sama, hasilnya ialah ...

- **A.** P 55 persen, Q 47,5 persen
- **B.** Keduanya 50 persen
- **C.** P 66,7 persen, Q 36,7 persen
- **D.** P 90 persen, Q 15 persen

**Kunci: A.** P=(90+20)/2=55 persen. Q=(80+15)/2=47,5 persen. Ini bobot kelompok sama, berbeda dari menggabung semua foto.

## 78. Sulit

Proporsi lolos gabungan semua foto untuk P ialah ...

- **A.** 90 persen tepat
- **B.** 55 persen tepat
- **C.** 20/30, sekitar 66,7 persen
- **D.** 20/20, yaitu 100 persen

**Kunci: C.** P memiliki delapan belas tambah dua sama dengan dua puluh foto lolos dari tiga puluh, bukan rata-rata dua proporsi tanpa bobot.

## 79. Sulit

Mengapa hasil gabungan dan berbobot kelompok sama dapat berbeda?

- **A.** Jumlah percobaan tiap kelompok berbeda sehingga kontribusi bobotnya berbeda
- **B.** Bobot kelompok tidak memengaruhi nilai apabila hasil ditulis dalam persen
- **C.** Rerata dua kelompok dan gabungan foto selalu sama jika total masing-masing cara tiga puluh
- **D.** Seluruh foto terang harus dihitung dua kali agar mewakili gelap

**Kunci: A.** Keduanya menjawab ukuran berbeda: setiap foto berbobot sama atau setiap kelompok berbobot sama. Tujuan perlu dinyatakan sebelum memilih ringkasan.

## 80. Sulit

Cara P lebih tinggi pada kedua kelompok dalam data ini. Klaim yang tetap perlu dibatasi ialah ...

- **A.** P lebih tinggi pada dua kelompok yang diamati
- **B.** Ada perbedaan jumlah percobaan per kelompok
- **C.** Lolos kualitas berbeda dari akurasi prediksi
- **D.** P pasti unggul pada seluruh jenis benda, kamera, dan lingkungan yang belum diuji

**Kunci: D.** Bukti pada konteks terbatas belum membuktikan keunggulan universal. Kesimpulan dapat dipakai sesuai cakupan sambil diuji lebih lanjut.

---

**Bacaan 9**

Enam pengukuran pasangan (jam paparan cahaya, tinggi tanaman cm) ialah (1,5),(2,6),(3,6),(4,8),(5,9),(6,10). Tiap pasangan berasal dari tanaman berbeda. Varietas, usia, air, dan kondisi lain belum dikendalikan. Diagram titik dimaksudkan menunjukkan hubungan dua besaran, bukan memberi diagnosis tanaman.

## 81. Mudah

Besaran pada sumbu mendatar yang direncanakan ialah ...

- **A.** Persentase prediksi benar
- **B.** Kode tanaman saja
- **C.** Jam paparan cahaya
- **D.** Tinggi tanaman dalam meter

**Kunci: C.** Pasangan menempatkan paparan cahaya sebagai besaran pertama dan satuannya jam.

## 82. Mudah

Besaran pada sumbu tegak ialah ...

- **A.** Jumlah daun per menit
- **B.** Nomor urut foto
- **C.** Tinggi tanaman dalam sentimeter
- **D.** Waktu penyiraman

**Kunci: C.** Besaran kedua dinyatakan tinggi tanaman dengan satuan sentimeter.

## 83. Mudah

Banyak titik data ialah ...

- **A.** 36
- **B.** 6
- **C.** 5
- **D.** 10

**Kunci: B.** Ada enam pasangan pengukuran dan setiap pasangan ditampilkan sebagai satu titik.

## 84. Sedang

Dua paparan yang memiliki tinggi sama pada data ialah ...

- **A.** 1 jam dan 2 jam
- **B.** 5 jam dan 6 jam
- **C.** 4 jam dan 5 jam
- **D.** 2 jam dan 3 jam

**Kunci: D.** Pasangan pada dua dan tiga jam sama-sama memiliki tinggi enam sentimeter.

## 85. Sedang

Pola umum yang terlihat ialah ...

- **A.** Tinggi cenderung lebih besar pada paparan lebih lama dalam contoh ini
- **B.** Tinggi selalu turun ketika paparan bertambah
- **C.** Semua tanaman memiliki tinggi sama
- **D.** Tidak ada nilai tinggi yang diketahui

**Kunci: A.** Titik-titik secara umum naik, meskipun tinggi pada dua dan tiga jam sama. Pernyataan dibatasi pada contoh teramati.

## 86. Sedang

Mengapa diagram titik sesuai untuk data ini?

- **A.** Mengharuskan setiap kategori berjumlah seratus
- **B.** Menghapus kebutuhan satuan
- **C.** Menampilkan pasangan dua besaran numerik dan persebaran hubungannya
- **D.** Membuktikan penyebab tanpa data tambahan

**Kunci: C.** Titik mempertahankan hubungan pasangan pengamatan. Jenis grafik tidak dengan sendirinya menetapkan sebab-akibat.

## 87. Sulit

Apakah data ini membuktikan menambah cahaya satu jam pasti meningkatkan tinggi setiap tanaman?

- **A.** Tidak, karena data dari tanaman berbeda tidak dapat menunjukkan hubungan teramati apa pun
- **B.** Ya, selama seluruh pasangan memakai satuan numerik
- **C.** Ya, pola enam titik cukup menjamin pengaruh satu jam pada setiap tanaman
- **D.** Tidak, ada faktor lain yang belum dikendalikan dan pengamatan bukan jaminan individu

**Kunci: D.** Hubungan teramati berbeda dari efek kausal yang pasti. Varietas, usia, dan faktor lain dapat ikut memengaruhi tinggi.

## 88. Sulit

Mengapa menggambar garis lurus yang diklaim harus melewati semua titik tidak sesuai?

- **A.** Data tidak semuanya berada pada satu garis lurus; pendekatan garis tidak boleh menghapus penyimpangan yang nyata
- **B.** Pola cenderung naik berarti keenam titik pasti tepat segaris
- **C.** Jika dua tinggi sama, seluruh titik harus dianggap tidak memiliki pola
- **D.** Garis yang rapi membuktikan titik yang menyimpang salah dan boleh dipindah

**Kunci: A.** Representasi perlu mempertahankan variasi. Dua dan tiga jam sama-sama setinggi enam, sedangkan titik lain mengikuti perubahan berbeda.

## 89. Sulit

Jika tim ingin memperkirakan tinggi pada paparan 12 jam hanya dari contoh ini, keterbatasan utamanya ialah ...

- **A.** Enam titik otomatis mencakup semua paparan hingga dua puluh empat jam
- **B.** Dua belas jam berada di luar rentang pengamatan sehingga pola yang sama belum terjamin
- **C.** Prediksi di luar rentang selalu lebih pasti karena polanya lebih jauh dari kerumunan titik
- **D.** Rentang data cukup karena dua belas hanya dua kali nilai terbesar sehingga hubungan pasti sama

**Kunci: B.** Perkiraan di luar rentang data memerlukan kehati-hatian dan informasi tambahan; pola pada satu sampai enam jam belum menjamin keadaan dua belas jam.

## 90. Sulit

Tambahan data yang paling relevan untuk menilai apakah pola berlaku lintas kondisi ialah ...

- **A.** Tambah salinan enam pasangan lama tanpa memperluas kondisi sumber
- **B.** Ubah warna titik untuk setiap kelompok usia tanpa mencatat usia sebenarnya
- **C.** Pilih hanya titik yang paling lurus lalu anggap berlaku pada seluruh tanaman
- **D.** Pengamatan dengan metadata usia, varietas, air, dan rentang lingkungan yang sesuai tujuan

**Kunci: D.** Data yang memperluas kondisi dan menjelaskan faktor relevan membantu menilai cakupan, sedangkan perubahan kosmetik tidak menambah bukti.

---

**Bacaan 10**

Dataset v1 berisi 50 catatan: 30 label A dan 20 label B. Pemeriksaan sumber menemukan 4 dari 30 label A seharusnya B, dan 3 catatan B adalah salinan dari tiga catatan B lain yang sudah ada. Tidak ada hubungan antara kasus label salah dan duplikat itu. Dataset v2 mengoreksi label lalu menghapus tiga salinan tambahan, mempertahankan satu catatan tiap sumber asli.

## 91. Mudah

Jumlah catatan awal ialah ...

- **A.** 47
- **B.** 20
- **C.** 30
- **D.** 50

**Kunci: D.** Versi pertama memuat tiga puluh A dan dua puluh B, total lima puluh catatan.

## 92. Mudah

Banyak label yang perlu dikoreksi ialah ...

- **A.** 7
- **B.** 4
- **C.** 3
- **D.** 30

**Kunci: B.** Pemeriksaan sumber menemukan empat catatan A salah label; tiga kasus lain adalah penggandaan catatan.

## 93. Mudah

Banyak salinan tambahan yang dihapus ialah ...

- **A.** 4
- **B.** 20
- **C.** 3
- **D.** 6

**Kunci: C.** Tiga catatan B merupakan salinan tambahan dari sumber yang sudah terwakili, bukan enam catatan yang semuanya dihapus.

## 94. Sedang

Setelah koreksi label tetapi sebelum penghapusan duplikat, jumlah A dan B ialah ...

- **A.** 30 dan 20
- **B.** 26 dan 21
- **C.** 27 dan 23
- **D.** 26 dan 24

**Kunci: D.** Empat dipindahkan dari A ke B sehingga A dua puluh enam, B dua puluh empat; total tetap lima puluh.

## 95. Sedang

Jumlah catatan v2 sesudah kedua langkah ialah ...

- **A.** 47
- **B.** 43
- **C.** 53
- **D.** 50

**Kunci: A.** Koreksi label tidak mengubah jumlah baris. Penghapusan tiga salinan mengurangi lima puluh menjadi empat puluh tujuh.

## 96. Sedang

Komposisi akhir A dan B ialah ...

- **A.** 27 dan 20
- **B.** 26 dan 24
- **C.** 30 dan 17
- **D.** 26 dan 21

**Kunci: D.** Setelah koreksi A dua puluh enam dan B dua puluh empat, tiga salinan B dihapus sehingga B dua puluh satu.

## 97. Sulit

Mengapa hanya membandingkan jumlah total v1 dan v2 tidak mengungkap seluruh perubahan?

- **A.** Setiap perubahan label pasti terlihat sebagai berkurangnya jumlah baris
- **B.** Selisih tiga baris membuktikan hanya tiga tindakan yang pernah dilakukan
- **C.** Jumlah akhir saja cukup menentukan ID dan kategori setiap koreksi
- **D.** Empat koreksi label mengubah komposisi tanpa mengubah banyak baris

**Kunci: D.** Total hanya memperlihatkan pengurangan tiga catatan. Riwayat perubahan dibutuhkan untuk mengetahui empat perpindahan kategori.

## 98. Sulit

Riwayat perubahan yang paling berguna mencatat ...

- **A.** ID terdampak, tindakan, alasan sumber, dan versi aturan atau proses
- **B.** Simpan jumlah akhir dan buang sumber alasan karena versi baru sudah menggantikannya
- **C.** Catat nama pembuat berkas saja tanpa ID atau tindakan koreksi
- **D.** Simpan hanya grafik terbaru tanpa mengaitkan data yang digunakan

**Kunci: A.** Penelusuran memungkinkan perubahan diperiksa dan hasil lama ditafsirkan sesuai data serta aturan yang digunakan pada saat itu.

## 99. Sulit

Jika grafik v2 masih memakai hitungan A=30 dan B=20, masalahnya ialah ...

- **A.** Grafik tidak diperbarui mengikuti sumber versi yang dinyatakan
- **B.** Jumlah awal harus dipertahankan agar perbandingan versi selalu sama
- **C.** Label v2 boleh dipakai karena warna grafik sudah diperbarui meskipun angka masih v1
- **D.** Komposisi tidak perlu diperbarui selama kedua kategori masih bernama A dan B

**Kunci: A.** Laporan dan dataset harus mengacu pada versi yang sama. Bentuk grafik yang rapi tidak memperbaiki sumber angka yang tertinggal.

## 100. Sulit

Sebelum memakai v2 pada tahap berikutnya, pemeriksaan yang paling sesuai ialah ...

- **A.** Cukup lihat grafik dapat dibuat karena itu membuktikan hasil transformasi benar
- **B.** Cukup pastikan semua label berupa teks tanpa menelusuri sumber koreksi
- **C.** Cukup cocokkan jumlah akhir tanpa menilai perpindahan label atau asal duplikat
- **D.** Cocokkan jumlah, komposisi, keunikan sumber, dan jejak koreksi dengan aturan yang dinyatakan

**Kunci: D.** Kualitas hasil transformasi meliputi isi, hubungan, dan asal perubahan. Keberhasilan membuka berkas tidak membuktikan seluruh syarat terpenuhi.
