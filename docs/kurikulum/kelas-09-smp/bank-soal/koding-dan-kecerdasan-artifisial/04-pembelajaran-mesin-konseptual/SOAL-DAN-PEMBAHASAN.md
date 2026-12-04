# Pembelajaran mesin konseptual — kelas 9 SMP

Bacaan bersama ditampilkan sekali untuk pertanyaan di bawahnya. Di CSV dan aplikasi, setiap soal tetap menyertakan bacaan lengkap.

---

**Bacaan 1**

Tim membuat pengenal kartu berdasarkan contoh yang sudah diberi label. Setiap kartu memiliki panjang dalam satuan yang sama dan label K atau P dari petugas. Proses belajar memilih pola dari contoh; saat pemakaian, pola yang sudah dipilih menghasilkan perkiraan label untuk kartu baru. Kartu baru belum menjadi contoh belajar kecuali dimasukkan melalui proses pembaruan yang ditetapkan.

## 1. Mudah

Label pada contoh belajar berfungsi sebagai ...

- **A.** Urutan pengambilan foto saja
- **B.** Jumlah seluruh kartu
- **C.** Kategori acuan yang ingin diperkirakan
- **D.** Nama perangkat keras

**Kunci: C.** Label menyediakan kategori acuan, sedangkan ciri masukan menjelaskan sifat kartu yang dipakai untuk mempelajari hubungan.

## 2. Mudah

Panjang kartu merupakan ...

- **A.** Identitas pembuat program
- **B.** Hasil akhir yang selalu benar
- **C.** Banyak model yang tersedia
- **D.** Ciri masukan

**Kunci: D.** Panjang adalah informasi yang dipakai untuk memperkirakan kategori, bukan otomatis label atau ukuran kebenaran.

## 3. Mudah

Menghasilkan perkiraan dengan pola yang sudah dipilih merupakan tahap ...

- **A.** Pembaruan otomatis pada semua sistem
- **B.** Pemakaian model atau inferensi
- **C.** Pengukuran label ulang oleh petugas
- **D.** Penghapusan seluruh data

**Kunci: B.** Inferensi memakai model saat ini untuk masukan. Proses itu dibedakan dari pembentukan atau perubahan model.

## 4. Sedang

Tim menulis sendiri aturan “panjang minimal 7 berarti P” tanpa memilihnya dari contoh. Aturan itu ...

- **A.** Dapat menjadi program berbasis aturan, belum membuktikan proses belajar dari data
- **B.** Tidak dapat dijalankan komputer
- **C.** Pasti pembelajaran mesin karena memakai bilangan
- **D.** Selalu lebih tepat dari semua pola lain

**Kunci: A.** Keberadaan kondisi tidak dengan sendirinya membuktikan pembelajaran. Perlu diketahui bagaimana aturan diperoleh dan diperbarui.

## 5. Sedang

Model memberi P untuk kartu baru, sementara petugas kemudian memberi label K. Kejadian ini menunjukkan ...

- **A.** Model langsung belajar ulang tanpa langkah tambahan
- **B.** Semua contoh lama harus dihapus
- **C.** Label petugas pasti harus diubah menjadi P
- **D.** Perkiraan dapat berbeda dari acuan dan perlu ditinjau

**Kunci: D.** Keluaran adalah perkiraan, bukan jaminan benar. Perbedaan perlu ditelusuri sesuai mutu data dan proses pembaruan.

## 6. Sedang

Agar koreksi kartu baru dapat digunakan pada proses belajar berikutnya, tim perlu ...

- **A.** Mengganti nama berkas tanpa memeriksa isinya
- **B.** Membiarkan kategori berganti tanpa catatan
- **C.** Memeriksa koreksi dan memasukkannya melalui alur data yang jelas
- **D.** Menganggap model sudah berubah hanya karena koreksi ditampilkan

**Kunci: C.** Pembaruan membutuhkan pengelolaan contoh dan proses yang ditetapkan; tidak diasumsikan terjadi dari setiap pemakaian.

## 7. Sulit

Dua program memberikan label sama pada lima kartu. Mengapa belum cukup menyatakan keduanya belajar dengan cara sama?

- **A.** Semua program dengan label K dan P pasti pembelajaran mesin
- **B.** Keluaran terbatas tidak menjelaskan asal aturan atau perilaku pada masukan lain
- **C.** Label sama selalu membuktikan kode dan data identik
- **D.** Cara memperoleh pola tidak pernah memengaruhi tafsir

**Kunci: B.** Perilaku pada beberapa contoh berbeda dari proses pembentukannya. Bisa ada aturan manual atau model berbeda yang sementara memberi jawaban sama.

## 8. Sulit

Pengenal tampak tepat pada contoh yang dipakai belajar. Bukti yang masih diperlukan untuk menilai pemakaian baru ialah ...

- **A.** Hanya ukuran berkas model
- **B.** Hanya banyaknya syarat dalam aturan
- **C.** Tampilan ulang contoh belajar yang sama dengan nama baru
- **D.** Hasil pada contoh relevan yang tidak digunakan untuk memilih pola

**Kunci: D.** Tepat pada data yang telah dilihat belum menunjukkan kemampuan pada kasus baru; pemeriksaan perlu sesuai cakupan penggunaan yang dituju.

## 9. Sulit

Jika petugas label juga kadang keliru, mengapa perbedaan model dan label tidak langsung membuktikan model salah?

- **A.** Semua label menjadi tidak berguna
- **B.** Mutu acuan serta masukan perlu diperiksa sebelum menyimpulkan sumber kesalahan
- **C.** Model harus selalu dianggap lebih benar daripada petugas
- **D.** Kesamaan model dan label selalu membuktikan kebenaran dunia nyata

**Kunci: B.** Acuan merupakan bagian proses yang perlu dijaga kualitasnya. Perbedaan memberi alasan menyelidiki, bukan memilih pihak benar tanpa bukti.

## 10. Sulit

Pernyataan tentang pembelajaran mesin yang paling sesuai kasus ialah ...

- **A.** Model memahami semua makna kartu seperti manusia hanya dari labelnya
- **B.** Banyak contoh selalu menghilangkan seluruh kesalahan
- **C.** Pola dipilih dari data untuk membuat perkiraan dengan batas cakupan yang perlu diuji
- **D.** Setiap perkiraan baru otomatis mengubah model dalam semua rancangan

**Kunci: C.** Penjelasan membedakan proses belajar, pemakaian, dan keterbatasan bukti tanpa menganggap sistem memiliki jaminan atau perilaku pembaruan universal.

---

**Bacaan 2**

Sekolah merancang tiga sistem: A memperkirakan banyak buku yang akan dipinjam besok sebagai bilangan; B memperkirakan kategori “perlu perbaikan” atau “siap” untuk perangkat; C mengelompokkan catatan penggunaan yang mirip tanpa label kelompok awal. Pada latihan ini, regresi memperkirakan nilai numerik, klasifikasi kategori yang didefinisikan, dan pengelompokan mencari kelompok kemiripan.

## 11. Mudah

Sistem A merupakan contoh ...

- **A.** Regresi
- **B.** Klasifikasi kategori tetap
- **C.** Penyusunan abjad nama
- **D.** Pengelompokan tanpa label

**Kunci: A.** Sasaran A berupa jumlah numerik, sesuai definisi regresi yang diberikan pada stimulus.

## 12. Mudah

Sistem B merupakan contoh ...

- **A.** Regresi jumlah buku
- **B.** Pengelompokan tanpa kategori awal
- **C.** Pengurutan waktu saja
- **D.** Klasifikasi

**Kunci: D.** B memilih salah satu kategori sasaran yang sudah didefinisikan, bukan memperkirakan besaran numerik.

## 13. Mudah

Sistem C terutama mencari ...

- **A.** Jumlah buku besok yang pasti
- **B.** Kelompok catatan dengan kemiripan
- **C.** Label kerusakan yang telah diverifikasi
- **D.** Kategori acuan yang sudah diberikan pada semua baris

**Kunci: B.** Tidak ada label kelompok awal pada rancangan C; kelompok dibentuk menurut ciri dan definisi kemiripan.

## 14. Sedang

Model menghasilkan angka 2 sebagai kode kategori. Apakah itu otomatis regresi?

- **A.** Ya, semua angka keluaran pasti besaran numerik
- **B.** Ya, kode kategori tidak memiliki makna
- **C.** Tidak, karena regresi tidak pernah memakai bilangan
- **D.** Tidak, makna hasil dapat tetap kategori meskipun ditulis sebagai angka

**Kunci: D.** Bentuk representasi tidak sama dengan sasaran. Kode dua bisa menamai kategori, bukan menunjukkan ukuran dengan operasi yang bermakna.

## 15. Sedang

Sistem A menghasilkan 12,5 buku. Tindakan produk yang diperlukan bergantung pada ...

- **A.** Nama model yang paling pendek
- **B.** Cara hasil perkiraan akan dipakai dan aturan penyajian atau pembulatannya
- **C.** Kewajiban mengubah tugas menjadi klasifikasi
- **D.** Anggapan semua hasil desimal pasti bug

**Kunci: B.** Perkiraan numerik dapat berupa desimal; keputusan jumlah nyata memerlukan aturan penggunaan yang jelas tanpa menyebutnya jumlah buku fisik pecahan.

## 16. Sedang

Kelompok hasil C diberi nomor 1 dan 2. Nomor itu belum otomatis berarti ...

- **A.** Hasil pembagian menurut ciri
- **B.** Label untuk membedakan kelompok
- **C.** Dua pengenal kelompok
- **D.** Kelompok baik dan buruk

**Kunci: D.** Makna penilaian seperti baik atau buruk tidak terkandung dalam nomor kelompok tanpa dasar tambahan.

## 17. Sulit

Tim mengganti tugas B menjadi perkiraan biaya perbaikan. Apa yang berubah?

- **A.** Sasaran bergeser dari kategori ke nilai numerik
- **B.** Kebutuhan data tidak perlu ditinjau
- **C.** Semua label lama otomatis cukup menentukan biaya tepat
- **D.** Klasifikasi tetap sama hanya karena alatnya sama

**Kunci: A.** Objek yang sama dapat memiliki sasaran berbeda. Perubahan keluaran memerlukan peninjauan data dan cara mengukur keberhasilannya.

## 18. Sulit

C menghasilkan kelompok yang rapi. Mengapa itu belum membuktikan kelompoknya berguna bagi sekolah?

- **A.** Kemiripan yang dipakai belum tentu terkait tujuan keputusan yang diperlukan
- **B.** Kerapian tampilan membuktikan makna kelompok sudah benar
- **C.** Nomor kelompok otomatis menyatakan prioritas kebijakan
- **D.** Kelompok tanpa label selalu tidak dapat digunakan

**Kunci: A.** Kelompok matematis atau visual perlu ditafsirkan dalam konteks. Pola yang tampak jelas belum menjamin relevansi untuk setiap keputusan.

## 19. Sulit

Satu proyek memerlukan kategori perangkat dan perkiraan biaya. Rancangan yang sesuai ialah ...

- **A.** Anggap kategori yang sama selalu memiliki biaya identik
- **B.** Jelaskan kedua sasaran dan data acuannya, lalu nilai masing-masing hasil
- **C.** Pakai satu angka tanpa menjelaskan apakah kode atau biaya
- **D.** Hapus salah satu kebutuhan karena perangkatnya sama

**Kunci: B.** Dua sasaran dapat ditangani dalam rancangan yang jelas, tetapi makna hasil dan pembuktian kinerjanya tidak boleh dicampurkan.

## 20. Sulit

Mengapa istilah klasifikasi tidak dapat ditentukan dari warna grafik hasil saja?

- **A.** Grafik berwarna selalu pengelompokan
- **B.** Jenis tugas ditentukan makna sasaran dan proses, bukan dekorasi penyajian
- **C.** Grafik tanpa warna selalu regresi
- **D.** Warna menggantikan kebutuhan mengetahui label

**Kunci: B.** Visualisasi membantu komunikasi, tetapi definisi sasaran tetap diperlukan untuk memahami jenis masalah pembelajaran.

---

**Bacaan 3**

Contoh belajar satu ciri: panjang 1 dan 2 berlabel K; panjang 7 dan 8 berlabel P. Tim memilih salah satu aturan calon: “jika panjang minimal t, beri P; selain itu K”, dengan t hanya boleh 3, 5, atau 7. Biaya belajar dihitung sebagai banyak label yang salah pada empat contoh. Semua nilai adalah bilangan dalam satuan yang sama.


![Ilustrasi data](gambar/calon-ambang-belajar.png)



## 21. Mudah

Banyak contoh belajar ialah ...

- **A.** 4
- **B.** 3
- **C.** 8
- **D.** 2

**Kunci: A.** Ada empat pasangan panjang-label, meskipun hanya dua nama kategori.

## 22. Mudah

Nilai t merupakan ...

- **A.** Label setiap kartu
- **B.** Jumlah contoh yang pasti salah
- **C.** Parameter ambang aturan
- **D.** Nama alat pengukur

**Kunci: C.** t menentukan batas keputusan calon model, bukan jumlah kelas atau hasil pemeriksaan.

## 23. Mudah

Menurut t=5, panjang 6 diperkirakan ...

- **A.** Selalu label salah
- **B.** P
- **C.** K
- **D.** Tidak memiliki keluaran

**Kunci: B.** Enam minimal lima sehingga aturan memberi P, tanpa menyatakan apakah acuan dunia nyata kartu itu memang P.

## 24. Sedang

Calon yang tidak salah pada empat contoh belajar ialah ...

- **A.** Hanya t=7
- **B.** Ketiganya: t=3,5,7
- **C.** Hanya t=3
- **D.** Hanya t=5

**Kunci: B.** Semua ambang berada di atas dua dan tidak melebihi tujuh, sehingga memisahkan empat contoh dengan benar.

## 25. Sedang

Untuk panjang 4, hasil t=3 dan t=7 berturut-turut ialah ...

- **A.** P lalu K
- **B.** K lalu P
- **C.** K lalu K
- **D.** P lalu P

**Kunci: A.** Empat mencapai ambang tiga tetapi belum mencapai tujuh; calon yang sama baik pada data belajar dapat berbeda pada masukan baru.

## 26. Sedang

Untuk panjang 7, ketiga calon memberi ...

- **A.** P
- **B.** Tiga keluaran yang tidak dapat dihitung
- **C.** Dua K dan satu P
- **D.** K

**Kunci: A.** Tujuh minimal tiga, lima, maupun tujuh, sehingga seluruh aturan menghasilkan P.

## 27. Sulit

Mengapa data belajar ini belum menentukan satu ambang terbaik yang unik?

- **A.** Semua calon memiliki biaya belajar sama nol tetapi berbeda pada bagian rentang yang belum dicontohkan
- **B.** Nilai tengah lima pasti terbukti benar di semua tempat
- **C.** Empat contoh tidak dapat dipakai menghitung kesalahan
- **D.** Ambang selalu harus tepat sama dengan satu nilai contoh

**Kunci: A.** Data menyisakan beberapa aturan yang sama-sama cocok. Pemilihan tambahan perlu dasar yang dijelaskan, bukan klaim bahwa kecocokan sudah menentukan satu kebenaran.

## 28. Sulit

Contoh terverifikasi baru panjang 4 berlabel P ditambahkan. Calon yang kini tetap tanpa salah ialah ...

- **A.** Ketiganya
- **B.** t=5 saja
- **C.** t=7 saja
- **D.** t=3 saja

**Kunci: D.** Pada panjang empat, hanya ambang tiga menghasilkan P. Dua calon lainnya memberi K sehingga masing-masing memiliki satu kesalahan baru.

## 29. Sulit

Jika contoh baru panjang 6 justru berlabel K, sementara empat contoh awal tetap, calon yang tanpa salah ialah ...

- **A.** t=3 saja
- **B.** Tidak ada calon
- **C.** t=5 saja
- **D.** t=7 saja

**Kunci: D.** Panjang enam berada di bawah ambang tujuh tetapi melewati tiga dan lima. Jadi hanya t tujuh mempertahankan label K pada contoh tambahan itu.

## 30. Sulit

Panjang 4 diberi P dan panjang 6 diberi K sekaligus, bersama empat contoh awal. Apa kesimpulannya untuk himpunan calon?

- **A.** Tidak ada calon yang cocok pada semua contoh
- **B.** t=5 cocok sempurna
- **C.** t=3 cocok sempurna
- **D.** t=7 cocok sempurna

**Kunci: A.** Ambang tiga menerima empat dan enam sebagai P; ambang tujuh menolak keduanya; lima salah pada kedua contoh baru. Himpunan calon tidak memuat solusi tanpa kesalahan.

---

**Bacaan 4**

Simulasi perkiraan memakai satu ciri x. Tiga contoh belajar adalah (1,3),(2,5),(3,7), dengan angka kedua sebagai nilai acuan y. Calon A memakai y=2x+1; B memakai y=3x; C memakai y=x+2. Kesalahan mutlak satu contoh ialah selisih besar antara perkiraan dan acuan tanpa tanda negatif. Biaya calon adalah jumlah kesalahan mutlak ketiga contoh.

## 31. Mudah

Nilai acuan ketika x=2 ialah ...

- **A.** 2
- **B.** 3
- **C.** 5
- **D.** 7

**Kunci: C.** Pasangan kedua menyatakan x dua dan y lima; posisi dalam pasangan harus dibedakan.

## 32. Mudah

Keluaran ketiga calon berupa ...

- **A.** Perkiraan nilai numerik y
- **B.** Kode warna perangkat
- **C.** Nama kelompok yang tidak berurutan
- **D.** Daftar seluruh contoh tanpa proses

**Kunci: A.** Rumus menghasilkan besaran numerik yang dibandingkan dengan nilai acuan, sesuai tugas perkiraan numerik.

## 33. Mudah

Perkiraan A untuk x=3 ialah ...

- **A.** 7
- **B.** 5
- **C.** 9
- **D.** 6

**Kunci: A.** Dua kali tiga ditambah satu menghasilkan tujuh.

## 34. Sedang

Perkiraan B untuk x=2 ialah ...

- **A.** 6
- **B.** 4
- **C.** 5
- **D.** 3

**Kunci: A.** Calon B menggunakan tiga kali x, sehingga pada dua hasilnya enam.

## 35. Sedang

Kesalahan mutlak B pada x=2 ialah ...

- **A.** 1
- **B.** 6
- **C.** 5
- **D.** −1

**Kunci: A.** Perkiraan enam berbeda satu dari acuan lima. Kesalahan mutlak dinyatakan tanpa tanda negatif.

## 36. Sedang

Calon yang cocok tepat pada ketiga contoh ialah ...

- **A.** Ketiganya
- **B.** A
- **C.** B
- **D.** C

**Kunci: B.** A menghasilkan tiga, lima, tujuh; B dan C tidak cocok pada seluruh tiga pasangan.

## 37. Sulit

Biaya B pada ketiga contoh ialah ...

- **A.** 6
- **B.** 1
- **C.** 3
- **D.** 0

**Kunci: C.** B memperkirakan tiga,enam,sembilan dengan kesalahan nol,satu,dua. Jumlahnya tiga.

## 38. Sulit

Biaya C pada ketiga contoh ialah ...

- **A.** 0
- **B.** 3
- **C.** 1
- **D.** 2

**Kunci: B.** C menghasilkan tiga,empat,lima, dengan kesalahan nol,satu,dua. Jumlah biaya sama dengan B meskipun arah penyimpangannya berbeda.

## 39. Sulit

A dipakai memperkirakan x=10. Pernyataan yang tepat ialah ...

- **A.** Rumus memberi 21 sehingga acuan nyata pasti 21
- **B.** Rumus tidak dapat dihitung karena x lebih besar dari tiga
- **C.** Rumus selalu harus berubah menjadi B pada x besar
- **D.** Rumus memberi 21, tetapi ketepatan di luar rentang contoh belum terbukti

**Kunci: D.** Menghitung keluaran berbeda dari membuktikan ketepatan pada kondisi baru. Rentang belajar hanya satu sampai tiga pada contoh ini.

## 40. Sulit

B dan C memiliki biaya sama. Apa yang belum dapat disimpulkan?

- **A.** Keduanya memberi perkiraan yang sama pada setiap masukan
- **B.** Keduanya cocok pada pasangan pertama
- **C.** Keduanya berbiaya tiga pada data ini
- **D.** Keduanya memiliki contoh yang meleset

**Kunci: A.** Jumlah kesalahan yang sama tidak berarti pola prediksi identik; pada x dua B memberi enam dan C empat.

---

**Bacaan 5**

Simulasi pengenal memakai contoh panjang berlabel: A0=(0,K), A2=(2,K), B5=(5,P), B9=(9,P), A12=(12,K). Untuk kartu baru q, jarak adalah selisih mutlak panjang. Model satu tetangga mengambil label contoh terdekat. Jika jarak sama, pilih kode alfabetis terkecil. Model tiga tetangga memilih tiga terdekat lalu mengambil label mayoritas; aturan seri urutan jarak tetap sama.

## 41. Mudah

Jarak q=6 dari contoh panjang 5 ialah ...

- **A.** 11
- **B.** 6
- **C.** 1
- **D.** 5

**Kunci: C.** Selisih mutlak enam dan lima adalah satu, bukan jumlah kedua nilai.

## 42. Mudah

Label contoh panjang 12 ialah ...

- **A.** 12
- **B.** K
- **C.** P
- **D.** A0

**Kunci: B.** Contoh A12 didefinisikan sebagai panjang dua belas dengan kategori K; angka panjang bukan labelnya.

## 43. Mudah

Tiga tetangga berarti ...

- **A.** Tiga label baru yang dibuat acak
- **B.** Semua contoh dengan angka terbesar
- **C.** Tiga kali menyalin contoh pertama
- **D.** Tiga contoh terdekat menurut jarak yang didefinisikan

**Kunci: D.** Pemilihan didasarkan kemiripan yang dioperasionalkan sebagai jarak, kemudian label diputuskan dengan aturan mayoritas.

## 44. Sedang

Perkiraan satu tetangga untuk q=6 ialah ...

- **A.** Tidak ada karena enam belum pernah muncul
- **B.** Selalu label A0
- **C.** P
- **D.** K

**Kunci: C.** Contoh panjang lima paling dekat dengan selisih satu, sehingga labelnya P dipakai.

## 45. Sedang

Tiga contoh terdekat untuk q=6 berurutan ialah ...

- **A.** B5, B9, A2
- **B.** B5, A2, B9
- **C.** A12, B9, B5
- **D.** A2, A0, B5

**Kunci: A.** Jaraknya satu ke B5, tiga ke B9, empat ke A2; contoh lain lebih jauh.

## 46. Sedang

Perkiraan tiga tetangga untuk q=6 ialah ...

- **A.** Tiga kategori sekaligus
- **B.** K
- **C.** Tidak ada mayoritas
- **D.** P

**Kunci: D.** Dua dari tiga contoh terdekat berlabel P, satu K, sehingga mayoritas P.

## 47. Sulit

Untuk q=11, perkiraan satu tetangga dan tiga tetangga berturut-turut ialah ...

- **A.** K lalu K
- **B.** K lalu P
- **C.** P lalu P
- **D.** P lalu K

**Kunci: B.** Tetangga terdekat A12 berjarak satu memberi K. Tiga terdekat A12,B9,B5 memiliki dua P sehingga model tiga tetangga memberi P.

## 48. Sulit

Apa yang diperlihatkan perbedaan pada q=11?

- **A.** Model tiga tetangga selalu benar pada semua kasus
- **B.** Model satu tetangga tidak memakai data
- **C.** Salah satu aturan pasti dihitung keliru
- **D.** Pilihan banyak tetangga dapat mengubah keputusan pada data yang sama

**Kunci: D.** Dua rancangan memakai aturan keputusan berbeda. Perbedaan keluaran tidak menentukan mana tepat tanpa acuan atau pemeriksaan yang sesuai.

## 49. Sulit

Untuk q=7, B5 dan B9 sama-sama berjarak dua. Pada model satu tetangga, contoh terpilih ialah ...

- **A.** A12
- **B.** B9
- **C.** A2
- **D.** B5

**Kunci: D.** Jarak seri dipecahkan menurut kode alfabetis; B5 mendahului B9. Keduanya kebetulan berlabel P, tetapi aturan memilih contoh tetap jelas.

## 50. Sulit

Jika panjang q ditulis dalam sentimeter tetapi contoh dalam meter tanpa konversi, masalahnya ialah ...

- **A.** Seluruh jarak tetap sama karena kedua satuan berupa panjang
- **B.** Jarak angka tidak lagi mewakili perbandingan besaran yang sepadan
- **C.** Jumlah tetangga otomatis menjadi lima
- **D.** Semua contoh otomatis berubah menjadi K

**Kunci: B.** Metode kemiripan memerlukan satuan yang selaras. Kesamaan jenis besaran tidak mengizinkan angka bersatuan berbeda langsung dikurangkan.

---

**Bacaan 6**

Simulasi pengelompokan memiliki data satu dimensi [1,2,8,9]. Dua pusat awal L=2 dan R=8. Setiap nilai masuk pusat terdekat berdasarkan selisih mutlak; jika seri pilih L. Setelah pembagian, pusat baru adalah rata-rata anggota kelompok. Tidak ada label “baik” atau “buruk” sebelumnya. Semua kelompok pada putaran yang dibahas memiliki anggota.

## 51. Mudah

Banyak pusat awal ialah ...

- **A.** 4
- **B.** 2
- **C.** 8
- **D.** 1

**Kunci: B.** Simulasi menetapkan pusat L dan R, dua perwakilan kelompok awal.

## 52. Mudah

Nilai 1 mula-mula masuk ...

- **A.** Keduanya
- **B.** L
- **C.** R
- **D.** Tidak ada kelompok

**Kunci: B.** Jarak satu ke L dua adalah satu, sedangkan ke R delapan tujuh; L lebih dekat.

## 53. Mudah

Nomor atau nama kelompok pada simulasi ini ...

- **A.** Membedakan kelompok tanpa otomatis memberi nilai moral
- **B.** Pasti menunjukkan label benar yang sudah tersedia
- **C.** Selalu berarti peringkat prestasi
- **D.** Menentukan harga tiap data

**Kunci: A.** L dan R adalah pengenal kelompok; makna seperti baik atau buruk memerlukan dasar lain yang tidak diberikan.

## 54. Sedang

Anggota R setelah pembagian pertama ialah ...

- **A.** 1 dan 2
- **B.** 8 dan 9
- **C.** 1 dan 9
- **D.** 2 dan 8

**Kunci: B.** Delapan serta sembilan lebih dekat ke pusat delapan daripada ke pusat dua.

## 55. Sedang

Pusat L yang baru ialah ...

- **A.** 1
- **B.** 3
- **C.** 1,5
- **D.** 2

**Kunci: C.** Anggota L satu dan dua memberi rata-rata satu koma lima.

## 56. Sedang

Pusat R yang baru ialah ...

- **A.** 9
- **B.** 17
- **C.** 8
- **D.** 8,5

**Kunci: D.** Anggota R delapan dan sembilan dirata-ratakan menjadi delapan koma lima.

## 57. Sulit

Dengan pusat baru, nilai tambahan 5 masuk ...

- **A.** Keduanya tanpa aturan
- **B.** Tidak bisa dihitung meskipun jarak diketahui
- **C.** L karena jarak seri dan aturan memilih L
- **D.** R karena lima selalu masuk kelompok terbesar

**Kunci: C.** Jarak lima ke satu koma lima dan delapan koma lima sama tiga koma lima; aturan seri menetapkan L.

## 58. Sulit

Mengapa hasil kelompok dapat berubah jika pusat awal diganti?

- **A.** Pusat awal hanya dekorasi yang tidak digunakan
- **B.** Pembagian ditentukan jarak terhadap pusat yang dipakai, sehingga awal merupakan bagian proses
- **C.** Data tanpa label tidak dapat dibandingkan jaraknya
- **D.** Setiap pengelompokan selalu menghasilkan kelompok identik

**Kunci: B.** Proses yang didefinisikan bergantung pada pusat. Perubahan awal dapat mengubah anggota dan pembaruan berikutnya; tidak diklaim selalu berubah pada setiap kasus.

## 59. Sulit

Jika satu kelompok tidak memiliki anggota pada rancangan yang lebih luas, apa yang harus ditambahkan?

- **A.** Hapus seluruh data tanpa penjelasan
- **B.** Kelompok kosong pasti berarti semua data salah label
- **C.** Aturan menangani pusat kelompok kosong sebelum menghitung rata-ratanya
- **D.** Pembagian nol dianggap otomatis sama dengan pusat nol

**Kunci: C.** Rata-rata membutuhkan anggota. Kasus yang tidak muncul pada contoh tetap memerlukan definisi bila rancangan diperluas agar perilakunya jelas.

## 60. Sulit

Tim menyebut L sebagai “perlu bantuan” hanya karena anggotanya bernilai rendah. Mengapa perlu pemeriksaan tambahan?

- **A.** Makna nilai dan tujuan penggunaan harus mendukung tafsir itu, bukan sekadar posisi kelompok
- **B.** Semua kelompok numerik boleh langsung dipakai untuk keputusan apa pun
- **C.** Nama kelompok otomatis menjadi label acuan
- **D.** Pusat lebih kecil selalu membuktikan kebutuhan manusia yang sama

**Kunci: A.** Pengelompokan menunjukkan kemiripan menurut ciri, bukan secara otomatis kategori keputusan yang sah untuk semua konteks.

---

**Bacaan 7**

Tim membandingkan dua cara memperkirakan label benda. Cara H menyimpan semua pasangan ciri-label yang pernah dilihat dan mengembalikan label itu bila persis sama; untuk ciri baru ia selalu memberi K. Cara P memakai pola umum dari contoh. Dalam uji belajar keduanya tepat 20 dari 20. Pada 10 contoh baru yang relevan dan terpisah, H tepat 4 dan P tepat 8. Angka ini hanya hasil uji yang disebut.

## 61. Mudah

Ketepatan kedua cara pada contoh belajar ialah ...

- **A.** 8 dari 10
- **B.** 4 dari 10
- **C.** 10 dari 20
- **D.** 20 dari 20

**Kunci: D.** Stimulus menyatakan keduanya tepat pada dua puluh contoh yang sudah digunakan untuk belajar.

## 62. Mudah

Cara yang memberi K untuk ciri baru tanpa aturan lain ialah ...

- **A.** Keduanya selalu
- **B.** Tidak ada
- **C.** H
- **D.** P

**Kunci: C.** Perilaku bawaan H untuk ciri yang belum pernah dilihat didefinisikan sebagai K.

## 63. Mudah

Banyak contoh baru pada uji ialah ...

- **A.** 8
- **B.** 10
- **C.** 20
- **D.** 4

**Kunci: B.** Sepuluh adalah jumlah kesempatan evaluasi baru, sedangkan empat dan delapan merupakan banyak yang tepat.

## 64. Sedang

Proporsi tepat H pada contoh baru ialah ...

- **A.** 20 persen
- **B.** 80 persen
- **C.** 4 persen
- **D.** 40 persen

**Kunci: D.** Empat dibagi sepuluh menghasilkan empat puluh persen pada uji ini.

## 65. Sedang

Proporsi tepat P pada contoh baru ialah ...

- **A.** 8 persen
- **B.** 80 persen
- **C.** 100 persen
- **D.** 40 persen

**Kunci: B.** Delapan dari sepuluh setara delapan puluh persen, berbeda dari hasil belajar yang seratus persen.

## 66. Sedang

Pada uji baru yang tersedia, cara yang lebih banyak tepat ialah ...

- **A.** H
- **B.** P
- **C.** Tidak dapat dibandingkan karena jumlah uji sama
- **D.** Keduanya sama

**Kunci: B.** P tepat delapan dibanding H empat dari sepuluh kesempatan yang sama; klaim dibatasi pada uji tersebut.

## 67. Sulit

Apa kelemahan memilih H hanya karena ia sempurna pada data belajar?

- **A.** P selalu pasti lebih tepat pada semua lingkungan
- **B.** Semua data belajar harus diabaikan
- **C.** Kesempurnaan pada contoh yang diingat belum menunjukkan kemampuan pada contoh baru
- **D.** H tidak pernah menyimpan satu pun label

**Kunci: C.** Perbedaan uji baru menunjukkan perlunya menilai generalisasi, bukan hanya kecocokan pada yang telah dipakai membentuk model.

## 68. Sulit

Mengapa hasil P 80 persen belum boleh dijadikan jaminan untuk seluruh benda?

- **A.** Setiap uji terpisah selalu tidak sah
- **B.** Persen delapan puluh tidak dapat dihitung
- **C.** Ukuran serta cakupan sepuluh contoh membatasi kesimpulan
- **D.** P pasti salah pada semua contoh di luar sepuluh

**Kunci: C.** Hasil relevan memberi bukti terbatas. Kinerja pada variasi lain perlu diuji sesuai tujuan penggunaan, bukan diasumsikan universal.

## 69. Sulit

Tim memperbaiki P berkali-kali berdasarkan sepuluh contoh baru yang sama. Peran kumpulan itu berubah menjadi ...

- **A.** Data yang otomatis tidak memiliki label
- **B.** Jaminan ketepatan seratus persen pada semua tempat
- **C.** Bukti akhir yang tetap tidak terpengaruh semua penyetelan
- **D.** Bahan pemilihan atau penyetelan, sehingga evaluasi akhir perlu data terpisah yang sesuai

**Kunci: D.** Penggunaan berulang untuk memilih perbaikan dapat membuat rancangan menyesuaikan kumpulan tersebut. Perlu menjaga pemisahan peran evaluasi akhir.

## 70. Sulit

Apakah menghafal selalu salah untuk seluruh kebutuhan program?

- **A.** Ya, semua penyimpanan pasangan selalu dilarang
- **B.** Tidak, sehingga semua sistem hafalan pasti memahami ciri baru
- **C.** Tidak; kesesuaiannya bergantung tujuan, tetapi klaim pada ciri baru perlu bukti yang relevan
- **D.** Ya, karena ketepatan data belajar tidak pernah memiliki arti

**Kunci: C.** Penyimpanan bisa memenuhi tugas pencarian tepat tertentu. Masalah muncul ketika keberhasilan itu disamakan dengan kemampuan umum yang belum diuji.

---

**Bacaan 8**

Sistem pengenal menghasilkan skor bilangan bulat 0–100. Kebijakan latihan: skor di bawah 40 memberi K; skor minimal 60 memberi P; skor 40 sampai 59 dikirim untuk tinjauan petugas. Skor tidak dinyatakan sebagai peluang terkalibrasi bahwa keluaran benar. Model dan kebijakan keputusan dicatat terpisah.

## 71. Mudah

Skor 30 menghasilkan ...

- **A.** P
- **B.** Tinjauan
- **C.** Tidak ada aturan
- **D.** K

**Kunci: D.** Tiga puluh di bawah empat puluh sehingga kebijakan memberi K.

## 72. Mudah

Skor 60 menghasilkan ...

- **A.** K
- **B.** Tinjauan
- **C.** P
- **D.** Selalu gagal

**Kunci: C.** Batas minimal enam puluh termasuk enam puluh, sehingga kategori P dipilih.

## 73. Mudah

Skor 50 menghasilkan ...

- **A.** Nilai acuan pasti 50
- **B.** K
- **C.** Tinjauan
- **D.** P

**Kunci: C.** Lima puluh berada di rentang empat puluh sampai lima puluh sembilan yang memerlukan tinjauan.

## 74. Sedang

Skor tepat 40 diperlakukan sebagai ...

- **A.** Tinjauan
- **B.** Kesalahan input
- **C.** K
- **D.** P

**Kunci: A.** K hanya untuk di bawah empat puluh. Nilai empat puluh sudah masuk rentang tinjauan.

## 75. Sedang

Pada skor [20,39,40,59,60,90], banyak yang ditinjau ialah ...

- **A.** 3
- **B.** 1
- **C.** 4
- **D.** 2

**Kunci: D.** Hanya empat puluh dan lima puluh sembilan berada pada rentang tinjauan; dua rendah K dan dua tinggi P.

## 76. Sedang

Mengapa skor 90 tidak boleh langsung disebut peluang benar 90 persen?

- **A.** Makna peluang terkalibrasi belum diberikan atau dibuktikan
- **B.** Angka skor tidak dapat dipakai kebijakan apa pun
- **C.** Skor besar selalu berarti keluaran salah
- **D.** Semua skor 0–100 selalu persen kebenaran

**Kunci: A.** Rentang numerik saja tidak menetapkan makna statistik. Kebijakan dapat memakai skor tanpa menganggapnya jaminan persentase benar.

## 77. Sulit

Jika batas P dinaikkan dari 60 menjadi 70 sementara K tetap di bawah 40, skor yang berubah dari P ke tinjauan ialah ...

- **A.** 0 sampai 39
- **B.** 70 sampai 100
- **C.** 60 sampai 69
- **D.** 40 sampai 59

**Kunci: C.** Rentang enam puluh hingga enam puluh sembilan semula P, tetapi tidak lagi memenuhi batas baru dan kini masuk tinjauan yang diperluas.

## 78. Sulit

Perubahan batas kebijakan tanpa mengubah model berarti ...

- **A.** Skor model dapat tetap sama meski keputusan akhir beberapa contoh berubah
- **B.** Semua skor otomatis bertambah sepuluh
- **C.** Seluruh parameter model pasti sudah dilatih ulang
- **D.** Label acuan lama harus diganti mengikuti keputusan

**Kunci: A.** Lapisan keputusan memakai skor sebagai masukan. Mengubah batas tidak dengan sendirinya mengubah cara model menghasilkan skor.

## 79. Sulit

Mengapa mengirim kasus ragu untuk tinjauan belum menjamin keputusan akhir benar?

- **A.** Semua petugas pasti selalu keliru
- **B.** Tinjauan tetap memerlukan informasi, prosedur, dan mutu pemeriksaan
- **C.** Kebijakan angka tidak dapat dipakai bersama petugas
- **D.** Kasus ditinjau otomatis menjadi label P

**Kunci: B.** Pelibatan petugas adalah mekanisme proses, bukan jaminan tanpa batas. Mutu langkah lanjutan juga perlu dinilai.

## 80. Sulit

Pemilihan rentang tinjauan perlu mempertimbangkan ...

- **A.** Hanya skor terbesar pada satu contoh
- **B.** Keinginan agar grafik selalu seratus persen
- **C.** Hanya membuat jumlah kategori sama banyak
- **D.** Tujuan, konsekuensi kesalahan, kapasitas petugas, dan bukti kinerja

**Kunci: D.** Kebijakan merupakan keputusan penggunaan yang perlu didukung konteks serta bukti, bukan semata bentuk distribusi skor.

---

**Bacaan 9**

Contoh kartu belajar: semua lingkaran berlatar biru diberi label A dan semua persegi berlatar merah diberi label B. Belum ada lingkaran berlatar merah atau persegi berlatar biru. Tujuan sistem sesungguhnya membedakan bentuk lingkaran dari persegi, terlepas dari latar. Dua calon memakai bentuk saja atau warna latar saja; keduanya tepat pada contoh yang tersedia.

## 81. Mudah

Ciri yang sesuai sasaran sesungguhnya ialah ...

- **A.** Warna latar saja
- **B.** Nama berkas
- **C.** Nomor kamera saja
- **D.** Bentuk kartu

**Kunci: D.** Tujuan membedakan lingkaran dan persegi tidak ditentukan oleh warna latarnya.

## 82. Mudah

Kombinasi yang belum dicontohkan ialah ...

- **A.** Lingkaran berlatar merah
- **B.** Persegi berlatar merah
- **C.** Seluruh kartu yang memiliki bentuk
- **D.** Lingkaran berlatar biru

**Kunci: A.** Dua kombinasi baru belum ada; di antara opsi yang disebut hanya lingkaran merah merupakan salah satunya.

## 83. Mudah

Mengapa kedua calon tepat pada data awal?

- **A.** Latar otomatis menentukan bentuk fisik
- **B.** Bentuk dan warna latar selalu berpasangan dengan label yang sama pada contoh itu
- **C.** Kedua ciri pasti memiliki makna sama di semua tempat
- **D.** Tidak ada data yang memiliki label

**Kunci: B.** Keterkaitan pada sampel membuat aturan berbeda dapat tampak sama tepat meskipun sasaran penggunaannya berbeda.

## 84. Sedang

Uji yang langsung membedakan dua calon ialah ...

- **A.** Lingkaran berlatar merah dengan label bentuk terverifikasi
- **B.** Nama berkas baru untuk gambar lama
- **C.** Salinan lingkaran biru yang sama
- **D.** Persegi merah lain tanpa variasi latar

**Kunci: A.** Bentuk lingkaran memberi A menurut tujuan, sedangkan calon berbasis merah akan cenderung B sesuai aturan awalnya; contoh memisahkan petunjuk yang semula beriringan.

## 85. Sedang

Menambah banyak contoh dengan pasangan bentuk-latar lama saja ...

- **A.** Mengubah sasaran menjadi warna tanpa keputusan
- **B.** Belum mengisi kombinasi yang hilang
- **C.** Menjamin semua latar baru tercakup
- **D.** Pasti memisahkan kedua aturan

**Kunci: B.** Ukuran bertambah tidak otomatis menciptakan variasi yang diperlukan untuk membedakan hipotesis.

## 86. Sedang

Jika calon warna memberi B pada lingkaran merah, terhadap tujuan bentuk hasilnya ...

- **A.** Sesuai karena latar merah lebih penting secara otomatis
- **B.** Tidak dapat ditentukan meskipun bentuk dan tujuan jelas
- **C.** Harus mengubah bentuk kartu menjadi persegi
- **D.** Tidak sesuai label A yang dibutuhkan

**Kunci: D.** Sasaran dinyatakan bentuk, sehingga lingkaran tetap A walaupun warna latarnya berbeda dari contoh awal.

## 87. Sulit

Apa yang dapat disimpulkan dari dua calon yang sama-sama cocok pada data awal?

- **A.** Warna sudah terbukti menyebabkan bentuk
- **B.** Kedua ciri pasti dapat dipertukarkan di semua kondisi
- **C.** Tidak ada cara merancang pemeriksaan lanjutan
- **D.** Kecocokan belajar belum mengidentifikasi ciri yang benar-benar sesuai tujuan

**Kunci: D.** Beberapa pola dapat menjelaskan sampel yang sama. Variasi relevan dan acuan sasaran diperlukan untuk menilai generalisasi.

## 88. Sulit

Setelah satu lingkaran merah berhasil, mengapa persegi biru masih layak diuji?

- **A.** Persegi tidak termasuk tujuan sistem
- **B.** Kombinasi lain yang hilang menguji apakah ketergantungan pada latar benar-benar berkurang
- **C.** Satu contoh baru otomatis membuktikan seluruh kombinasi
- **D.** Semua contoh dengan warna biru pasti A

**Kunci: B.** Satu keberhasilan tidak menjamin pola untuk kombinasi lain. Uji diarahkan pada variasi yang belum tercakup.

## 89. Sulit

Tim menghapus kolom latar dari tabel tetapi foto masih memuat latar. Mengapa petunjuk latar belum tentu hilang?

- **A.** Informasi warna tetap dapat berada pada masukan gambar
- **B.** Hapus tabel membuat model pasti tidak dapat membaca gambar
- **C.** Nama kolom selalu menentukan seluruh informasi piksel
- **D.** Semua foto tanpa kolom latar otomatis hanya berisi bentuk

**Kunci: A.** Menghilangkan satu metadata tidak sama dengan menghapus ciri pada representasi lain yang tetap dipakai sistem.

## 90. Sulit

Perbaikan data yang lebih relevan ialah ...

- **A.** Ulangi hanya pasangan lama lebih banyak lalu klaim seluruh variasi lengkap
- **B.** Ganti nama label agar model warna terlihat benar
- **C.** Tambahkan variasi bentuk-latar yang sesuai penggunaan dan uji terpisah menurut kombinasi
- **D.** Pilih calon dari hasil satu gambar tanpa mengetahui acuan bentuk

**Kunci: C.** Rancangan data perlu membantu membedakan ciri sasaran dari hubungan kebetulan, kemudian dibuktikan pada contoh yang relevan dan terpisah.

---

**Bacaan 10**

Model v1 memakai aturan “nilai minimal 5 menjadi P, selain itu K”. Dalam pemakaian, masukan [4,6] menghasilkan K,P. Petugas memberi koreksi terverifikasi bahwa 4 seharusnya P. Proses pembaruan kemudian memilih v2 dengan batas minimal 4. Model baru diaktifkan hanya setelah pemeriksaan yang ditetapkan. Riwayat v1 tetap disimpan.

## 91. Mudah

Batas keputusan v1 ialah ...

- **A.** 4
- **B.** 2
- **C.** 5
- **D.** 6

**Kunci: C.** Versi awal menggunakan ambang lima; perubahan menjadi empat baru terjadi pada v2.

## 92. Mudah

Masukan 4 pada v1 menghasilkan ...

- **A.** Tidak ada keluaran
- **B.** P
- **C.** K
- **D.** Versi baru otomatis

**Kunci: C.** Empat kurang dari lima, sehingga aturan awal memberi K meskipun kemudian ada koreksi acuan.

## 93. Mudah

Batas keputusan v2 ialah ...

- **A.** 4
- **B.** 6
- **C.** 0
- **D.** 5

**Kunci: A.** Versi kedua didefinisikan menggunakan minimal empat sebagai batas P.

## 94. Sedang

Pada masukan [4,6], keluaran v2 ialah ...

- **A.** P,K
- **B.** K,K
- **C.** P,P
- **D.** K,P

**Kunci: C.** Keduanya minimal empat sehingga v2 mengelompokkan kedua nilai sebagai P.

## 95. Sedang

Nilai yang berubah kategori antara kedua versi di antara [3,4,5,6] ialah ...

- **A.** 3 saja
- **B.** 5 dan 6
- **C.** Semua nilai
- **D.** 4 saja

**Kunci: D.** Tiga tetap K; lima serta enam tetap P; hanya empat melewati batas baru tetapi belum melewati batas lama.

## 96. Sedang

Mengapa v1 tetap disimpan?

- **A.** Karena model tidak pernah boleh berubah
- **B.** Agar label koreksi dihapus
- **C.** Untuk menelusuri hasil lama dan membandingkan perilaku versi
- **D.** Agar semua pengguna harus selalu memakai v1

**Kunci: C.** Riwayat membantu menjelaskan hasil pada waktu berbeda dan mengevaluasi perubahan tanpa menyamarkan sumber keputusan lama.

## 97. Sulit

Satu koreksi 4 menjadi P belum membuktikan v2 lebih baik pada semua contoh karena ...

- **A.** Batas empat pasti selalu lebih buruk
- **B.** Keluaran dua versi tidak pernah dapat dibandingkan
- **C.** Perubahan batas dapat memengaruhi contoh lain yang perlu diperiksa
- **D.** Semua koreksi petugas harus diabaikan

**Kunci: C.** Perbaikan pada satu kasus tidak otomatis menjamin dampak pada seluruh cakupan. Pemeriksaan regresi dan data relevan tetap diperlukan.

## 98. Sulit

Kumpulan baru menunjukkan nilai 4 lain berlabel K dengan ciri masukan identik. Apa yang perlu ditinjau?

- **A.** Hapus kedua catatan tanpa jejak
- **B.** Ubah semua label K menjadi P tanpa pemeriksaan
- **C.** Mutu label, kelengkapan ciri, dan kemungkinan satu ciri belum cukup membedakan kondisi
- **D.** Anggap satu ambang pasti memisahkan kedua kasus identik dengan hasil berbeda

**Kunci: C.** Konflik dapat berasal dari acuan atau informasi yang belum memadai. Aturan deterministik satu ciri tidak dapat memberi dua kategori untuk masukan identik tanpa pembeda tambahan.

## 99. Sulit

Setelah v2 aktif, laporan lama dari v1 tetap dibaca sebagai hasil saat itu. Informasi penting ialah ...

- **A.** Hanya warna judul laporan
- **B.** Hanya jumlah total pengguna
- **C.** Nama perangkat yang tidak terkait versi
- **D.** Versi model dan waktu keputusan

**Kunci: D.** Penelusuran keputusan memerlukan tahu model yang berlaku, agar perbedaan hasil tidak disalahartikan sebagai data yang berubah diam-diam.

## 100. Sulit

Pernyataan yang paling tepat tentang koreksi dan pembaruan ialah ...

- **A.** Koreksi yang terverifikasi dapat menjadi bahan belajar; perubahan model tetap memerlukan proses dan evaluasi
- **B.** Sekali model diperbarui tidak perlu pengamatan lagi
- **C.** Semua keluaran lama harus ditulis ulang seolah berasal dari v2
- **D.** Setiap koreksi langsung menjamin model sempurna

**Kunci: A.** Pembelajaran dan pengelolaan versi menghubungkan data baru dengan perubahan yang dapat diperiksa, bukan jaminan bebas salah atau penghapusan riwayat.
