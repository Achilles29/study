# Notasi sederhana — Seni Musik kelas 3 SD

1. Semester 1, materi 02; tersedia 100 soal: 30 mudah, 30 sedang, 40 sulit. Semua memiliki empat pilihan, kunci, dan pembahasan dalam [impor.csv](impor.csv).
2. [naskah.txt](naskah.txt) menyimpan naskah tiap butir dengan jawaban benar pada kolom ketiga sebelum pengacakan opsi. [RESEARCH.md](RESEARCH.md) mencatat sumber dan legenda durasi.
3. Tiga putaran kurasi mencakup ruang lingkup Fase B, penyelesaian serta kunci, lalu ambiguitas/pengulangan dan tingkat penalaran. [verify.py](verify.py) memeriksa model simbol dan kombinasi pilihan secara independen pada 37 pertanyaan.
4. Kurasi memperbaiki tiga draf bermasalah: perbandingan awal bunyi yang semula sama, serta dua soal susunan yang semula mempunyai beberapa pilihan benar. Versi final menambahkan syarat yang dapat dipenuhi dan mengecek semua opsi dengan model.
5. Soal sulit yang hanya membedakan simbol tahan dan pengulangan diperkuat menjadi perbandingan beberapa tahap dan diagnosis dua catatan salah. Paket belum diimpor oleh penulis; checksum yang telah dikurasi ada dalam `review.json`.
