# Evaluasi model serta kesalahan — kelas 9 SMP

Bacaan bersama ditampilkan sekali untuk pertanyaan di bawahnya. Di CSV dan aplikasi, setiap soal tetap menyertakan bacaan lengkap.

---

**Bacaan 1**

Sistem menandai perangkat “perlu diperiksa” sebagai positif dan “tidak perlu” sebagai negatif. Pada 100 contoh terpisah, acuan menyatakan 20 positif dan 80 negatif. Model benar menandai 18 positif, melewatkan 2 positif, salah menandai 6 negatif sebagai positif, dan benar menandai 74 negatif. TP=positif benar, FN=positif terlewat, FP=tanda positif keliru, TN=negatif benar. Akurasi=(TP+TN)/total; presisi=TP/(TP+FP); recall=TP/(TP+FN).


![Ilustrasi data](gambar/hasil-klasifikasi-100.png)



## 1. Mudah

Banyak TP ialah ...

- **A.** 18
- **B.** 2
- **C.** 6
- **D.** 74

**Kunci: A.** Delapan belas contoh positif ditandai positif dengan benar, sesuai definisi TP.

## 2. Mudah

Banyak FN ialah ...

- **A.** 74
- **B.** 18
- **C.** 6
- **D.** 2

**Kunci: D.** Dua contoh sebenarnya positif tetapi terlewat, sehingga masuk FN, bukan FP.

## 3. Mudah

Banyak FP ialah ...

- **A.** 80
- **B.** 2
- **C.** 18
- **D.** 6

**Kunci: D.** Enam contoh negatif keliru ditandai positif, sesuai definisi FP.

## 4. Sedang

Banyak TN ialah ...

- **A.** 80
- **B.** 18
- **C.** 74
- **D.** 6

**Kunci: C.** Tujuh puluh empat merupakan contoh negatif yang diputuskan negatif dengan benar, bukan seluruh negatif yang berjumlah delapan puluh.

## 5. Sedang

Akurasi model pada uji ini ialah ...

- **A.** 92 persen
- **B.** 90 persen
- **C.** 75 persen
- **D.** 80 persen

**Kunci: A.** Hasil benar 18+74=92 dari seratus contoh menghasilkan sembilan puluh dua persen.

## 6. Sedang

Recall kategori positif ialah ...

- **A.** 75 persen
- **B.** 92 persen
- **C.** 18 persen
- **D.** 90 persen

**Kunci: D.** Delapan belas positif ditemukan dari dua puluh positif acuan, sehingga 18/20=90 persen.

## 7. Sulit

Presisi kategori positif ialah ...

- **A.** 90 persen
- **B.** 75 persen
- **C.** 60 persen
- **D.** 92 persen

**Kunci: B.** Dari semua tanda positif ada 18 benar dan 6 keliru, sehingga 18/24=75 persen. Penyebutnya bukan semua positif acuan.

## 8. Sulit

Untuk latihan ini F1=2TP/(2TP+FP+FN). Nilainya ialah ...

- **A.** 9/11, sekitar 81,8 persen
- **B.** 18/100, yaitu 18 persen
- **C.** 90 persen tepat
- **D.** 82,5 persen tepat

**Kunci: A.** Pembilang 36 dan penyebut 36+6+2=44, jadi 36/44=9/11. Ini bukan rata-rata aritmetika presisi dan recall.

## 9. Sulit

Pengamat menghitung recall sebagai 18/24. Kesalahannya ialah ...

- **A.** Menjumlahkan semua hasil benar
- **B.** Menggunakan seluruh contoh sebagai penyebut akurasi
- **C.** Menghitung negatif benar sebagai positif
- **D.** Memakai banyak prediksi positif sebagai penyebut, sehingga yang dihitung presisi

**Kunci: D.** Definisi recall memakai semua positif acuan, yaitu TP+FN=20, bukan TP+FP=24.

## 10. Sulit

Jika kategori negatif lama kini disebut positif untuk pelaporan, prediksi dan acuan sama-sama ditukar. Apa yang tetap dan berubah?

- **A.** Semua metrik pasti tetap karena total sama
- **B.** Akurasi tetap 92 persen; recall positif baru 74/80=92,5 persen
- **C.** Akurasi menjadi 8 persen
- **D.** Recall baru selalu sama dengan presisi lama

**Kunci: B.** Penamaan positif menentukan kelompok yang diringkas recall. Akurasi tetap menghitung semua prediksi yang cocok dengan acuan.

---

**Bacaan 2**

Uji berisi 1.000 contoh, hanya 20 positif dan 980 negatif. Model A selalu memutuskan negatif. Model B memberi TP=15, FN=5, FP=30, TN=950. Akurasi menghitung semua benar dibagi total; recall menghitung positif ditemukan dibagi seluruh positif acuan. Pada skenario biaya, satu FN bernilai 5 unit dan satu FP 1 unit; biaya lain tidak dihitung.

## 11. Mudah

Jumlah positif acuan ialah ...

- **A.** 980
- **B.** 1.000
- **C.** 15
- **D.** 20

**Kunci: D.** Dua puluh merupakan seluruh contoh positif, terlepas dari keputusan tiap model.

## 12. Mudah

Keluaran A untuk setiap contoh ialah ...

- **A.** Negatif
- **B.** Bergantian tanpa aturan
- **C.** Tinjauan manusia
- **D.** Positif

**Kunci: A.** A secara eksplisit merupakan pembanding yang selalu memilih negatif.

## 13. Mudah

Banyak positif yang ditemukan A ialah ...

- **A.** 1.000
- **B.** 980
- **C.** 20
- **D.** 0

**Kunci: D.** Karena tidak pernah menandai positif, A tidak menemukan satu pun dari dua puluh positif.

## 14. Sedang

Akurasi A ialah ...

- **A.** 100 persen
- **B.** 2 persen
- **C.** 0 persen
- **D.** 98 persen

**Kunci: D.** A benar pada 980 negatif dari seribu, meskipun melewatkan semua dua puluh positif.

## 15. Sedang

Recall B ialah ...

- **A.** 50 persen
- **B.** 95 persen
- **C.** 75 persen
- **D.** 98 persen

**Kunci: C.** B menemukan lima belas dari dua puluh positif, sehingga tiga per empat atau tujuh puluh lima persen.

## 16. Sedang

Akurasi B ialah ...

- **A.** 75 persen
- **B.** 98 persen
- **C.** 96,5 persen
- **D.** 95 persen

**Kunci: C.** Hasil benar B=15+950=965 dari seribu contoh.

## 17. Sulit

Jika tujuan menekan biaya yang ditetapkan, model mana lebih baik pada data ini?

- **A.** B, biaya 55 dibanding A 100
- **B.** Keduanya berbiaya 100
- **C.** B, biaya 30 dibanding A 20
- **D.** A, karena akurasinya lebih tinggi

**Kunci: A.** A memiliki 20 FN dan 0 FP, biaya 100. B memiliki 5 FN dan 30 FP, biaya 25+30=55.

## 18. Sulit

Mengapa akurasi A yang tinggi tidak cukup menunjukkan tugas positif ditangani baik?

- **A.** Kelompok kecil selalu harus dihapus dari uji
- **B.** Kelompok negatif yang besar mendominasi total sementara semua positif terlewat
- **C.** Akurasi tidak dapat dihitung pada seribu contoh
- **D.** A sebenarnya menemukan dua puluh positif

**Kunci: B.** Ringkasan keseluruhan dapat menutupi kegagalan kategori yang penting. Metrik perlu mengikuti tujuan, bukan hanya memilih angka terbesar.

## 19. Sulit

Dengan presisi=TP/(TP+FP), presisi A menurut formula tanpa aturan tambahan ialah ...

- **A.** Tidak terdefinisi karena penyebut nol
- **B.** 20 persen karena ada dua puluh positif
- **C.** 100 persen karena tidak ada FP
- **D.** 0,98 karena akurasinya 98 persen

**Kunci: A.** A tidak memberi tanda positif sehingga TP dan FP sama-sama nol. Pelaporan kasus penyebut nol perlu aturan yang jelas, bukan nilai sempurna otomatis.

## 20. Sulit

Jika lingkungan baru memiliki proporsi positif berbeda, apa yang perlu ditinjau?

- **A.** Anggap akurasi 98 persen A pasti tetap
- **B.** Keterwakilan uji dan perilaku per kategori pada lingkungan baru
- **C.** Ubah semua label mengikuti proporsi lama
- **D.** Abaikan positif karena sebelumnya jarang

**Kunci: B.** Komposisi data dan kondisi penggunaan memengaruhi makna ringkasan. Hasil pada satu campuran tidak menjamin seluruh lingkungan.

---

**Bacaan 3**

Enam contoh memiliki pasangan (skor,acuan): A=(95,negatif), B=(85,positif), C=(75,positif), D=(65,negatif), E=(55,positif), F=(20,negatif). Kebijakan memprediksi positif jika skor minimal t, selain itu negatif. Calon t adalah 60,80,90. Skor lebih besar tidak dijamin selalu benar. TP,FP,FN,TN mengikuti definisi kecocokan prediksi dengan acuan.

## 21. Mudah

Banyak positif acuan ialah ...

- **A.** 2
- **B.** 4
- **C.** 3
- **D.** 6

**Kunci: C.** B, C, dan E berlabel positif, sehingga ada tiga.

## 22. Mudah

Pada t=60, contoh E diprediksi ...

- **A.** Selalu benar tanpa acuan
- **B.** Tidak memiliki keluaran
- **C.** Positif
- **D.** Negatif

**Kunci: D.** Skor E lima puluh lima di bawah enam puluh, sehingga kebijakan memberi negatif, walaupun acuannya positif.

## 23. Mudah

Contoh dengan skor tertinggi ialah ...

- **A.** F
- **B.** E
- **C.** A
- **D.** B

**Kunci: C.** A memiliki skor sembilan puluh lima, tetapi acuan A tetap negatif; besar skor tidak mengubah data acuan.

## 24. Sedang

Pada t=60, contoh yang diprediksi positif ialah ...

- **A.** A,B
- **B.** A saja
- **C.** B,C,E
- **D.** A,B,C,D

**Kunci: D.** Keempat skor pertama minimal enam puluh. E dan F di bawah batas.

## 25. Sedang

Pada t=60, TP dan FP berturut-turut ialah ...

- **A.** 2 dan 2
- **B.** 3 dan 1
- **C.** 1 dan 3
- **D.** 2 dan 1

**Kunci: A.** B serta C positif benar, sedangkan A serta D merupakan tanda positif keliru.

## 26. Sedang

Pada t=80, recall ialah ...

- **A.** 1/3
- **B.** 1
- **C.** 1/2
- **D.** 2/3

**Kunci: A.** Hanya B dari tiga positif acuan ditemukan; C dan E di bawah ambang baru.

## 27. Sulit

Presisi pada t=90 dibanding t=80 menjadi ...

- **A.** Naik dari 1/2 ke 1
- **B.** Tidak terdefinisi karena tidak ada prediksi positif
- **C.** Turun dari 1/2 ke 0
- **D.** Tetap 1/2

**Kunci: C.** Pada delapan puluh, A dan B dipilih dengan satu benar. Pada sembilan puluh hanya A dipilih dan acuannya negatif, sehingga presisi nol dengan penyebut satu.

## 28. Sulit

Apa yang dibuktikan contoh itu tentang menaikkan ambang?

- **A.** Recall pasti selalu meningkat
- **B.** Presisi tidak dijamin selalu meningkat pada setiap kumpulan data
- **C.** Semua skor menjadi salah jika ambang berubah
- **D.** Ambang tidak pernah memengaruhi keputusan

**Kunci: B.** Calon sembilan puluh memberi presisi lebih rendah daripada delapan puluh, sehingga membantah klaim peningkatan presisi yang mutlak.

## 29. Sulit

Biaya FP=1 dan FN=4, tanpa biaya lain. Calon berbiaya minimum ialah ...

- **A.** t=60, biaya 6
- **B.** Ketiganya biaya 6
- **C.** t=80, biaya 5
- **D.** t=90, biaya 1

**Kunci: A.** t60 memiliki 2 FP+1 FN, biaya 6; t80 1 FP+2 FN, biaya 9; t90 1 FP+3 FN, biaya 13.

## 30. Sulit

Akurasi t60 dan t80 sama-sama 3/6. Mengapa keputusan pemakaian tetap dapat berbeda?

- **A.** Kedua calon memiliki jenis dan jumlah kesalahan positif yang berbeda
- **B.** Akurasi sama berarti semua keluaran identik
- **C.** Semua metrik harus sama bila akurasi sama
- **D.** Total enam membuat biaya tidak dapat dihitung

**Kunci: A.** Ringkasan akurasi sama tidak menghilangkan perbedaan FN, FP, recall, dan konsekuensi yang relevan bagi tujuan.

---

**Bacaan 4**

Dua model diuji pada 20 contoh yang sama. Keduanya benar pada 14 contoh; hanya A benar pada 2; hanya B benar pada 3; keduanya salah pada 1. Setiap contoh masuk tepat satu kelompok. Label acuan sudah diperiksa. Tidak tersedia mekanisme yang dapat mengetahui sebelumnya model mana benar untuk satu contoh baru.

## 31. Mudah

Banyak contoh uji ialah ...

- **A.** 14
- **B.** 19
- **C.** 21
- **D.** 20

**Kunci: D.** Empat kelompok yang saling terpisah berjumlah 14+2+3+1=20.

## 32. Mudah

Banyak contoh ketika keduanya benar ialah ...

- **A.** 2
- **B.** 1
- **C.** 14
- **D.** 3

**Kunci: C.** Empat belas merupakan irisan keberhasilan, bukan total benar masing-masing model.

## 33. Mudah

Banyak contoh ketika keduanya salah ialah ...

- **A.** 5
- **B.** 3
- **C.** 2
- **D.** 1

**Kunci: D.** Satu contoh tidak dijawab benar oleh salah satu model menurut acuan yang tersedia.

## 34. Sedang

Banyak hasil benar A ialah ...

- **A.** 19
- **B.** 16
- **C.** 17
- **D.** 14

**Kunci: B.** A benar pada empat belas bersama ditambah dua yang hanya A benar, total enam belas.

## 35. Sedang

Akurasi B ialah ...

- **A.** 85 persen
- **B.** 95 persen
- **C.** 80 persen
- **D.** 70 persen

**Kunci: A.** B benar pada 14+3=17 dari dua puluh, sehingga delapan puluh lima persen.

## 36. Sedang

Selisih akurasi B dan A ialah ...

- **A.** 5 poin persentase
- **B.** 1 poin persentase
- **C.** 5 kali lipat
- **D.** 25 poin persentase

**Kunci: A.** A delapan puluh persen dan B delapan puluh lima persen, selisih lima poin persentase; ini berbeda dari pertambahan relatif.

## 37. Sulit

Jika pemilih sempurna secara hipotetis selalu mengambil jawaban benar bila salah satu model benar, maksimum benar ialah ...

- **A.** 16 dari 20
- **B.** 20 dari 20
- **C.** 19 dari 20
- **D.** 17 dari 20

**Kunci: C.** Gabungan keberhasilan 14+2+3=19. Satu contoh keduanya salah tidak dapat diperbaiki hanya dengan memilih salah satu jawaban yang ada.

## 38. Sulit

Mengapa angka hipotetis 19 tidak boleh langsung dilaporkan sebagai hasil sistem gabungan yang siap digunakan?

- **A.** Semua gabungan model pasti tidak dapat dibuat
- **B.** Dua model selalu memberi jawaban sama
- **C.** Mekanisme pemilih benar belum tersedia atau diuji
- **D.** Label acuan tidak boleh digunakan untuk analisis

**Kunci: C.** Batas kemungkinan dengan pengetahuan acuan tidak sama dengan kinerja aturan pemilihan yang dapat dijalankan pada contoh baru.

## 39. Sulit

B lebih akurat keseluruhan. Apakah B benar pada semua contoh yang A jawab benar?

- **A.** Tidak, karena B tidak benar pada satu pun contoh
- **B.** Tidak, ada 2 contoh hanya A benar
- **C.** Ya, karena 17 lebih besar dari 16
- **D.** Ya, karena data ujinya sama

**Kunci: B.** Rincian berpasangan menunjukkan model yang lebih baik secara total masih dapat kehilangan keberhasilan model lain pada contoh tertentu.

## 40. Sulit

Apa yang belum dibuktikan oleh hasil ini?

- **A.** Ada contoh yang keduanya salah
- **B.** B pasti lebih baik pada seluruh lingkungan di luar uji
- **C.** B lebih banyak benar pada dua puluh contoh ini
- **D.** Ada contoh yang hanya A benar

**Kunci: B.** Cakupan terbatas tidak menjamin keunggulan universal. Hasil tetap berguna sebagai bukti untuk konteks yang diamati.

---

**Bacaan 5**

Empat nilai acuan adalah [10,20,30,40]. Perkiraan P=[12,18,31,39], Q=[10,20,30,46]. Galat bertanda=perkiraan−acuan. MAE adalah rata-rata nilai mutlak galat; MSE adalah rata-rata kuadrat galat. Nilai acuan dan perkiraan menggunakan satuan besaran yang sama, dan tidak ada nilai hilang.

## 41. Mudah

Galat bertanda P pada contoh pertama ialah ...

- **A.** 2
- **B.** 12
- **C.** 10
- **D.** −2

**Kunci: A.** Dua belas dikurangi sepuluh menghasilkan dua. Tanda menunjukkan arah penyimpangan menurut definisi.

## 42. Mudah

Galat Q pada contoh terakhir ialah ...

- **A.** 40
- **B.** 46
- **C.** −6
- **D.** 6

**Kunci: D.** Empat puluh enam dikurangi empat puluh adalah enam, bukan besar nilai acuannya.

## 43. Mudah

Banyak contoh untuk pembagi rata-rata ialah ...

- **A.** 10
- **B.** 4
- **C.** 2
- **D.** 40

**Kunci: B.** Ada empat pasangan acuan dan perkiraan yang harus dibandingkan pada masing-masing model.

## 44. Sedang

Galat bertanda P berturut-turut ialah ...

- **A.** [2,−2,1,−1]
- **B.** [2,2,1,1]
- **C.** [12,18,31,39]
- **D.** [−2,2,−1,1]

**Kunci: A.** Definisi perkiraan dikurangi acuan memberi dua,minus dua,satu,minus satu. Nilai mutlak baru dipakai pada MAE.

## 45. Sedang

MAE P ialah ...

- **A.** 2,5
- **B.** 0
- **C.** 1,5
- **D.** 6

**Kunci: C.** Jumlah galat mutlak 2+2+1+1=6 dibagi empat menghasilkan satu koma lima.

## 46. Sedang

MAE Q ialah ...

- **A.** 6
- **B.** 0
- **C.** 9
- **D.** 1,5

**Kunci: D.** Galat Q nol,nol,nol,enam. Jumlah mutlak enam dibagi empat sama dengan satu koma lima.

## 47. Sulit

Rata-rata galat bertanda P ialah 0. Mengapa itu bukan bukti semua perkiraan tepat?

- **A.** P sama persis dengan seluruh acuan
- **B.** Nol tidak dapat muncul dari penjumlahan
- **C.** MAE harus selalu sama dengan galat bertanda rata-rata
- **D.** Galat positif dan negatif saling meniadakan dalam jumlah

**Kunci: D.** Ukuran bertanda dapat menyembunyikan besar kesalahan. P memiliki empat penyimpangan meskipun jumlah bertandanya nol.

## 48. Sulit

MSE P dan Q berturut-turut ialah ...

- **A.** 1,5 dan 1,5
- **B.** 2,5 dan 9
- **C.** 10 dan 36
- **D.** 0 dan 6

**Kunci: B.** P memiliki kuadrat 4+4+1+1=10, dibagi empat 2,5. Q berjumlah kuadrat 36, dibagi empat 9. MSE memakai satuan kuadrat besaran asal.

## 49. Sulit

Jika syarat tambahan galat mutlak tiap contoh paling banyak 3, model yang memenuhi ialah ...

- **A.** Q saja
- **B.** P saja
- **C.** Keduanya
- **D.** Tidak ada

**Kunci: B.** P memiliki galat maksimum dua, Q enam. Kesamaan MAE belum menunjukkan pemenuhan batas setiap kasus.

## 50. Sulit

Apa pelajaran perbandingan P dan Q?

- **A.** MSE tidak bergantung besar galat
- **B.** MAE sama menjamin semua galat identik
- **C.** Hasil nol pada tiga contoh menjamin seluruh tujuan terpenuhi
- **D.** Ukuran ringkasan sama dapat menyembunyikan pola dan galat terbesar yang berbeda

**Kunci: D.** Pemilihan ukuran perlu sesuai tujuan. Rata-rata, sebaran, dan batas kasus tidak dapat dipertukarkan tanpa alasan.

---

**Bacaan 6**

Dua jenis perangkat diuji: X sebanyak 80 contoh, Y 20. Model A benar 72 pada X dan 8 pada Y. Model B benar 64 pada X dan 16 pada Y. Semua contoh memiliki satu acuan yang diperiksa. Kebijakan penggunaan pada soal mensyaratkan proporsi benar minimal 70 persen pada setiap jenis perangkat.

## 51. Mudah

Banyak contoh seluruhnya ialah ...

- **A.** 80
- **B.** 120
- **C.** 100
- **D.** 20

**Kunci: C.** Dua kelompok berisi delapan puluh dan dua puluh contoh, total seratus.

## 52. Mudah

Banyak hasil benar A pada Y ialah ...

- **A.** 16
- **B.** 20
- **C.** 8
- **D.** 72

**Kunci: C.** Delapan merupakan keberhasilan A di kelompok Y, bukan seluruh kelompok atau hasil model B.

## 53. Mudah

Syarat kebijakan diterapkan pada ...

- **A.** Setiap jenis perangkat
- **B.** Model yang namanya pertama
- **C.** Total saja tanpa rincian
- **D.** Perangkat dengan contoh terbanyak saja

**Kunci: A.** Syarat minimal dinyatakan perkelompok sehingga hasil gabungan belum cukup menentukan kelayakan.

## 54. Sedang

Proporsi benar A pada X dan Y ialah ...

- **A.** 70 persen dan 70 persen
- **B.** 90 persen dan 40 persen
- **C.** 80 persen dan 80 persen
- **D.** 72 persen dan 8 persen

**Kunci: B.** 72/80=90 persen, 8/20=40 persen. Jumlah berhasil harus dibandingkan dengan penyebut kelompoknya.

## 55. Sedang

Proporsi benar B pada X dan Y ialah ...

- **A.** 70 persen dan 90 persen
- **B.** 64 persen dan 16 persen
- **C.** 90 persen dan 40 persen
- **D.** 80 persen dan 80 persen

**Kunci: D.** 64/80 dan 16/20 sama-sama delapan puluh persen.

## 56. Sedang

Akurasi gabungan A dan B ialah ...

- **A.** A 72 persen, B 64 persen
- **B.** Keduanya 80 persen
- **C.** A 40 persen, B 80 persen
- **D.** A 90 persen, B 80 persen

**Kunci: B.** A benar 72+8=80, B 64+16=80, masing-masing dari seratus contoh.

## 57. Sulit

Model yang memenuhi kebijakan pada data ini ialah ...

- **A.** Tidak ada
- **B.** Keduanya
- **C.** B saja
- **D.** A saja

**Kunci: C.** A gagal batas tujuh puluh persen pada Y, sedangkan kedua kelompok B delapan puluh persen.

## 58. Sulit

Mengapa memilih hanya berdasarkan akurasi gabungan dapat melewatkan masalah A?

- **A.** Hasil Y otomatis tidak sah karena lebih sedikit
- **B.** Akurasi gabungan A salah hitung
- **C.** Semua kelompok harus memiliki jumlah identik
- **D.** Kelompok X yang besar menutupi hasil Y yang jauh lebih rendah

**Kunci: D.** Ringkasan keseluruhan berbobot jumlah contoh dapat menyamarkan kekurangan kelompok tertentu yang tetap penting menurut tujuan.

## 59. Sulit

Dengan 20 contoh Y tetap, berapa tambahan kasus A yang semula salah harus menjadi benar agar mencapai 70 persen pada Y?

- **A.** 6
- **B.** 8
- **C.** 4
- **D.** 14

**Kunci: A.** Tujuh puluh persen dari dua puluh ialah empat belas benar. Saat ini delapan, perlu enam perbaikan kasus tanpa mengubah penyebut.

## 60. Sulit

Jika tujuan berubah menjadi rata-rata dua proporsi kelompok berbobot sama, nilai A dan B ialah ...

- **A.** 80 persen dan 80 persen
- **B.** 40 persen dan 80 persen
- **C.** 65 persen dan 80 persen
- **D.** 90 persen dan 80 persen

**Kunci: C.** A=(90+40)/2=65 persen; B=(80+80)/2=80 persen. Ini ukuran berbeda dari menggabung seratus contoh.

---

**Bacaan 7**

Sepuluh kejadian diuji. Lima diberi perkiraan peluang positif 0,2; dari kelimanya satu benar-benar positif. Lima lainnya diberi 0,8; empat benar-benar positif. Keputusan positif jika perkiraan minimal 0,5. Untuk pembahasan ini, kecocokan peluang kelompok membandingkan angka perkiraan dengan frekuensi positif di kelompok yang sama; contoh kecil tidak menjamin perilaku semua kejadian masa depan.

## 61. Mudah

Banyak kejadian dalam kelompok perkiraan 0,2 ialah ...

- **A.** 2
- **B.** 5
- **C.** 10
- **D.** 1

**Kunci: B.** Setiap kelompok memuat lima kejadian; satu adalah banyak positif yang benar-benar terjadi pada kelompok rendah.

## 62. Mudah

Kelompok perkiraan 0,8 diputuskan ...

- **A.** Tidak memiliki kategori
- **B.** Positif
- **C.** Negatif
- **D.** Selalu acuan salah

**Kunci: B.** Nol koma delapan mencapai batas nol koma lima, sehingga kebijakan memberi positif.

## 63. Mudah

Kelompok perkiraan 0,2 diputuskan ...

- **A.** Selalu pasti benar
- **B.** Positif
- **C.** Tinjauan wajib yang tidak dinyatakan
- **D.** Negatif

**Kunci: D.** Nol koma dua berada di bawah batas. Keputusan negatif tidak berarti setiap contoh di dalamnya benar-benar negatif.

## 64. Sedang

Banyak keputusan benar seluruhnya ialah ...

- **A.** 8
- **B.** 5
- **C.** 6
- **D.** 10

**Kunci: A.** Kelompok rendah memiliki empat negatif benar; kelompok tinggi empat positif benar. Total delapan.

## 65. Sedang

Akurasi keputusan pada contoh ialah ...

- **A.** 20 persen
- **B.** 100 persen
- **C.** 50 persen
- **D.** 80 persen

**Kunci: D.** Delapan dari sepuluh keputusan cocok dengan acuan, menghasilkan delapan puluh persen.

## 66. Sedang

Frekuensi positif teramati pada kelompok 0,8 ialah ...

- **A.** 4/5=0,8
- **B.** 1/5=0,2
- **C.** 4/10=0,4
- **D.** 5/5=1

**Kunci: A.** Empat dari lima anggota kelompok tinggi positif; penyebutnya kelompok yang sedang dinilai.

## 67. Sulit

Semua perkiraan rendah diganti 0,49 dan tinggi 0,51, batas tetap 0,5. Apa yang terjadi pada keputusan kelas?

- **A.** Tidak ada keputusan dapat dihitung
- **B.** Tetap sama walaupun angka perkiraan peluang berubah
- **C.** Seluruh keputusan otomatis berbalik
- **D.** Akurasi pasti menjadi seratus persen

**Kunci: B.** Kedua kelompok tetap di sisi batas yang sama. Kecocokan kelas dan makna angka peluang merupakan dua aspek berbeda.

## 68. Sulit

Mengapa akurasi yang sama tidak menjamin kecocokan angka peluang yang sama?

- **A.** Semua angka di atas 0,5 selalu setara untuk setiap tujuan
- **B.** Akurasi memuat seluruh nilai peluang secara lengkap
- **C.** Frekuensi kelompok harus diubah mengikuti model
- **D.** Nilai 0,49 dan 0,51 dapat memberi kelas sama dengan 0,2 dan 0,8 meski berbeda dari frekuensi kelompok

**Kunci: D.** Keputusan memakai batas, sedangkan penilaian peluang memperhatikan besar angka. Informasi yang diperlukan tidak identik.

## 69. Sulit

Apakah dua kelompok yang cocok pada sepuluh kejadian membuktikan peluang model selalu tepat?

- **A.** Ya, karena semua perkiraan memiliki satu desimal
- **B.** Ya, karena akurasi sudah delapan puluh persen
- **C.** Tidak, jumlah kecil dan cakupan terbatas masih membatasi kesimpulan
- **D.** Tidak, karena kecocokan kelompok tidak pernah berguna

**Kunci: C.** Pengamatan memberi bukti pada kelompok yang diuji, tetapi belum menjamin seluruh konteks serta variasi di luar sampel kecil.

## 70. Sulit

Mengapa perkiraan 0,8 tidak berarti setiap satu kejadian pasti positif?

- **A.** Semua hasil individu selalu negatif
- **B.** Angka peluang menentukan acuan secara paksa
- **C.** Nol koma delapan sama dengan nol
- **D.** Peluang kelompok bukan kepastian hasil individu

**Kunci: D.** Bahkan kelompok yang frekuensinya cocok dapat memuat hasil negatif. Perkiraan tidak menghapus ketidakpastian kejadian tertentu.

---

**Bacaan 8**

Tim memilih model dengan memakai 20 contoh validasi berlabel. Versi awal benar 18; versi baru yang dipilih setelah beberapa percobaan benar 19 pada kumpulan yang sama. Keputusan benar/salah dihitung terhadap acuan yang tidak berubah. Contoh uji akhir yang terpisah belum dipakai. Angka ini tidak menyatakan contoh mana yang berubah benar atau salah.

## 71. Mudah

Peran 20 contoh yang dipakai memilih versi ialah ...

- **A.** Validasi atau pemilihan rancangan
- **B.** Data tanpa label
- **C.** Seluruh lingkungan penggunaan
- **D.** Uji akhir yang tidak pernah disentuh

**Kunci: A.** Kumpulan digunakan untuk menilai pilihan selama pengembangan, sehingga tidak boleh dianggap masih terpisah dari pemilihan.

## 72. Mudah

Banyak benar versi awal ialah ...

- **A.** 1
- **B.** 18
- **C.** 19
- **D.** 20

**Kunci: B.** Delapan belas merupakan capaian awal pada kumpulan validasi yang disebut.

## 73. Mudah

Banyak benar versi baru pada validasi ialah ...

- **A.** 20
- **B.** 18
- **C.** 2
- **D.** 19

**Kunci: D.** Sembilan belas dari dua puluh benar pada pengukuran versi yang baru dipilih.

## 74. Sedang

Akurasi validasi awal dan baru ialah ...

- **A.** 18 persen dan 19 persen
- **B.** 80 persen dan 90 persen
- **C.** 90 persen dan 95 persen
- **D.** 95 persen dan 100 persen

**Kunci: C.** 18/20=90 persen, 19/20=95 persen. Penyebut sama perlu dipertahankan.

## 75. Sedang

Kenaikan jumlah benar bersih ialah ...

- **A.** 2 contoh
- **B.** 1 contoh
- **C.** 5 contoh
- **D.** 19 contoh

**Kunci: B.** Sembilan belas dikurangi delapan belas sama dengan satu, tetapi ini belum menunjukkan semua peralihan kasus secara rinci.

## 76. Sedang

Bukti yang perlu digunakan untuk evaluasi akhir sesuai rancangan ialah ...

- **A.** Contoh relevan yang terpisah dari pemilihan versi
- **B.** Hanya versi yang paling sering diuji
- **C.** Salinan validasi yang hanya diganti nama
- **D.** Hanya banyak parameter model

**Kunci: A.** Pemisahan peran membantu menilai kinerja pada data yang tidak dipakai berulang untuk memilih perbaikan.

## 77. Sulit

Apakah kenaikan bersih satu membuktikan tidak ada contoh yang memburuk?

- **A.** Ya, karena jumlah benar meningkat
- **B.** Tidak, karena seluruh dua puluh pasti berubah salah
- **C.** Tidak, dua bisa membaik dan satu memburuk sehingga bersihnya satu
- **D.** Ya, semua perubahan kasus pasti positif

**Kunci: C.** Jumlah total tidak menentukan irisan hasil. Pola dua perbaikan dan satu penurunan konsisten dengan 18 menjadi 19 benar.

## 78. Sulit

Dengan banyak benar awal 18 dan baru 19 pada 20 contoh, maksimum contoh yang berubah status benar/salah ialah ...

- **A.** 20
- **B.** 1
- **C.** 3
- **D.** 19

**Kunci: C.** Kesalahan awal dua dan baru satu dapat berada pada contoh berbeda, menghasilkan dua membaik serta satu memburuk, total tiga perubahan status.

## 79. Sulit

Mengapa mengulang pemilihan pada validasi yang sama dapat membuat hasilnya terlalu optimistis?

- **A.** Semua validasi selalu harus tidak berlabel
- **B.** Rancangan dapat makin menyesuaikan kekhasan kumpulan yang dipakai memilih
- **C.** Kenaikan angka selalu membuktikan kinerja dunia nyata sama
- **D.** Setiap pengulangan otomatis menghapus label

**Kunci: B.** Data pemilihan bukan penilaian akhir yang sepenuhnya terpisah dari keputusan pengembangan.

## 80. Sulit

Laporan yang paling jujur setelah memilih versi baru menyatakan ...

- **A.** Seluruh data akhir sudah teruji meskipun belum digunakan
- **B.** Seratus persen karena hanya satu yang salah
- **C.** 95 persen pada validasi yang dipakai memilih; hasil uji akhir belum tersedia
- **D.** 95 persen pasti berlaku pada seluruh pengguna

**Kunci: C.** Pernyataan perlu menyebut peran data dan cakupan bukti, tanpa mengubah hasil pemilihan menjadi jaminan penggunaan umum.

---

**Bacaan 9**

Model dinilai pada 50 contoh terhadap label sementara. Awalnya 42 cocok dan 8 tidak cocok. Audit sumber kemudian menemukan: pada 5 dari 8 ketidakcocokan, label sementara salah dan prediksi model sesuai acuan final; pada 1 dari 42 kecocokan, label sementara salah sehingga prediksi menjadi salah terhadap acuan final. Label lain tetap, prediksi model tidak berubah.

## 81. Mudah

Jumlah contoh uji ialah ...

- **A.** 8
- **B.** 42
- **C.** 6
- **D.** 50

**Kunci: D.** Lima puluh merupakan seluruh kesempatan penilaian, bukan jumlah benar atau jumlah label yang diperbaiki.

## 82. Mudah

Jumlah cocok pada pemeriksaan awal ialah ...

- **A.** 46
- **B.** 47
- **C.** 42
- **D.** 8

**Kunci: C.** Catatan awal menunjukkan empat puluh dua kecocokan terhadap label sementara, yang kemudian diaudit.

## 83. Mudah

Yang berubah selama audit dalam kasus ini ialah ...

- **A.** Jumlah contoh menjadi lima puluh enam
- **B.** Acuan label tertentu
- **C.** Seluruh prediksi model
- **D.** Semua label tanpa pengecualian

**Kunci: B.** Stimulus menegaskan prediksi tetap dan hanya sejumlah label dikoreksi berdasarkan sumber final.

## 84. Sedang

Akurasi awal terhadap label sementara ialah ...

- **A.** 92 persen
- **B.** 84 persen
- **C.** 16 persen
- **D.** 42 persen

**Kunci: B.** Empat puluh dua dari lima puluh adalah delapan puluh empat persen.

## 85. Sedang

Jumlah benar terhadap acuan final ialah ...

- **A.** 46
- **B.** 47
- **C.** 48
- **D.** 41

**Kunci: A.** Empat puluh dua ditambah lima kecocokan baru lalu dikurangi satu yang berubah salah menghasilkan empat puluh enam.

## 86. Sedang

Akurasi terhadap acuan final ialah ...

- **A.** 94 persen
- **B.** 92 persen
- **C.** 84 persen
- **D.** 96 persen

**Kunci: B.** Empat puluh enam dibagi lima puluh menghasilkan sembilan puluh dua persen.

## 87. Sulit

Mengapa perubahan skor tidak membuktikan model telah dilatih ulang lebih baik?

- **A.** Setiap kenaikan skor pasti mengubah parameter
- **B.** Label final tidak boleh memengaruhi penilaian
- **C.** Prediksi tetap; perubahan berasal dari acuan penilaian yang dikoreksi
- **D.** Jumlah contoh bertambah sehingga hasil otomatis naik

**Kunci: C.** Kinerja terukur bergantung kecocokan prediksi dan acuan. Perubahan satu sisi perlu dibedakan dari perubahan model.

## 88. Sulit

Berapa ketidakcocokan akhir terhadap acuan final?

- **A.** 4
- **B.** 3
- **C.** 5
- **D.** 8

**Kunci: A.** Dari delapan awal, lima menjadi benar sehingga tersisa tiga; satu dari kelompok awal benar menjadi salah, total empat.

## 89. Sulit

Mengapa menyetel model agar selalu cocok dengan label sementara tanpa audit dapat keliru?

- **A.** Model harus selalu dianggap benar tanpa sumber
- **B.** Model dapat dipaksa mengikuti sebagian acuan yang salah
- **C.** Kesamaan label tidak pernah dapat dipakai evaluasi
- **D.** Setiap label sementara pasti salah seluruhnya

**Kunci: B.** Penelusuran kualitas acuan penting sebelum menganggap setiap ketidakcocokan sebagai kesalahan model.

## 90. Sulit

Catatan evaluasi perlu menyimpan ...

- **A.** Penghapusan seluruh hasil awal tanpa jejak
- **B.** Hanya skor akhir tanpa versi label
- **C.** Versi acuan, alasan koreksi, dan hubungan hasil lama dengan hasil final
- **D.** Hanya banyak berkas foto

**Kunci: C.** Riwayat memungkinkan perubahan skor dipahami dan diperiksa, tanpa menyamarkan sumber serta waktu koreksi.

---

**Bacaan 10**

Sistem menangani 10 contoh. Delapan diputuskan otomatis; tujuh dari delapan benar dan satu salah terhadap acuan. Dua dikirim ke petugas dan setelah tinjauan keduanya benar. Cakupan otomatis=jumlah diputuskan otomatis/total. Akurasi otomatis=benar otomatis/jumlah otomatis. Akurasi akhir menghitung seluruh keputusan setelah tinjauan selesai.

## 91. Mudah

Banyak keputusan otomatis ialah ...

- **A.** 8
- **B.** 2
- **C.** 10
- **D.** 7

**Kunci: A.** Delapan adalah jumlah kasus yang diputuskan tanpa tahap tinjauan, bukan semua hasil yang benar.

## 92. Mudah

Banyak kasus yang ditinjau petugas ialah ...

- **A.** 7
- **B.** 1
- **C.** 2
- **D.** 8

**Kunci: C.** Dua kasus menggunakan jalur tinjauan sesuai rancangan yang dinyatakan.

## 93. Mudah

Banyak benar pada bagian otomatis ialah ...

- **A.** 7
- **B.** 10
- **C.** 8
- **D.** 9

**Kunci: A.** Dari delapan keputusan otomatis, tujuh benar dan satu salah.

## 94. Sedang

Cakupan otomatis ialah ...

- **A.** 70 persen
- **B.** 80 persen
- **C.** 90 persen
- **D.** 87,5 persen

**Kunci: B.** Delapan dibagi seluruh sepuluh contoh memberi delapan puluh persen; ini bukan ketepatan keputusan otomatis.

## 95. Sedang

Akurasi otomatis ialah ...

- **A.** 90 persen
- **B.** 70 persen
- **C.** 80 persen
- **D.** 87,5 persen

**Kunci: D.** Tujuh benar dari delapan otomatis menghasilkan tujuh per delapan atau delapan puluh tujuh koma lima persen.

## 96. Sedang

Akurasi akhir seluruh alur ialah ...

- **A.** 100 persen
- **B.** 90 persen
- **C.** 80 persen
- **D.** 87,5 persen

**Kunci: B.** Tujuh benar otomatis ditambah dua benar setelah tinjauan menjadi sembilan dari sepuluh.

## 97. Sulit

Jika satu dari dua tinjauan ternyata salah, sementara hasil otomatis tetap, akurasi akhir menjadi ...

- **A.** 87,5 persen
- **B.** 70 persen
- **C.** 90 persen
- **D.** 80 persen

**Kunci: D.** Benar akhir tujuh otomatis ditambah satu tinjauan sama dengan delapan dari sepuluh.

## 98. Sulit

Mengapa akurasi otomatis 87,5 persen tidak boleh disebut hasil untuk seluruh sepuluh tanpa penjelasan?

- **A.** Angka persen tidak dapat dipakai dua kali
- **B.** Tujuh hasil benar tidak dapat dibandingkan dengan delapan
- **C.** Penyebutnya hanya delapan kasus yang dipilih otomatis
- **D.** Dua kasus tinjauan wajib selalu dihitung salah

**Kunci: C.** Seleksi kasus memengaruhi cakupan laporan. Bagian otomatis dan seluruh alur harus dibedakan dengan penyebut yang tepat.

## 99. Sulit

Petugas hanya sanggup meninjau satu kasus per periode, tetapi kebijakan mengirim dua. Apa yang perlu diperiksa?

- **A.** Kelayakan kapasitas dan rancangan alur sebelum menjanjikan semua keputusan selesai
- **B.** Anggap satu kasus sisa pasti benar otomatis
- **C.** Sebut akurasi seratus persen karena beban kecil
- **D.** Hapus kasus yang tidak tertangani dari total tanpa catatan

**Kunci: A.** Kinerja sistem mencakup kemampuan menyelesaikan alur, bukan hanya ketepatan pada kasus yang telah ditangani.

## 100. Sulit

Laporan yang paling lengkap memisahkan ...

- **A.** Hanya kecepatan perangkat tanpa hasil
- **B.** Hanya satu persen tertinggi yang tersedia
- **C.** Cakupan otomatis, ketepatan otomatis, beban tinjauan, dan hasil akhir
- **D.** Hanya banyak prediksi positif

**Kunci: C.** Beberapa ukuran menjawab aspek berbeda. Pelaporan terpisah membantu pembaca memahami manfaat dan keterbatasan alur penggunaan.
