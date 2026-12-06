# Menguji dan mendebug program — revisi bahasa 4 Desember 2026

Soal melatih pengujian instruksi, hasil harapan dan hasil nyata, jejak langkah, kasus batas dan pembetulan aturan. Seluruh contoh menggunakan model kertas, hitungan atau permainan bidak, bukan pengujian keamanan sistem nyata.

## 1. Mudah — ID 35442

Sebuah pola seharusnya berakhir dengan bintang, tetapi pita yang dicetak berakhir dengan lingkaran. Informasi mana yang perlu dibaca bersama untuk memulai pemeriksaan?

- **A.** warna pena dan nama kertas
- **B.** urutan bentuk yang diminta dan urutan yang tercetak
- **C.** jumlah huruf pada judul dan nama pencetak
- **D.** banyak pita milik regu lain

**Kunci: B.** Perbandingan tujuan dan hasil nyata membantu menunjukkan bagian yang berbeda. Informasi lain belum langsung menunjukkan letak persoalan.

## 2. Mudah — ID 35444

Pada permainan kartu perintah, Dila menemukan langkah yang tidak memberi hasil sesuai sasaran. Ia menelusuri penyebabnya, membetulkan langkah itu, dan mengujinya lagi. Kegiatan tersebut disebut ... .

- **A.** debugging (mencari dan memperbaiki kesalahan)
- **B.** menghitung jumlah kartu
- **C.** memulai permainan dari target
- **D.** mengganti seluruh tujuan

**Kunci: A.** Debugging adalah mencari penyebab hasil tidak sesuai, memperbaikinya, dan memeriksa hasil perbaikan. Contoh ini menggunakan kartu permainan, bukan sistem nyata.

## 3. Mudah — ID 35446

Untuk menguji rute yang sudah diperbaiki dari awal, bidak perlu ...

- **A.** dikembalikan ke posisi dan hadap awal yang ditentukan
- **B.** diletakkan di target sebelum petunjuk dijalankan
- **C.** tetap di tempat salah terakhir tanpa mencatat perubahan awal
- **D.** diubah arah hadapnya secara acak agar uji lebih cepat

**Kunci: A.** Keadaan awal yang sama membantu membandingkan petunjuk lama dan baru. Memulai dari target atau tempat berbeda tanpa ketentuan akan mengubah tugas pengujiannya.

## 4. Mudah — ID 35448

Aturan pola angka menyatakan setiap angka masukan ditambah dua. Untuk uji masukan 5, hasil harapan yang harus dicatat ialah ... .

- **A.** 7
- **B.** 5
- **C.** 2
- **D.** 10

**Kunci: A.** Tujuan menetapkan tambah dua, sehingga hasil yang diperiksa adalah 5+2=7.

## 5. Mudah — ID 35450

Tugas membuat lima segitiga pada kertas. Hasil yang terlihat adalah empat segitiga. Catatan yang langsung didukung oleh hasil itu ialah ... .

- **A.** semua bentuk seharusnya lingkaran
- **B.** jumlah segitiga kurang satu
- **C.** lima segitiga sudah tercetak
- **D.** empat segitiga berarti semua langkah salah

**Kunci: B.** Sasaran jumlah lima belum tercapai karena yang terlihat empat. Belum ada bukti bahwa bentuknya salah atau seluruh perintah salah.

## 6. Mudah — ID 35452

Raka mengubah satu kartu instruksi yang diduga menyebabkan pola salah. Sebelum menyatakan perbaikan berhasil, ia perlu ... .

- **A.** membuat sasaran baru sesuai hasil yang tadi salah
- **B.** menjalankan versi baru dan mencocokkan hasil dengan pola sasaran
- **C.** menyimpan kartu baru tanpa mencobanya
- **D.** menambah dua kartu lain tanpa membaca hasil

**Kunci: B.** Revisi adalah dugaan pemecahan. Hasil uji versi baru diperlukan untuk mengetahui apakah masalah teratasi.

## 7. Mudah — ID 35454

Pemilah kartu seharusnya menerima setiap angka ganjil. Pada uji nomor 6, kartu diterima. Catatan uji yang benar ialah ... .

- **A.** lulus; 6 ganjil
- **B.** gagal; 6 genap dan seharusnya ditolak
- **C.** gagal; 6 seharusnya diterima
- **D.** lulus; 6 lebih besar daripada 5

**Kunci: B.** Enam genap, sehingga tidak termasuk angka ganjil yang diterima. Hasil nyata diterima berbeda dari harapan ditolak.

## 8. Mudah — ID 35456

Dua teman mencoba petunjuk menggambar garis. Mana catatan yang paling membantu menemukan bagian yang perlu diperbaiki?

- **A.** Garisnya kurang bagus menurutku.
- **B.** Langkah ketiga membuat garis ke bawah, padahal diagram meminta ke atas.
- **C.** Program ini lebih panjang daripada milik kelompok lain.
- **D.** Semua petunjuk perlu diganti.

**Kunci: B.** Keterangan langkah ketiga beserta arah nyata dan arah harapan menunjuk bagian yang dapat diperiksa. Pendapat umum belum memberi petunjuk serupa.

## 9. Mudah — ID 35458

Instruksi memiliki delapan langkah dan hasil akhir berbeda dari gambar contoh. Cara menemukan ketidaksesuaian pertama ialah ... .

- **A.** hitung judul instruksi tanpa melihat langkah
- **B.** ubah seluruh langkah menjadi satu perintah baru
- **C.** catat hasil setiap langkah dan bandingkan dengan urutan yang diharapkan
- **D.** periksa hanya langkah terakhir dan anggap sebelumnya benar

**Kunci: C.** Catatan bertahap membantu mengetahui kapan hasil mulai berbeda. Langkah akhir saja tidak menunjukkan sumber perbedaan awal.

## 10. Mudah — ID 35460

Mesin penjumlah kelereng menghasilkan jawaban benar ketika diberi tiga kelereng. Kotak kosong belum diuji. Apa kesimpulan yang tepat?

- **A.** Semua jumlah kelereng pasti benar.
- **B.** Kotak kosong pasti menghasilkan tiga.
- **C.** Pengujian dengan tiga kelereng tidak memberi informasi apa pun.
- **D.** Hasil pada tiga kelereng sesuai; hasil pada kotak kosong belum diketahui.

**Kunci: D.** Satu uji mendukung kesesuaian pada masukan itu saja. Kotak kosong adalah keadaan lain yang perlu diperiksa.

## 11. Mudah — ID 35462

Dalam permainan, K berarti putar kanan di tempat, bukan pindah ke petak sebelah kanan. Teman menjalankan K dengan cara menggeser bidak. Apa yang perlu dibetulkan sebelum menguji kembali?

- **A.** posisi bintang agar sesuai hasil salah
- **B.** cara menjalankan K sesuai legenda
- **C.** arti semua simbol selain K
- **D.** jumlah petak di papan

**Kunci: B.** Kesalahan dapat muncul karena perintah dilakukan tidak sesuai maknanya. Jalankan K sebagai putaran tanpa perpindahan sebelum menilai susunan perintah.

## 12. Mudah — ID 35464

Lembar uji hanya berisi keterangan “berhasil”. Agar teman dapat mengulang percobaan yang sama, informasi yang perlu dicatat ialah ... .

- **A.** nomor percobaan dan jumlah masukan tanpa nilai masukannya
- **B.** jumlah baris lembar uji saja
- **C.** masukan, keadaan awal dan versi petunjuk yang digunakan
- **D.** nama kelompok tanpa rincian petunjuk

**Kunci: C.** Masukan, awal dan versi menentukan percobaan yang akan diulang. Catatan berhasil saja tidak menunjukkan kondisi percobaan.

## 13. Mudah — ID 35466

Pemilah memilih bentuk lingkaran dan menolak bentuk lainnya. Seluruh kartu uji bergambar lingkaran dan telah diterima. Contoh tambahan yang menguji cabang lain ialah ... .

- **A.** kartu lingkaran dengan harapan diterima
- **B.** kartu lingkaran dengan harapan ditolak
- **C.** kartu segitiga dengan harapan ditolak
- **D.** kartu segitiga dengan harapan diterima

**Kunci: C.** Segitiga bukan lingkaran dan seharusnya ditolak. Contoh itu memeriksa perilaku yang belum diuji.

## 14. Mudah — ID 35468

Dua anak menjalankan perintah maju dua petak, tetapi satu bidak mulai di petak 1 dan lainnya di petak 3. Mereka berhenti di tempat berbeda. Apa yang perlu dipastikan sebelum menyebut salah satu hasil salah?

- **A.** posisi awal, arah hadap dan sasaran yang berlaku bagi setiap percobaan
- **B.** bahwa kedua bidak harus selalu berhenti di petak yang sama
- **C.** bahwa perintah maju harus dihapus
- **D.** warna bidak menentukan jarak maju

**Kunci: A.** Petunjuk yang sama dapat menghasilkan lokasi akhir berbeda dari awal berbeda. Kondisi tiap percobaan dan sasaran harus dibandingkan.

## 15. Mudah — ID 35470

Penguji melihat urutan A–B–D, padahal tujuan A–B–C–D. Bagian yang jelas terlewat ialah ...

- **A.** B di tengah
- **B.** A di awal
- **C.** C di antara B dan D
- **D.** D di akhir

**Kunci: C.** Tiga bagian yang terlihat sudah ada pada tempat relatifnya. C yang seharusnya sebelum D belum muncul, sehingga itu temuan yang langsung didukung perbandingan.

## 16. Mudah — ID 35472

Program harus menghitung banyak kartu pada kotak. Untuk menguji saat tidak ada kartu sama sekali, masukan yang dipakai ialah ...

- **A.** kotak berisi lima kartu tanpa menghitungnya
- **B.** kotak kosong tetapi hasil harapan ditebak 1
- **C.** kotak kosong dengan hasil harapan 0
- **D.** kotak berisi satu kartu dengan hasil harapan 0

**Kunci: C.** Kasus kosong menguji apakah penghitung memberi nol saat tidak ada benda. Ini keadaan berbeda dari satu benda atau beberapa benda dan perlu hasil harapan yang jelas.

## 17. Mudah — ID 35474

Pita target A–B–A–B, tetapi hasilnya A–B–B–A. Jumlah tiap huruf sama. Apa yang tetap perlu diperiksa?

- **A.** hanya jumlah A sekali lagi
- **B.** urutan hurufnya
- **C.** hanya jumlah B sekali lagi
- **D.** bahwa semua huruf berasal dari dua jenis

**Kunci: B.** Kesamaan jumlah belum memastikan susunan sama. Posisi ketiga serta keempat berbeda dari target, sehingga pengujian perlu memperhatikan urutan.

## 18. Mudah — ID 35476

Teman baru selesai menulis tiga dari enam langkah gambar. Jika ia mencoba tiga langkah awal sekarang, apa manfaatnya?

- **A.** dapat menganggap tiga langkah yang belum ditulis sudah benar
- **B.** dapat memeriksa bagian awal sebelum menambah langkah lanjutan
- **C.** tidak perlu menguji gambar lengkap nanti
- **D.** dapat mengganti tujuan gambar tanpa membaca hasil

**Kunci: B.** Pengujian bertahap mempersempit bagian yang perlu diperiksa. Langkah lanjutan dan keseluruhan tetap memerlukan uji setelah lengkap.

## 19. Mudah — ID 35478

Sesudah revisi, contoh yang dulu gagal kini berhasil. Penguji masih menyimpan contoh lain yang dulu sudah benar. Mengapa contoh lama yang benar juga dicoba lagi?

- **A.** karena keberhasilan lama membuktikan program baru pasti sama
- **B.** karena contoh yang dulu gagal tidak boleh dipakai ulang
- **C.** agar masukan lama dapat diganti diam-diam tanpa dicatat
- **D.** untuk memeriksa apakah revisi mengganggu bagian yang semula sesuai

**Kunci: D.** Perubahan dapat memperbaiki satu keadaan tetapi memengaruhi keadaan lain. Mencoba kembali kedua jenis contoh membantu menilai perbaikan secara lebih lengkap.

## 20. Mudah — ID 35480

Targetnya enam ketukan. Kartu saat ini berbunyi Ulangi 4 kali [ketuk; ketuk]. Hanya angka di depan kurung boleh diubah. Angka pengulangan yang benar ... .

- **A.** 2
- **B.** 4
- **C.** 6
- **D.** 3

**Kunci: D.** Setiap putaran menghasilkan dua ketuk. Tiga putaran menghasilkan enam sesuai sasaran.

## 21. Mudah — ID 35482

Tabel percobaan menyimpan angka harapan 7 dan angka nyata 9 pada satu uji. Mengapa sebaiknya kedua angka tidak digabung menjadi satu?

- **A.** agar perbedaan hasil sasaran dan hasil percobaan tetap dapat diperiksa
- **B.** agar selalu dapat dijumlah menjadi 16
- **C.** agar angka harapan bisa diganti otomatis menjadi 9
- **D.** agar hasil nyata tidak pernah dibandingkan

**Kunci: A.** Dua angka mempunyai fungsi berbeda. Menyimpannya secara terpisah menjaga bukti selisih yang perlu ditelusuri.

## 22. Mudah — ID 35484

Aturan menambah satu poin hanya ketika kartu memiliki bintang. Untuk menguji keadaan yang tidak menambah poin, pilihan yang sesuai ialah ... .

- **A.** kartu berbintang, harapan poin tetap
- **B.** kartu tanpa bintang, harapan poin bertambah satu
- **C.** kartu tanpa bintang, harapan poin tetap
- **D.** kartu berbintang, harapan poin bertambah satu

**Kunci: C.** Kartu tanpa bintang gagal memenuhi syarat penambahan, sehingga nilai tetap.

## 23. Mudah — ID 35486

Bidak baru menjalankan dua dari tiga perintah. Ia belum sampai ke bintang. Sebelum menilai hasil keseluruhan, penguji sebaiknya ... .

- **A.** hapus perintah ketiga karena belum dipakai
- **B.** selesaikan perintah ketiga sesuai aturan, kemudian periksa posisi
- **C.** ganti tempat bintang dengan petak sekarang
- **D.** tambah satu perintah baru sebelum membaca perintah ketiga

**Kunci: B.** Keadaan sementara belum merupakan hasil seluruh petunjuk. Jalankan semua perintah sesuai ketentuan sebelum menilai akhir.

## 24. Mudah — ID 35488

Sebuah kartu diperbaiki dari kiri menjadi kanan. Untuk mengetahui pengaruh perubahan itu, versi lama dan baru sebaiknya ...

- **A.** disamakan namanya tanpa menyimpan isi mana yang dipakai
- **B.** dihapus seluruh catatannya setelah satu uji
- **C.** dicampur tiap langkah tanpa mencatat pergantian
- **D.** dibedakan dan diberi catatan perubahan

**Kunci: D.** Catatan versi membantu menautkan hasil dengan petunjuk yang benar-benar dijalankan. Mencampur dua versi membuat letak perbaikan dan hasilnya sulit diperiksa.

## 25. Mudah — ID 35490

Empat kotak masing-masing harus mendapat satu cap. Hasil nyata pada kotak 1–4 adalah 1,0,2,1. Bagian yang perlu ditinjau ... .

- **A.** kotak 1 dan 4
- **B.** kotak 3 saja
- **C.** kotak 2 dan 3
- **D.** tidak ada karena total cap empat

**Kunci: C.** Kotak kedua kurang satu dan kotak ketiga kelebihan satu. Total empat tidak menutupi pembagian yang salah.

## 26. Mudah — ID 35492

Penguji ingin memeriksa perintah putar di tempat, tetapi hanya mencatat petak akhir. Informasi tambahan yang langsung perlu dicatat ialah ...

- **A.** arah hadap sebelum dan sesudah putaran
- **B.** hanya banyak kartu maju tanpa menelusuri putaran
- **C.** hanya apakah target ada di atas kertas
- **D.** hanya nomor urut petak awal sekali lagi

**Kunci: A.** Putaran dapat mengubah hadap tanpa memindahkan petak. Mencatat petak saja dapat melewatkan kesalahan arah, sehingga aspek yang diuji perlu sesuai dengan fungsi perintah.

## 27. Mudah — ID 35494

Pita petunjuk V1 mempunyai huruf B pada posisi kedua. Pada V2, posisi kedua diganti C. Agar teman tahu apakah revisi membantu, catatan mana paling lengkap?

- **A.** nomor V2 saja tanpa hasil uji
- **B.** isi sebelum dan sesudah perubahan, masukan uji, serta hasil uji ulang
- **C.** jumlah teman yang membaca pita
- **D.** jumlah huruf pada kedua pita saja

**Kunci: B.** Versi dan perubahan perlu dikaitkan dengan uji yang benar-benar dilakukan. Dengan demikian hasil perbaikan dapat diperiksa kembali.

## 28. Mudah — ID 35496

Bidak harus berhenti tepat pada bintang. Setelah mencapai bintang di petak 5, petunjuk masih menyuruh maju ke petak 6. Bagian yang perlu diperjelas ialah ... .

- **A.** ubah warna bintang menjadi biru
- **B.** jadikan petak 6 selalu tujuan baru
- **C.** hentikan perpindahan ketika bidak telah tiba di bintang
- **D.** ulangi perpindahan setelah bintang

**Kunci: C.** Masalah yang tampak ialah gerak lanjutan sesudah tujuan tercapai. Menetapkan kondisi berhenti menjaga sasaran semula.

## 29. Mudah — ID 35498

Sebuah penghitung boleh dimulai dari angka 0 hingga 4. Percobaan sudah dilakukan pada 1,2,3,4. Masukan sah mana masih perlu dicoba?

- **A.** 5
- **B.** 6
- **C.** 0
- **D.** 4 sekali lagi

**Kunci: C.** Nol merupakan batas bawah yang belum diuji. Empat sudah tercakup, sedangkan lima dan enam berada di luar rentang.

## 30. Mudah — ID 35500

Tujuan bidak adalah satu petak atas dan satu petak kanan, tanpa rintangan atau aturan arah akhir. Teman memakai atas lalu kanan, sedangkan contoh kanan lalu atas. Penilaian yang tepat ... .

- **A.** keduanya dapat memenuhi tujuan posisi karena urutan gerak berbeda tidak selalu salah
- **B.** hanya contoh benar karena semua urutan lain dilarang
- **C.** keduanya salah karena harus melangkah dua petak ke kanan
- **D.** teman salah karena atas tidak boleh menjadi langkah pertama

**Kunci: A.** Kedua urutan mencapai satu kanan satu atas dari awal. Tidak ada syarat lintasan lain, sehingga kedua cara sah.

## 31. Sedang — ID 35502

Penghitung model harus menghasilkan banyak kancing. Lima kancing memberi hasil 7. Jejak menunjukkan catatan awal 2 dan tambahan satu untuk setiap kancing sudah benar. Perbaikan yang menjaga tujuan ialah ... .

- **A.** isi penghitung awal menjadi 5
- **B.** isi penghitung awal menjadi 0
- **C.** kurangi satu pada setiap penambahan
- **D.** ganti hasil akhir tetap 5 pada semua masukan

**Kunci: B.** Dua awal yang tidak mewakili kancing membuat hasil lebih dua. Memulai nol memberi lima pada uji ini dan jumlah tepat pada masukan lain.

## 32. Sedang — ID 35504

Untuk setiap angka masukan, mesin harus menghasilkan dua kali angka tersebut. Uji masukan 3 menghasilkan 9 karena kartu perintah berbunyi “kalikan 3”. Perbaikannya ... .

- **A.** ganti kalikan 3 dengan kalikan 2
- **B.** isi hasil selalu 6
- **C.** ganti masukan 3 menjadi 2
- **D.** kurangi hasil 3 pada setiap masukan

**Kunci: A.** Pengali tiga tidak sesuai syarat dua kali. Mengganti pengali memperbaiki hubungan untuk semua masukan, sedangkan hasil tetap atau pengurangan tiga hanya kebetulan cocok pada contoh tertentu.

## 33. Sedang — ID 35506

Model menerima pita dengan panjang paling banyak 6 cm. Salinan aturan salah memakai “kurang dari 6 cm”. Uji panjang 5 dan 7 cm belum menunjukkan perbedaan. Ukuran mana perlu dicoba?

- **A.** 4 cm
- **B.** 6 cm
- **C.** 5 cm lagi
- **D.** 8 cm

**Kunci: B.** Enam seharusnya diterima pada paling banyak enam, tetapi ditolak syarat kurang dari enam. Dua aturan sepakat pada 5 dan 7.

## 34. Sedang — ID 35508

Pencetak memberi cap pada nomor 2–6 termasuk batas. Dua salinan bermasalah: P hanya keliru menolak nomor 2; Q hanya keliru menolak nomor 6. Pasangan masukan yang menjamin menemukan kedua masalah ialah ... .

- **A.** 2 dan 4
- **B.** 4 dan 6
- **C.** 2 dan 6
- **D.** 1 dan 7

**Kunci: C.** P hanya berbeda pada dua dan Q hanya pada enam. Kedua batas perlu dicoba agar masing-masing contoh salah muncul.

## 35. Sedang — ID 35510

Bidak harus berjalan menuju petak target dan berhenti tanpa langkah jika sejak awal sudah berada di target. Program salah selalu melangkah dahulu baru memeriksa target. Uji yang langsung membongkar kesalahan itu ialah ...

- **A.** mulai tepat di petak target dengan harapan nol langkah
- **B.** memindah target setelah bidak mulai tanpa mencatatnya
- **C.** mulai dua petak sebelum target dengan harapan dua langkah
- **D.** mulai satu petak sebelum target dengan harapan satu langkah

**Kunci: A.** Keadaan mulai sama dengan target seharusnya tidak memerlukan perpindahan. Program yang memaksa satu langkah dahulu sudah gagal pada langkah awal. Dua keadaan sebelum target belum tentu mengungkap masalah pemeriksaan yang terlambat itu.

## 36. Sedang — ID 35512

Bidak seharusnya maju satu petak mengikuti arah hadap. P selalu maju ke utara tanpa melihat hadap. Uji sebelumnya menghadap utara memberi hasil benar. Masukan yang menunjukkan masalah ialah ... .

- **A.** menghadap utara, dengan harapan satu petak utara
- **B.** menghadap barat, dengan harapan satu petak utara
- **C.** menghadap utara tanpa gerakan
- **D.** menghadap barat, dengan harapan bergerak satu petak ke barat

**Kunci: D.** Ketika hadap barat, maju yang benar bergerak ke barat. P tetap ke utara. Uji berbeda hadap memisahkan dua perilaku.

## 37. Sedang — ID 35514

Skor boleh paling tinggi 10. Satu kejadian harus menambah 2 lalu membatasi hasil menjadi 10 jika berlebih. Program keliru membatasi dahulu lalu menambah 2. Uji awal 4 berhasil, tetapi awal 9 memberi 11. Perbaikan paling langsung ialah ...

- **A.** tempatkan pemeriksaan batas setelah penambahan
- **B.** ganti semua skor awal menjadi 4
- **C.** hapus pemeriksaan batas karena satu uji berhasil
- **D.** tetapkan hasil selalu 10 walau masih di bawah batas

**Kunci: A.** Dari sembilan, batas sebelum penambahan belum terlampaui, lalu tambah dua membuat sebelas lolos tanpa pemeriksaan akhir. Memindah pemeriksaan sesudah penambahan menjaga batas sekaligus tetap memberi hasil enam untuk awal empat.

## 38. Sedang — ID 35516

Variabel K menghitung kartu kotak, L menghitung kartu lingkaran. Keduanya mulai nol. Pada kartu kotak, program keliru menambah L dua; pada lingkaran, L ditambah satu dengan benar. Uji dua kotak satu lingkaran memberi K0,L5. Perbaikan cabang kotak ... .

- **A.** tambahkan dua pada K dan tetap menambah L dua
- **B.** kurangi L satu pada setiap kotak, K tetap
- **C.** tambahkan satu pada K, bukan dua pada L
- **D.** tetapkan K=2 untuk semua kotak tanpa menghitung

**Kunci: C.** Tujuan menghitung satu per kartu sesuai bentuk. Memperbarui K satu kali untuk setiap kotak memberi K2,L1 pada uji ini dan tetap bekerja pada jumlah lain.

## 39. Sedang — ID 35518

Dua baris masing-masing harus berisi tiga titik. Pencetak membuat empat titik di atas dan dua di bawah. Hasil total enam benar. Apa yang belum memenuhi?

- **A.** jumlah titik pada setiap baris
- **B.** jumlah titik keseluruhan
- **C.** banyak baris yang dibuat
- **D.** jenis bentuk yang dicetak

**Kunci: A.** Aturan meminta tiga per baris. Empat dan dua tidak sesuai, walaupun totalnya enam dan ada dua baris.

## 40. Sedang — ID 35520

Penghitung kartu perlu diuji pada kotak kosong, kotak satu kartu dan kotak dengan sedikitnya dua kartu. Daftar percobaan yang mencakup ketiga keadaan ialah ... .

- **A.** 1,2,4 kartu
- **B.** 0,2,4 kartu
- **C.** 0,0,1 kartu
- **D.** 0,1,4 kartu

**Kunci: D.** Nol menguji kosong, satu menguji tepat satu dan empat mewakili beberapa kartu. Ketiganya diperlukan.

## 41. Sedang — ID 35522

Sasaran pita P–Q–R–Q. Hasil cetak P–Q–R–R–Q. Satu simbol boleh dihapus. Tindakan tepat ... .

- **A.** hapus Q pertama
- **B.** hapus salah satu dari dua R yang berdampingan
- **C.** hapus P
- **D.** hapus Q terakhir

**Kunci: B.** Dua R berurutan mewakili satu R tambahan yang tidak diminta. Menghapus salah satu menghasilkan P–Q–R–Q tepat.

## 42. Sedang — ID 35524

Uji satu menghitung dua benda dari nol dan berhasil. Uji berikutnya menghitung empat benda namun hasil 6 karena penghitung masih menyimpan angka 2. Tiap uji seharusnya berdiri sendiri. Perbaikan ... .

- **A.** isi penghitung dua pada awal seluruh uji
- **B.** isi penghitung nol pada awal setiap uji
- **C.** kurangi dua hanya jika jumlah benda empat
- **D.** gabungkan dua uji menjadi satu jumlah

**Kunci: B.** Pengisian awal per uji menghilangkan hasil sebelumnya. Empat benda akan dihitung dari nol dan memberi empat.

## 43. Sedang — ID 35526

Aturan model: gandakan masukan, kemudian tambah tiga. Pada masukan 4, penguji menulis harapan 14, sedangkan model menghasilkan 11. Hasil mana yang sesuai?

- **A.** 14; tambahan tiga harus sebelum penggandaan
- **B.** 11; aturan seharusnya diganti menjadi hanya tambah tujuh
- **C.** 11; harapan salah karena penggandaan dilakukan dahulu
- **D.** 14; output harus selalu lebih besar tiga dari 11

**Kunci: C.** Empat digandakan menjadi delapan, lalu ditambah tiga menjadi sebelas. Harapan empat belas berasal dari urutan berbeda: (4+3)×2.

## 44. Sedang — ID 35528

Empat langkah seharusnya memberi nilai 2,4,6,8. Catatan hasil adalah 2,4,7,9. Langkah mana memunculkan perbedaan pertama yang tercatat?

- **A.** langkah 1
- **B.** langkah 2
- **C.** langkah 3
- **D.** langkah 4

**Kunci: C.** Dua nilai awal cocok. Pada langkah ketiga, seharusnya enam tetapi tercatat tujuh. Perbedaan pertama teramati di sana.

## 45. Sedang — ID 35530

Sebuah pemetaan simbol hanya menerima A, B dan C. Hasilnya ditentukan sepenuhnya oleh simbol masukan dan tidak menggunakan keadaan lain atau pilihan acak. Ketiga masukan sudah diuji dan hasil lengkapnya sesuai aturan. Kesimpulan ... .

- **A.** masukan D juga terbukti benar walaupun tidak diizinkan
- **B.** hanya satu dari tiga masukan telah dicoba
- **C.** seluruh masukan sah dalam model ini telah diuji sesuai
- **D.** ketiganya harus dianggap tidak teruji karena modelnya kecil

**Kunci: C.** Domain model hanya tiga simbol dan setiap kemungkinan telah diperiksa dengan seluruh hasil yang diminta. Kesimpulan tidak berlaku otomatis untuk masukan di luar model.

## 46. Sedang — ID 35532

Tujuan memilih pita lebih panjang; jika dua pita sama panjang, pilih A. Program salah memakai “jika A lebih panjang, pilih A; selain itu B”. Uji 4 cm dan 6 cm berhasil memilih B. Masukan tambahan yang mengungkap kesalahan ialah ...

- **A.** A 7 cm, B 2 cm; harapan A
- **B.** A 4 cm, B 6 cm lagi; harapan B
- **C.** A 5 cm, B 5 cm; harapan A
- **D.** A 3 cm, B 6 cm; harapan B

**Kunci: C.** Saat panjang sama, perbandingan lebih panjang salah sehingga program memilih B, padahal ketentuan meminta A. Dua kasus panjang berbeda belum menguji aturan khusus saat sama.

## 47. Sedang — ID 35534

Satu kartu bernilai “geser 4 petak” berhasil menggerakkan bidak empat petak. Penghitung perjalanan malah bertambah satu karena satu kartu dibaca. Agar kartu berisi berbagai jumlah langkah tetap dihitung benar ... .

- **A.** tambahkan jumlah petak yang dilalui, bukan jumlah kartu saja
- **B.** tetapkan penghitung selalu empat pada setiap gerak
- **C.** hapus seluruh kartu dengan jumlah petak lebih dari satu
- **D.** hitung warna kartu sebagai jumlah petak

**Kunci: A.** Yang diminta total petak, bukan banyak kartu. Kartu dengan empat petak menambah empat pada penghitung.

## 48. Sedang — ID 35536

Baris hanya memiliki petak 1 sampai 5. Tujuan melarang keluar papan pada setiap langkah. Dari petak 4, program kanan 2 lalu kiri 1 berakhir bersih di 5 jika dibiarkan. Mengapa uji tetap harus dinyatakan gagal?

- **A.** langkah kanan kedua menuju petak 6 yang terlarang sebelum kembali
- **B.** karena setiap akhir di 5 selalu salah
- **C.** karena gerak kiri tidak pernah diizinkan pada papan apa pun
- **D.** karena tiga perpindahan otomatis lebih dari lima petak

**Kunci: A.** Batas berlaku sepanjang pelaksanaan, bukan hanya posisi akhir. Setelah 4→5, langkah berikut 5→6 sudah melanggar. Kembali ke lima tidak menghapus pelanggaran yang terjadi di tengah.

## 49. Sedang — ID 35538

Pemilah harus menerima kartu bergaris dan bernomor genap. Versi P menerima kartu yang bergaris atau genap. Uji kartu bergaris nomor 2 diterima keduanya. Contoh pembeda yang benar ialah ... .

- **A.** kartu bergaris nomor 3, harapan ditolak tetapi P menerima
- **B.** kartu tanpa garis nomor 3, harapan ditolak dan P menolak
- **C.** kartu bergaris nomor 4, harapan diterima dan P menerima
- **D.** kartu bergaris nomor 2 lagi

**Kunci: A.** Kartu bergaris nomor tiga memenuhi tepat satu syarat. Aturan dan menolak, tetapi atau menerima, sehingga contoh itu membedakan keduanya.

## 50. Sedang — ID 35540

Pada denah, S mulai di A1 dan T target di B3. Petak A2 tertutup. Kanan dan bawah masing-masing berpindah satu petak pada kertas. Urutan lama kanan–kanan–bawah gagal karena menabrak petak tertutup. Susunan tiga kartu yang memperbaiki rute tanpa menambah langkah ialah ... 

![Kartu pengalaman](gambar/50-uji-grid.png)



- **A.** bawah–kanan–kanan
- **B.** kanan–kanan–bawah
- **C.** bawah–kanan–bawah
- **D.** kanan–bawah–kanan

**Kunci: A.** Bawah dahulu membawa S ke B1, lalu kanan ke B2 dan B3. Semua petak terbuka dan target tercapai. Dua urutan yang mulai kanan langsung menyentuh A2; bawah–kanan–bawah berakhir C2, bukan B3.

## 51. Sedang — ID 35542

Sebuah mesin menyalin kata dengan cara membuang huruf terakhir. Tujuan sebenarnya menyalin UTUH, termasuk kata satu huruf. Uji kata “A” menghasilkan teks kosong. Perbaikan yang sesuai ialah ...

- **A.** jangan membuang huruf terakhir saat menyalin
- **B.** selalu isi hasil “A” untuk semua kata
- **C.** tambahkan huruf terakhir dua kali pada semua hasil
- **D.** tolak kata satu huruf meski tujuan mengizinkannya

**Kunci: A.** Kasus satu huruf memperlihatkan seluruh isi hilang ketika huruf terakhir dibuang. Menyalin semua huruf mempertahankan kata pendek maupun panjang; hasil tetap A atau penolakan masukan mengubah tujuan yang ditetapkan.

## 52. Sedang — ID 35544

Pita perintah V1 dan V2 sama panjang, tetapi berbeda pada posisi keempat. Catatan hasil salah tidak menyebut versi. Apa yang harus diketahui sebelum menyimpulkan perubahan posisi keempat penyebabnya?

- **A.** bahwa V2 selalu benar karena lebih baru
- **B.** versi yang digunakan, masukan dan keadaan awal saat uji
- **C.** jumlah simbol saja pada kedua versi
- **D.** warna tinta label versi

**Kunci: B.** Tanpa kaitan hasil dengan versi dan kondisi uji, perbedaan hasil belum dapat dihubungkan ke perubahan tersebut.

## 53. Sedang — ID 35546

Kotak kosong mendapat cap karena petunjuk selalu membuat cap pertama sebelum memeriksa benda. Tujuan satu cap per benda. Perbaikan yang sesuai ... .

- **A.** beri dua cap ketika kotak kosong
- **B.** periksa apakah ada benda yang belum dihitung sebelum setiap cap
- **C.** anggap satu cap pada kotak kosong benar
- **D.** tetapkan setiap kotak harus berisi tepat satu benda

**Kunci: B.** Cap hanya boleh dibuat untuk benda yang benar-benar dihitung. Pemeriksaan sebelum cap menjaga hasil nol saat kosong dan satu per benda saat berisi.

## 54. Sedang — ID 35548

Sasaran pita A–C–B–D. Penguji hanya mencocokkan simbol pertama dan terakhir. Pita salah yang masih lolos dua pemeriksaan itu ialah ... .

- **A.** D–C–B–A
- **B.** A–C–D–B
- **C.** C–A–B–D
- **D.** A–B–C–D

**Kunci: D.** A–B–C–D mempunyai awal A dan akhir D seperti sasaran, tetapi simbol tengah tertukar. Ketiga pilihan lain gagal pada paling sedikit satu ujung.

## 55. Sedang — ID 35550

Target untuk masukan 1,2,3 adalah masukan dikali dua. Revisi memberi hasil tetap 4. Percobaan pada masukan 2 lulus. Apakah revisi memenuhi semua masukan?

- **A.** Ya; hasil 4 cocok untuk semua masukan.
- **B.** Tidak; masukan 1 dan 3 seharusnya menghasilkan 2 dan 6.
- **C.** Tidak; pada masukan 2 seharusnya hasil 2.
- **D.** Ya; cukup mengganti semua masukan menjadi 2.

**Kunci: B.** Hasil tetap empat cocok hanya pada masukan dua. Masukan lain memerlukan hasil berbeda sesuai aturan penggandaan.

## 56. Sedang — ID 35552

Kartu diterima jika berangka lebih dari 5 dan genap. Uji sebelumnya menunjukkan 6 diterima dan 3 ditolak. Nomor mana menguji bahwa besar angka saja belum cukup?

- **A.** 8, dengan harapan diterima
- **B.** 3, dengan harapan ditolak
- **C.** 6, dengan harapan diterima
- **D.** 7, dengan harapan ditolak

**Kunci: D.** Tujuh lebih dari lima tetapi ganjil, sehingga harus ditolak. Jika aturan keliru hanya memeriksa lebih dari lima, tujuh akan diterima.

## 57. Sedang — ID 35554

Dua program memberi hasil akhir sama, tetapi mungkin berbeda pada langkah sebelumnya. Bagaimana memeriksanya?

- **A.** catat nilai akhir sekali lagi tanpa melihat langkah
- **B.** catat nilai setelah tiap langkah lalu cocokkan jejaknya
- **C.** hapus semua langkah yang berada di tengah
- **D.** anggap seluruh jejak sama karena hasil terakhir sama

**Kunci: B.** Langkah antara dapat berbeda dan kemudian tertutup oleh pembaruan berikutnya. Catatan tiap langkah memungkinkan membandingkan jejak.

## 58. Sedang — ID 35556

Target menyebut masukan hanya bilangan 1 sampai 3. Penguji mencoba 9 dan memperoleh keluaran yang tidak dirancang. Berdasarkan kejadian itu saja, ia ...

- **A.** belum membuktikan kesalahan terhadap masukan sah; perilaku di luar rentang perlu ketentuan sendiri
- **B.** boleh menulis bahwa 9 termasuk rentang 1 sampai 3
- **C.** harus menghapus tiga uji sah yang sebelumnya benar
- **D.** sudah membuktikan semua masukan 1 sampai 3 salah

**Kunci: A.** Masukan sembilan berada di luar lingkup yang dinyatakan. Jika perilaku luar rentang juga diinginkan, tujuannya perlu ditetapkan; tidak boleh menilai ketentuan yang belum ada seolah sudah menjadi janji program.

## 59. Sedang — ID 35558

Penghitung mulai nol dan bertambah satu ketika sebuah kartu sudah selesai diwarnai. Satu kartu baru mulai dikerjakan dan tiga kartu lain sudah selesai. Nilai yang seharusnya terbaca ... .

- **A.** 4
- **B.** 1
- **C.** 0
- **D.** 3

**Kunci: D.** Yang dihitung adalah tiga kartu yang telah selesai, bukan semua kartu yang sudah mulai dikerjakan.

## 60. Sedang — ID 35560

Dua bidak mencapai petak T. Target juga meminta hadap barat. P berhenti menghadap barat, Q menghadap selatan. Penilaian lengkap ... .

- **A.** keduanya memenuhi karena tiba di T
- **B.** P memenuhi kedua sasaran; Q hanya memenuhi sasaran posisi
- **C.** Q memenuhi keduanya karena selatan bersebelahan dengan barat
- **D.** keduanya gagal sebab arah mereka berbeda

**Kunci: B.** Lokasi dan hadap merupakan dua bagian tujuan. P benar keduanya, Q benar pada lokasi saja.

## 61. Sulit — ID 35562

Penghitung harus menghasilkan banyak benda, termasuk nol. Program salah mulai dari 1 dan melewatkan benda pertama, lalu tambah satu untuk setiap benda berikutnya. Uji 1,2,3 benda tampak benar, tetapi kosong menghasilkan 1. Hanya dua pilihan boleh diubah: nilai awal 0/1 dan apakah benda pertama ikut dihitung. Perbaikan yang benar untuk semua kasus ialah ...

- **A.** mulai 0 dan hitung semua benda
- **B.** mulai 0 tetapi tetap lewatkan benda pertama
- **C.** tetap mulai 1 dan lewatkan pertama karena tiga uji sudah lulus
- **D.** mulai 1 dan hitung semua benda

**Kunci: A.** Pada jumlah positif, satu awal menggantikan benda pertama yang terlewat sehingga dua kesalahan saling menutupi. Saat kosong tidak ada benda yang dapat menutupi satu awal itu. Mulai nol serta menghitung semua benda memperbaiki keduanya; mengubah satu saja membuat hasil positif kurang atau lebih satu.

## 62. Sulit — ID 35564

Ada empat kemungkinan kesalahan, tepat satu yang terjadi. P gagal hanya pada masukan 1 atau 2; Q pada 2 atau 3; R pada 3 atau 4; S pada 4 atau 5. Pada masukan lain masing-masing selalu benar. Dua masukan mana menjamin sedikitnya satu uji gagal, apa pun jenis kesalahannya?

- **A.** 1 dan 3
- **B.** 2 dan 3
- **C.** 2 dan 4
- **D.** 3 dan 5

**Kunci: C.** Masukan dua mengungkap P serta Q, empat mengungkap R serta S. Setiap pasangan lain pada pilihan melewatkan setidaknya satu kemungkinan. Satu masukan saja tidak dapat mencakup keempatnya karena tidak ada angka yang terdapat dalam empat daftar gagal sekaligus; dua cukup lewat pasangan dua-empat.

## 63. Sulit — ID 35566

Empat versi mesin belum dikenali: P memberi n+1, Q n+2, R dua kali n, S n sendiri. Penguji boleh satu kali mencoba bilangan bulat n dari 0 sampai 4. Pilih n paling kecil agar empat versi memberi empat hasil berbeda sehingga versi yang dipakai dapat diketahui. Jawabannya ...

- **A.** 3
- **B.** 2
- **C.** 1
- **D.** 0

**Kunci: A.** Untuk nol, R dan S sama nol. Untuk satu, P serta R sama dua; untuk dua, Q serta R sama empat. Pada tiga, hasil P=4,Q=5,R=6,S=3 semuanya berbeda. Jadi tiga paling kecil dalam pilihan yang diizinkan; cukup mencatat satu keluaran pada masukan itu.

## 64. Sulit — ID 35568

Bidak mulai menghadap utara. M maju satu petak mengikuti hadap, K putar kanan seperempat di tempat. Pita perintah salah M–K–M–K–M–M. Sasaran dua petak ke utara, dua ke timur dan hadap akhir selatan. Jumlah kartu tetap; satu tindakan hanya menukar dua kartu yang bersebelahan. Berapa tindakan minimum agar pita mencapai sasaran?


![Kartu pengalaman](gambar/revisi-koding3-uji-064-v1.png)



- **A.** 2 tindakan
- **B.** 4 tindakan
- **C.** 5 tindakan
- **D.** 3 tindakan

**Kunci: D.** Dua putaran membagi empat M ke arah utara, timur, selatan. Untuk mencapai dua utara dan dua timur, semuanya harus berupa M–M–K–M–M–K, tanpa maju ke selatan. K pertama semula di posisi 2 harus bergeser ke 3, K kedua dari 4 ke 6. Satu tukar menggeser satu K satu posisi. Jumlah minimum 1+2=3, dan dapat dicapai berturut-turut dengan memindahkan K pertama lalu K kedua.

## 65. Sulit — ID 35570

Lima kartu seharusnya menambah satu setiap kali dari awal 0. Tepat dua kartu salah: satu menambah 0, satu lagi menambah 2. Jejak sesudah kartu 1–5 adalah 1,1,2,4,5. Kartu mana harus diperbaiki, meskipun hasil akhir lima sudah tepat?

- **A.** kartu 1 dan 3
- **B.** kartu 3 dan 5
- **C.** kartu 2 dan 5
- **D.** kartu 2 dan 4

**Kunci: D.** Selisih tiap nilai dengan nilai sebelumnya ialah 1,0,1,2,1. Tambahan nol pada kartu kedua dan tambahan dua pada kartu keempat saling menutupi pada hasil akhir. Keduanya harus kembali menambah satu agar jejak lengkap benar.

## 66. Sulit — ID 35572

Tiga dugaan kesalahan diberikan: P gagal tepat saat angka masukan genap; Q gagal tepat saat bidak mulai menghadap timur; R gagal tepat saat angka masukan 2. Tepat satu dugaan benar. Uji angka 2 dari hadap timur gagal pada ketiganya. Pasangan dua uji tambahan yang membedakan semua dugaan ialah ...

- **A.** angka 4 dari utara, lalu angka 3 dari timur
- **B.** angka 4 dari timur, lalu angka 6 dari timur
- **C.** angka 3 dari utara, lalu angka 5 dari utara
- **D.** angka 2 dari timur, lalu angka 2 dari utara

**Kunci: A.** Pada 4-utara lalu 3-timur, P memberi gagal–lulus, Q lulus–gagal, R lulus–lulus, tiga pola berbeda. Dua angka genap dari timur menyamakan P/Q; dua ganjil dari utara tidak mengungkap satu pun; dua uji angka dua menyamakan P/R. Perbandingan memakai dugaan yang ditetapkan, bukan menyimpulkan sebab dari satu uji campuran.

## 67. Sulit — ID 35574

Model gambar menerima sepasang angka: banyak baris dan banyak titik per baris. Penulis selalu mengirim nilai kedua dalam pasangan titik, sehingga angka 2 berarti empat titik. Pencetak salah membaca angka kedua sebagai jumlah titik tunggal. Uji tiga baris, dua pasangan titik per baris menghasilkan enam titik. Hasil harapan dan perbaikan umum ialah ... .

- **A.** 6 titik; tidak perlu mengubah sambungan
- **B.** 12 titik; kalikan angka kedua dengan 2 sebelum dikirim sebagai banyak titik
- **C.** 12 titik; gandakan angka pertama sehingga menjadi enam baris
- **D.** 8 titik; selalu tambahkan dua titik tanpa memandang baris

**Kunci: B.** Tiga baris masing-masing dua pasangan berarti empat titik per baris, total dua belas. Pencetak memerlukan satuan titik, bukan pasangan titik. Jumlah titik sama dengan dua kali banyak pasangan. Pengubahan angka kedua saja mempertahankan jumlah baris yang diminta.

## 68. Sulit — ID 35576

Target gambar memuat tiga titik pada baris 1, tiga pada baris 2, dan tidak ada pada baris 3. Tiga versi mungkin menghasilkan banyak titik per baris: P=(3,3,0), Q=(2,4,0), R=(3,0,3). Uji total enam titik meluluskan ketiganya. Bila hanya boleh mengamati JUMLAH pada satu baris lagi, baris mana dapat membedakan semua versi?

- **A.** jumlah seluruh baris dihitung lagi tanpa dibedakan
- **B.** baris 2
- **C.** baris 3
- **D.** baris 1

**Kunci: B.** Pada baris dua, keluaran P tiga, Q empat, R nol, semuanya berbeda. Baris satu menyamakan P/R pada tiga, baris tiga menyamakan P/Q pada nol. Mengulang jumlah enam tidak menambah pembeda. Satu pengamatan yang tepat lebih berguna daripada uji baru yang memeriksa hal sama.

## 69. Sulit — ID 35578

Penghitung dimulai 0 setiap percobaan dan harus menghitung kartu biru tanpa memedulikan urutannya. Program salah: biru menambah 1, merah mengisi penghitung menjadi 0. Uji merah–biru–biru memberi 2 sehingga tampak benar. Uji dan perbaikan yang membongkar masalah ialah ...

- **A.** ulang merah–biru–biru saja; ganti semua hasil menjadi 2
- **B.** hapus kartu merah dari semua masukan agar pengisian nol tidak pernah dijalankan
- **C.** uji biru–biru–merah, harapan tetap 2; pada merah biarkan penghitung tetap
- **D.** uji biru–biru–merah dengan harapan 0 karena kartu terakhir merah

**Kunci: C.** Biru dua kali kemudian merah membuat hasil salah kembali nol, padahal jumlah biru tetap dua. Merah bukan alasan menghapus hitungan biru yang sudah terkumpul. Mengganti cabang merah menjadi tidak mengubah nilai memperbaiki semua urutan tanpa mengubah masukan atau mengisi hasil tetap.

## 70. Sulit — ID 35580

Tujuan untuk bilangan awal 0–8 adalah tambah dua kemudian batasi hasil paling tinggi 6. Versi P membatasi angka awal paling tinggi 6, baru menambah dua; Q menambah dua lalu membatasi hasil paling tinggi 7. Angka 0–4 sudah diuji sesuai. Masukan terkecil yang belum diuji dan memperlihatkan kesalahan kedua versi sekaligus adalah ... .

- **A.** 4; P dan Q memberi 6, target 6
- **B.** 6; P memberi 8, Q memberi 8, target 6
- **C.** 5; P dan Q memberi 7, target 6
- **D.** 7; P memberi 8, Q memberi 7, target 6

**Kunci: C.** Pada awal 0–4, kedua versi menghasilkan nilai yang sama dengan tujuan, yaitu 2–6. Awal 5 seharusnya dibatasi menjadi 6 setelah penambahan, tetapi P dan Q masing-masing memberi 7. Jadi lima merupakan masukan terkecil yang menyingkap kedua kesalahan.

## 71. Sulit — ID 35582

Delapan kartu seharusnya masing-masing menambah 1 dari awal 0. Tepat satu kartu rusak sehingga tidak menambah; hasil akhir 7. Penguji boleh mengulang dari awal dan memilih satu tempat untuk membaca nilai sesudah kartu ke-k. Tiap pembacaan memberitahu apakah kartu rusak termasuk kartu yang sudah dibaca atau yang belum dibaca. Dengan memilih tempat berikutnya berdasarkan temuan sebelumnya, paling sedikit berapa pembacaan diperlukan agar letak kartu pasti ditemukan dalam keadaan terburuk?

- **A.** 2
- **B.** 4
- **C.** 3
- **D.** 1

**Kunci: C.** Baca setelah kartu keempat: nilai empat berarti rusak pada separuh akhir, nilai tiga berarti separuh awal. Bagi empat calon menjadi dua dengan pembacaan berikutnya, lalu dua menjadi satu dengan pembacaan ketiga. Dua pembacaan hanya dapat membedakan paling banyak empat pola hasil, belum delapan letak. Tiga cukup dengan pembagian delapan–empat–dua–satu.

## 72. Sulit — ID 35584

Tiga pita menambah nilai dari 0 sebanyak empat kali, dengan tambahan P=(1,0,2,1), Q=(1,1,0,2), R=(1,0,1,2). Ketiganya berakhir pada 4. Penguji boleh membaca nilai pada dua nomor langkah yang dipilih sebelum percobaan. Pasangan mana menjamin ketiga pita dapat dibedakan?


![Kartu pengalaman](gambar/revisi-koding3-uji-072-v1.png)



- **A.** sesudah langkah 1 dan 2
- **B.** sesudah langkah 1 dan 4
- **C.** sesudah langkah 2 dan 3
- **D.** sesudah langkah 3 dan 4

**Kunci: C.** Jejak P=1,1,3,4; Q=1,2,2,4; R=1,1,2,4. Langkah 2 membedakan Q dari P/R; langkah 3 membedakan P dari Q/R. Gabungan memberi P(1,3), Q(2,2), R(1,2), tiga hasil berbeda. Langkah 1 dan 4 sama pada seluruh pita.

## 73. Sulit — ID 35586

Model menerima bilangan bulat 0–5. Target memberi cap A untuk bilangan genap kurang dari 5, cap B untuk yang lain. Versi lama memberi A pada semua angka kurang dari 5. Empat usul mengganti syarat pemberian A. Mana yang menjaga seluruh masukan sah?

- **A.** angka genap
- **B.** angka kurang dari 4
- **C.** angka genap atau kurang dari 5
- **D.** angka lebih dari 2 dan genap

**Kunci: A.** Pada domain 0–5, angka genap hanya 0,2,4 dan semuanya kurang dari 5. Jadi memeriksa genap saja setara dengan target. Kurang dari 4 salah menerima 1,3; atau kurang dari 5 salah menerima ganjil kecil; lebih dari 2 melewatkan 0 dan 2.

## 74. Sulit — ID 35588

Target keluaran ialah masukan ditambah 1, hanya untuk masukan 0,1,2. Versi lama memberi berturut-turut 0,2,3; versi baru memberi 1,2,2. Masing-masing lulus dua dari tiga uji. Laporan perbaikan yang paling tepat ialah ...

- **A.** versi lama dan baru sama-sama benar pada 0 serta 2
- **B.** kesalahan pada 0 sudah pulih, tetapi revisi menimbulkan kesalahan pada 2
- **C.** kedua versi gagal pada masukan yang sama sehingga revisi tidak mengubah perilaku
- **D.** versi baru sudah benar seluruhnya karena jumlah uji lulus tetap dua

**Kunci: B.** Target berturut-turut satu, dua, tiga. Versi lama salah pada nol saja, versi baru salah pada dua saja. Jumlah lulus sama tidak berarti kasus yang berhasil juga sama. Catatan tiap masukan menunjukkan satu perbaikan sekaligus satu bagian yang terganggu.

## 75. Sulit — ID 35590

Skor seharusnya bertambah 2 untuk tiap merah dan 1 untuk tiap biru. Program tertukar: merah tambah 1, biru tambah 2. Semua uji dengan merah dan biru sama banyak tampak sesuai. Pada uji merah–merah–biru, hasil nyata dan revisi yang memperbaiki semua campuran ialah ...

- **A.** hasil 4, seharusnya 5; tukar kembali kedua nilai penambahan
- **B.** hasil 6, seharusnya 5; hapus satu kartu merah dari masukan
- **C.** hasil 5, seharusnya 4; cukup ganti penambahan merah menjadi 2
- **D.** hasil 4, seharusnya 5; selalu tambahkan 1 di akhir untuk semua campuran

**Kunci: A.** Dua merah dan satu biru pada program salah memberi satu+satu+dua=empat, sedangkan tujuan dua+dua+satu=lima. Kedua cabang perlu dikembalikan ke bobotnya. Tambahan satu di akhir hanya menutup contoh itu: pada satu merah satu biru hasil tiga justru menjadi empat. Campuran seimbang menutupi pertukaran bobot.

## 76. Sulit — ID 35592

Tiga tanda pada kartu ialah merah, bulat, dan besar. Tujuan menerima kartu jika paling sedikit DUA tanda benar. Program lama hanya menerima jika ketiganya benar. Usulan revisi malah menerima jika paling sedikit SATU benar. Uji semua tanda benar belum membedakan ketiganya. Jenis dua uji tambahan yang membongkar kesalahan lama dan usulan revisi ialah ...

- **A.** tepat dua tanda benar harus ditolak; tepat satu harus diterima
- **B.** tidak ada tanda benar harus diterima; tiga tanda benar harus ditolak
- **C.** tepat dua tanda benar harus diterima; tepat satu harus ditolak
- **D.** tiga tanda benar harus diterima; tidak ada tanda benar harus ditolak

**Kunci: C.** Pada dua tanda, tujuan menerima tetapi versi lama menolak. Pada satu tanda, tujuan menolak tetapi usulan revisi menerima. Semua tiga dan tidak ada benar belum membedakan kesalahan itu karena ketiga aturan sepakat pada kedua ujung tersebut. Dua uji tengah memeriksa batas keputusan dari kedua sisi.

## 77. Sulit — ID 35594

Penghitung mulai 0. P menjalankan urutan CATAT–TAMBAH 2 sebanyak tiga kali. Q menjalankan TAMBAH 2–CATAT sebanyak tiga kali. Catatan salah satu pita adalah 0,2,4 dan angka akhir 6. Teman menduga tambahan ketiga hilang karena tidak melihat catatan 6. Penilaian benar ialah ... .

- **A.** pita Q; nilai akhir harus 4 karena catatan terakhir 4
- **B.** pita P; satu tambahan hilang sehingga nilai akhir2
- **C.** pita Q; harus menambah dua lagi agar catatan cocok
- **D.** pita P; semua tambahan terjadi tetapi catatan terakhir diambil sebelum tambahan ketiga

**Kunci: D.** Pada P, pencatatan sebelum setiap tambahan memberi 0,2,4; tambahan terakhir menghasilkan 6 walau tidak dicatat. Q akan mencatat 2,4,6. Catatan dan nilai akhir sesuai P, tidak membuktikan adanya langkah hilang.

## 78. Sulit — ID 35596

Model menerima angka 0,1,2 dan dua keadaan awal “atas” atau “bawah”. Target hanya ditentukan oleh dua masukan tersebut. Penguji sudah mencoba 0-atas, 1-atas, 2-bawah dan 1-bawah, semuanya sesuai. Berapa uji tambahan minimum dan pasangan mana yang harus dicoba untuk mencakup seluruh kemungkinan?

- **A.** 1 uji: 2-atas saja
- **B.** 2 uji: 0-atas dan 1-bawah lagi
- **C.** 3 uji: semua angka baru dari atas
- **D.** 2 uji: 2-atas dan 0-bawah

**Kunci: D.** Enam pasangan mungkin dari tiga angka dan dua keadaan. Empat telah diperiksa, sehingga dua tersisa ialah 2-atas dan 0-bawah. Keduanya harus diuji; mengulang pasangan lama tidak menambah cakupan.

## 79. Sulit — ID 35598

Tiga kotak A,B,C mula-mula kosong. Syarat pertama: A harus berisi satu cap lebih banyak daripada B. Syarat kedua: B dan C sama banyak. Syarat ketiga: total tepat 5 cap. Program memberi A3,B1,C1 dan penguji hendak mengubah kartunya agar memenuhi ketiga syarat. Kesimpulan setelah memeriksa tujuan ialah ...

- **A.** hasil A3,B1,C1 sudah memenuhi semua karena totalnya 5
- **B.** cukup memindah satu cap dari A ke C agar menjadi A2,B1,C2
- **C.** cukup memindah satu cap dari A ke B agar menjadi A2,B2,C1
- **D.** ketiga syarat tidak dapat dipenuhi sekaligus; jumlah total yang mungkin selalu 1 lebih dari kelipatan 3

**Kunci: D.** Jika B dan C masing-masing satu, A harus dua, total empat. Jika B dan C masing-masing dua, A harus tiga, total tujuh. Umumnya tiga kelompok sama banyak ditambah satu tidak menghasilkan lima. Hasil nyata memenuhi total tetapi selisih A-B dua, bukan satu. Ketentuan perlu diperjelas, bukan mencari susunan kartu untuk sasaran yang saling bertentangan.

## 80. Sulit — ID 35600

Dua bagian mesin menukar data dua angka. Penulis mengirim [banyak baris, banyak cap tiap baris], tetapi pencetak membaca [banyak cap tiap baris, banyak baris]. Uji [2,2] tampak benar. Untuk membuktikan dan memperbaiki masalah tanpa membatasi masukan, pasangan yang tepat ialah ...

- **A.** selalu kirim [2,2] untuk setiap permintaan agar uji tidak gagal
- **B.** uji [2,2] lagi; ubah tujuan agar semua gambar harus persegi
- **C.** uji [3,2] dengan memeriksa total 6 saja; biarkan urutan data tertukar
- **D.** uji [3,2] dengan harapan 3 baris berisi 2; samakan urutan arti kedua data pada sambungan

**Kunci: D.** Pada tiga-dua, tujuan tiga baris masing-masing dua, tetapi pencetak salah membuat dua baris masing-masing tiga. Jumlah enam sama sehingga total saja tidak membuka pertukaran. Menyamakan urutan serta arti data memperbaiki semua pasangan; membatasi keduanya dua hanya menghindari contoh yang berbeda.

## 81. Sulit — ID 35602

Empat lampu bernomor 1–4 mula-mula mati. Satu kartu sentuh membalik satu lampu: mati menjadi nyala, nyala menjadi mati. Target semua nyala. Program menyentuh 1,2,2,4. Hanya satu nomor pada satu kartu boleh diganti. Perbaikan mana tepat, sekaligus menjelaskan mengapa empat sentuhan belum cukup membuktikan berhasil?

- **A.** ganti sentuhan 4 menjadi 3; semua nomor kecil sudah pernah disentuh
- **B.** tidak perlu revisi karena empat kartu selalu menyalakan empat lampu
- **C.** ganti sentuhan 1 menjadi 2; tiga sentuhan pada 2 membuat semua lampu nyala
- **D.** ganti salah satu sentuhan 2 menjadi 3; pada program lama lampu 2 disentuh dua kali dan 3 belum pernah

**Kunci: D.** Jejak awal menyalakan satu, menyalakan dua, mematikan dua, lalu menyalakan empat. Lampu dua serta tiga mati meski total empat sentuhan. Mengganti salah satu dua menjadi tiga membuat tiap lampu disentuh sekali. Mengganti satu atau empat justru meninggalkan lampu lain tanpa sentuhan.

## 82. Sulit — ID 35604

Dua rancangan sama-sama mengubah angka n menjadi tiga kali n. Tujuan berbeda: dua kali n ditambah dua. Keduanya sukses pada sebuah masukan bulat dan gagal pada semua masukan bulat lainnya. Masukan sukses itu dan hasil seharusnya pada n=4 ialah ... .

- **A.** n=2; pada 4 seharusnya 10
- **B.** n=1; pada 4 seharusnya 12
- **C.** n=2; pada 4 seharusnya 12
- **D.** n=4; pada 4 seharusnya 8

**Kunci: A.** Tiga kali n sama dengan dua kali n ditambah dua hanya saat n=2, karena satu salinan tambahan n harus bernilai dua. Untuk n=4, dua kali empat ditambah dua adalah sepuluh, sedangkan kedua versi memberi dua belas.

## 83. Sulit — ID 35606

Empat versi pemilih simbol mempunyai hasil pada tiga jenis kartu P,Q,R: A=(merah,merah,merah), B=(merah,biru,biru), C=(biru,merah,biru), D=(biru,biru,merah). Penguji ingin dapat mengenali versi meskipun salah satu catatan hasil uji hilang. Berapa jenis kartu minimum harus diuji?


![Kartu pengalaman](gambar/revisi-koding3-uji-083-v1.png)



- **A.** 2 jenis
- **B.** 3 jenis
- **C.** 1 jenis
- **D.** 4 jenis

**Kunci: B.** Tiap pasangan kolom dari ketiga kolom menghasilkan empat pasangan warna berbeda, jadi tiga uji cukup meski satu catatan hilang. Jika hanya dua uji, satu yang hilang menyisakan satu hasil warna dengan dua kemungkinan saja, tidak dapat membedakan empat versi. Maka tiga minimum.

## 84. Sulit — ID 35608

Permainan harus menghitung banyak WARNA BERBEDA pada setiap kotak secara terpisah. Program menyimpan daftar warna yang pernah dilihat dan lupa mengosongkannya saat kotak baru. Kotak pertama merah-biru benar menghasilkan 2; kotak kedua biru-hijau malah menghasilkan 1 warna baru. Perbaikan yang menjaga tujuan untuk setiap kotak ialah ...

- **A.** hapus biru dari kotak kedua agar masukan cocok dengan hasil 1
- **B.** selalu tambahkan 1 pada hasil semua kotak setelah kotak pertama
- **C.** kosongkan daftar warna pada awal tiap kotak, kemudian hitung warna berbeda dalam kotak itu
- **D.** gabungkan semua kotak dan nyatakan setiap warna hanya boleh dihitung sekali selamanya

**Kunci: C.** Biru kotak kedua ikut terabaikan karena tersimpan dari kotak pertama. Tujuan meminta dua warna berbeda di kotak kedua, tanpa hubungan dengan kotak lama. Mengosongkan daftar tiap awal memisahkan penghitungan. Tambah satu tetap akan salah pada kotak baru yang tidak berbagi warna atau berbagi lebih dari satu warna.

## 85. Sulit — ID 35610

Program harus menyalin huruf pada petak 1,2,3 ke petak 2,3,4; petak 1 tetap. Keadaan awal [A,B,C,kosong], target [A,A,B,C]. Program salah menyalin 1→2, lalu 2→3, lalu 3→4 sehingga mendapat [A,A,A,A]. Susunan salin yang memakai tepat tiga kartu itu dan menjaga huruf asal ialah ...

- **A.** 2→3, lalu 1→2, lalu 3→4
- **B.** 3→4, lalu 2→3, lalu 1→2
- **C.** 1→2, lalu 2→3, lalu 3→4 diulang sekali lagi
- **D.** 1→2, lalu 3→4, lalu 2→3

**Kunci: B.** Salin dari ujung kanan agar huruf yang masih diperlukan tidak tertimpa: C ke empat, B ke tiga, A ke dua. Jika satu ke dua lebih dulu, B asli hilang; jika dua ke tiga lebih dulu sebelum menyimpan C, C asli hilang. Masalah terdapat pada urutan salin, bukan pada huruf awal.

## 86. Sulit — ID 35612

Empat catatan terpisah A=1, B=2, C=3 dan T kosong. Target A=2, B=3, C=1. Satu tindakan hanya menyalin isi satu catatan ke catatan lain; salinan ke T juga dihitung satu tindakan. Berapa langkah paling sedikit untuk mencapai target tanpa kehilangan nilai awal yang masih diperlukan?

- **A.** 3 langkah: A←B, B←C, C←A
- **B.** 3 langkah: B←C, C←A, A←B
- **C.** 4 langkah: T←A, A←B, B←C, C←T
- **D.** 4 langkah: T←C, A←B, B←C, C←T

**Kunci: C.** Ketiga A,B,C harus berubah sehingga perlu sedikitnya tiga penulisan. Namun mengganti salah satu terlebih dahulu akan menghilangkan nilai awal yang masih diperlukan di tempat lain. Satu salinan sementara wajib. Empat langkah kunci menyimpan A awal satu, lalu A dua, B tiga, C satu. Pilihan lain menyalin nilai yang telah berubah.

## 87. Sulit — ID 35614

Mesin mencari kartu bernomor terkecil; jika sama kecil, pilih yang muncul lebih DULU. Dari kiri ada A2,B1,C1,D3. Program mengganti pilihan setiap melihat nomor lebih kecil ATAU sama, sehingga memilih C. Mengganti syarat mana memperbaiki aturan untuk susunan lain juga?

- **A.** ganti pilihan hanya jika nomor baru lebih kecil, bukan ketika sama
- **B.** ganti pilihan saat sama saja, tetapi abaikan nomor yang lebih kecil
- **C.** selalu pilih B karena pada contoh ini B paling awal bernomor 1
- **D.** ganti pilihan hanya jika nomor baru lebih besar

**Kunci: A.** Saat B satu ditemukan, ia menggantikan A dua. C satu tidak lebih kecil sehingga B perlu dipertahankan sebagai yang lebih dulu. Memilih B tetap tidak menjadi aturan umum bila susunan berubah. Hanya mengganti ketika lebih kecil menjaga nomor minimum sekaligus pemenang pertama saat seri.

## 88. Sulit — ID 35616

Sebuah uji memiliki dua ketentuan sekaligus: lima kartu harus dibaca, dan setiap biru menambah satu tanpa mengubah kartu lain. Masukan biru-merah-biru-merah-biru harus memberi 3. Program berhenti membaca begitu hitungan mencapai 2. Usul revisi hanya mengganti hasil akhir 2 menjadi 3 jika hitungan 2. Mengapa revisi itu belum benar untuk semua masukan lima kartu?

- **A.** pada biru-biru-merah-merah-merah jumlah benar 2, tetapi revisi akan memberi 3 dan tetap tidak membaca semua kartu
- **B.** karena setiap lima kartu selalu memuat tiga biru sehingga revisi harus memberi 5
- **C.** karena dua biru tidak boleh berdampingan meski tugas tidak melarang
- **D.** karena mengubah angka akhir pasti membuat semua masukan menjadi 0

**Kunci: A.** Contoh tandingan dua biru di awal membuat program berhenti di dua, lalu revisi memaksa tiga padahal hanya dua biru tersedia. Ketentuan membaca lima kartu juga tetap gagal. Perbaikan harus menghilangkan berhenti dini dan menelusuri seluruh lima, bukan menebak angka akhir dari hasil yang sudah kehilangan informasi.

## 89. Sulit — ID 35618

Tiga kemungkinan salah pada pemilah kartu: P berbeda dari sasaran hanya pada nomor 1 dan 2; Q hanya 2 dan 3; R hanya 3 dan 4. Setiap nomor hanya perlu diuji sekali. Biaya pengujian nomor 1,2,3,4 berturut-turut 1,4,2,3 kupon. Pilihan biaya minimum yang menjamin menemukan sedikitnya satu perbedaan dari setiap kemungkinan ialah ... .

- **A.** nomor 2 dan 3, biaya 6 kupon
- **B.** nomor 2 dan 4, biaya 7 kupon
- **C.** nomor 1 dan 3, biaya 3 kupon
- **D.** nomor 1 dan 4, biaya 4 kupon

**Kunci: C.** Nomor 1 mencakup P; nomor 3 mencakup Q dan R. Total biaya tiga. Tidak ada satu nomor mencakup tiga kemungkinan, dan dua biaya paling kecil adalah satu dan dua, sehingga tidak mungkin biaya kurang dari tiga. Pasangan 1 dan 4 justru melewatkan Q.

## 90. Sulit — ID 35620

Papan memuat petak 1–4. Tujuan dari petak 3 ialah kanan satu lalu kiri satu, kembali ke 3 tanpa keluar papan. Mesin salah membaca kanan satu sebagai kanan dua. Hasil akhir dipaksa kembali ke 3 oleh kartu tambahan sehingga uji lokasi akhir lulus. Pemeriksaan yang membongkar masalah serta perbaikan yang sesuai ialah ...

- **A.** periksa jejak: 3→4→5 sudah keluar; perbaiki arti kanan satu, lalu uji ulang tanpa penutup kesalahan
- **B.** hapus batas papan 1–4 supaya petak 5 dapat dianggap sah tanpa mengubah tujuan
- **C.** cukup percaya petak akhir 3 karena semua pelanggaran sebelumnya otomatis hilang
- **D.** ganti awal menjadi petak 1 saja agar kesalahan arti kanan tidak perlu ditinjau

**Kunci: A.** Arti kanan satu salah membuat dua perpindahan, dari tiga ke empat lalu lima, sehingga batas dilanggar sebelum hasil akhir dikembalikan. Uji jejak mengungkap pelanggaran yang tertutup lokasi akhir. Mengubah awal atau batas menghindari contoh, bukan memperbaiki pelaksanaan satu langkah sesuai tujuan.

## 91. Sulit — ID 35622

Program harus menghitung setiap kartu tepat sekali berdasarkan nomor kartunya; warna tidak menentukan apakah dua kartu sama. Dua catatan dari kartu yang sama bernomor 7 tidak boleh dihitung dua kali. Namun kartu merah nomor 7 dan merah nomor 8 harus dihitung dua. Program keliru membuang semua catatan yang warnanya pernah muncul. Perbaikan yang lolos kedua jenis uji ialah ...

- **A.** hitung semua catatan termasuk nomor 7 yang sama berulang kali
- **B.** abaikan semua kartu merah setelah merah pertama, berapa pun nomornya
- **C.** simpan nomor kartu yang sudah dihitung, lalu abaikan hanya nomor yang sudah tercatat
- **D.** setiap dua catatan selalu dianggap dua kartu tanpa membaca nomornya

**Kunci: C.** Warna sama tidak berarti kartu sama; tujuh dan delapan tetap dua kartu. Sebaliknya nomor tujuh yang tercatat ulang mewakili kartu yang sama. Daftar nomor membedakan pengulangan catatan dari kartu lain yang kebetulan berwarna sama. Menghitung semua atau menolak semua warna berulang gagal pada salah satu uji.

## 92. Sulit — ID 35624

Rancangan bidak dari utara ialah M–K–M–K–M–K–M. M maju satu petak; K putar kanan seperempat di tempat. Saat dicoba, tepat satu dari tiga perintah K keliru dijalankan sebagai putar kiri; semua M dilaksanakan benar. Bidak justru berhenti dua petak utara dan dua petak timur dari awal, menghadap timur. Putaran mana yang keliru?

- **A.** putaran kedua
- **B.** putaran pertama
- **C.** putaran ketiga
- **D.** semua putaran sama-sama mungkin

**Kunci: A.** Jika putaran pertama keliru, empat M bergerak utara, barat, utara, timur sehingga akhir dua utara. Jika putaran kedua keliru, M bergerak utara, timur, utara, timur sehingga akhir dua utara dua timur. Jika putaran ketiga keliru, gerak utara, timur, selatan, timur berakhir dua timur. Ketiganya mempunyai hadap akhir timur; posisi membedakan putaran kedua.

## 93. Sulit — ID 35626

Model menempatkan benda pada wadah berkapasitas tiga, mulai wadah baru hanya jika masih ada benda tersisa. Program P hanya menghitung kelompok tiga yang penuh; Q selalu menambah satu wadah setelah menghitung kelompok penuh, meski tidak ada sisa. Dari masukan 1 sampai 8, pasangan uji yang masing-masing mengungkap P dan Q ialah ... .

- **A.** 3 dan 6
- **B.** 2 dan 5
- **C.** 2 dan 6
- **D.** 1 dan 8

**Kunci: C.** Dua benda memiliki sisa sehingga perlu satu wadah; P memberi nol dan Q satu. Enam benda tepat dua kelompok penuh; P benar dua, Q berlebih satu menjadi tiga. Pasangan kedua hanya menguji kegagalan Q, pilihan ketiga dan keempat hanya kegagalan P.

## 94. Sulit — ID 35628

Dua keping awalnya putih. A membalik keping kiri dan B membalik keping kanan. Pita A–B–A–B–B–A memuat enam perintah. Target kedua keping hitam. Tepat dua kartu boleh dihapus. Berapa pasangan posisi penghapusan yang memenuhi target?

- **A.** 3 pasangan
- **B.** 9 pasangan
- **C.** 6 pasangan
- **D.** 12 pasangan

**Kunci: C.** Awal pita memuat tiga A dan tiga B, keduanya ganjil sehingga sudah membuat kedua keping hitam. Setelah dua penghapusan, banyak A dan B harus tetap ganjil. Itu terjadi jika dua A dihapus atau dua B dihapus, bukan masing-masing satu. Dari tiga A ada tiga pasangan, dan dari tiga B tiga pasangan, total enam.

## 95. Sulit — ID 35630

Tujuan memberi dua kali masukan ditambah 2. Versi P menggandakan lalu menambah 2; Q menambah 1 lalu menggandakan; R menambah 2 lalu menggandakan. Semua menerima bilangan 0–5. Penguji hendak mencari masukan yang membuktikan Q salah hanya karena susunan kartunya berbeda dari P. Kesimpulan yang tepat setelah menelusuri aturan ialah ...

- **A.** semua susunan kartu berbeda harus salah meskipun hasil untuk setiap masukan sesuai
- **B.** tidak ada masukan sah yang membedakan P dan Q; keduanya sesuai, sedangkan R selalu lebih 2
- **C.** masukan 1 membedakan P dan Q karena P memberi 4 dan Q memberi 6
- **D.** masukan 0 membedakan P dan Q karena P memberi 2 dan Q memberi 0

**Kunci: B.** Menambah satu lalu menggandakan berarti dua kelompok masukan-plus-satu: dua kali masukan ditambah dua, sama seperti P. R menggandakan tambahan dua menjadi tambahan empat, sehingga berlebih dua. Perbedaan susunan bukan bukti kesalahan jika tujuan hasil terpenuhi untuk seluruh rentang; kartu juga dapat mempunyai cara berbeda yang setara.

## 96. Sulit — ID 35632

Target bidak dari utara ialah mengelilingi persegi pada sisi TIMUR titik awal lalu kembali ke awal menghadap utara. Uji akhir saja menerima dua program: P mengulang 4 kali [maju 1, putar kanan]; Q mengulang 4 kali [maju 1, putar kiri]. Tidak ada rintangan. Catatan tambahan paling awal yang membedakan lintasan keduanya ialah ...

- **A.** arah hadap akhir: P utara, Q selatan
- **B.** lokasi akhir saja dihitung lagi karena P dan Q pasti berbeda di sana
- **C.** posisi setelah maju pertama: P timur titik awal, Q barat titik awal
- **D.** arah hadap setelah putaran pertama: P timur, Q barat

**Kunci: D.** Keduanya maju pertama ke satu petak utara, jadi lokasi pertama belum berbeda. Sesudah putaran pertama, P menghadap timur dan Q barat; langkah berikutnya akan mengelilingi sisi berbeda. Empat putaran kanan maupun kiri mengembalikan hadap utara serta lokasi awal. Tujuan lintasan memerlukan pengamatan sebelum akhir.

## 97. Sulit — ID 35634

Satu skor harus diberikan ketika tombol BERUBAH dari lepas menjadi tekan, bukan setiap kali tombol yang masih ditahan dibaca. Tombol awal lepas; pembacaan berturut-turut tekan, tekan, lepas, tekan. Program salah menambah setiap pembacaan tekan sehingga memberi 3, padahal seharusnya 2. Perbaikan yang juga benar jika tombol ditahan lebih lama ialah ...

- **A.** selalu kurangi hasil akhir dengan 1 pada setiap percobaan
- **B.** ingat keadaan sebelumnya; tambah hanya ketika sekarang tekan dan sebelumnya lepas
- **C.** tambah pada setiap pembacaan kecuali pembacaan kedua, apa pun keadaan tombolnya
- **D.** hitung semua pembacaan lepas sebagai skor tanpa memeriksa keadaan awal

**Kunci: B.** Perubahan lepas→tekan terjadi pada pembacaan pertama dan keempat. Pembacaan kedua masih satu penekanan yang sama. Membandingkan keadaan kini serta sebelumnya mengenali awal tiap penekanan, berapa pun lama ditahan. Pengurangan satu hanya cocok contoh ini, bukan percobaan dengan satu penekanan singkat atau tahan lebih panjang.

## 98. Sulit — ID 35636

Model untuk masukan 0–5 seharusnya memberi n+2. Catatan nyata pada 0–5 adalah 2,2,4,4,6,6. Diketahui aturan menghitung dua lebih dari bilangan genap terbesar yang tidak melampaui masukan. Hanya satu perubahan boleh ditambahkan pada hasil lama berdasarkan genap atau ganjil masukan. Perbaikan yang tepat ... .

- **A.** tambah 1 hanya untuk masukan genap
- **B.** kurangi 1 untuk masukan ganjil
- **C.** tambah 1 untuk semua masukan
- **D.** tambah 1 hanya untuk masukan ganjil

**Kunci: D.** Hasil harapan 2,3,4,5,6,7. Masukan genap sudah benar karena bilangan genap terbesar sama dengan masukan. Masukan ganjil kurang satu karena menggunakan genap sebelumnya. Tambahan satu khusus ganjil memperbaiki tepat tiga hasil salah dan menjaga tiga hasil benar.

## 99. Sulit — ID 35638

Pita rusak C–A–D–B harus menjadi A–B–C–D. Satu tindakan hanya menukar dua kartu bertetangga. Berapa tindakan minimum dan satu urutan hasil antara yang sah?

- **A.** 3 tindakan: A–C–D–B, A–C–B–D, A–B–C–D
- **B.** 2 tindakan: A–C–D–B, A–B–C–D
- **C.** 4 tindakan: A–C–D–B, A–C–B–D, A–B–D–C, A–B–C–D
- **D.** 1 tindakan: A–B–C–D

**Kunci: A.** Pada awal ada tiga pasangan yang urutannya terbalik terhadap sasaran: C sebelum A, C sebelum B, D sebelum B. Satu pertukaran bertetangga hanya membetulkan satu pasangan terbalik. Sedikitnya tiga diperlukan dan urutan kunci mencapainya.

## 100. Sulit — ID 35640

Ada empat versi mesin. Pada uji U, P dan Q gagal sedangkan R dan S lulus. Pada uji V, hanya P gagal. Pada uji W, hanya R gagal. Satu versi dipakai dan setiap uji boleh diulang dari awal tanpa mengubahnya. Penguji boleh memilih uji kedua sesudah melihat hasil pertama. Rencana yang pasti mengenali versi dengan paling banyak dua uji ialah ...

- **A.** uji V lalu W untuk setiap hasil, tanpa memakai U
- **B.** uji V; jika gagal lanjut W, jika lulus lanjut U
- **C.** uji W; jika gagal lanjut V, jika lulus lanjut U
- **D.** uji U; jika gagal lanjut V, jika lulus lanjut W

**Kunci: D.** U membagi calon menjadi P/Q dan R/S. Pada cabang gagal, V membedakan P gagal dari Q lulus; pada cabang lulus, W membedakan R gagal dari S lulus. Mulai V atau W dapat menyisakan tiga calon yang satu uji lagi belum pisahkan. V dan W saja menyamakan Q/S, sehingga memilih cabang berdasarkan U diperlukan untuk batas dua uji.
