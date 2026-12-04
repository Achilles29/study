# Pemrograman serta debugging — kelas 9 SMP

Bacaan bersama ditampilkan sekali untuk pertanyaan di bawahnya. Di CSV dan aplikasi, setiap soal tetap menyertakan bacaan lengkap.

---

**Bacaan 1**

Program menjumlahkan bilangan sampai penanda 0, yang tidak dihitung. Negatif selain penanda adalah data sah. Versi awal: total=0; baca setiap x dari kiri; tambahkan x ke total; jika x=0, berhenti. Data contoh [4,−2,0,7]. Jika penanda tidak ada, seluruh data dibaca. Pengembang ingin memastikan urutan pemeriksaan dan pengolahan sesuai kontrak.

## 1. Mudah

Nilai yang menjadi penanda ialah ...

- **A.** 7
- **B.** 0
- **C.** 4
- **D.** −2

**Kunci: B.** Kontrak menetapkan nol sebagai penanda, berbeda dari bilangan negatif yang masih sah.

## 2. Mudah

Data sah sebelum penanda pada contoh ialah ...

- **A.** 4,−2,0,7
- **B.** 4 dan −2
- **C.** 7 saja
- **D.** 4 saja

**Kunci: B.** Empat dan minus dua mendahului nol. Tujuh terletak setelah penanda sehingga tidak termasuk.

## 3. Mudah

Nilai awal total ialah ...

- **A.** 0
- **B.** 7
- **C.** −2
- **D.** 4

**Kunci: A.** Inisialisasi dilakukan sebelum pembacaan daftar dan dinyatakan nol.

## 4. Sedang

Jumlah yang diminta pada contoh ialah ...

- **A.** 9
- **B.** 0
- **C.** 4
- **D.** 2

**Kunci: D.** Empat ditambah minus dua menghasilkan dua. Nol penanda dan tujuh sesudahnya tidak dihitung.

## 5. Sedang

Versi awal juga memberi 2. Mengapa urutan salah belum tampak dari hasil angka?

- **A.** Program membaca tujuh tetapi menghapusnya lagi
- **B.** Bilangan negatif otomatis diabaikan
- **C.** Menambahkan penanda nol tidak mengubah total
- **D.** Semua penanda selalu boleh dihitung

**Kunci: C.** Nol bersifat netral pada penjumlahan, sehingga satu keluaran ini dapat menutupi perbedaan proses.

## 6. Sedang

Langkah yang membuat penanda benar-benar tidak diproses sebagai data ialah ...

- **A.** Hapus semua bilangan negatif
- **B.** Periksa penanda sebelum menambahkan x
- **C.** Pindahkan total=0 ke setiap langkah
- **D.** Tambahkan x dua kali

**Kunci: B.** Pemeriksaan awal menghentikan putaran sebelum pengolahan penanda, sesuai definisi tugas.

## 7. Sulit

Program diperluas untuk menghitung banyak data selain jumlahnya. Jika penanda tetap dihitung sebelum pemeriksaan, hasil banyak pada contoh menjadi ...

- **A.** 3, padahal yang sah 2
- **B.** 1, padahal yang sah 2
- **C.** 2, sama dengan yang sah
- **D.** 4, padahal yang sah 3

**Kunci: A.** Empat, minus dua, dan nol terlanjur menaikkan pencacah, walaupun jumlah tetap dua. Ukuran tambahan mengungkap kesalahan yang tersembunyi.

## 8. Sulit

Mengapa menguji jumlah saja pada banyak contoh berpenanda nol tetap belum membedakan urutan kedua versi itu?

- **A.** Banyak uji selalu membuat kedua versi benar
- **B.** Nol tidak pernah dapat muncul pada masukan
- **C.** Penambahan nol selalu netral, meskipun semantik memasukkan penanda tetap berbeda
- **D.** Bilangan negatif membuat semua jumlah sama

**Kunci: C.** Kebutuhan proses atau keluaran tambahan seperti banyak data diperlukan untuk memperlihatkan perbedaan ini; angka jumlah dapat tetap setara.

## 9. Sulit

Versi lain berhenti pada x≤0. Contoh mana membedakannya dari kontrak yang benar?

- **A.** [4,0,7]
- **B.** [4,7]
- **C.** [4,−2,0,7]
- **D.** [0,7]

**Kunci: C.** Pada contoh pertama, versi salah berhenti di minus dua dan memberi empat, padahal minus dua sah dan hasil benar dua. Kandidat lain tidak memuat negatif sah sebelum akhir.

## 10. Sulit

Uji regresi setelah perbaikan sebaiknya mencakup ...

- **A.** Hanya contoh positif yang sama diulang
- **B.** Hanya daftar yang sengaja sudah berisi hasil akhir
- **C.** Hanya panjang nama fungsi
- **D.** Penanda di awal, negatif sah, tanpa penanda, dan hitungan data selain jumlah

**Kunci: D.** Kasus uji perlu mencakup perbedaan semantik, batas, dan keluaran yang menjadi kontrak, bukan satu contoh yang tidak membedakan.

---

**Bacaan 2**

Daftar D=[5,2,8,1] memakai posisi mulai 1. Program harus menjumlahkan semua elemen. Versi salah mengulang i dari 1 sampai n−1, termasuk kedua batas, dengan n=panjang D. Setiap langkah menambah D[i] ke total yang semula 0. Daftar kosong harus menghasilkan 0 tanpa membaca elemen.

## 11. Mudah

Panjang D ialah ...

- **A.** 16
- **B.** 3
- **C.** 1
- **D.** 4

**Kunci: D.** Ada empat elemen dalam daftar; banyak elemen berbeda dari jumlah nilainya.

## 12. Mudah

Elemen pada posisi 3 ialah ...

- **A.** 5
- **B.** 8
- **C.** 1
- **D.** 2

**Kunci: B.** Posisi dihitung mulai satu sehingga elemen ketiga bernilai delapan.

## 13. Mudah

Posisi terakhir yang seharusnya dibaca ialah ...

- **A.** 5
- **B.** 0
- **C.** 3
- **D.** 4

**Kunci: D.** Pada daftar panjang empat dengan posisi mulai satu, posisi sah terakhir adalah empat.

## 14. Sedang

Hasil versi salah pada D ialah ...

- **A.** 15
- **B.** 11
- **C.** 16
- **D.** 10

**Kunci: A.** Program membaca posisi satu, dua, tiga: lima ditambah dua ditambah delapan sama dengan lima belas, tanpa elemen terakhir satu.

## 15. Sedang

Jumlah yang benar ialah ...

- **A.** 16
- **B.** 14
- **C.** 8
- **D.** 15

**Kunci: A.** Keempat elemen dijumlahkan: 5+2+8+1=16.

## 16. Sedang

Perbaikan batas atas pengulangan ialah ...

- **A.** Sampai n, termasuk n
- **B.** Mulai posisi 0 hingga n
- **C.** Hanya baca posisi n
- **D.** Sampai n+1, termasuk n+1

**Kunci: A.** Seluruh posisi sah satu sampai n perlu dibaca. Memperluas sampai n+1 justru mengakses di luar daftar.

## 17. Sulit

Masukan mana membuat kesalahan melewatkan elemen akhir tersembunyi dari jumlah?

- **A.** [5,2,8,1]
- **B.** [5,2,8,0]
- **C.** [5,2,8,−1]
- **D.** [5,2,8,3]

**Kunci: B.** Elemen terakhir nol tidak mengubah jumlah, sehingga versi yang mengabaikannya kebetulan memberi hasil sama.

## 18. Sulit

Program lain menghitung rata-rata dengan jumlah versi salah tetapi pembagi n. Untuk D, hasilnya ialah ...

- **A.** 3,75
- **B.** 4
- **C.** 15
- **D.** 5

**Kunci: A.** Jumlah salah lima belas dibagi empat menghasilkan tiga koma tujuh lima, bukan rata-rata benar empat.

## 19. Sulit

Pada daftar satu elemen [9], versi salah dengan rentang 1 sampai 0 tidak menjalankan langkah. Dampaknya ialah ...

- **A.** Menghasilkan 0 padahal seharusnya 9
- **B.** Menghasilkan 9 karena elemen pertama selalu otomatis dibaca
- **C.** Mengakses posisi 2 pada setiap percobaan
- **D.** Menghasilkan 18 karena dua batas sama

**Kunci: A.** Rentang kosong membuat tidak ada penambahan. Kasus satu elemen mengungkap batas yang terlewat secara langsung.

## 20. Sulit

Mengapa mengubah semua penomoran menjadi mulai 0 tanpa menyesuaikan akses bukan perbaikan yang cukup?

- **A.** Daftar berisi empat elemen harus selalu punya lima posisi
- **B.** Posisi nol selalu dilarang dalam semua bahasa
- **C.** Nama i menjamin penomoran otomatis berubah
- **D.** Konvensi posisi dan seluruh batas akses harus konsisten

**Kunci: D.** Perubahan konvensi memengaruhi awal, akhir, dan pemetaan akses. Mengubah satu bagian saja dapat membuat kesalahan baru.

---

**Bacaan 3**

Pendaftaran klub menerima peserta jika usia minimal 12 dan formulir lengkap. Variabel lengkap bernilai benar atau salah. Versi program keliru memakai “usia≥12 atau lengkap”. Contoh peserta: A usia 13 lengkap; B usia 13 belum lengkap; C usia 11 lengkap; D usia 11 belum lengkap. Ini aturan kegiatan fiktif, bukan ketentuan hukum.

## 21. Mudah

Hubungan dua syarat menurut kebutuhan ialah ...

- **A.** Keduanya harus gagal
- **B.** Usia tidak perlu diperiksa
- **C.** Keduanya harus terpenuhi
- **D.** Salah satu saja cukup

**Kunci: C.** Kebutuhan memakai dan sehingga usia serta kelengkapan sama-sama menjadi syarat wajib.

## 22. Mudah

Peserta yang jelas memenuhi kedua syarat ialah ...

- **A.** D
- **B.** B
- **C.** C
- **D.** A

**Kunci: D.** A berusia tiga belas dan formulirnya lengkap, sesuai kedua batas yang ditentukan.

## 23. Mudah

Jenis nilai variabel lengkap ialah ...

- **A.** Waktu mulai
- **B.** Daftar seluruh usia
- **C.** Bilangan jarak
- **D.** Benar atau salah

**Kunci: D.** Variabel lengkap adalah kondisi logis, bukan angka usia atau daftar peserta.

## 24. Sedang

Peserta yang diterima versi salah ialah ...

- **A.** A dan B
- **B.** A, B, C, D
- **C.** A saja
- **D.** A, B, C

**Kunci: D.** A memenuhi dua syarat; B usia cukup; C formulir lengkap. Operator atau menerima ketiganya, sedangkan D gagal keduanya.

## 25. Sedang

Peserta yang diterima menurut kebutuhan benar ialah ...

- **A.** A dan B
- **B.** A dan C
- **C.** A saja
- **D.** B dan C

**Kunci: C.** B dan C masing-masing gagal satu syarat wajib, sehingga hanya A lolos.

## 26. Sedang

Perbaikan logika yang sesuai ialah ...

- **A.** Abaikan lengkap jika usia diketahui
- **B.** Ganti usia minimal menjadi usia tepat 12
- **C.** Balik semua hasil menjadi kebalikannya
- **D.** Ganti atau menjadi dan

**Kunci: D.** Kesalahan terletak pada hubungan dua syarat, bukan batas usia yang sudah sesuai kebutuhan.

## 27. Sulit

Uji A dan D saja tidak mengungkap kesalahan karena ...

- **A.** A dan D memakai usia yang sama
- **B.** Operator dan serta atau selalu setara
- **C.** D tidak boleh menjadi masukan pengujian
- **D.** Kedua operator memberi hasil sama ketika dua kondisi sama-sama benar atau sama-sama salah

**Kunci: D.** Perbedaan terlihat pada kondisi campuran, yaitu satu benar dan satu salah. Uji harus mencakup kombinasi itu.

## 28. Sulit

Himpunan uji terkecil yang memuat contoh untuk dua bentuk salah-terima yang berbeda ialah ...

- **A.** B dan C
- **B.** A dan D
- **C.** A dan B
- **D.** C dan D

**Kunci: A.** B menunjukkan formulir gagal tetapi usia cukup; C menunjukkan usia gagal tetapi formulir lengkap. Keduanya diterima keliru oleh atau.

## 29. Sulit

Jika aturan baru adalah usia minimal 12 atau izin khusus, apakah mengganti semua operator atau di seluruh proyek menjadi dan tepat?

- **A.** Ya, operator atau selalu menunjukkan bug
- **B.** Ya, karena perbaikan pertama berlaku untuk semua aturan
- **C.** Tidak, karena semua operator dan pasti salah
- **D.** Tidak, tiap keputusan harus diperiksa terhadap kebutuhannya sendiri

**Kunci: D.** Operator yang benar bergantung pada hubungan syarat yang dimaksud. Perbaikan tidak dilakukan lewat penggantian global tanpa menilai konteks.

## 30. Sulit

Data uji batas usia yang relevan setelah perbaikan ialah ...

- **A.** Usia 11 dan 12 dengan kelengkapan yang dikendalikan
- **B.** Hanya nama peserta yang berbeda
- **C.** Hanya usia 20 dan 30 yang lengkap
- **D.** Semua usia diubah menjadi 12 tanpa memeriksa kelengkapan

**Kunci: A.** Nilai tepat di bawah dan pada ambang memeriksa batas inklusif. Kondisi kelengkapan juga perlu jelas agar hasil dapat ditafsirkan.

---

**Bacaan 4**

Dalam pseudocode ini, penugasan B=A membuat B merujuk daftar yang sama dengan A. Menambahkan elemen ke B juga mengubah daftar yang dilihat A. Fungsi salin(A) membuat daftar baru dengan nilai awal sama; semua elemennya bilangan, tanpa struktur bertingkat. Kebutuhan: membuat hasil baru tanpa mengubah masukan A=[2,4].

## 31. Mudah

Sesudah B=A, jumlah daftar yang dirujuk A dan B ialah ...

- **A.** Tidak ada daftar
- **B.** Satu daftar bersama
- **C.** Dua daftar independen
- **D.** Empat daftar

**Kunci: B.** Konvensi penugasan pada stimulus menyatakan keduanya memakai objek daftar yang sama.

## 32. Mudah

Perintah untuk membuat daftar terpisah pada kasus ini ialah ...

- **A.** Hapus A
- **B.** B=salin(A)
- **C.** B=A
- **D.** A=B tanpa nilai B

**Kunci: B.** Fungsi salin didefinisikan menghasilkan daftar baru dengan nilai awal sama, sesuai kebutuhan independensi pada contoh datar ini.

## 33. Mudah

Masukan A harus tetap ...

- **A.** []
- **B.** [2,4]
- **C.** [6]
- **D.** [2,4,6]

**Kunci: B.** Kebutuhan menegaskan masukan tidak diubah; daftar hasil boleh berbeda, tetapi A tetap seperti semula.

## 34. Sedang

B=A lalu tambahkan 6 ke B. Nilai yang dilihat A menjadi ...

- **A.** [2,4,6]
- **B.** [6]
- **C.** [2,4]
- **D.** [6,2,4]

**Kunci: A.** A dan B merujuk daftar yang sama, sehingga penambahan melalui B tampak pula melalui A.

## 35. Sedang

B=salin(A) lalu tambahkan 6 ke B, dengan A mula-mula [2,4]. Hasil A dan B ialah ...

- **A.** A=[2,4,6], B=[2,4,6]
- **B.** A=[], B=[6]
- **C.** A=[2,4], B=[2,4,6]
- **D.** A=[2,4], B=[6]

**Kunci: C.** Salinan terpisah membuat perubahan B tidak mengubah daftar masukan pada kasus yang dijelaskan.

## 36. Sedang

Kesalahan versi yang memakai B=A berkaitan dengan ...

- **A.** Efek perubahan pada masukan bersama
- **B.** Jumlah elemen yang tidak dapat dihitung
- **C.** Rumus penjumlahan yang selalu salah
- **D.** Nama variabel yang terlalu pendek

**Kunci: A.** Bug muncul karena hubungan referensi dan kebutuhan menjaga masukan, bukan karena angka enam tidak sah.

## 37. Sulit

Uji hanya memeriksa isi B dan menyatakan lolos ketika [2,4,6]. Kekurangannya ialah ...

- **A.** Isi B pasti salah dalam semua versi
- **B.** Belum memeriksa keutuhan A yang juga termasuk kontrak
- **C.** A tidak mungkin diperiksa setelah program selesai
- **D.** Hasil baru tidak boleh memiliki elemen tambahan

**Kunci: B.** Dua versi dapat menghasilkan B sama, tetapi efek pada A berbeda. Pengujian perlu mencakup kedua bagian kebutuhan.

## 38. Sulit

Pengembang memakai salin(A), tetapi kemudian mengurutkan A asli sebelum hasil dikembalikan. Apakah kebutuhan terjaga?

- **A.** Pasti terjaga karena satu salinan sudah pernah dibuat
- **B.** Tidak perlu dinilai jika contoh A kebetulan terurut
- **C.** Belum tentu; perubahan A tetap harus diperiksa, bukan hanya keberadaan salinan
- **D.** Pasti terjaga selama B memiliki panjang benar

**Kunci: C.** Pembuatan salinan tidak mengizinkan perubahan lain terhadap sumber. Contoh yang sudah terurut juga dapat menyembunyikan efek pengurutan.

## 39. Sulit

Masukan yang lebih langsung mengungkap pengurutan sumber secara tidak sengaja ialah ...

- **A.** [2,2]
- **B.** [2,4]
- **C.** []
- **D.** [4,2]

**Kunci: D.** Daftar empat lalu dua akan berubah jika diurutkan menaik; tiga kandidat lain dapat tampak tetap meskipun pengurutan dilakukan.

## 40. Sulit

Mengapa kesimpulan kasus ini tidak boleh langsung diperluas ke semua daftar bertingkat?

- **A.** Salinan selalu menghapus seluruh struktur bertingkat
- **B.** Nama salin menjamin semua bahasa berperilaku identik
- **C.** Kontrak salin hanya dijelaskan untuk daftar datar dengan elemen bilangan
- **D.** Semua daftar bertingkat pasti terpisah penuh tanpa aturan

**Kunci: C.** Perilaku penyalinan struktur bersarang memerlukan definisi tambahan. Tidak tepat mengasumsikan rincian yang tidak ada pada stimulus.

---

**Bacaan 5**

Fungsi hitung(data) dimaksudkan mengembalikan banyak nilai positif pada satu panggilan. Versi salah memakai penghitung bersama n yang semula 0 dan tidak diatur ulang saat fungsi dipanggil. Untuk tiap x positif, tambahkan 1 ke n lalu kembalikan n setelah semua elemen dibaca. Dua panggilan berturut-turut: hitung([2,−1,3]), lalu hitung([0,5]).

## 41. Mudah

Yang dihitung menurut kebutuhan ialah ...

- **A.** Jumlah seluruh bilangan
- **B.** Akumulasi semua panggilan sejak program dibuka
- **C.** Banyak nilai positif pada panggilan saat itu
- **D.** Hanya nilai terakhir

**Kunci: C.** Kontrak memisahkan tiap panggilan. Riwayat panggilan lain tidak seharusnya menambah hasilnya.

## 42. Mudah

Nilai 0 pada syarat positif ...

- **A.** Menghentikan fungsi
- **B.** Menghapus seluruh hitungan
- **C.** Tidak menambah hitungan
- **D.** Menambah satu

**Kunci: C.** Positif berarti lebih dari nol, sehingga nol tidak termasuk.

## 43. Mudah

Banyak positif pada daftar pertama ialah ...

- **A.** 3
- **B.** 4
- **C.** 2
- **D.** 1

**Kunci: C.** Dua dan tiga positif, sedangkan minus satu tidak menambah hitungan.

## 44. Sedang

Hasil dua panggilan versi salah berturut-turut ialah ...

- **A.** 3 lalu 4
- **B.** 2 lalu 1
- **C.** 1 lalu 2
- **D.** 2 lalu 3

**Kunci: D.** Panggilan pertama menaikkan n ke dua. Panggilan kedua menambah satu lagi dari lima sehingga hasil tiga, bukan satu.

## 45. Sedang

Hasil dua panggilan yang benar seharusnya ...

- **A.** 2 lalu 1
- **B.** 3 lalu 1
- **C.** 1 lalu 1
- **D.** 2 lalu 3

**Kunci: A.** Masing-masing daftar dihitung sendiri tanpa membawa penghitung sebelumnya.

## 46. Sedang

Perbaikan yang sesuai ialah ...

- **A.** Tetapkan hasil sama dengan panjang data
- **B.** Tambahkan satu hanya pada panggilan pertama
- **C.** Mulai n=0 sebelum setiap elemen
- **D.** Mulai penghitung lokal 0 pada setiap panggilan

**Kunci: D.** Penghitung diinisialisasi per panggilan, tetapi tetap dipertahankan antarelemen agar hitungannya tidak hilang.

## 47. Sulit

Mengapa uji yang selalu memulai proses baru sebelum satu panggilan dapat melewatkan bug ini?

- **A.** Satu panggilan tidak pernah bisa diperiksa
- **B.** Semua uji terpisah pasti tidak berguna
- **C.** Setiap proses baru membuat data selalu negatif
- **D.** Penghitung bersama kembali 0 sehingga ketergantungan riwayat belum terlihat

**Kunci: D.** Kegagalan memerlukan riwayat beberapa panggilan pada keadaan yang sama. Uji tunggal dari awal bersih dapat kebetulan sesuai.

## 48. Sulit

Sesudah dua panggilan versi salah, hitung([]) menghasilkan ...

- **A.** 0, sama dengan kebutuhan
- **B.** 1, karena daftar kosong dianggap satu
- **C.** 3, padahal yang benar 0
- **D.** 2, karena panggilan terakhir diabaikan

**Kunci: C.** Tanpa elemen positif n tidak berubah dan tetap tiga. Ini memperlihatkan kebocoran keadaan lama ke kebutuhan daftar kosong.

## 49. Sulit

Perbaikan “atur n=0 pada setiap elemen” menghasilkan apa untuk [2,−1,3]?

- **A.** 2, sesuai kebutuhan
- **B.** 1, bukan 2
- **C.** 3, sesuai panjang
- **D.** 0 pada semua data

**Kunci: B.** Penghitung terhapus tiap langkah dan hanya elemen terakhir tiga menaikkannya menjadi satu. Lokasi inisialisasi penting.

## 50. Sulit

Uji regresi yang paling terkait masalah ialah ...

- **A.** Beberapa panggilan berurutan, termasuk kosong, pada proses yang sama
- **B.** Hanya ukuran tampilan hasil
- **C.** Hanya nilai maksimum semua daftar
- **D.** Hanya satu panggilan positif setelah memulai ulang

**Kunci: A.** Perilaku yang salah bergantung pada riwayat, sehingga pengujian perlu mempertahankan keadaan antar-panggilan sebagaimana penggunaan yang dituju.

---

**Bacaan 6**

Pseudocode mulai k=0. Selama k<4, jika k genap maka catat k; selain itu tambahkan 1 ke k. Karena penambahan hanya berada pada cabang selain itu, program perlu ditinjau sebelum dijalankan tanpa batas. Versi yang diinginkan mencatat bilangan genap dari 0 sampai 3 dan selalu maju satu pada setiap putaran.


![Ilustrasi data](gambar/debug-cabang-k.png)



## 51. Mudah

Nilai awal k ialah ...

- **A.** 4
- **B.** 3
- **C.** 1
- **D.** 0

**Kunci: D.** Keadaan awal dinyatakan nol, yang juga memenuhi kondisi genap.

## 52. Mudah

Kondisi untuk masuk pengulangan ialah ...

- **A.** k>4
- **B.** k<4
- **C.** k tidak boleh nol
- **D.** k=4 saja

**Kunci: B.** Selama k lebih kecil dari empat, tubuh pengulangan dijalankan.

## 53. Mudah

Cabang yang dijalankan pertama ialah ...

- **A.** Cabang selain itu yang menambah k
- **B.** Cabang genap yang mencatat k
- **C.** Langsung keluar karena k=0
- **D.** Tidak ada cabang

**Kunci: B.** Nol genap sehingga putaran pertama memakai cabang pencatatan tanpa penambahan pada versi salah.

## 54. Sedang

Sesudah satu putaran versi salah, k bernilai ...

- **A.** 1
- **B.** 4
- **C.** 2
- **D.** 0

**Kunci: D.** Cabang genap tidak mengubah k. Keadaan tetap nol sehingga tidak ada kemajuan menuju batas berhenti.

## 55. Sedang

Apa yang terjadi jika versi salah diteruskan dengan kondisi sama?

- **A.** Nol dicatat berulang dan proses tidak maju
- **B.** Program mencatat nol sekali lalu selesai
- **C.** k langsung menjadi empat
- **D.** Hasil pasti [0,2]

**Kunci: A.** Selalu k nol membuat kondisi tetap benar dan cabang yang sama terus dijalankan.

## 56. Sedang

Perbaikan yang sesuai kebutuhan ialah ...

- **A.** Tambahkan hanya pada cabang ganjil seperti semula
- **B.** Tambahkan k satu setelah percabangan pada setiap putaran
- **C.** Ubah kondisi menjadi k≤4 tanpa perubahan lain
- **D.** Hapus kondisi berhenti

**Kunci: B.** Pembaruan di luar percabangan memastikan kemajuan satu pada setiap iterasi sambil mempertahankan pemilihan genap.

## 57. Sulit

Hasil catatan versi yang benar ialah ...

- **A.** [0,2]
- **B.** [0,1,2,3]
- **C.** [2,4]
- **D.** [0,2,4]

**Kunci: A.** k diperiksa untuk nol, satu, dua, tiga; hanya nol dan dua genap. Nilai empat tidak masuk karena batasnya ketat.

## 58. Sulit

Jika penambahan dilakukan sebelum pemeriksaan genap pada tiap putaran, dengan kondisi awal tetap k<4, hasil menjadi ...

- **A.** [2,4]
- **B.** [0,2,4]
- **C.** [0,2]
- **D.** [1,3]

**Kunci: A.** Nilai yang diperiksa di tubuh kini satu, dua, tiga, empat. Kondisi masuk terakhir diperiksa ketika k masih tiga, sehingga empat terlanjur dicatat.

## 59. Sulit

Ukuran kemajuan yang menjelaskan versi benar akan berhenti ialah ...

- **A.** Banyak catatan selalu bertambah satu setiap putaran
- **B.** Jumlah cabang program makin sedikit
- **C.** Nilai k selalu tetap nol
- **D.** Sisa 4−k turun satu setiap putaran saat masih berjalan

**Kunci: D.** k bertambah satu tanpa pengecualian hingga empat. Banyak catatan tidak selalu berubah karena nilai ganjil tidak dicatat.

## 60. Sulit

Untuk memeriksa versi salah secara aman dalam alat uji, tindakan yang sesuai ialah ...

- **A.** Biarkan berjalan tanpa batas sampai hasil muncul
- **B.** Hapus bukti keadaan awal
- **C.** Anggap proses selesai karena tidak menampilkan pesan kesalahan
- **D.** Batasi jumlah langkah simulasi dan periksa keadaan berulang

**Kunci: D.** Batas langkah membantu mengungkap ketidakmajuan tanpa menggantung pengujian. Tidak adanya pesan bukan bukti penghentian.

---

**Bacaan 7**

Program menerima daftar teks [“3”,“x”,“0”,“5”]. Setiap teks yang dapat diubah menjadi bilangan bulat tak negatif masuk penjumlahan; yang tidak sah dicatat bersama posisinya. Posisi mulai 1. Kebutuhan meminta jumlah nilai sah dan banyak masukan ditolak. Teks “x” tidak dapat dikonversi menurut aturan ini.

## 61. Mudah

Teks yang tidak sah ialah ...

- **A.** “x”
- **B.** “5”
- **C.** “3”
- **D.** “0”

**Kunci: A.** Huruf x tidak merepresentasikan bilangan yang diizinkan; tiga teks lainnya dapat menjadi bilangan tak negatif.

## 62. Mudah

Posisi teks tidak sah ialah ...

- **A.** 3
- **B.** 2
- **C.** 1
- **D.** 4

**Kunci: B.** Urutan daftar menempatkan x di elemen kedua dengan penomoran mulai satu.

## 63. Mudah

Teks “0” setelah konversi merupakan ...

- **A.** Status gagal
- **B.** Bilangan satu
- **C.** Penanda berhenti wajib
- **D.** Bilangan nol yang sah

**Kunci: D.** Kebutuhan membolehkan tak negatif dan tidak menetapkan nol sebagai penanda, sehingga nol tetap sah.

## 64. Sedang

Jumlah nilai sah ialah ...

- **A.** 13
- **B.** 3
- **C.** 9
- **D.** 8

**Kunci: D.** Tiga ditambah nol ditambah lima menghasilkan delapan. Masukan x tidak dijadikan angka acak.

## 65. Sedang

Banyak masukan ditolak ialah ...

- **A.** 2
- **B.** 0
- **C.** 4
- **D.** 1

**Kunci: D.** Hanya x ditolak pada daftar contoh, sehingga pencacah gagal bernilai satu.

## 66. Sedang

Penanganan yang menjaga informasi masalah ialah ...

- **A.** Hapus seluruh daftar sumber
- **B.** Selalu anggap teks tak dikenal bernilai satu
- **C.** Catat posisi gagal dan lanjutkan sesuai aturan pengolahan nilai sah
- **D.** Ganti setiap gagal menjadi nol tanpa penanda

**Kunci: C.** Penolakan menjadi keluaran yang diminta. Menggantinya diam-diam dengan nilai sah menghilangkan informasi kegagalan.

## 67. Sulit

Mengganti x dengan nol menghasilkan jumlah tetap 8. Mengapa belum memenuhi kebutuhan?

- **A.** Nol tidak boleh digunakan pada semua program
- **B.** Hitungan masukan ditolak dan makna kegagalan hilang walaupun jumlah kebetulan sama
- **C.** Teks x seharusnya selalu menghasilkan nilai delapan
- **D.** Jumlah delapan pasti salah secara aritmetika

**Kunci: B.** Kebutuhan memiliki dua keluaran dan makna validitas. Kecocokan satu total tidak membuktikan keduanya terpenuhi.

## 68. Sulit

Jika uji hanya berisi teks angka positif, kelemahan cakupannya ialah ...

- **A.** Seluruh uji pasti tidak dapat dijalankan
- **B.** Angka positif tidak termasuk masukan sah
- **C.** Tidak menguji konversi gagal dan nol sah
- **D.** Semua jenis kesalahan telah terwakili

**Kunci: C.** Kasus gagal dan batas nol merupakan bagian kontrak yang tidak dilalui masukan positif biasa.

## 69. Sulit

Versi baru menghentikan seluruh pengolahan saat x gagal. Untuk daftar contoh, hasil jumlah parsial menjadi ...

- **A.** 0
- **B.** 8
- **C.** 3
- **D.** 5

**Kunci: C.** Hanya teks tiga di posisi pertama yang telah diproses. Penghentian mengabaikan nol serta lima berikutnya dan berbeda dari kebutuhan lanjutkan.

## 70. Sulit

Laporan debugging yang paling dapat ditindaklanjuti memuat ...

- **A.** Hanya kalimat “program aneh” tanpa contoh
- **B.** Hanya nama pembuat program tanpa perilaku
- **C.** Hanya foto warna tombol
- **D.** Masukan contoh, aturan yang diharapkan, keluaran nyata, dan posisi gagal

**Kunci: D.** Contoh terukur dan perbedaan hasil membantu mengulang kegagalan serta menilai apakah perbaikan memenuhi kebutuhan.

---

**Bacaan 8**

Aturan latihan kasir: total=harga×jumlah untuk satu barang; jika total minimal 100, potongan 10, selain itu 0. Hasil akhir total−potongan. Semua bilangan satuan biaya bulat tak negatif. Versi salah memeriksa jumlah minimal 100, bukan total. Tidak ada pajak atau aturan lain.

## 71. Mudah

Besaran yang harus dibandingkan dengan 100 ialah ...

- **A.** Total sebelum potongan
- **B.** Harga satuan saja
- **C.** Jumlah barang saja
- **D.** Nilai potongan

**Kunci: A.** Kebutuhan menetapkan ambang berdasarkan total harga kali jumlah, bukan salah satu faktor secara terpisah.

## 72. Mudah

Untuk harga 20 dan jumlah 5, totalnya ...

- **A.** 25
- **B.** 100
- **C.** 20
- **D.** 15

**Kunci: B.** Perkalian dua puluh dengan lima menghasilkan seratus satuan biaya.

## 73. Mudah

Nilai potongan ketika syarat terpenuhi ialah ...

- **A.** 1
- **B.** 0 selalu
- **C.** 10
- **D.** 100

**Kunci: C.** Aturan memberikan potongan tetap sepuluh, bukan sepuluh persen atau seratus.

## 74. Sedang

Hasil akhir yang benar untuk harga 20 jumlah 5 ialah ...

- **A.** 110
- **B.** 90
- **C.** 95
- **D.** 100

**Kunci: B.** Total seratus memenuhi ambang inklusif, lalu dikurangi sepuluh menjadi sembilan puluh.

## 75. Sedang

Versi salah menghasilkan ...

- **A.** 100
- **B.** 95
- **C.** 0
- **D.** 90

**Kunci: A.** Jumlah lima kurang dari seratus sehingga versi salah tidak memberi potongan, meskipun total sebenarnya memenuhi syarat.

## 76. Sedang

Perbaikan pemeriksaan ialah ...

- **A.** Gunakan total≥100
- **B.** Berikan potongan untuk semua total
- **C.** Gunakan jumlah>100 saja
- **D.** Gunakan harga≥100 saja

**Kunci: A.** Nilai dan batas harus mengikuti definisi kebutuhan: total sebelum potongan minimal seratus.

## 77. Sulit

Uji harga 1 jumlah 100 kebetulan lolos pada kedua versi karena ...

- **A.** Versi salah telah benar untuk seluruh masukan
- **B.** Jumlah barang tidak pernah memengaruhi total
- **C.** Total dan jumlah sama-sama mencapai ambang pada masukan itu
- **D.** Potongan seharusnya tidak diberikan sama sekali

**Kunci: C.** Satu masukan membuat dua besaran kebetulan sama, sehingga tidak membedakan variabel yang salah diperiksa.

## 78. Sulit

Masukan mana paling langsung menguji kesetaraan tepat di ambang tanpa membuat jumlah juga 100?

- **A.** Harga 10, jumlah 9
- **B.** Harga 5, jumlah 10
- **C.** Harga 25, jumlah 4
- **D.** Harga 1, jumlah 100

**Kunci: C.** Dua puluh lima kali empat tepat seratus, sedangkan jumlah empat. Ini memeriksa batas total sekaligus membedakan pemeriksaan jumlah.

## 79. Sulit

Jika pengembang mengganti syarat menjadi total>100, kasus mana menunjukkan kesalahan batas?

- **A.** Harga 20, jumlah 5
- **B.** Harga 20, jumlah 6
- **C.** Harga 20, jumlah 4
- **D.** Harga 1, jumlah 0

**Kunci: A.** Total seratus tepat harus mendapat potongan menurut minimal, tetapi syarat ketat lebih besar menolaknya. Nilai di atas dan di bawah tidak membedakan kedua batas.

## 80. Sulit

Cara uji yang lebih lengkap menggabungkan ...

- **A.** Hanya harga nol tanpa kasus lain
- **B.** Total di bawah, tepat, di atas ambang serta variasi faktor yang memberi total sama
- **C.** Hanya jumlah barang seratus pada semua percobaan
- **D.** Hanya satu transaksi dengan hasil akhir positif

**Kunci: B.** Variasi faktor membantu mengungkap variabel yang tertukar, sedangkan nilai sekitar ambang menguji batas keputusan.

---

**Bacaan 9**

Robot mulai di (0,0) menghadap utara. Maju menambah y satu ketika utara, menambah x satu ketika timur, mengurangi y satu ketika selatan, dan mengurangi x satu ketika barat. Belok kanan mengubah arah utara→timur→selatan→barat→utara tanpa mengubah posisi. Program wajib empat kali menjalankan “maju dua langkah, lalu belok kanan”. Tidak ada rintangan.

## 81. Mudah

Arah setelah satu belok kanan dari utara ialah ...

- **A.** Barat
- **B.** Timur
- **C.** Selatan
- **D.** Utara

**Kunci: B.** Urutan arah yang didefinisikan menempatkan timur sesudah utara untuk belok kanan.

## 82. Mudah

Belok kanan sendiri mengubah ...

- **A.** Semua koordinat menjadi nol
- **B.** Arah, bukan posisi
- **C.** Posisi y dua langkah
- **D.** Posisi x dua langkah

**Kunci: B.** Gerak belok tidak memindahkan robot menurut konvensi stimulus; maju merupakan tindakan yang mengubah posisi.

## 83. Mudah

Posisi setelah maju dua dari keadaan awal ialah ...

- **A.** (2,0)
- **B.** (0,2)
- **C.** (0,−2)
- **D.** (−2,0)

**Kunci: B.** Arah utara menambah y; dua langkah menghasilkan nol pada x dan dua pada y.

## 84. Sedang

Keadaan setelah satu putaran lengkap ialah ...

- **A.** (2,0), utara
- **B.** (0,2), timur
- **C.** (0,0), timur
- **D.** (0,2), utara

**Kunci: B.** Robot maju dua ke utara lalu berbelok kanan, sehingga posisi nol,dua dan arah timur.

## 85. Sedang

Posisi setelah empat putaran yang benar ialah ...

- **A.** (0,2)
- **B.** (2,0)
- **C.** (2,2)
- **D.** (0,0)

**Kunci: D.** Empat sisi dua langkah membentuk persegi tertutup dan kembali ke posisi awal.

## 86. Sedang

Arah akhir setelah empat putaran ialah ...

- **A.** Selatan
- **B.** Timur
- **C.** Utara
- **D.** Barat

**Kunci: C.** Empat belok kanan mengembalikan arah ke utara sesuai putaran empat arah.

## 87. Sulit

Jika pengulangan salah hanya tiga kali, posisi dan arah akhirnya ialah ...

- **A.** (2,2), selatan
- **B.** (0,2), timur
- **C.** (2,0), barat
- **D.** (0,0), utara

**Kunci: C.** Sesudah tiga sisi robot berada di dua,nol. Tiga belok kanan mengarahkannya ke barat, sehingga sisi penutup belum dikerjakan.

## 88. Sulit

Program lain berbelok dahulu lalu maju dua, tetap empat kali. Apa yang dapat disimpulkan?

- **A.** Posisi dan arah akhir sama, tetapi urutan lintasan berbeda
- **B.** Arah akhir pasti barat
- **C.** Posisi akhir pasti (2,2)
- **D.** Seluruh lintasan pasti identik karena keadaan akhir sama

**Kunci: A.** Versi itu mulai ke timur, bukan utara, lalu menutup persegi lain. Pemeriksaan akhir saja tidak menjamin urutan gerak yang diminta.

## 89. Sulit

Bukti uji yang paling langsung membedakan dua urutan itu ialah ...

- **A.** Keadaan setelah tindakan pertama
- **B.** Hanya panjang total lintasan
- **C.** Hanya koordinat setelah empat putaran
- **D.** Hanya arah setelah empat belokan

**Kunci: A.** Tindakan pertama asli berpindah ke utara, sedangkan versi lain hanya berubah arah ke timur. Ukuran akhir yang disebut tetap sama.

## 90. Sulit

Mengapa kebutuhan lintasan harus ditentukan sebelum menyebut versi kedua salah atau setara?

- **A.** Semua program dengan empat putaran selalu identik
- **B.** Kesetaraan keadaan akhir berbeda dari kesetaraan urutan tindakan yang mungkin diwajibkan
- **C.** Arah robot tidak pernah menjadi bagian kontrak
- **D.** Nama maju otomatis membuat semua lintasan sah

**Kunci: B.** Penilaian bug mengikuti kontrak yang diminta. Dua proses dapat setara untuk tujuan akhir tetapi berbeda untuk tugas urutan lintasan.

---

**Bacaan 10**

Aplikasi menghitung nilai terbesar pada daftar tidak kosong. Pengguna melaporkan: masukan [−4,−2,−7] memberi 0, padahal seharusnya −2. Kode mengisi terbesar=0, lalu menggantinya dengan x jika x>terbesar. Tim hendak memperbaiki kasus ini dan menjaga perilaku yang sudah dijanjikan; masukan kosong belum didefinisikan.

## 91. Mudah

Hasil yang diharapkan pada contoh ialah ...

- **A.** −4
- **B.** −2
- **C.** 0
- **D.** −7

**Kunci: B.** Minus dua adalah bilangan terbesar di antara tiga masukan negatif; nol tidak ada dalam daftar.

## 92. Mudah

Nilai awal versi salah ialah ...

- **A.** −4
- **B.** −2
- **C.** 0
- **D.** −7

**Kunci: C.** Kode mengawali kandidat dengan nol yang tidak harus menjadi anggota masukan.

## 93. Mudah

Mengapa tidak ada elemen contoh menggantikan nol?

- **A.** Seluruh nilai lebih kecil dari nol
- **B.** Semua nilainya sama
- **C.** Daftar tidak dibaca karena kosong
- **D.** Operator lebih besar selalu berarti lebih kecil

**Kunci: A.** Ketiga nilai negatif gagal syarat x>0 sehingga kandidat yang tidak sah tetap dipertahankan.

## 94. Sedang

Perbaikan yang sesuai untuk daftar tidak kosong ialah ...

- **A.** Ganti awal menjadi 1
- **B.** Urutkan nama pengguna
- **C.** Awali terbesar dengan elemen pertama lalu periksa sisanya
- **D.** Abaikan semua negatif

**Kunci: C.** Kandidat awal menjadi anggota data, lalu perbandingan menemukan maksimum sebenarnya termasuk pada daftar seluruhnya negatif.

## 95. Sedang

Untuk masukan [−9], versi yang diperbaiki seharusnya memberi ...

- **A.** Tidak ada hasil karena hanya satu
- **B.** 0
- **C.** 9
- **D.** −9

**Kunci: D.** Daftar tidak kosong dengan satu elemen memiliki maksimum elemen itu sendiri.

## 96. Sedang

Sebelum mendukung daftar kosong, tim perlu ...

- **A.** Menyebut nol pasti maksimum data kosong
- **B.** Menentukan hasil atau status khususnya dalam kontrak
- **C.** Menyalin hasil panggilan sebelumnya
- **D.** Membaca elemen pertama yang tidak ada

**Kunci: B.** Perluasan masukan memerlukan definisi perilaku, karena daftar kosong tidak mempunyai elemen maksimum dari datanya.

## 97. Sulit

Mengganti nilai awal menjadi −1000 belum merupakan perbaikan umum karena ...

- **A.** Masukan sah dapat seluruhnya lebih kecil daripada −1000
- **B.** Semua bilangan negatif pasti lebih besar daripada −1000
- **C.** Perbaikan hanya perlu cocok pada satu contoh laporan
- **D.** Nilai awal tidak pernah memengaruhi maksimum

**Kunci: A.** Kandidat konstan tetap berisiko tidak menjadi anggota dan lebih besar daripada semua nilai sah; contoh di bawah minus seribu membantahnya.

## 98. Sulit

Masukan yang paling langsung membantah perbaikan awal −1000 ialah ...

- **A.** [−1000,−900]
- **B.** [−4,−2,−7]
- **C.** [−2000,−1500]
- **D.** [0,2,7]

**Kunci: C.** Pada kandidat pertama tidak ada nilai melebihi minus seribu, sehingga hasil keliru tetap minus seribu, bukan minus seribu lima ratus.

## 99. Sulit

Uji regresi yang paling sesuai meliputi ...

- **A.** Hanya contoh laporan yang sama tanpa variasi
- **B.** Hanya angka positif yang selalu bertambah
- **C.** Satu elemen, semua negatif, duplikat maksimum, dan campuran bertanda
- **D.** Hanya panjang daftar tanpa memeriksa nilai hasil

**Kunci: C.** Kasus bervariasi memeriksa batas serta perilaku yang tetap dijanjikan setelah perubahan, bukan hanya satu bug yang telah diketahui.

## 100. Sulit

Sesudah semua uji terpilih lolos, pernyataan yang tepat ialah ...

- **A.** Tidak perlu menyimpan hasil uji lagi
- **B.** Seluruh kemungkinan masukan otomatis terbukti dari banyaknya uji
- **C.** Bukti mendukung kasus yang diuji; cakupan dan alasan algoritma tetap perlu dinilai
- **D.** Tidak ada perubahan masa depan yang dapat menimbulkan bug

**Kunci: C.** Pengujian memberi bukti terarah dengan batas cakupan. Penalaran tentang kontrak dan proses tetap membantu menilai kasus di luar contoh yang dijalankan.
