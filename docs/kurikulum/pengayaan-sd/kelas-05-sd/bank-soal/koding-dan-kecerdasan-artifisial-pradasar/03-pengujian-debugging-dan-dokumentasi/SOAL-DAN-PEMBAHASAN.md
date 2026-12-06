# Pengujian debugging dan dokumentasi — naskah sinkron

24 dari 100 baris materi ini sudah tercakup audit melalui paket sumber lain. ID yang sama tidak dihitung dua kali. Status lainnya mengikuti laporan audit.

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

## 13. Mudah — ID 91498

Catatan uji menyebut “masukan 2, harapan 4, aktual 5”. Bagian mana menunjukkan hasil yang benar-benar muncul?

- **A.** nama penguji
- **B.** aktual 5
- **C.** harapan 4
- **D.** masukan 2

**Kunci: B.** Aktual adalah hasil pelaksanaan, bukan hasil tujuan.

## 14. Mudah — ID 91500

Agar teman dapat mengulangi temuan bug, apa yang perlu disertakan?

- **A.** langkah untuk memunculkan masalah
- **B.** hasil akhir tanpa masukan
- **C.** versi program tanpa langkah pemicu
- **D.** masukan tanpa keadaan awal yang memicu

**Kunci: A.** Langkah reproduksi membantu orang lain memunculkan masalah yang sama.

## 15. Mudah — ID 91502

Sesudah mengganti satu blok, Bima menyimpan versi baru. Mengapa versi lama tetap berguna?

- **A.** sebagai pembanding perubahan
- **B.** untuk menyembunyikan kesalahan
- **C.** untuk mengganti tujuan diam-diam
- **D.** sebagai bukti semua uji lolos

**Kunci: A.** Versi lama membantu menelusuri bagian yang berubah dan dampaknya.

## 16. Mudah — ID 91504

Tujuan menerima angka 1 sampai 9. Angka 1 merupakan jenis masukan apa?

- **A.** data yang tidak dapat diuji
- **B.** nilai batas atas
- **C.** nilai di luar rentang
- **D.** nilai batas bawah

**Kunci: D.** Satu adalah nilai terkecil yang masih diterima.

## 17. Mudah — ID 91506

Penguji menulis “tombol simpan tidak merespons setelah diklik”. Informasi tambahan yang paling membantu?

- **A.** hanya hasil uji versi lain
- **B.** hanya komentar bahwa tombol buruk
- **C.** versi program dan urutan tindakan sebelumnya
- **D.** hanya jumlah tombol tanpa tindakan pemicu

**Kunci: C.** Perilaku dapat bergantung pada versi serta keadaan yang terbentuk sebelumnya.

## 18. Mudah — ID 91508

Menguji ulang fungsi yang dulu berhasil setelah perbaikan disebut apa dalam latihan ini?

- **A.** penghapusan tujuan
- **B.** penambahan hiasan
- **C.** uji regresi
- **D.** penggantian pengguna

**Kunci: C.** Uji regresi memeriksa apakah perubahan merusak perilaku yang sebelumnya sesuai.

## 19. Mudah — ID 91510

Program menerima 8 padahal harus menolak. Status kasus uji ini?

- **A.** belum dijalankan
- **B.** gagal
- **C.** lolos
- **D.** tidak memiliki hasil

**Kunci: B.** Hasil nyata tidak sesuai harapan penolakan.

## 20. Mudah — ID 91512

Sebelum mencari kesalahan pada hitungan, Nita membaca jejak nilai per langkah. Yang sedang dilakukan ialah apa?

- **A.** penggantian perangkat
- **B.** penerbitan
- **C.** penelusuran
- **D.** pengumpulan izin

**Kunci: C.** Jejak memperlihatkan bagaimana nilai berubah selama pelaksanaan.

## 21. Mudah — ID 91514

Dokumentasi menyatakan tombol merah menghapus, tetapi program kini menjadikannya batal. Bagian mana perlu diperbarui?

- **A.** hanya judul bab
- **B.** hanya tanggal lahir pengguna
- **C.** keterangan fungsi tombol
- **D.** hanya foto penulis

**Kunci: C.** Dokumentasi harus sesuai perilaku versi saat ini.

## 22. Mudah — ID 91516

Satu perbaikan belum diuji. Status yang jujur?

- **A.** sudah diubah, hasil belum diperiksa
- **B.** seluruh program bebas bug
- **C.** semua masalah pasti selesai
- **D.** tidak perlu catatan perubahan

**Kunci: A.** Perubahan belum membuktikan keberhasilan tanpa pemeriksaan.

## 23. Mudah — ID 91518

Kasus kosong pada program penghitung daftar berarti apa?

- **A.** daftar yang judulnya pendek
- **B.** daftar tanpa anggota
- **C.** daftar dengan satu spasi sebagai anggota
- **D.** daftar dengan satu angka nol

**Kunci: B.** Kosong berkaitan dengan tidak adanya anggota, bukan nilai anggota tertentu.

## 24. Mudah — ID 91520

Laporan bug perlu membedakan harapan dan aktual agar apa?

- **A.** semua pengguna dianggap sama
- **B.** pengujian tidak perlu diulang
- **C.** selisih perilaku terlihat
- **D.** program otomatis diperbaiki

**Kunci: C.** Perbedaan itu memberi dasar diagnosis yang dapat diperiksa.

## 25. Mudah — ID 91522

Dua orang memakai versi berbeda saat membandingkan hasil. Apa yang perlu dicatat?

- **A.** hasil akhir tanpa identitas versi
- **B.** anggapan semua versi pasti sama
- **C.** versi masing-masing
- **D.** jumlah uji tanpa versi

**Kunci: C.** Versi dapat menjelaskan perbedaan perilaku walau masukan sama.

## 26. Mudah — ID 91524

Untuk memeriksa cabang “tidak ada hasil”, data uji perlu memiliki keadaan apa?

- **A.** pencarian menemukan banyak kecocokan
- **B.** pencarian tidak menemukan kecocokan
- **C.** pencarian menemukan satu kecocokan
- **D.** pencarian berhenti sebelum dijalankan

**Kunci: B.** Kasus uji harus membuat cabang sasaran dijalankan.

## 27. Mudah — ID 91526

Catatan “hasil 12” belum menyebut hasil seharusnya. Apa yang belum dapat diputuskan?

- **A.** bahwa angka yang tercatat 12
- **B.** bahwa ada hasil yang dilaporkan
- **C.** apakah uji sesuai tujuan
- **D.** bahwa hasil berupa angka

**Kunci: C.** Lolos/gagal membutuhkan pembandingan dengan harapan.

## 28. Mudah — ID 91528

Saat menelusuri program, mengubah beberapa blok sekaligus dapat menyulitkan apa?

- **A.** menentukan perubahan yang menyebabkan hasil baru
- **B.** mengetahui bahwa ada hasil sesudah perubahan
- **C.** mengetahui bahwa beberapa blok telah berubah
- **D.** mengetahui bahwa versi baru disimpan

**Kunci: A.** Banyak perubahan bersamaan membuat pengaruh masing-masing lebih sulit dipisahkan.

## 29. Mudah — ID 91530

Komentar kode menjelaskan alasan pembatasan skor. Komentar itu terutama membantu siapa?

- **A.** jaringan mengirim paket
- **B.** sensor mengukur air
- **C.** pembaca yang meninjau aturan
- **D.** printer memilih kertas

**Kunci: C.** Komentar menjelaskan maksud kepada pembaca; tidak otomatis menjalankan pembatasan.

## 30. Mudah — ID 91532

Uji dihentikan sebelum program selesai. Catatan yang tepat?

- **A.** hasil akhir pasti sesuai
- **B.** hasil akhir pasti nol
- **C.** semua cabang sudah diuji
- **D.** pelaksanaan belum selesai

**Kunci: D.** Status pelaksanaan perlu jujur; hasil akhir belum diperoleh.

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

## 43. Sedang — ID 91534

Aturan menerima 2–6, termasuk batas. Data uji 1,2,6,7 dipilih untuk memeriksa apa?

- **A.** semua bilangan bulat
- **B.** kedua batas dan tetangganya di luar
- **C.** hanya nilai tengah
- **D.** hanya keadaan kosong

**Kunci: B.** Empat nilai memeriksa masuk/keluar di kedua ujung, bukan seluruh kemungkinan.

## 44. Sedang — ID 91536

Tujuan menampilkan A,B,C. Aktual A,C. Perbaikan perlu memeriksa bagian apa dahulu?

- **A.** langkah yang menghasilkan B
- **B.** nama urutan sasaran tanpa memeriksa pembentuk B
- **C.** langkah yang sudah menghasilkan C sesuai tujuan
- **D.** langkah yang sudah menghasilkan A sesuai tujuan

**Kunci: A.** B adalah keluaran yang hilang; diagnosis dimulai pada pembentuknya.

## 45. Sedang — ID 91538

Versi P lolos uji 0 dan 3. Versi Q sesudah perbaikan lolos 3 saja; 0 belum dicoba. Kesimpulan?

- **A.** Q pasti lolos 0 karena P lolos
- **B.** P dan Q pasti sama
- **C.** Q pasti gagal 0
- **D.** perilaku Q pada 0 belum diverifikasi

**Kunci: D.** Hasil versi lama tidak otomatis berlaku pada perubahan baru.

## 46. Sedang — ID 91540

Dua uji memakai masukan sama, tetapi satu mulai dengan skor 0 dan satu skor 5. Perbedaan hasil belum membuktikan bug karena apa?

- **A.** nilai awal tak perlu masuk catatan uji
- **B.** keadaan awal berbeda
- **C.** masukan sama pasti berarti seluruh keadaan sama
- **D.** setiap hasil berbeda pasti bug

**Kunci: B.** Perbandingan perlu mempertimbangkan seluruh keadaan yang memengaruhi keluaran.

## 47. Sedang — ID 91542

Kesalahan hanya muncul setelah tombol diklik dua kali. Uji satu klik berhasil. Tambahan uji yang relevan?

- **A.** memeriksa tampilan sebelum kejadian saja
- **B.** membuka layar tanpa klik
- **C.** dua uji satu klik dengan reset di antaranya
- **D.** dua klik berurutan dari keadaan awal yang sama

**Kunci: D.** Urutan peristiwa yang memicu masalah harus dicoba.

## 48. Sedang — ID 91544

Program harus membatasi skor maksimal 8. Uji awal 7, tambahan 3 menghasilkan 10. Harapan yang tepat?

- **A.** 10
- **B.** 3
- **C.** 7
- **D.** 8

**Kunci: D.** Tujuan pembatasan menentukan harapan delapan, meski penjumlahan biasa menghasilkan sepuluh.

## 49. Sedang — ID 91546

Tiga kasus uji memberi 2 lolos dan 1 gagal. Ringkasan mana jujur?

- **A.** seluruh program pasti salah
- **B.** satu kasus masih tidak sesuai
- **C.** semua lolos karena mayoritas
- **D.** uji gagal boleh dihapus dari catatan

**Kunci: B.** Satu kegagalan tetap perlu dicatat dan ditangani.

## 50. Sedang — ID 91548

Perubahan memperbaiki nilai batas 5, tetapi merusak hasil untuk 4. Apa yang diperlukan?

- **A.** nyatakan nilai 4 tak penting tanpa mengubah spesifikasi
- **B.** perbaiki sambil mempertahankan kedua tuntutan uji
- **C.** hapus uji 4
- **D.** hanya tampilkan hasil 5

**Kunci: B.** Perbaikan harus memenuhi spesifikasi lengkap, termasuk perilaku yang semula benar.

## 51. Sedang — ID 91550

Draf dokumentasi menyebut daftar disortir menaik. Program menghasilkan 9,6,2. Ketidaksesuaian apa yang tampak?

- **A.** hasil menurun, bukan menaik
- **B.** angka pasti hilang
- **C.** daftar tidak berisi angka
- **D.** jumlah anggota bertambah

**Kunci: A.** Urutan besar ke kecil berlawanan dengan keterangan menaik.

## 52. Sedang — ID 91552

Penguji menemukan hasil yang salah, tetapi tak menyimpan data uji. Mengapa catatan belum cukup untuk reproduksi?

- **A.** masukan pemicu belum diketahui pembaca
- **B.** hasil salah tak boleh dicatat
- **C.** semua bug pasti acak
- **D.** data uji tidak pernah memengaruhi hasil

**Kunci: A.** Masukan menjadi salah satu syarat untuk menjalankan ulang kejadian.

## 53. Sedang — ID 91554

Uji P menguji pemuatan berkas; Q menguji hitungan isi; R menguji tombol kembali. Jika P gagal sehingga berkas tak terbuka, status Q yang belum dijalankan?

- **A.** gagal dengan angka nol
- **B.** pasti sama dengan R
- **C.** belum diuji
- **D.** lolos

**Kunci: C.** Kegagalan prasyarat tidak sama dengan pelaksanaan uji berikutnya.

## 54. Sedang — ID 91556

Versi baru mengubah tulisan tombol, tanpa mengubah algoritma hitung. Uji yang paling langsung menilai perubahan itu?

- **A.** banyak blok hitung tanpa tugas pengguna
- **B.** jumlah anggota yang bisa menghitung di luar aplikasi
- **C.** pengguna mengenali fungsi tombol dengan benar
- **D.** hasil hitungan lama tanpa membaca tombol

**Kunci: C.** Pengujian sebaiknya menyasar akibat perubahan, sambil menjaga cek fungsi terkait.

## 55. Sedang — ID 91558

Tujuan menolak data hilang. Program salah mengubah kolom kosong menjadi angka nol. Masukan yang membedakan perilaku?

- **A.** angka 3
- **B.** kolom kosong
- **C.** angka 1
- **D.** angka 2

**Kunci: B.** Kolom kosong harus ditolak, bukan diubah menjadi nilai terukur.

## 56. Sedang — ID 91560

Catatan revisi menyebut “ubah syarat x>3 menjadi x>=3”. Kasus mana wajib dimasukkan ke uji regresi?

- **A.** x=6 saja
- **B.** x=4 saja
- **C.** x=5 saja
- **D.** x=3

**Kunci: D.** Perbedaan kedua syarat berada tepat pada tiga.

## 57. Sedang — ID 91562

Uji otomatis menyatakan lulus karena jumlah cap tiga. Tugas juga meminta bentuk lingkaran, tetapi hasil tiga kotak. Kekurangan uji?

- **A.** semua cap hilang
- **B.** belum memeriksa bentuk cap
- **C.** jumlah cap tidak terhitung
- **D.** program tidak pernah berjalan

**Kunci: B.** Lolos pada satu kriteria belum memenuhi kriteria bentuk.

## 58. Sedang — ID 91564

Pembuat memperbaiki program, tetapi panduan masih menampilkan langkah lama. Apa tindakan sebelum dibagikan?

- **A.** anggap panduan tak berpengaruh
- **B.** ubah tanggal tanpa isi
- **C.** hapus semua hasil uji
- **D.** selaraskan panduan dan uji langkah pengguna

**Kunci: D.** Pengguna dapat mengikuti langkah salah jika dokumentasi tidak sesuai versi.

## 59. Sedang — ID 91566

Program membaca daftar satu per satu. Uji daftar satu anggota dan lima anggota berhasil. Mengapa daftar kosong tetap berguna?

- **A.** membuktikan semua ukuran selalu benar
- **B.** memastikan semua nilai sama
- **C.** memeriksa keadaan tanpa putaran
- **D.** menggantikan uji lima anggota

**Kunci: C.** Keadaan nol putaran dapat membuka bug yang tak muncul saat anggota tersedia.

## 60. Sedang — ID 91568

Dua perubahan P dan Q dibuat bersamaan, lalu bug hilang. Klaim yang didukung?

- **A.** gabungan perubahan menghilangkan gejala pada uji itu
- **B.** Q sendiri pasti tidak berpengaruh
- **C.** semua masukan sudah benar
- **D.** P sendiri pasti penyebab perbaikan

**Kunci: A.** Uji gabungan belum memisahkan kontribusi setiap perubahan atau seluruh cakupan.

## 61. Sulit — ID 91570

Spesifikasi menerima bilangan bulat 4 sampai 8, termasuk kedua ujung, dan menolak lainnya. Program A salah hanya pada 4: ia menolak 4. Program B salah hanya pada 8: ia menolak 8. Program C salah hanya pada 3: ia menerima 3. Untuk nilai lain masing-masing sesuai spesifikasi. Set uji harus dapat menemukan ketiga kesalahan itu.

Set terkecil yang menjamin ketiga bug terungkap?


![Ilustrasi soal](gambar/uji-batas.png)



- **A.** 2,6,10
- **B.** 4,6,8
- **C.** 3,5,9
- **D.** 3,4,8

**Kunci: D.** Setiap bug hanya muncul pada satu nilai berbeda, sehingga ketiga nilai pemicu diperlukan.

## 62. Sulit — ID 91572

Spesifikasi menerima bilangan bulat 4 sampai 8, termasuk kedua ujung, dan menolak lainnya. Program A salah hanya pada 4: ia menolak 4. Program B salah hanya pada 8: ia menolak 8. Program C salah hanya pada 3: ia menerima 3. Untuk nilai lain masing-masing sesuai spesifikasi. Set uji harus dapat menemukan ketiga kesalahan itu.

Uji 4 saja dapat membongkar program mana?

- **A.** A saja
- **B.** A dan B
- **C.** C saja
- **D.** B saja

**Kunci: A.** Hanya A berbeda dari tujuan pada empat.

## 63. Sulit — ID 91574

Spesifikasi menerima bilangan bulat 4 sampai 8, termasuk kedua ujung, dan menolak lainnya. Program A salah hanya pada 4: ia menolak 4. Program B salah hanya pada 8: ia menolak 8. Program C salah hanya pada 3: ia menerima 3. Untuk nilai lain masing-masing sesuai spesifikasi. Set uji harus dapat menemukan ketiga kesalahan itu.

Mengapa set 5,6,7 belum cukup walau ada tiga nilai?

- **A.** semua angka itu di luar rentang
- **B.** jumlah uji harus selalu genap
- **C.** tidak mencakup satu pun nilai pemicu bug
- **D.** nilai tengah tidak pernah boleh diuji

**Kunci: C.** Keragaman jumlah angka tidak otomatis mencakup batas atau kasus yang bermasalah.

## 64. Sulit — ID 91576

Spesifikasi menerima bilangan bulat 4 sampai 8, termasuk kedua ujung, dan menolak lainnya. Program A salah hanya pada 4: ia menolak 4. Program B salah hanya pada 8: ia menolak 8. Program C salah hanya pada 3: ia menerima 3. Untuk nilai lain masing-masing sesuai spesifikasi. Set uji harus dapat menemukan ketiga kesalahan itu.

Harapan untuk masukan 3 apa?

- **A.** tolak
- **B.** ragu karena tak ada spesifikasi
- **C.** terima
- **D.** terima hanya pada C

**Kunci: A.** Tujuan menolak semua bilangan di luar empat sampai delapan; perilaku salah C bukan acuan.

## 65. Sulit — ID 91578

Spesifikasi menerima bilangan bulat 4 sampai 8, termasuk kedua ujung, dan menolak lainnya. Program A salah hanya pada 4: ia menolak 4. Program B salah hanya pada 8: ia menolak 8. Program C salah hanya pada 3: ia menerima 3. Untuk nilai lain masing-masing sesuai spesifikasi. Set uji harus dapat menemukan ketiga kesalahan itu.

Sesudah A diperbaiki, uji regresi minimum untuk bug asal tetap memuat apa?

- **A.** 5
- **B.** 7
- **C.** 6
- **D.** 4

**Kunci: D.** Kasus yang semula gagal perlu dijaga agar tidak muncul lagi pada revisi berikutnya.

## 66. Sulit — ID 91580

Program menghitung banyak kartu. Spesifikasi: setiap pemanggilan harus mulai dari hitung=0 lalu menambah satu per kartu. Versi salah hanya menetapkan nol saat aplikasi pertama dibuka, bukan pada awal tiap pemanggilan. Jalankan berturut-turut daftar berisi 2 kartu, daftar kosong, lalu daftar berisi 1 kartu tanpa menutup aplikasi.

Urutan hasil nyata versi salah?

- **A.** 2,1,1
- **B.** 2,2,3
- **C.** 2,0,1
- **D.** 0,0,0

**Kunci: B.** Nilai tersimpan dua tetap pada daftar kosong, lalu bertambah satu menjadi tiga.

## 67. Sulit — ID 91582

Program menghitung banyak kartu. Spesifikasi: setiap pemanggilan harus mulai dari hitung=0 lalu menambah satu per kartu. Versi salah hanya menetapkan nol saat aplikasi pertama dibuka, bukan pada awal tiap pemanggilan. Jalankan berturut-turut daftar berisi 2 kartu, daftar kosong, lalu daftar berisi 1 kartu tanpa menutup aplikasi.

Urutan harapan yang benar?

- **A.** 2,2,3
- **B.** 2,0,1
- **C.** 0,2,1
- **D.** 1,0,2

**Kunci: B.** Setiap daftar dihitung sendiri mulai nol.

## 68. Sulit — ID 91584

Program menghitung banyak kartu. Spesifikasi: setiap pemanggilan harus mulai dari hitung=0 lalu menambah satu per kartu. Versi salah hanya menetapkan nol saat aplikasi pertama dibuka, bukan pada awal tiap pemanggilan. Jalankan berturut-turut daftar berisi 2 kartu, daftar kosong, lalu daftar berisi 1 kartu tanpa menutup aplikasi.

Mengapa uji satu daftar setelah membuka aplikasi belum menunjukkan bug ini?

- **A.** pengisian awal kebetulan memenuhi kebutuhan panggilan pertama
- **B.** dua kartu selalu menutupi semua jenis bug
- **C.** daftar pertama belum mempunyai kartu
- **D.** setiap pembukaan aplikasi menghapus tujuan

**Kunci: A.** Masalah timbul ketika pemanggilan berikutnya mewarisi nilai lama.

## 69. Sulit — ID 91586

Program menghitung banyak kartu. Spesifikasi: setiap pemanggilan harus mulai dari hitung=0 lalu menambah satu per kartu. Versi salah hanya menetapkan nol saat aplikasi pertama dibuka, bukan pada awal tiap pemanggilan. Jalankan berturut-turut daftar berisi 2 kartu, daftar kosong, lalu daftar berisi 1 kartu tanpa menutup aplikasi.

Perbaikan paling langsung ditempatkan di mana?

- **A.** hanya pada daftar dua kartu
- **B.** awal setiap pemanggilan penghitung
- **C.** hanya pada layar judul
- **D.** akhir aplikasi sesudah ditutup

**Kunci: B.** Pengisian ulang perlu berlaku pada setiap pekerjaan yang harus mandiri.

## 70. Sulit — ID 91588

Program menghitung banyak kartu. Spesifikasi: setiap pemanggilan harus mulai dari hitung=0 lalu menambah satu per kartu. Versi salah hanya menetapkan nol saat aplikasi pertama dibuka, bukan pada awal tiap pemanggilan. Jalankan berturut-turut daftar berisi 2 kartu, daftar kosong, lalu daftar berisi 1 kartu tanpa menutup aplikasi.

Uji regresi yang mempertahankan pemicu masalah perlu apa?

- **A.** hanya pemanggilan kosong pertama
- **B.** reset manual sebelum setiap panggilan versi salah
- **C.** dua atau lebih pemanggilan berurutan tanpa menutup aplikasi
- **D.** satu daftar selalu dari aplikasi baru

**Kunci: C.** Urutan panggilan menguji kebocoran keadaan antarpemanggilan.

## 71. Sulit — ID 91590

Fungsi seharusnya memberi dua poin untuk setiap kartu merah dan satu poin untuk setiap kartu biru. Skor awal 0. Jejak pada masukan merah,biru: setelah merah skor 1, setelah biru skor 2. Kode memperlihatkan cabang merah “tambah 1” dan biru “tambah 1”. Hanya satu konstanta pada salah satu cabang boleh diubah.

Perubahan yang memenuhi tujuan untuk semua urutan dua warna?

- **A.** hasil akhir selalu menjadi 3
- **B.** tambahan merah menjadi 2
- **C.** skor awal menjadi 1
- **D.** tambahan biru menjadi 2

**Kunci: B.** Cabang merah salah besar tambahan; cabang biru sudah sesuai.

## 72. Sulit — ID 91592

Fungsi seharusnya memberi dua poin untuk setiap kartu merah dan satu poin untuk setiap kartu biru. Skor awal 0. Jejak pada masukan merah,biru: setelah merah skor 1, setelah biru skor 2. Kode memperlihatkan cabang merah “tambah 1” dan biru “tambah 1”. Hanya satu konstanta pada salah satu cabang boleh diubah.

Harapan untuk merah,merah,biru setelah perbaikan?

- **A.** 6
- **B.** 5
- **C.** 3
- **D.** 4

**Kunci: B.** Dua merah memberi empat dan satu biru memberi satu.

## 73. Sulit — ID 91594

Fungsi seharusnya memberi dua poin untuk setiap kartu merah dan satu poin untuk setiap kartu biru. Skor awal 0. Jejak pada masukan merah,biru: setelah merah skor 1, setelah biru skor 2. Kode memperlihatkan cabang merah “tambah 1” dan biru “tambah 1”. Hanya satu konstanta pada salah satu cabang boleh diubah.

Mengapa mengisi skor awal 1 hanya menutupi contoh merah,biru?

- **A.** awal satu selalu dilarang pada semua tugas
- **B.** tambahan tetap tidak mengikuti banyak merah
- **C.** biru tidak lagi diproses
- **D.** semua data pasti berisi satu merah

**Kunci: B.** Nilai awal tetap tidak memperbaiki kontribusi tiap merah pada jumlah berbeda.

## 74. Sulit — ID 91596

Fungsi seharusnya memberi dua poin untuk setiap kartu merah dan satu poin untuk setiap kartu biru. Skor awal 0. Jejak pada masukan merah,biru: setelah merah skor 1, setelah biru skor 2. Kode memperlihatkan cabang merah “tambah 1” dan biru “tambah 1”. Hanya satu konstanta pada salah satu cabang boleh diubah.

Uji mana memeriksa cabang yang semula sudah benar?

- **A.** daftar satu kartu biru
- **B.** daftar merah saja
- **C.** mengganti latar layar
- **D.** daftar tanpa kartu saja

**Kunci: A.** Uji biru menjaga perilaku cabang biru setelah perbaikan.

## 75. Sulit — ID 91598

Fungsi seharusnya memberi dua poin untuk setiap kartu merah dan satu poin untuk setiap kartu biru. Skor awal 0. Jejak pada masukan merah,biru: setelah merah skor 1, setelah biru skor 2. Kode memperlihatkan cabang merah “tambah 1” dan biru “tambah 1”. Hanya satu konstanta pada salah satu cabang boleh diubah.

Catatan perubahan yang paling berguna?

- **A.** ubah harapan uji mengikuti hasil versi lama
- **B.** ubah nilai hasil untuk satu contoh menjadi tiga
- **C.** ubah skor awal agar contoh tertentu cocok
- **D.** ubah tambahan cabang merah 1→2, uji merah dan biru

**Kunci: D.** Catatan menjelaskan sebab perubahan serta cakupan pemeriksaan.

## 76. Sulit — ID 91600

Tujuan menggambar satu titik pada tiap petak 1,2,3. Versi P menghasilkan tiga titik semuanya di petak 1. Pemeriksaan otomatis hanya menghitung total titik. Versi Q hasil perbaikannya menaruh titik pada petak 1,2,3, tetapi juga satu titik tambahan di petak 4.

Mengapa P dapat dinyatakan lolos oleh pemeriksaan yang lemah?

- **A.** tujuan tak pernah meminta lokasi
- **B.** total benar, sebaran tidak diperiksa
- **C.** tiga titik pasti berarti tiga petak berbeda
- **D.** pemeriksaan juga menilai lokasi dengan benar

**Kunci: B.** Kriteria otomatis hanya menilai satu aspek tujuan.

## 77. Sulit — ID 91602

Tujuan menggambar satu titik pada tiap petak 1,2,3. Versi P menghasilkan tiga titik semuanya di petak 1. Pemeriksaan otomatis hanya menghitung total titik. Versi Q hasil perbaikannya menaruh titik pada petak 1,2,3, tetapi juga satu titik tambahan di petak 4.

Uji tambahan yang membongkar P?

- **A.** total titik saja sekali lagi
- **B.** jumlah titik pada setiap petak sasaran
- **C.** hanya urutan nama tiga petak
- **D.** hanya ada tidaknya satu titik pertama

**Kunci: B.** Sebaran tiga,nol,nol berbeda dari satu,satu,satu.

## 78. Sulit — ID 91604

Tujuan menggambar satu titik pada tiap petak 1,2,3. Versi P menghasilkan tiga titik semuanya di petak 1. Pemeriksaan otomatis hanya menghitung total titik. Versi Q hasil perbaikannya menaruh titik pada petak 1,2,3, tetapi juga satu titik tambahan di petak 4.

Mengapa Q tetap gagal spesifikasi?

- **A.** totalnya kurang dari tiga
- **B.** petak 1 kosong
- **C.** ada keluaran tambahan di petak 4
- **D.** petak 2 mempunyai dua titik

**Kunci: C.** Perbaikan sebaran belum memenuhi syarat hanya tiga titik pada lokasi sasaran.

## 79. Sulit — ID 91606

Tujuan menggambar satu titik pada tiap petak 1,2,3. Versi P menghasilkan tiga titik semuanya di petak 1. Pemeriksaan otomatis hanya menghitung total titik. Versi Q hasil perbaikannya menaruh titik pada petak 1,2,3, tetapi juga satu titik tambahan di petak 4.

Kriteria lengkap yang tepat?

- **A.** masing-masing petak 1–3 satu titik, tempat lain nol
- **B.** petak 1 punya titik apa pun lainnya
- **C.** total titik sedikitnya tiga
- **D.** tiap petak sasaran berisi sedikitnya satu tanpa batas tambahan

**Kunci: A.** Spesifikasi mencakup jumlah per lokasi dan ketiadaan keluaran tambahan.

## 80. Sulit — ID 91608

Tujuan menggambar satu titik pada tiap petak 1,2,3. Versi P menghasilkan tiga titik semuanya di petak 1. Pemeriksaan otomatis hanya menghitung total titik. Versi Q hasil perbaikannya menaruh titik pada petak 1,2,3, tetapi juga satu titik tambahan di petak 4.

Jika Q diterima dengan mengubah tujuan menjadi empat titik setelah melihat hasil, apa masalahnya?

- **A.** semua titik lama hilang
- **B.** uji regresi tak boleh dipakai
- **C.** tujuan digeser agar bug tampak lolos
- **D.** perbaikan kode sudah terbukti

**Kunci: C.** Kriteria perlu berasal dari kebutuhan, bukan diubah diam-diam mengikuti kegagalan.

## 81. Sulit — ID 91610

Versi 1 program menerima 0–5, tetapi salah pada 5. Versi 2 memperbaiki 5, namun kini salah pada 0. Versi 3 dirancang memenuhi seluruh rentang. Catatan setiap kasus memuat versi, masukan, harapan, aktual, dan status. Uji versi 1 tidak otomatis dihitung sebagai uji versi 3.

Set uji yang paling langsung menjaga dua bug yang pernah terjadi?

- **A.** 3 dan 4
- **B.** 2 dan 3
- **C.** 1 dan 2
- **D.** 0 dan 5

**Kunci: D.** Kedua nilai pernah menjadi pemicu bug pada versi berbeda.

## 82. Sulit — ID 91612

Versi 1 program menerima 0–5, tetapi salah pada 5. Versi 2 memperbaiki 5, namun kini salah pada 0. Versi 3 dirancang memenuhi seluruh rentang. Catatan setiap kasus memuat versi, masukan, harapan, aktual, dan status. Uji versi 1 tidak otomatis dihitung sebagai uji versi 3.

Status versi 2 jika 5 lolos tetapi 0 gagal?

- **A.** belum memenuhi seluruh tujuan
- **B.** pasti lebih baik pada semua nilai
- **C.** tidak boleh dicatat sebagai versi
- **D.** sepenuhnya benar karena bug pertama hilang

**Kunci: A.** Perbaikan satu kasus tidak menutupi regresi pada kasus lain.

## 83. Sulit — ID 91614

Versi 1 program menerima 0–5, tetapi salah pada 5. Versi 2 memperbaiki 5, namun kini salah pada 0. Versi 3 dirancang memenuhi seluruh rentang. Catatan setiap kasus memuat versi, masukan, harapan, aktual, dan status. Uji versi 1 tidak otomatis dihitung sebagai uji versi 3.

Mengapa hasil versi 1 pada 0 belum cukup membuktikan versi 3 pada 0?

- **A.** versi baru tidak boleh diuji
- **B.** angka nol selalu berubah makna
- **C.** semua catatan lama palsu
- **D.** kode yang diuji sudah berbeda

**Kunci: D.** Hasil pengujian terikat implementasi yang benar-benar dijalankan.

## 84. Sulit — ID 91616

Versi 1 program menerima 0–5, tetapi salah pada 5. Versi 2 memperbaiki 5, namun kini salah pada 0. Versi 3 dirancang memenuhi seluruh rentang. Catatan setiap kasus memuat versi, masukan, harapan, aktual, dan status. Uji versi 1 tidak otomatis dihitung sebagai uji versi 3.

Dokumentasi menyebut “versi 3 sudah diuji” padahal baru direncanakan. Revisi yang jujur?

- **A.** hapus nomor versi
- **B.** uji versi lama dianggap otomatis baru
- **C.** semua versi pasti lolos
- **D.** versi 3 dirancang, pengujian belum dijalankan

**Kunci: D.** Rencana pengujian berbeda dari bukti pelaksanaan.

## 85. Sulit — ID 91618

Versi 1 program menerima 0–5, tetapi salah pada 5. Versi 2 memperbaiki 5, namun kini salah pada 0. Versi 3 dirancang memenuhi seluruh rentang. Catatan setiap kasus memuat versi, masukan, harapan, aktual, dan status. Uji versi 1 tidak otomatis dihitung sebagai uji versi 3.

Catatan uji tak menyebut versi berisiko apa?

- **A.** program tak punya keluaran
- **B.** semua masukan menjadi nol
- **C.** semua tanggal harus sama
- **D.** hasil dikaitkan ke kode yang tidak pernah diuji

**Kunci: D.** Tanpa versi, hubungan bukti dan perubahan tidak jelas.

## 86. Sulit — ID 91620

Dua blok berbagi penghitung. Blok A menetapkan x menjadi 0 lalu menambah 1. Blok B menambah 2. Keduanya dijalankan sekali saat mulai, tetapi urutannya belum ditentukan. Sebelum mulai x=5. Untuk tugas akhir x harus 3 secara konsisten, bukan kadang 1.

Hasil jika A lalu B?

- **A.** 8
- **B.** 3
- **C.** 7
- **D.** 1

**Kunci: B.** A mengganti lima menjadi nol lalu satu; B menambah dua.

## 87. Sulit — ID 91622

Dua blok berbagi penghitung. Blok A menetapkan x menjadi 0 lalu menambah 1. Blok B menambah 2. Keduanya dijalankan sekali saat mulai, tetapi urutannya belum ditentukan. Sebelum mulai x=5. Untuk tugas akhir x harus 3 secara konsisten, bukan kadang 1.

Hasil jika B lalu A?

- **A.** 1
- **B.** 8
- **C.** 3
- **D.** 7

**Kunci: A.** B membuat tujuh, lalu A menghapusnya dengan penetapan nol dan penambahan satu.

## 88. Sulit — ID 91624

Dua blok berbagi penghitung. Blok A menetapkan x menjadi 0 lalu menambah 1. Blok B menambah 2. Keduanya dijalankan sekali saat mulai, tetapi urutannya belum ditentukan. Sebelum mulai x=5. Untuk tugas akhir x harus 3 secara konsisten, bukan kadang 1.

Mengapa laporan hanya “kadang hasil salah” belum cukup?

- **A.** urutan dan jejak pembaruan perlu ditelusuri
- **B.** tidak ada hasil yang dapat dicatat
- **C.** semua program harus acak
- **D.** nilai awal tak pernah berpengaruh

**Kunci: A.** Urutan menentukan apakah tambahan B terhapus oleh A.

## 89. Sulit — ID 91626

Dua blok berbagi penghitung. Blok A menetapkan x menjadi 0 lalu menambah 1. Blok B menambah 2. Keduanya dijalankan sekali saat mulai, tetapi urutannya belum ditentukan. Sebelum mulai x=5. Untuk tugas akhir x harus 3 secara konsisten, bukan kadang 1.

Perbaikan untuk tujuan x=3 yang konsisten?

- **A.** tetapkan x awal tiga tanpa mengubah kedua blok
- **B.** jalankan A selesai sebelum B
- **C.** anggap kedua urutan menghasilkan tiga
- **D.** jalankan B selesai sebelum A

**Kunci: B.** Ketergantungan urutan eksplisit menghasilkan tiga setiap pelaksanaan model.

## 90. Sulit — ID 91628

Dua blok berbagi penghitung. Blok A menetapkan x menjadi 0 lalu menambah 1. Blok B menambah 2. Keduanya dijalankan sekali saat mulai, tetapi urutannya belum ditentukan. Sebelum mulai x=5. Untuk tugas akhir x harus 3 secara konsisten, bukan kadang 1.

Uji yang hanya mencoba A lalu B melewatkan apa?

- **A.** jumlah kata pada komentar
- **B.** urutan B lalu A yang mungkin terjadi pada versi awal
- **C.** semua angka negatif
- **D.** perubahan bentuk tombol

**Kunci: B.** Cakupan penjadwalan perlu memuat urutan yang diizinkan sistem.

## 91. Sulit — ID 91630

Sebuah prosedur menerima daftar angka lalu mengembalikan angka terbesar. Jika daftar kosong, ia harus memberi “tidak ada data”. Versi salah langsung membaca anggota pertama tanpa memeriksa kekosongan. Uji [2], [2,5] berhasil. Tidak ada nilai acuan maksimum yang ditetapkan untuk daftar kosong.

Kasus tambahan yang langsung menyasar bug?

- **A.** daftar [3,6]
- **B.** daftar [3]
- **C.** daftar [4,6,8]
- **D.** daftar kosong

**Kunci: D.** Program mencoba membaca anggota yang tidak tersedia pada daftar kosong.

## 92. Sulit — ID 91632

Sebuah prosedur menerima daftar angka lalu mengembalikan angka terbesar. Jika daftar kosong, ia harus memberi “tidak ada data”. Versi salah langsung membaca anggota pertama tanpa memeriksa kekosongan. Uji [2], [2,5] berhasil. Tidak ada nilai acuan maksimum yang ditetapkan untuk daftar kosong.

Mengapa mengembalikan 0 untuk daftar kosong belum sesuai?

- **A.** nol tidak dapat ditampilkan
- **B.** tujuan meminta status tidak ada data
- **C.** semua daftar harus bernilai positif
- **D.** nol selalu lebih besar dari semua angka

**Kunci: B.** Status kekosongan bukan nilai terukur nol, kecuali spesifikasi menyatakan demikian.

## 93. Sulit — ID 91634

Sebuah prosedur menerima daftar angka lalu mengembalikan angka terbesar. Jika daftar kosong, ia harus memberi “tidak ada data”. Versi salah langsung membaca anggota pertama tanpa memeriksa kekosongan. Uji [2], [2,5] berhasil. Tidak ada nilai acuan maksimum yang ditetapkan untuk daftar kosong.

Perbaikan awal yang tepat?

- **A.** periksa kosong sebelum membaca anggota pertama
- **B.** anggap anggota pertama kosong bernilai nol
- **C.** hitung maksimum dahulu baru periksa kosong
- **D.** baca anggota kedua lebih dahulu

**Kunci: A.** Prasyarat keberadaan anggota harus diperiksa sebelum akses.

## 94. Sulit — ID 91636

Sebuah prosedur menerima daftar angka lalu mengembalikan angka terbesar. Jika daftar kosong, ia harus memberi “tidak ada data”. Versi salah langsung membaca anggota pertama tanpa memeriksa kekosongan. Uji [2], [2,5] berhasil. Tidak ada nilai acuan maksimum yang ditetapkan untuk daftar kosong.

Uji [7,7] berguna memeriksa apa?

- **A.** semua urutan yang mungkin
- **B.** penanganan nilai terbesar yang seri
- **C.** izin data pribadi
- **D.** daftar kosong

**Kunci: B.** Nilai sama perlu tetap menghasilkan maksimum tujuh, bukan kesalahan karena seri.

## 95. Sulit — ID 91638

Sebuah prosedur menerima daftar angka lalu mengembalikan angka terbesar. Jika daftar kosong, ia harus memberi “tidak ada data”. Versi salah langsung membaca anggota pertama tanpa memeriksa kekosongan. Uji [2], [2,5] berhasil. Tidak ada nilai acuan maksimum yang ditetapkan untuk daftar kosong.

Bila sesudah perbaikan [2,5] menghasilkan 2, apa yang harus dilakukan?

- **A.** catat regresi dan periksa pembandingan berikutnya
- **B.** anggap lolos karena kosong sudah tertangani
- **C.** ganti harapan menjadi 2
- **D.** hapus 5 dari data uji

**Kunci: A.** Kebutuhan maksimum pada daftar tak kosong tetap berlaku.

## 96. Sulit — ID 91640

Penguji ingin tahu pengaruh label tombol terhadap keberhasilan pengguna. Prototipe P bertuliskan “Buka daftar”, huruf besar, latar polos. Q bertuliskan “Lanjut”, huruf kecil, latar ramai. Tugas dan perangkat uji sama. P lebih sering berhasil, tetapi tiga unsur tampilan berbeda sekaligus.

Kesimpulan sebab yang didukung?

- **A.** latar pasti tidak berpengaruh
- **B.** label pasti satu-satunya sebab
- **C.** belum dapat memisahkan pengaruh label saja
- **D.** ukuran pasti tidak berpengaruh

**Kunci: C.** Perubahan gabungan tidak mengisolasi satu faktor.

## 97. Sulit — ID 91642

Penguji ingin tahu pengaruh label tombol terhadap keberhasilan pengguna. Prototipe P bertuliskan “Buka daftar”, huruf besar, latar polos. Q bertuliskan “Lanjut”, huruf kecil, latar ramai. Tugas dan perangkat uji sama. P lebih sering berhasil, tetapi tiga unsur tampilan berbeda sekaligus.

Pembanding untuk menguji label saja terhadap P?

- **A.** “Lanjut”, huruf kecil, latar ramai
- **B.** hapus tombol seluruhnya
- **C.** “Buka daftar”, huruf kecil, latar ramai
- **D.** “Lanjut”, huruf besar, latar polos

**Kunci: D.** Hanya teks label berubah; ukuran dan latar dipertahankan.

## 98. Sulit — ID 91644

Penguji ingin tahu pengaruh label tombol terhadap keberhasilan pengguna. Prototipe P bertuliskan “Buka daftar”, huruf besar, latar polos. Q bertuliskan “Lanjut”, huruf kecil, latar ramai. Tugas dan perangkat uji sama. P lebih sering berhasil, tetapi tiga unsur tampilan berbeda sekaligus.

Apa yang perlu dicatat selain berhasil/gagal?

- **A.** hanya versi tanpa tugas dan bantuan
- **B.** tugas, versi, kondisi, dan bantuan yang diberikan
- **C.** hanya hasil akhir tanpa versi
- **D.** hanya jumlah peserta tanpa kondisi

**Kunci: B.** Keadaan uji memengaruhi penafsiran hasil dan reproduksi.

## 99. Sulit — ID 91646

Penguji ingin tahu pengaruh label tombol terhadap keberhasilan pengguna. Prototipe P bertuliskan “Buka daftar”, huruf besar, latar polos. Q bertuliskan “Lanjut”, huruf kecil, latar ramai. Tugas dan perangkat uji sama. P lebih sering berhasil, tetapi tiga unsur tampilan berbeda sekaligus.

Jika pembuat memberi petunjuk pada Q tetapi tidak P, apa masalah tambahannya?

- **A.** bantuan tidak setara menjadi faktor lain
- **B.** hasil Q pasti selalu salah
- **C.** label tidak lagi ada
- **D.** semua pengujian otomatis lebih baik

**Kunci: A.** Perbandingan perlu memperhatikan perbedaan perlakuan, bukan hanya desain.

## 100. Sulit — ID 91648

Penguji ingin tahu pengaruh label tombol terhadap keberhasilan pengguna. Prototipe P bertuliskan “Buka daftar”, huruf besar, latar polos. Q bertuliskan “Lanjut”, huruf kecil, latar ramai. Tugas dan perangkat uji sama. P lebih sering berhasil, tetapi tiga unsur tampilan berbeda sekaligus.

Sesudah label baru dipilih, apa perlu dilakukan terhadap petunjuk tertulis?

- **A.** hapus seluruh dokumentasi
- **B.** selaraskan nama tombol dengan versi baru
- **C.** biarkan semua nama lama tanpa cek
- **D.** ganti tujuan aplikasi

**Kunci: B.** Dokumentasi yang tak sesuai dapat kembali menyesatkan pengguna.
