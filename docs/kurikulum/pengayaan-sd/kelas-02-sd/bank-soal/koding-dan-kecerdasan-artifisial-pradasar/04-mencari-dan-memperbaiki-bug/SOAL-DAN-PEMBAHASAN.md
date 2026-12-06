# Mencari dan memperbaiki bug — revisi bahasa 4 Desember 2026

Materi ini melatih menemukan ketidaksesuaian dalam instruksi permainan kertas, memperbaiki kesalahan secara terarah, mempertahankan kondisi awal dan tujuan, mencatat perbedaan, serta menguji ulang hasil dan kasus terkait.

## 1. Mudah — ID 55442

Tio menulis petunjuk membuat tiga bintang. Saat diuji, petunjuk tersebut hanya menghasilkan dua. Dalam kegiatan koding, kesalahan pada petunjuk seperti ini disebut apa?

- **A.** Hasil yang sesuai tujuan.
- **B.** Langkah pengujian.
- **C.** Contoh keluaran yang benar.
- **D.** Bug.

**Kunci: D.** Bug adalah masalah pada instruksi atau pelaksanaannya yang membuat hasil tidak sesuai tujuan.

## 2. Mudah — ID 55444

Dari kertas kosong, dua perintah gambar menghasilkan dua lingkaran. Targetnya tiga lingkaran. Perubahan mana mengatasinya?

- **A.** Tambahkan satu perintah menggambar lingkaran.
- **B.** Buat dua lingkaran tadi lebih besar.
- **C.** Tambahkan satu segitiga.
- **D.** Ganti warna kedua lingkaran.

**Kunci: A.** Target jumlah belum terpenuhi. Tambahan satu lingkaran membuat jumlah tiga.

## 3. Mudah — ID 55446

Nani ingin memindahkan pion satu petak ke kiri halaman, tetapi petunjuknya berbunyi “kanan satu petak”. Kata mana perlu diubah?

- **A.** Satu menjadi dua, tetap kanan.
- **B.** Kanan menjadi atas.
- **C.** Kanan menjadi bawah.
- **D.** Kanan menjadi kiri.

**Kunci: D.** Arah yang salah harus diganti dari kanan ke kiri, sedangkan jumlah satu petak sudah benar.

## 4. Mudah — ID 55448

Sebuah pion memulai percobaan di petak A menghadap atas halaman, lalu berakhir di B. Setelah perintah diperbaiki, dari keadaan mana percobaan baru dimulai?

- **A.** Petak B tanpa mengubah hadap.
- **B.** Petak A menghadap sisi lain.
- **C.** Petak bebas dengan arah apa saja.
- **D.** Petak A menghadap atas halaman.

**Kunci: D.** Kondisi awal yang disepakati ialah A dan hadap atas. Menguji dari kondisi berbeda tidak menunjukkan hasil tugas semula.

## 5. Mudah — ID 55450

Mira mencoba instruksi membuat pola dan mendapatkan hasil yang berbeda dari harapannya. Apa yang perlu dibandingkan untuk mencari kesalahan?

- **A.** Warna kertas dengan nama penulis.
- **B.** Hasil percobaan dengan tujuan dan ketentuan pola.
- **C.** Jumlah kata petunjuk dengan jumlah penonton.
- **D.** Kecepatan satu murid dan murid lain saja.

**Kunci: B.** Ketidaksesuaian dikenali dengan membandingkan hasil aktual dan patokan tugas.

## 6. Mudah — ID 55452

Tujuan tiga simbol berurutan ialah A, B, C. Catatan hasil menunjukkan A, C, C. Pada langkah mana perbedaan pertama muncul?

- **A.** Langkah pertama.
- **B.** Langkah ketiga.
- **C.** Langkah kedua.
- **D.** Tidak ada perbedaan.

**Kunci: C.** Simbol A pada langkah pertama benar. Simbol kedua seharusnya B tetapi tercatat C.

## 7. Mudah — ID 55454

Setelah membetulkan langkah yang salah, Rina yakin hasilnya akan sesuai. Apa langkah berikut yang membuktikan dugaan itu?

- **A.** Anggap hasil sudah benar tanpa mencoba.
- **B.** Ubah tujuan mengikuti hasil lama.
- **C.** Jalankan kembali instruksi dan bandingkan hasil dengan tujuan.
- **D.** Hapus catatan percobaan pertama.

**Kunci: C.** Perbaikan perlu diuji ulang. Hasil uji menunjukkan apakah perubahan berhasil pada kasus yang dicoba.

## 8. Mudah — ID 55456

Guru menuliskan hasil setelah setiap langkah. Ketika satu hasil mulai berbeda dari target, ia memberi lingkaran pada bagian catatan itu. Mengapa cara ini membantu?

- **A.** Semua langkah langsung menjadi benar setelah dilingkari.
- **B.** Bagian awal yang bermasalah lebih mudah diketahui.
- **C.** Hasil akhir tidak perlu diperiksa lagi.
- **D.** Langkah yang dilingkari pasti harus dihapus.

**Kunci: B.** Penanda membantu menemukan titik perbedaan. Penyebabnya masih perlu diperiksa sebelum memilih perbaikan.

## 9. Mudah — ID 55458



![Kisi permainan dan perbandingan simbol](gambar/04-kisi-rute.png)

 Pion mulai 7 dan harus ke 4 dalam satu gerak terhadap halaman. Instruksi salah menyebut kanan. Penggantinya ialah ...

- **A.** dua kanan
- **B.** kanan lagi
- **C.** atas
- **D.** bawah

**Kunci: C.** Petak 4 tepat di atas 7. Mengganti kanan dengan atas mencapai tujuan satu gerak; dua kanan justru ke 9.

## 10. Mudah — ID 55460

Petunjuk menyebut empat tepuk seluruhnya, sedangkan pola musik memerlukan tiga tepuk. Perubahan mana tepat?

- **A.** Ganti tepuk menjadi lambaian empat kali.
- **B.** Tambah satu tepuk lagi.
- **C.** Ganti jumlah pengulangan menjadi tiga.
- **D.** Tepuk tetap empat kali kemudian tulis bahwa jumlahnya tiga.

**Kunci: C.** Targetnya tiga tindakan tepuk. Jumlah ulang yang tepat adalah tiga.

## 11. Mudah — ID 55462

Aturan yang diminta: kartu merah masuk A, warna lainnya masuk B. Draf justru menuliskan “jika biru, masuk A; jika tidak, masuk B”. Bagian mana harus dibetulkan?

- **A.** Jumlah kotak menjadi tiga.
- **B.** Ciri warna pada syarat memilih A menjadi merah.
- **C.** Warna kartu yang diuji diganti semuanya merah.
- **D.** Cabang B dihapus.

**Kunci: B.** Perbaiki syarat agar A dipilih pada merah, dan B tetap dipilih untuk warna lainnya.

## 12. Mudah — ID 55464

Dodi mengatakan susunan temannya salah, tetapi tidak memberi tahu susunan yang diinginkan. Apa yang harus diketahui sebelum memperbaikinya?

- **A.** Siapa yang paling cepat mengerjakan.
- **B.** Warna pakaian teman.
- **C.** Susunan target dan aturan yang harus dipenuhi.
- **D.** Jumlah nama pada papan tulis.

**Kunci: C.** Tujuan dan aturan menjadi dasar untuk menilai hasil. Tanpa patokan ini, kesalahan belum dapat ditentukan.

## 13. Mudah — ID 55466

Teman mendapat petunjuk “letakkan persegi di sana” tanpa penanda tempat. Apa cara memperbaiki petunjuk?

- **A.** Ulangi “di sana” tanpa penjelasan.
- **B.** Sebut letak yang dimaksud dengan patokan yang jelas.
- **C.** Minta teman menebak maksud penulis.
- **D.** Ganti persegi dengan lingkaran.

**Kunci: B.** Masalahnya rujukan tempat yang belum jelas. Patokan membantu orang lain memahami instruksi.

## 14. Mudah — ID 55468

Target gambar ialah satu lingkaran merah, tetapi draf menghasilkan satu lingkaran biru. Pembuat mengubah tulisan target menjadi biru tanpa kesepakatan. Apakah kesalahan awal telah diperbaiki?

- **A.** Belum, hanya patokan yang berubah, bukan hasil terhadap tugas semula.
- **B.** Sudah, karena kata target kini berbeda.
- **C.** Sudah, karena lingkaran tidak bisa salah warna.
- **D.** Belum, karena jumlah lingkaran harus menjadi dua.

**Kunci: A.** Perbaikan seharusnya membuat hasil memenuhi target semula. Mengganti patokan diam-diam tidak membenarkan hasil lama.

## 15. Mudah — ID 55470

Tugas menggambar pola memiliki tiga langkah dan harus selesai setelah langkah ketiga. Draf justru kembali ke langkah pertama tanpa batas. Apa yang harus diperbaiki?

- **A.** Jalankan langkah pertama dua kali sebelum langkah kedua.
- **B.** Hapus langkah ketiga dari tugas.
- **C.** Hentikan alur setelah langkah ketiga selesai.
- **D.** Kembali ke langkah kedua tanpa batas.

**Kunci: C.** Pengulangan yang tidak diminta membuat alur tidak berhenti pada tujuan. Tanda berhenti setelah langkah ketiga menyelesaikan masalah.

## 16. Mudah — ID 55472

Petunjuk pertama meminta mengambil satu balok dari kotak, padahal kotak masih kosong. Apa tanggapan yang tepat?

- **A.** Tulis bahwa langkah berhasil tanpa mengetahui hasilnya.
- **B.** Lanjutkan seolah ada balok di tangan.
- **C.** Catat bahwa langkah belum dapat dijalankan karena balok tidak tersedia.
- **D.** Hitung isi kotak sebagai satu tanpa menambah balok.

**Kunci: C.** Mengambil memerlukan balok yang tersedia. Catat keadaan awal dan perjelas persiapan agar pelaksanaan dapat diuji.

## 17. Mudah — ID 55474

Pada permainan kertas, putar mengubah hadap tanpa pindah petak. Tujuannya berpindah satu petak, tetapi draf hanya menyuruh putar. Apa perbaikan yang diperlukan?

- **A.** Ulangi putar dua kali tanpa pindah.
- **B.** Gunakan perintah pindah satu petak sesuai arah tujuan.
- **C.** Ganti warna tanda petak.
- **D.** Ubah nama pion tanpa memindahkannya.

**Kunci: B.** Putar dan pindah memiliki arti berbeda. Pindah diperlukan untuk mencapai petak lain.

## 18. Mudah — ID 55476

Untuk menyimpan kartu dalam kotak tertutup, draf memerintahkan memasukkan kartu sebelum membuka kotak. Apa urutan yang benar?

- **A.** Buka kotak, lalu masukkan kartu.
- **B.** Masukkan kartu, lalu buka kotak.
- **C.** Tutup kotak, lalu masukkan kartu.
- **D.** Buka dan tutup kotak, lalu masukkan kartu.

**Kunci: A.** Kotak harus terbuka lebih dahulu agar kartu dapat dimasukkan.

## 19. Mudah — ID 55478

Dua rute berbeda sama-sama memenuhi semua syarat tujuan. Salah satunya tidak persis sama dengan contoh guru. Penilaian yang adil ialah ...

- **A.** hanya contoh guru yang dapat benar
- **B.** rute paling panjang pasti salah meskipun panjang tidak dibatasi
- **C.** perbedaan rute saja belum membuktikan ada bug
- **D.** semua rute berbeda pasti gagal

**Kunci: C.** Lebih dari satu solusi dapat memenuhi tugas. Bug dinilai dari syarat yang gagal, bukan semata-mata karena langkah berbeda dari contoh.

## 20. Mudah — ID 55480

Pada papan permainan kertas, pion seharusnya maju dua petak, tetapi draf memerintah maju satu petak. Apa yang diubah?

- **A.** Arah maju menjadi mundur dua petak.
- **B.** Jumlah maju dari satu menjadi dua petak.
- **C.** Jumlah maju menjadi tiga petak.
- **D.** Nama papan permainan saja.

**Kunci: B.** Selisihnya pada banyak petak, bukan arah. Ubah satu menjadi dua.

## 21. Mudah — ID 55482

Gambar yang diminta menampilkan tiga bentuk terpisah. Draf sudah membuat ketiga bentuk, tetapi salah satunya tertumpuk persis di atas bentuk lain. Bagian mana perlu diperbaiki?

- **A.** Jumlah bentuk menjadi dua.
- **B.** Jenis ketiga bentuk diganti sekaligus.
- **C.** Letak bentuk agar ketiganya tampak sebagai bentuk terpisah.
- **D.** Judul gambar saja.

**Kunci: C.** Jumlah bentuk sudah benar, sedangkan tujuan juga mengharuskan ketiganya terpisah. Penempatan ulang menyasar masalah itu.

## 22. Mudah — ID 55484

Perubahan petunjuk belum membuat pola sesuai target. Apa yang sebaiknya dilakukan?

- **A.** Anggap seluruh perbaikan selamanya gagal.
- **B.** Hapus catatan percobaan yang gagal.
- **C.** Nyatakan berhasil agar tugas dianggap selesai.
- **D.** Catat perbedaan yang masih ada dan telaah langkah yang terkait.

**Kunci: D.** Uji yang belum berhasil memberi petunjuk untuk perbaikan berikutnya. Catatan jujur menjaga bukti.

## 23. Mudah — ID 55486

Rina mencatat posisi pion setelah setiap langkah. Catatan itu membantu ...

- **A.** menjamin setiap rute pasti paling pendek
- **B.** mengubah semua petak menjadi tujuan
- **C.** membuat pion berpindah tanpa perintah
- **D.** menelusuri kapan rute mulai berbeda dari rencana

**Kunci: D.** Riwayat posisi memperlihatkan perubahan bertahap. Gunakan untuk membandingkan hasil antara dengan rencana, bukan hanya melihat petak terakhir.

## 24. Mudah — ID 55488

Lingkaran pada gambar seharusnya biru, tetapi berwarna merah. Segitiga di sampingnya sudah benar. Anak menghapus segitiga. Apakah masalah selesai?

- **A.** Sudah, karena jumlah bentuk berkurang.
- **B.** Sudah, karena segitiga tidak berwarna biru.
- **C.** Belum, karena semua bentuk harus dihapus.
- **D.** Belum, warna lingkaran masih salah dan segitiga yang benar malah hilang.

**Kunci: D.** Perbaikan perlu menargetkan warna lingkaran sambil mempertahankan bentuk lain yang sudah sesuai.

## 25. Mudah — ID 55490

Draf seharusnya menaruh kartu di kotak A. Karena salah tulis, petunjuk menunjuk kotak B. Apa perbaikan paling langsung?

- **A.** Tambahkan kotak ketiga.
- **B.** Betulkan label tujuan dari B menjadi A.
- **C.** Ganti seluruh kartu dengan warna lain.
- **D.** Ubah judul permainan saja.

**Kunci: B.** Label tujuan yang salah perlu dibetulkan, bukan seluruh tugas diubah.

## 26. Mudah — ID 55492

Dalam pemeriksaan, warna awal pion ternyata berbeda dari bahan yang disepakati dan aturan memakai warna itu. Apa yang perlu dicatat?

- **A.** bahan awal harus selalu disembunyikan
- **B.** warna awal tidak pernah memengaruhi aturan warna
- **C.** semua hasil tetap pasti setara
- **D.** perbedaan bahan awal dapat memengaruhi hasil uji

**Kunci: D.** Jika aturan memeriksa warna, perubahan warna awal dapat mengubah cabang. Catat dan atur kondisi awal agar pengujian sesuai tugas.

## 27. Mudah — ID 55494

Satu contoh dari lima jenis kartu telah berhasil mengikuti aturan. Apakah semua jenis kartu sudah terbukti benar?

- **A.** Ya, satu berhasil berarti kelima jenis pasti benar.
- **B.** Belum, empat jenis lain masih perlu diperiksa.
- **C.** Tidak, satu keberhasilan tidak memberi bukti apa pun.
- **D.** Ya, selama contoh yang berhasil diuji berkali-kali.

**Kunci: B.** Bukti satu jenis berlaku pada jenis itu. Empat jenis lain masih membutuhkan pemeriksaan.

## 28. Mudah — ID 55496

Teman menunjukkan langkah yang kurang jelas dalam petunjuk buatanmu. Respons yang membantu ialah ...

- **A.** menyalahkan teman karena bertanya
- **B.** mengubah hasil catatan tanpa mencoba
- **C.** dengarkan temuannya lalu perjelas dan uji lagi
- **D.** tolak semua saran karena kamu pembuatnya

**Kunci: C.** Temuan penguji dapat membantu memperbaiki instruksi. Nilai saran terhadap tujuan dan hasil percobaan, bukan hanya siapa yang membuat petunjuk.

## 29. Mudah — ID 55498

Nomor langkah tertulis 1, 2, 2, 4, padahal empat tindakan sudah berurutan benar. Bagian yang perlu diperbaiki ialah ...

- **A.** semua isi tindakan dihapus
- **B.** urutan dibalik seluruhnya
- **C.** nomor terakhir menjadi 1
- **D.** nomor ketiga menjadi 3

**Kunci: D.** Isi dan urutannya telah benar menurut soal. Kesalahan ada pada penomoran yang dapat membingungkan pembaca, jadi perbaiki label langkah itu.

## 30. Mudah — ID 55500

Beni menyimpan hasil pola sebelum dan sesudah memperbaiki instruksi. Mengapa catatan keduanya berguna?

- **A.** Untuk menggantikan pengujian yang belum dilakukan.
- **B.** Untuk memastikan tidak ada perubahan pada hasil.
- **C.** Untuk membandingkan perubahan terhadap target yang sama.
- **D.** Untuk menilai hanya siapa yang membuat instruksi.

**Kunci: C.** Catatan membantu memeriksa apakah masalah berkurang dan apakah bagian yang sudah benar tetap terjaga.

## 31. Sedang — ID 55502

Rencana mulai angka 1 dan menambah satu pada tiap langkah. Catatan hasil setelah tiga langkah ialah 2, 3, 5. Bagian pertama yang tidak sesuai ialah ...

- **A.** hasil langkah ketiga
- **B.** hasil langkah pertama
- **C.** hasil langkah kedua
- **D.** angka awal yang sudah sesuai

**Kunci: A.** Dari satu, urutan yang diharapkan 2, 3, 4. Dua hasil awal cocok; perbedaan pertama tampak saat hasil ketiga menjadi lima, bukan empat. Catatan ini menunjukkan letak penyimpangan, belum otomatis seluruh penyebabnya.

## 32. Sedang — ID 55504



![Kisi permainan dan perbandingan simbol](gambar/04-kisi-rute.png)

 Mulai 7, rute kanan lalu atas seharusnya berakhir di 5. Pelaksana justru mencatat 7–8–9. Perintah kedua yang sesuai rencana ialah ...

- **A.** atas, bukan kanan lagi
- **B.** kanan lagi
- **C.** bawah
- **D.** tetap di 8 tanpa bergerak

**Kunci: A.** Langkah pertama 7 ke 8 sudah benar. Dari 8, atas menuju 5, sedangkan kanan menuju 9. Perbaiki bagian kedua tanpa mengubah bagian awal yang sudah cocok.

## 33. Sedang — ID 55506

Target dua kartu merah lalu satu biru. Instruksi membuat merah–biru–merah. Perbaikan yang mempertahankan kartu sama dan mencapai target ialah ...

- **A.** tukar kartu kedua dan ketiga
- **B.** tambah kuning di akhir
- **C.** tukar kartu pertama dan ketiga
- **D.** hapus biru

**Kunci: A.** Menukar posisi kedua/ketiga membuat merah–merah–biru. Menukar dua merah di ujung tidak mengubah tampilan, sedangkan menghapus atau menambah mengubah bahan yang diperlukan.

## 34. Sedang — ID 55508

Tujuan dua pasangan lingkaran–segitiga, lalu bintang sekali. Draf mengulang lingkaran–segitiga–bintang dua kali. Perbaikan yang sesuai ialah ...

- **A.** ulang kelompok lama tiga kali
- **B.** keluarkan bintang dari kelompok ulang dan taruh sekali sesudahnya
- **C.** pindahkan bintang ke awal setiap kelompok
- **D.** hapus semua segitiga

**Kunci: B.** Bintang seharusnya di luar pengulangan. Membetulkan batas kelompok menghasilkan L–S–L–S–bintang, bukan L–S–bintang dua kali.

## 35. Sedang — ID 55510

Tujuan menerima semua kartu dengan sedikitnya tiga titik, tetapi draf menerima hanya lebih dari tiga. Kartu tiga titik ditolak. Bagaimana memperbaiki syarat?

- **A.** Ubah menjadi sedikitnya tiga titik.
- **B.** Ubah menjadi tepat tiga titik saja.
- **C.** Ubah menjadi kurang dari tiga titik.
- **D.** Ubah menjadi paling banyak tiga titik.

**Kunci: A.** Sedikitnya tiga menerima 3 dan jumlah di atasnya. Tepat tiga hanya satu nilai, sehingga tidak memenuhi sasaran lengkap.

## 36. Sedang — ID 55512

Poster tugas memerlukan tiga lingkaran biru. Hasil draf dua lingkaran merah. Mengubah merah menjadi biru saja ...

- **A.** membuat lingkaran hilang
- **B.** belum cukup karena jumlah masih dua
- **C.** mengubah jumlah otomatis menjadi tiga
- **D.** pasti menyelesaikan seluruh tujuan

**Kunci: B.** Ada dua ketidaksesuaian terpisah: jumlah dan warna. Perbaikan satu sifat tidak otomatis memperbaiki sifat lain.

## 37. Sedang — ID 55514

Pengujian rute dimulai 1 dan berakhir 4. Setelah satu perintah diubah, penguji menjalankan dari 4, bukan dari 1, dan sampai tujuan. Mengapa bukti perbaikannya belum tepat?

- **A.** semua perbaikan selalu tidak berguna
- **B.** keadaan awal uji baru berbeda dari tugas yang harus diperbaiki
- **C.** mulai dari 4 membuktikan benar dari 1
- **D.** nomor posisi tidak memengaruhi perintah

**Kunci: B.** Keberhasilan dari titik lain belum menunjukkan perbaikan bekerja dari awal yang disepakati. Atur kembali posisi awal, lalu uji perubahan pada tugas yang sama.

## 38. Sedang — ID 55516

Dua rute A/B sama-sama sampai tujuan, tetapi tugas juga melarang petak tengah. A melewati tengah, B menghindarinya. Penilaian yang sesuai ialah ...

- **A.** B memenuhi dua syarat; A masih melanggar larangan meskipun akhir benar
- **B.** A lebih benar karena melewati lebih banyak petak
- **C.** keduanya benar karena akhir sama
- **D.** keduanya salah hanya karena berbeda jalur

**Kunci: A.** Tujuan lengkap mencakup akhir dan batas rute. Memeriksa petak terakhir saja dapat melewatkan pelanggaran di tengah perjalanan.

## 39. Sedang — ID 55518

Targetnya enam titik. Perintah menambah dua titik tiga kali sudah menghasilkan enam. Teman mengganti tiga ulang menjadi dua agar terlihat singkat. Akibatnya apa?

- **A.** Tetap enam karena jumlah tiap kelompok tetap dua.
- **B.** Delapan titik karena langkah menjadi lebih singkat.
- **C.** Tiga titik karena hanya dua pengulangan.
- **D.** Hanya empat titik, sehingga tidak memenuhi target.

**Kunci: D.** Dua titik sebanyak dua putaran memberi empat. Memendekkan jumlah ulang bukan sekadar menyingkat catatan.

## 40. Sedang — ID 55520

Draf memilih A untuk merah dan B untuk biru. Tujuan sebenarnya merah B dan biru A. Keduanya harus tepat satu keluaran. Apa yang diperbaiki?

- **A.** Tukar warna semua kartu, tetapi biarkan salah pada aturan.
- **B.** Hapus keluaran B.
- **C.** Tukar keluaran A dan B pada dua cabang.
- **D.** Beri A dan B pada setiap kartu.

**Kunci: C.** Dua hubungan masukan–keluaran terbalik. Menukarnya sesuai target, kemudian periksa kedua warna.

## 41. Sedang — ID 55522

Dalam simulasi, perintah putar kanan berarti seperempat putaran di tempat. Pion menghadap atas, targetnya tetap di petak sama menghadap kanan. Draf menulis maju satu. Pengganti yang tepat ialah ...

- **A.** maju dua kali
- **B.** putar kiri sekali
- **C.** mundur satu kali
- **D.** putar kanan sekali

**Kunci: D.** Tujuan hanya mengubah hadap, bukan lokasi. Putar kanan dari atas menuju kanan tanpa pindah petak, sesuai definisi permainan.

## 42. Sedang — ID 55524

Tumpukan bawah ke atas biru–merah harus menjadi merah–biru. Pilihan P menukar dua balok; Q mengambil balok atas lalu meletakkannya di bawah. Keduanya diizinkan. Perbaikan yang memenuhi target ialah ...

- **A.** P saja
- **B.** tidak ada karena urutan tidak boleh berubah
- **C.** Q saja
- **D.** P dan Q sama-sama dapat dipakai

**Kunci: D.** P langsung menukar posisi. Q memindahkan merah ke dasar sehingga biru di atas. Dua cara berbeda dapat memperbaiki susunan yang sama jika seluruh tindakan memang diizinkan.

## 43. Sedang — ID 55526

Rani menduga langkah kedua menyebabkan pola salah. Ia sekaligus mengubah langkah kedua, susunan awal, dan target. Mengapa hasil percobaan baru tidak dapat menunjukkan pengaruh langkah kedua saja?

- **A.** Susunan awal tidak dapat memengaruhi hasil.
- **B.** Tiga hal berubah bersama sehingga penyebab perbedaan belum terpisah.
- **C.** Setiap target baru pasti langsung benar.
- **D.** Perubahan banyak hal selalu membuktikan semua dugaan.

**Kunci: B.** Untuk menilai pengaruh langkah kedua, susunan awal dan target perlu tetap sesuai tugas. Perubahan bersama membuat sebab tidak terpisah.

## 44. Sedang — ID 55528

Lembar tugas harus memuat judul dan nomor. Draf sudah memuat judul. Perbaikan menambahkan nomor tetapi menghapus judul. Apa penilaiannya?

- **A.** Lengkap karena adanya nomor menggantikan judul.
- **B.** Belum lengkap, sebab salah satu keterangan yang benar hilang.
- **C.** Lengkap jika nomor ditulis besar.
- **D.** Belum lengkap karena nomor tidak boleh ditulis.

**Kunci: B.** Dua keterangan sama-sama wajib. Perbaikan menutup satu kekurangan tetapi menciptakan kekurangan lain.

## 45. Sedang — ID 55530

Pion seharusnya ke kanan dua petak. Catatan posisi dari 2 ialah 3 lalu 4. Teman menyebut bug karena berharap akhir di 5. Berdasarkan tujuan yang tertulis, penilaian yang tepat ialah ...

- **A.** pasti bug karena setiap harapan benar
- **B.** dua gerak dari 2 selalu harus ke 5
- **C.** pion tidak pernah bergerak
- **D.** catatan sudah sesuai dua gerak; harapan akhir 5 perlu diperiksa

**Kunci: D.** Dua gerak satu petak kanan dari 2 menuju 3 lalu 4. Jangan mengubah instruksi yang sesuai hanya karena harapan tidak cocok dengan perhitungan tujuan.

## 46. Sedang — ID 55532

Penguji hanya mencoba kartu merah setelah memperbaiki aturan untuk merah dan biru. Merah sudah benar. Hal yang masih diperlukan ialah ...

- **A.** anggap semua warna pasti benar
- **B.** ganti target warna biru menjadi merah
- **C.** hapus cabang biru tanpa kesepakatan
- **D.** uji biru untuk memeriksa cabang yang belum dicoba

**Kunci: D.** Perbaikan dapat berdampak berbeda pada cabang lain. Kasus biru yang termasuk tugas perlu diuji, bukan disimpulkan dari keberhasilan merah saja.

## 47. Sedang — ID 55534

Tujuan tiga balok di kotak B. B semula satu. Draf menambah tiga balok sehingga menjadi empat. Perbaikan jumlah tambahan ialah ...

- **A.** ganti nama B tanpa memindah balok
- **B.** tambahkan empat
- **C.** hapus semua isi B lalu jangan melakukan apa pun
- **D.** tambahkan dua, bukan tiga

**Kunci: D.** Satu balok sudah ada. Dua tambahan cukup membuat tiga. Bug dapat terjadi karena tidak menghitung keadaan awal ketika menentukan tambahan yang diperlukan.

## 48. Sedang — ID 55536

Pada halaman pertama simbol A berarti lingkaran. Halaman kedua keliru menjelaskan A sebagai segitiga, padahal target tetap lingkaran. Perbaikan yang tepat ialah ...

- **A.** Biarkan dua arti sekaligus tanpa penjelasan.
- **B.** Ubah target menjadi segitiga tanpa kesepakatan.
- **C.** Hapus semua simbol sehingga petunjuk tidak dapat dipakai.
- **D.** Betulkan keterangan pada halaman kedua agar A berarti lingkaran.

**Kunci: D.** Arti simbol harus konsisten dengan tujuan yang disepakati. Betulkan keterangan yang keliru.

## 49. Sedang — ID 55538

Draf “jika merah beri bintang, jika tidak bulan” tidak mempunyai bug untuk dua warna yang disepakati. Tugas baru ingin hijau mendapat gambar awan, bukan bulan. Yang terjadi ialah ...

- **A.** aturan tidak boleh disesuaikan meskipun tujuan baru
- **B.** semua hasil uji lama tidak pernah terjadi
- **C.** kebutuhan tugas bertambah, sehingga aturan perlu diperluas lalu diuji
- **D.** draf pasti sejak awal salah untuk merah

**Kunci: C.** Perubahan kebutuhan dapat menuntut perubahan aturan yang sebelumnya benar untuk lingkup awal. Catat tujuan baru dan uji tanpa mengubah sejarah hasil uji lama.

## 50. Sedang — ID 55540

Kertas mula-mula kosong. Langkah 1 gambar segitiga; langkah 2 beri warna segitiga itu biru. Pelaksana membalik urutannya. Mengapa tidak setara pada kondisi ini?

- **A.** langkah mewarnai membutuhkan segitiga yang belum dibuat
- **B.** biru tidak boleh dipakai pada segitiga
- **C.** semua perintah mewarnai harus selalu terakhir pada tugas apa pun
- **D.** kertas kosong otomatis sudah memuat segitiga

**Kunci: A.** Ada ketergantungan pada hasil langkah pertama. Mewarnai segitiga yang dimaksud belum dapat dilakukan sebelum bentuk tersedia pada kertas kosong tersebut.

## 51. Sedang — ID 55542

Perbaikan membuat contoh X benar tetapi contoh Y yang tadinya benar kini gagal. Tindakan yang membantu ialah ...

- **A.** hapus catatan Y agar terlihat selesai
- **B.** ganti hasil Y di laporan tanpa menjalankan
- **C.** periksa kedua kasus dan sesuaikan perbaikan agar seluruh tujuan tetap terjaga
- **D.** anggap Y tidak penting meskipun termasuk tugas

**Kunci: C.** Perbaikan sebaiknya tidak merusak kasus lain yang memang harus ditangani. Simpan bukti kedua kasus dan cari perubahan yang memenuhi semuanya.

## 52. Sedang — ID 55544

Kelompok yang diperlukan ialah lingkaran–segitiga. Draf menulis segitiga–lingkaran dan mengulang tiga kali. Anak hanya mengganti tiga ulang menjadi dua. Mengapa hasil masih tidak sesuai?

- **A.** Jumlah ulang dua membuat lingkaran selalu di depan.
- **B.** Bentuk segitiga otomatis berubah menjadi lingkaran.
- **C.** Urutan dalam kelompok masih terbalik.
- **D.** Satu perubahan selalu cukup untuk semua tujuan.

**Kunci: C.** Masalah yang disebut ada pada susunan di dalam kelompok. Jumlah ulang berbeda tidak memperbaiki urutan.

## 53. Sedang — ID 55546

Dalam catatan, pelaksana benar sampai langkah 3, tetapi langkah 4 menghasilkan tempat berbeda dari prediksi. Langkah 5 belum dilakukan. Bagian awal penelusuran yang paling terarah ialah ...

- **A.** periksa perintah dan pelaksanaan langkah 4 serta keadaan sesudah langkah 3
- **B.** ganti tujuan agar sama dengan catatan
- **C.** nilai langkah 5 seolah sudah terjadi
- **D.** langsung hapus langkah 1 tanpa alasan

**Kunci: A.** Titik penyimpangan pertama mempersempit bagian yang perlu ditelaah. Tetap periksa keadaan sebelum langkah 4 agar tidak hanya menyalahkan satu kata tanpa bukti.

## 54. Sedang — ID 55548

Aturan tujuan menerima jumlah paling banyak empat. Draf memakai kurang dari empat. Uji yang langsung menunjukkan perbedaan ialah ...

- **A.** 4
- **B.** 3
- **C.** 2
- **D.** 1

**Kunci: A.** Empat termasuk paling banyak empat tetapi bukan kurang dari empat. Ketiga angka lain memenuhi dua syarat, jadi tidak memperlihatkan bug batas itu.

## 55. Sedang — ID 55550

Draf memerintahkan mengambil kartu dari A kemudian meletakkannya di B. Kedua kotak kosong dan kartu masih di meja. Apa yang harus diperjelas sebelum petunjuk dapat dijalankan?

- **A.** B perlu ditutup meski tidak ada kartu di A.
- **B.** Kartu perlu tersedia di A terlebih dahulu sesuai aturan tugas.
- **C.** Jumlah kartu di B harus dianggap satu.
- **D.** Kartu di meja otomatis memenuhi syarat berada di A.

**Kunci: B.** Pengambilan dari A membutuhkan kartu berada di A. Perbaiki persiapan atau keadaan awal sesuai tujuan.

## 56. Sedang — ID 55552

Dua kartu harus merah–biru. Draf juga menghasilkan merah–biru, tetapi memakai tiga langkah yang sah, bukan dua seperti contoh. Tugas tidak membatasi banyak langkah. Yang dapat disimpulkan ialah ...

- **A.** tidak ada bug yang terbukti hanya dari perbedaan banyak langkah
- **B.** semua langkah tambahan selalu dilarang
- **C.** tiga langkah pasti salah untuk semua tugas
- **D.** hasil tidak boleh sama jika langkah berbeda

**Kunci: A.** Kebenaran mengikuti syarat tugas. Jika jumlah langkah tidak dibatasi dan hasil memenuhi semua ketentuan, perbedaan dari contoh belum menjadi bug; efisiensi dapat dinilai terpisah.

## 57. Sedang — ID 55554

Pada satu langkah, warna biru ternyata harus merah. Pembuat kemudian mengganti seluruh kata biru menjadi merah, padahal sebagian langkah memang perlu biru. Apa yang harus dilakukan?

- **A.** Periksa perubahan pada semua langkah terkait, termasuk yang sebelumnya sudah benar.
- **B.** Terima semua perubahan karena merah selalu tepat.
- **C.** Uji hanya langkah pertama dan abaikan yang lain.
- **D.** Hapus bagian yang sebelumnya benar.

**Kunci: A.** Perubahan luas dapat merusak langkah yang sudah sesuai. Uji ulang agar bagian benar dipertahankan.

## 58. Sedang — ID 55556



![Kisi permainan dan perbandingan simbol](gambar/04-kisi-rute.png)

 Pion mulai 7 dan draf atas–kanan–kanan berakhir 6. Targetnya 5 dan hanya boleh menghapus satu gerak tanpa mengubah yang lain. Perbaikan yang memenuhi ialah ...

- **A.** ganti nomor 6 menjadi 5 di catatan tanpa bergerak
- **B.** hapus gerak atas
- **C.** hapus salah satu dari dua kanan
- **D.** hapus semua gerak

**Kunci: C.** Atas–kanan dari 7 memberi 4 lalu 5. Dua kanan sejenis berurutan dapat dihapus salah satunya dengan hasil sama. Menghapus atas menghasilkan 7–8–9, bukan 5.

## 59. Sedang — ID 55558

Tugas hanya meminta mengambil kartu A tanpa mengubah kartu lain. Draf mengambil A tetapi juga membalik B. Mengapa masih perlu diperbaiki?

- **A.** semua kartu wajib dibalik setelah diambil
- **B.** mengambil A selalu salah
- **C.** ada efek pada B yang melanggar batas tugas
- **D.** B pasti berubah menjadi A

**Kunci: C.** Keberhasilan tidak hanya mengambil sasaran. Batas tidak mengubah kartu lain juga bagian tugas, sehingga tindakan pada B tetap merupakan ketidaksesuaian.

## 60. Sedang — ID 55560

Ejaan kata “kanan” sudah benar. Dua murid berada pada sisi berbeda dari kertas, sehingga memberi hasil berlawanan. Apa yang belum disepakati?

- **A.** Jumlah huruf pada kata kanan.
- **B.** Arah kanan terhadap sisi halaman yang sama.
- **C.** Warna pion yang digunakan.
- **D.** Nama murid yang menjalankan langkah.

**Kunci: B.** Instruksi arah memerlukan patokan yang konsisten. Ejaan benar belum menjelaskan sudut pandang.

## 61. Sulit — ID 55562



![Kisi permainan dan perbandingan simbol](gambar/04-kisi-rute.png)

 Mulai 7, target 3, satu petak per gerak. Draf empat gerak kanan–bawah–atas–kiri. Hanya mengganti arah satu gerak dihitung satu perubahan, panjang daftar tetap empat. Banyak perubahan paling sedikit agar rute sah di dalam kisi dan sampai target ialah ...

- **A.** 1
- **B.** 3
- **C.** 2
- **D.** 4

**Kunci: C.** Dua gerak bawah/kiri tidak dapat menjadi bagian rute empat gerak dari 7 ke 3 yang membutuhkan dua atas dan dua kanan. Ganti bawah menjadi kanan dan kiri menjadi atas menghasilkan kanan–kanan–atas–atas. Satu perubahan masih menyisakan satu gerak yang tidak sesuai arah tujuan terpendek.

## 62. Sulit — ID 55564

Target penambahan balok: setelah langkah pertama dua balok, setelah langkah kedua empat. Awal kosong. Draf menambah satu lalu tiga, sehingga akhir tetap empat. Mengapa masih ada bug menurut target lengkap?

- **A.** tidak ada bug karena akhir selalu satu-satunya syarat
- **B.** empat balok berarti langkah pertama pasti dua
- **C.** tiga tambahan menghapus semua hasil pertama
- **D.** hasil antara pertama tidak sesuai, meskipun kekurangan lalu kelebihan saling menutupi pada akhir

**Kunci: D.** Tujuan secara jelas menetapkan hasil antara dua. Draf baru satu pada tahap itu, lalu tambahan tiga menutupi selisih agar akhir empat. Pemeriksaan akhir saja tidak menguji seluruh ketentuan.

## 63. Sulit — ID 55566

Tujuan dari kotak kosong ialah tiga kartu, tetapi hasil uji empat. Dua dugaan belum dibedakan: P kotak sebenarnya mulai satu dan menambah tiga; Q mulai kosong tetapi menambah empat. Pemeriksaan yang langsung membedakan dua dugaan itu ialah ...

- **A.** periksa jumlah awal sebelum tindakan dijalankan lagi
- **B.** beri nama baru pada kotak
- **C.** hanya hitung hasil akhir empat lagi
- **D.** ubah tujuan menjadi empat

**Kunci: A.** Kedua dugaan memberi akhir sama, tetapi keadaan awalnya berbeda. Memeriksa awal membedakan sumber selisih pada dua dugaan yang disebut. Hasil akhir saja tidak menentukan apakah salah pada awal atau jumlah tambahan.

## 64. Sulit — ID 55568

Dua rancangan perbaikan pola dievaluasi pada empat bentuk. P dan Q sama-sama benar untuk lingkaran dan persegi; pada segitiga keduanya juga memberi hasil sama tetapi belum dibandingkan dengan target. Hanya pada bintang mereka memberi hasil berbeda. Uji mana dapat membedakan perilaku P dan Q?

- **A.** Lingkaran dan persegi saja berulang kali.
- **B.** Bintang, lalu cocokkan masing-masing hasil dengan targetnya.
- **C.** Segitiga saja karena belum pernah dibandingkan target.
- **D.** Semua bentuk selain bintang.

**Kunci: B.** Untuk membedakan dua rancangan, pilih masukan dengan keluaran berbeda, yaitu bintang. Segitiga masih perlu diperiksa terhadap target, tetapi tidak membedakan P dan Q.

## 65. Sulit — ID 55570

Tujuan menerima nomor 2 sampai 5, termasuk keduanya. Draf menerima hanya lebih dari 2 dan kurang dari 5. Penguji ingin mencoba kedua jenis batas yang dulu salah ditolak. Pasangan uji yang tepat ialah ...

- **A.** 2 dan 3
- **B.** 2 dan 5
- **C.** 3 dan 4
- **D.** 1 dan 6

**Kunci: B.** Dua dan lima seharusnya diterima tetapi draf menolaknya pada batas bawah/atas. Tiga/empat sudah diterima; satu/enam memang di luar tujuan. Dua uji ini memeriksa dua batas yang berbeda, bukan menganggap satu kasus mewakili semuanya.

## 66. Sulit — ID 55572

Draf menambah satu titik pada setiap kartu merah. Tujuan menerima hanya merah lingkaran. Uji merah lingkaran berhasil, sehingga pembuat menganggap tak ada bug. Contoh yang dapat membantah simpulan itu ialah ...

- **A.** merah segitiga yang masih mendapat titik
- **B.** merah lingkaran dengan satu titik
- **C.** biru lingkaran tanpa titik
- **D.** biru segitiga tanpa titik

**Kunci: A.** Merah segitiga memenuhi draf tetapi tidak tujuan. Itu contoh kesalahan penerimaan yang luput dari uji pertama. Keberhasilan pada satu masukan benar belum memeriksa penolakan yang diperlukan.

## 67. Sulit — ID 55574

Tujuan menerima kartu merah dan besar. Draf menerima merah atau besar, termasuk keduanya. Dua jenis masukan yang dulu salah diterima dan perlu diperiksa setelah perbaikan ialah ...

- **A.** merah kecil dan biru besar
- **B.** dua merah besar yang sama
- **C.** dua biru kecil yang sama
- **D.** merah besar dan biru kecil

**Kunci: A.** Merah kecil gagal syarat besar, biru besar gagal syarat merah, tetapi aturan atau menerima keduanya. Merah besar memang diterima dan biru kecil memang ditolak oleh kedua aturan. Perbaikan harus menangani dua jenis kelebihan penerimaan itu.

## 68. Sulit — ID 55576

Rute asli dimulai 1 dan harus berakhir 3 pada baris. Draf kanan–kanan sudah benar. Seseorang menambah kiri lalu kanan dan mengatakan bug diperbaiki. Jika tidak ada syarat lain, yang dapat disimpulkan ialah ...

- **A.** dua langkah asli pasti salah karena hanya dua
- **B.** empat langkah selalu lebih benar dari dua
- **C.** tambahan kiri membuat akhir pasti berbeda
- **D.** belum ada bug asal yang ditunjukkan; tambahan itu hanya memberi rute lain dengan akhir sama

**Kunci: D.** Dari 1, dua kanan sampai 3. Tambahan kiri–kanan kembali ke 3, tetapi tidak membuktikan masalah pada rute asli. Perbaikan perlu didasarkan pada ketentuan yang memang gagal.

## 69. Sulit — ID 55578



![Kisi permainan dan perbandingan simbol](gambar/revisi-koding2-bug-069.png)

 Target dan hasil percobaan memiliki empat simbol. Jumlah setiap jenis sama, tetapi urutannya berbeda. Dua posisi mana harus ditukar agar hasil sesuai target?

- **A.** Posisi pertama dan ketiga.
- **B.** Posisi kedua dan keempat.
- **C.** Posisi kedua dan ketiga.
- **D.** Posisi pertama dan keempat.

**Kunci: B.** Pada gambar, posisi pertama dan ketiga sudah cocok. Posisi kedua serta keempat saling tertukar. Menukar pasangan itu menghasilkan urutan yang tepat.

## 70. Sulit — ID 55580

Kotak awal kosong. Dua perintah draf ialah ambil satu, lalu masukkan satu. Akhir yang dilaporkan kosong dianggap sesuai tujuan, tetapi pengambilan pertama sebenarnya tak dapat dilakukan. Penilaian yang tepat ialah ...

- **A.** kosong selalu membuktikan semua langkah berhasil
- **B.** akhir yang diklaim belum membuktikan urutan sah; prasyarat langkah pertama gagal
- **C.** setiap perintah boleh dianggap berhasil tanpa bahan
- **D.** masukkan satu otomatis membuat pengambilan sebelumnya benar

**Kunci: B.** Keabsahan tiap langkah perlu diperiksa, bukan hanya jumlah akhir yang dilaporkan. Memasukkan setelahnya tidak mengubah fakta bahwa pengambilan dari keadaan kosong belum dapat dilaksanakan.

## 71. Sulit — ID 55582

Susunan awal merah–biru–kuning harus menjadi kuning–biru–merah. Satu perubahan hanya boleh menukar dua kartu yang berdampingan. Banyak perubahan paling sedikit ialah ...

- **A.** 3
- **B.** 2
- **C.** 1
- **D.** 4

**Kunci: A.** Tiga pertukaran cukup: merah–biru–kuning menjadi biru–merah–kuning, lalu biru–kuning–merah, lalu kuning–biru–merah. Dua tidak cukup untuk membalik urutan ketiga pasangan; satu pertukaran berdampingan hanya membalik hubungan satu pasangan.

## 72. Sulit — ID 55584



![Kisi permainan dan perbandingan simbol](gambar/04-kisi-rute.png)

 Dari 7 ke 3, draf kanan–kanan–atas–atas–kiri–kanan berakhir benar. Tugas membatasi empat gerak. Jika hanya boleh menghapus perintah satu per satu, banyak penghapusan paling sedikit ialah ...

- **A.** 4
- **B.** 3
- **C.** 1
- **D.** 2

**Kunci: D.** Daftar semula enam gerak dan harus tinggal empat, jadi perlu sedikitnya dua penghapusan. Menghapus kiri dan kanan terakhir menyisakan kanan–kanan–atas–atas yang sah dan sampai 3. Akhir benar saja belum memenuhi batas panjang.

## 73. Sulit — ID 55586

Rancangan P mengubah syarat lebih dari tiga menjadi sedikitnya tiga. Q justru menambah satu titik pada semua kartu sebelum memeriksa lebih dari tiga. Tujuan menerima sedikitnya tiga titik berdasarkan jumlah asli kartu, tanpa mengubah kartu. Pada kartu tiga titik, keduanya menerima. Mengapa hanya P memenuhi seluruh tujuan?

- **A.** Q mengubah data asli, meskipun keluaran satu contoh tampak cocok
- **B.** menambah titik tidak pernah mengubah kartu
- **C.** keduanya pasti sama pada semua syarat tugas
- **D.** P salah karena tidak mengubah bahan

**Kunci: A.** Tujuan melarang perubahan kartu dan memakai jumlah aslinya. Q memodifikasi data agar syarat lama terlewati, sehingga melanggar batas itu. Satu hasil penerimaan sama tidak membuat seluruh perilaku setara.

## 74. Sulit — ID 55588

Tujuan pola A–B diulang dua kali lalu C sekali. Draf A–B–C diulang dua kali. Calon perbaikan P menghapus C pertama, Q menghapus C terakhir. Yang menghasilkan target ialah ...

- **A.** P dan Q
- **B.** Q saja
- **C.** tidak ada
- **D.** P saja

**Kunci: D.** Draf A–B–C–A–B–C. Menghapus C pertama memberi A–B–A–B–C sesuai target. Menghapus C terakhir memberi A–B–C–A–B dengan C tetap di tengah, walaupun panjangnya lima juga.

## 75. Sulit — ID 55590

Setiap kartu harus dinilai dari skor nol: merah mendapat satu, lingkaran dua, aturan independen. Draf membawa skor kartu sebelumnya ke kartu berikutnya. Merah lingkaran diuji lalu biru segitiga; hasilnya 3 lalu 3. Perbaikan yang paling terarah ialah ...

- **A.** ganti semua biru menjadi merah
- **B.** ubah target agar skor selalu bertambah
- **C.** hapus aturan lingkaran yang semula benar
- **D.** mulai kembali dari nol sebelum menilai setiap kartu

**Kunci: D.** Kartu kedua seharusnya nol karena tidak memenuhi kedua syarat. Skor tiga terbawa dari kartu pertama. Mengatur ulang skor tiap masukan menangani kesalahan keadaan awal tanpa merusak aturan warna/bentuk.

## 76. Sulit — ID 55592

Dua aturan diduga dipakai untuk kartu bernomor 1–8. P menerima nomor genap; Q menerima nomor paling banyak empat. Keduanya menerima 2 dan 4 serta menolak 5. Angka mana dapat membedakan kedua dugaan?

- **A.** 2.
- **B.** 4.
- **C.** 5.
- **D.** 6.

**Kunci: D.** Enam genap sehingga diterima P, tetapi lebih dari empat sehingga ditolak Q. Angka 2 dan 4 diterima keduanya, 5 ditolak keduanya.

## 77. Sulit — ID 55594

Target menerima angka 2, 3, 4, dan 5 saja. Perbaikan baru menerima 2 sampai 6. Penguji melihat angka 2 sekarang diterima. Kasus mana menunjukkan perbaikan masih memberikan penerimaan yang salah?

- **A.** 6 diterima padahal tidak termasuk target.
- **B.** 3 diterima sesuai target.
- **C.** 4 diterima sesuai target.
- **D.** 5 diterima sesuai target.

**Kunci: A.** Enam berada di luar daftar yang harus diterima. Perbaikan baru masih terlalu luas meskipun memperbaiki penerimaan angka dua.

## 78. Sulit — ID 55596

Robot kertas mulai menghadap atas halaman. Draf putar kanan seperempat putaran lalu maju satu menuju kanan, padahal target satu petak ke atas dengan hadap tetap atas. Hanya boleh menghapus satu perintah. Perbaikan yang memenuhi ialah ...

- **A.** tidak perlu mengubah karena kanan sama dengan atas
- **B.** hapus keduanya
- **C.** hapus putar kanan
- **D.** hapus maju

**Kunci: C.** Menghapus putaran membuat maju mengikuti hadap atas semula, sekaligus menjaga hadap. Menghapus maju hanya memutar di tempat; tujuan perpindahan belum tercapai. Menghapus keduanya di luar batas satu penghapusan dan tidak memindah.

## 79. Sulit — ID 55598

Dalam setiap uji, program menjalankan tahap awal lalu memilih tepat satu jalur: merah atau biru sesuai kartu satu warna. Ada tiga perbaikan yang ingin diperiksa pelaksanaannya: tahap awal, jalur merah, dan jalur biru. Paling sedikit berapa kartu uji perlu dijalankan agar ketiga tempat itu dilalui?

- **A.** 2
- **B.** 3
- **C.** 1
- **D.** 4

**Kunci: A.** Satu uji melewati tahap awal dan hanya satu jalur warna, sehingga jalur lain belum dilalui. Satu kartu merah dan satu biru membuat kedua jalur dilalui, sementara tahap awal ikut diperiksa pada keduanya. Tiga tempat perbaikan tidak selalu membutuhkan tiga uji terpisah.

## 80. Sulit — ID 55600

Tiga perbaikan calon harus menampilkan tepat dua lingkaran biru tanpa mengubah segitiga merah yang sudah ada. P menambah dua lingkaran biru dan membiarkan segitiga; Q mewarnai semua bentuk menjadi biru tanpa menambah bentuk; R menghapus segitiga lalu menambah dua lingkaran biru. Awalnya hanya segitiga merah. Pilihan yang memenuhi ialah ...

- **A.** Q dan R
- **B.** ketiganya
- **C.** P saja
- **D.** P dan Q

**Kunci: C.** P memenuhi tambahan bentuk dan menjaga segitiga. Q mengubah warna segitiga, R menghapusnya. Perbaikan yang terlihat bagus pada lingkaran tetap harus menjaga bagian lain yang secara jelas dilindungi tugas.

## 81. Sulit — ID 55602

Pion dari petak 1 di baris menjalankan kanan–kanan–kiri dan berakhir 2. Tujuan akhir 3 dengan tepat tiga gerak, tiap gerak hanya satu kanan atau satu kiri. Apakah cukup mengganti beberapa arah agar semua syarat terpenuhi?

- **A.** Ya, ganti kiri menjadi kanan
- **B.** Tidak ada rute tiga gerak kanan/kiri yang berakhir 3 dari 1
- **C.** Ya, tiga kiri selalu sampai 3
- **D.** Ya, satu perubahan nama petak cukup

**Kunci: B.** Setiap gerak berganti antara petak bernomor ganjil dan genap. Dari 1 ganjil, tiga gerak berakhir genap, sedangkan 3 ganjil. Mengganti kiri menjadi kanan berakhir 4, bukan 3. Batas tugas perlu ditinjau karena hanya mengganti arah tidak dapat menyelesaikannya.

## 82. Sulit — ID 55604

Rute diperbaiki dari kanan–kanan menjadi kanan–atas pada kisi 3×3 bernomor baris atas 1/2/3, tengah 4/5/6, bawah 7/8/9. Dari 7, target 5 kini tercapai. Mengapa perlu menguji titik awal lain jika petunjuk juga wajib bekerja dari titik-titik itu?

- **A.** petak awal tidak berkaitan dengan batas papan
- **B.** satu keberhasilan belum menunjukkan jalur tetap sah dan sesuai target lain
- **C.** semua rute pasti bekerja dari semua petak
- **D.** mengubah perintah otomatis memperbaiki semua awal

**Kunci: B.** Perintah yang benar dari satu tempat bisa keluar batas atau menuju tempat lain dari awal berbeda. Uji sesuai lingkup awal dan target yang diwajibkan, bukan menggeneralisasikan tanpa bukti.

## 83. Sulit — ID 55606

Dua versi berbeda hanya pada batas “kurang dari 4” dan “paling banyak 4”. Semua angka uji 1, 2, 3, 5 memberikan hasil sama. Penguji mengatakan versi pasti sama untuk 1 sampai 5. Masalah simpulan itu ialah ...

- **A.** angka 4 belum diuji dan justru membedakan kedua batas
- **B.** hasil sama pada empat angka berarti semua angka sama
- **C.** kedua syarat selalu mempunyai arti sama
- **D.** angka 5 tidak dapat menjadi masukan

**Kunci: A.** Empat termasuk paling banyak empat tetapi bukan kurang dari empat. Kasus pembeda belum dicoba, sehingga empat kecocokan lainnya tidak membuktikan kesetaraan pada seluruh kumpulan.

## 84. Sulit — ID 55608

Empat kartu berbeda mula-mula C–B–A–D. Target A–D–C–B. Satu perubahan boleh menukar sembarang dua kartu, dan tidak boleh menambah atau menghapus. Berapa perubahan paling sedikit?

- **A.** 1 pertukaran.
- **B.** 3 pertukaran.
- **C.** 4 pertukaran.
- **D.** 2 pertukaran.

**Kunci: D.** Keempat posisi awal salah. Satu pertukaran hanya mengubah dua posisi, sehingga sedikitnya dua. Tukar C dengan A, lalu B dengan D; hasil A–D–C–B.

## 85. Sulit — ID 55610

Penguji ingin memastikan dua hal: urutan warna benar dan total kartu tiga. Calon uji P menghitung total, Q memeriksa tiga posisi satu per satu terhadap target yang diketahui, R hanya memeriksa warna pertama. Uji tunggal yang memeriksa kedua hal bila seluruh baris juga dipastikan tepat tiga posisi ialah ...

- **A.** P
- **B.** R
- **C.** P dan R selalu cukup untuk semua urutan
- **D.** Q

**Kunci: D.** Q dengan pemeriksaan seluruh baris tepat tiga posisi dapat memastikan panjang serta warna tiap posisi. P tidak memeriksa urutan; R hanya satu bagian. P+R pun masih dapat melewatkan pertukaran posisi kedua dan ketiga.

## 86. Sulit — ID 55612

Kotak awal berisi dua balok. Draf mengambil satu bila isi lebih dari satu, kemudian mengambil satu lagi bila isi masih lebih dari satu. Tujuan mengosongkan kotak, setiap syarat memakai isi terbaru. Bagian mana masih membuat tujuan gagal?

- **A.** keadaan awal pasti sudah kosong
- **B.** syarat pertama selalu menambah balok
- **C.** syarat kedua menolak saat isi tinggal satu, sehingga masih ada satu
- **D.** kedua syarat pasti mengosongkan dua balok

**Kunci: C.** Setelah pengambilan pertama, isi satu. Syarat lebih dari satu pada pemeriksaan kedua salah, jadi tidak mengambil balok terakhir. Perbaikan perlu mempertimbangkan keadaan baru, misalnya syarat kedua yang sesuai tujuan dan bahan.

## 87. Sulit — ID 55614

Aturan draf memilih A untuk merah, jika tidak untuk lingkaran B, selain itu C. Tujuan memberi B pada semua lingkaran walau merah, lalu A untuk merah tanpa lingkaran. Perbaikan yang sesuai ialah ...

- **A.** pertahankan urutan karena nama warna lebih pendek
- **B.** hapus semua keluaran B
- **C.** dahulukan pemeriksaan lingkaran untuk B, lalu merah untuk A
- **D.** ubah semua lingkaran menjadi segitiga

**Kunci: C.** Kasus merah lingkaran sebelumnya berhenti di A, padahal target B. Prioritas lingkaran menangani tumpang tindih tanpa mengubah kartu. Kasus merah tanpa lingkaran tetap A sesudah pemeriksaan pertama gagal.

## 88. Sulit — ID 55616

Dalam uji, program salah menukar nama A/B pada keluaran, tetapi urutan dan jumlah kartunya benar. Pembuat sekaligus mengubah arah gerak yang tidak terkait. Mengapa langkah itu perlu dihindari sebagai dugaan perbaikan utama?

- **A.** nama tidak dapat menjadi bagian tujuan
- **B.** tidak menyasar hubungan nama keluaran yang salah dan dapat menambah perubahan lain
- **C.** mengubah arah selalu membuat nama benar
- **D.** semua perubahan yang banyak pasti lebih baik

**Kunci: B.** Perbaikan didasarkan pada ketidaksesuaian yang diketahui. Arah yang semula benar tidak menjadi penyebab dari bukti salah nama semata, sehingga perubahan itu perlu alasan dan pengujian terpisah.

## 89. Sulit — ID 55618

Target A–B–A–B–C. Draf A–B–A–C. Pembuat hanya boleh menambah satu simbol dan tidak boleh memindah simbol lain. Pada posisi mana B harus ditambahkan?

- **A.** Di awal sebelum A pertama.
- **B.** Tepat sebelum C.
- **C.** Sesudah B yang sudah ada dan sebelum A kedua.
- **D.** Di akhir setelah C.

**Kunci: B.** Tiga simbol pertama sudah sesuai A–B–A. Tambahkan B sebelum C sehingga keluarannya A–B–A–B–C.

## 90. Sulit — ID 55620

Tiga percobaan perbaikan dibandingkan dengan target sama. P berhasil dari awal yang benar tetapi memerlukan satu bahan tambahan yang dilarang; Q berhasil dengan seluruh bahan dan batas yang diizinkan; R berhasil setelah tujuan diganti. Pilihan yang terbukti memenuhi tugas semula ialah ...

- **A.** Q dan R
- **B.** Q saja
- **C.** P dan Q
- **D.** ketiganya

**Kunci: B.** Q menjaga tujuan serta batas tugas. P melanggar bahan, R mengubah tujuan. Keberhasilan dinilai pada ketentuan semula, bukan hanya laporan sudah selesai.

## 91. Sulit — ID 55622

Sebuah instruksi merapikan kartu harus menjaga total empat. Draf menyalin satu kartu dari A ke B alih-alih memindahnya; A semula dua, B dua. Sesudahnya A dua dan B tiga. Bukti yang menunjukkan efek salah itu ialah ...

- **A.** total menjadi lima, berbeda dari empat yang harus dijaga
- **B.** B bertambah selalu membuktikan benar
- **C.** A tetap dua pasti tidak memengaruhi tujuan apa pun
- **D.** warna kartu otomatis membuat total empat

**Kunci: A.** Pemindahan mengurangi sumber dan menambah tujuan, menjaga total. Penyalinan yang disebut menambah tanpa mengurangi sumber sehingga total lima. Periksa keseluruhan keadaan, bukan hanya B yang bertambah.

## 92. Sulit — ID 55624

Dua perbaikan memberi hasil akhir sama dari contoh awal. P juga menjaga tiga hasil antara yang diwajibkan, Q melewati salah satunya. Jika syarat antara tetap bagian tugas, yang dapat dinyatakan ialah ...

- **A.** Q selalu lebih baik karena melewati satu pemeriksaan
- **B.** keduanya pasti sama benar karena akhir sama
- **C.** syarat antara otomatis hilang ketika akhir benar
- **D.** P memenuhi ketentuan yang diuji, Q masih melanggar satu syarat antara

**Kunci: D.** Tujuan dapat mencakup lintasan atau tahap, bukan hanya akhir. Pemeriksaan perlu memuat bagian yang memang diwajibkan agar kesalahan yang tersembunyi di tengah tidak terlewat.

## 93. Sulit — ID 55626

Pion mulai 7 pada kisi 3×3 bernomor baris atas 1/2/3, tengah 4/5/6, bawah 7/8/9. Draf atas–kanan–atas–kanan menuju 3 tetapi melewati 5 yang dilarang. Satu operasi perbaikan boleh menukar dua perintah berdampingan. Perbaikan yang membuat rute tetap empat gerak dan menghindari 5 ialah ...

- **A.** tidak perlu perubahan karena akhir benar
- **B.** tukar perintah pertama dan kedua menjadi kanan–atas–atas–kanan
- **C.** tukar perintah kedua dan ketiga menjadi atas–atas–kanan–kanan
- **D.** tukar perintah ketiga dan keempat menjadi atas–kanan–kanan–atas

**Kunci: C.** Atas–atas–kanan–kanan melalui 7–4–1–2–3 tanpa tengah. Dua calon lain tetap masuk 5. Mengubah susunan satu pasangan dapat mempertahankan jumlah serta tujuan sambil memperbaiki syarat lintasan.

## 94. Sulit — ID 55628



![Kisi permainan dan perbandingan simbol](gambar/revisi-koding2-bug-094.png)

 Target memberi stiker hanya pada kartu merah lingkaran. Calon P memberi pada semua kartu merah; calon Q pada semua lingkaran. Kartu merah lingkaran membuat keduanya tampak tepat. Kartu mana saja dapat membedakan calon P dan Q sekaligus menunjukkan calon yang masih terlalu luas?

- **A.** Kartu kedua atau ketiga.
- **B.** Kartu pertama atau keempat.
- **C.** Hanya kartu pertama.
- **D.** Hanya kartu keempat.

**Kunci: A.** Kartu kedua (merah segitiga) diterima P, tetapi ditolak Q dan target. Kartu ketiga (biru lingkaran) diterima Q, tetapi ditolak P dan target. Keduanya membedakan calon, sedangkan pertama dan keempat memberi hasil sama.

## 95. Sulit — ID 55630

Awal ada satu lingkaran. Target total tiga. Draf menambah satu lingkaran tiga kali sehingga menjadi empat. Calon perbaikan P mengubah jumlah ulang menjadi dua; Q menghapus lingkaran awal tanpa izin mengubah bahan awal, lalu tetap menambah tiga. Jika keadaan awal wajib tetap satu, pilihan yang memenuhi ialah ...

- **A.** tidak ada
- **B.** P saja
- **C.** Q saja
- **D.** P dan Q

**Kunci: B.** P mempertahankan awal satu dan menambah dua menjadi tiga. Q mencapai jumlah akhir tiga dengan mengubah kondisi awal yang diwajibkan, sehingga melanggar batas tugas. Hasil akhir sama belum membuat kedua perbaikan sah.

## 96. Sulit — ID 55632

Sebuah langkah memberi nama “A” pada kartu, lalu langkah berikut menimpa seluruh nama menjadi “B”. Target akhir “A”. Hanya boleh menghapus satu langkah. Perbaikan yang memenuhi ialah ...

- **A.** hapus keduanya
- **B.** hapus langkah pertama
- **C.** hapus langkah kedua
- **D.** tidak perlu karena A pernah ditulis

**Kunci: C.** Langkah kedua menimpa hasil pertama. Menghapusnya mempertahankan A sebagai akhir; menghapus pertama masih menghasilkan B. Pernah sesuai di tengah tidak berarti akhir memenuhi target.

## 97. Sulit — ID 55634

Dua bug diduga ada pada langkah 2 dan 4. Penguji mengubah keduanya sekaligus dan hasil akhirnya berhasil. Kesimpulan mana yang melebihi bukti itu?

- **A.** gabungan perubahan berhasil pada uji yang dilakukan
- **B.** perlu uji terpisah jika ingin tahu pengaruh masing-masing perubahan
- **C.** hasil awal dan hasil baru dapat dibandingkan dengan target yang sama
- **D.** setiap perubahan sendirian pasti cukup memperbaiki seluruh tugas

**Kunci: D.** Uji gabungan hanya menunjukkan hasil gabungan pada kasus itu. Belum membuktikan satu perubahan saja cukup atau bagian mana paling berpengaruh. Untuk menilai masing-masing, diperlukan rancangan uji yang memisahkan pengaruhnya.

## 98. Sulit — ID 55636

Sebuah perbaikan diuji pada semua empat masukan yang diizinkan: merah lingkaran, merah segitiga, biru lingkaran, biru segitiga, dengan awal dan aturan tetap. Semua hasil sesuai target. Pernyataan yang tepat ialah ...

- **A.** seluruh masukan dalam lingkup empat kasus itu sudah diuji, tanpa mengklaim semua warna atau keadaan lain
- **B.** seluruh program di dunia pasti benar
- **C.** semua keadaan awal lain pasti setara
- **D.** tidak ada bukti karena hanya empat masukan

**Kunci: A.** Jika lingkup masukan berhingga dan semua dicoba pada kondisi yang ditentukan, bukti mencakup lingkup itu. Kesimpulan tetap tidak diperluas ke warna, keadaan awal, atau aturan yang tidak termasuk pengujian.

## 99. Sulit — ID 55638

Target setelah tiga langkah ialah satu merah, satu biru, satu kuning dalam urutan itu. Pada draf, langkah 2 menghasilkan hijau dan langkah 3 menulis ulang seluruh hasil menjadi merah–biru–kuning. Akhir benar. Apa yang perlu diperiksa sebelum menyatakan tidak ada bug?

- **A.** apakah ketepatan tahap dan cara membangun tiap langkah juga menjadi syarat, bukan akhir saja
- **B.** semua penulisan ulang pasti dilarang dalam setiap tugas
- **C.** hijau otomatis sama dengan biru setelah langkah 3
- **D.** akhir benar selalu membuktikan langkah 2 biru

**Kunci: A.** Jika tujuan hanya akhir dan penulisan ulang diizinkan, cara berbeda dapat sah; jika tiap tahap diwajibkan, langkah 2 tetap tidak sesuai. Penilaian membutuhkan ketentuan tugas yang jelas, bukan menyimpulkan seluruh proses dari tampilan akhir.

## 100. Sulit — ID 55640

Perbaikan rute harus memenuhi tiga syarat: mulai dari tempat semula, tidak melewati petak X, dan sampai tujuan Y. P sampai Y tetapi mulai dari tempat lain; Q mulai benar dan sampai Y tetapi lewat X; R memenuhi ketiganya. Yang dapat diterima menurut seluruh batas ialah ...

- **A.** P dan R
- **B.** ketiganya
- **C.** R saja
- **D.** Q dan R

**Kunci: C.** P gagal kondisi awal, Q gagal larangan lintasan. R memenuhi semua ketentuan. Memilih perbaikan perlu mencocokkan seluruh syarat, bukan hanya satu hasil yang paling mudah terlihat.
