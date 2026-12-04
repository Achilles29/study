# Kreasi pola musik — Seni Musik kelas 3 SD

1. Materi 06, semester 2. [impor.csv](impor.csv) memuat 100 soal: 30 mudah, 30 sedang, dan 40 sulit. Setiap soal mempunyai empat pilihan, kunci, dan pembahasan.
2. [naskah.txt](naskah.txt) menyimpan jawaban benar di kolom ketiga sebelum pengacakan opsi. CSV menggunakan kode kelas `sd_3`, mapel `seni-musik`, tingkat `advanced` untuk sulit dan `basic` untuk lainnya.
3. Riset dan batas pengayaan dicatat dalam [RESEARCH.md](RESEARCH.md). Beberapa soal memakai kartu bunyi atau perbandingan hasil uji. Semua petunjuk tersedia dalam teks tanpa gambar/audio tambahan.
4. Tiga putaran kurasi mencakup kesesuaian lingkup/semester, penyelesaian ulang kunci bersama seluruh syarat, serta keterbacaan, pengecoh, variasi, dan duplikasi. Satu rancangan kartu yang semula mustahil diperbaiki menjadi tujuh ketukan dengan tiga susunan yang dapat diperiksa.
5. [verify.py](verify.py) mengecek 40 model terbatas: enumerasi susunan, durasi, transformasi, irisan suara, pengendalian variabel, dan jarak revisi. Model membantu memeriksa hasil tertentu; model tidak mengukur validitas psikometrik ataupun mutu artistik penampilan nyata.
6. Draf yang sekadar mengganti jumlah jeda diganti dengan menelaah kelengkapan catatan irama. Pengecoh tidak berkaitan pada soal konsep diganti opsi musikal. Pada soal sulit, pemenuhan satu syarat saja belum cukup jika ada syarat lain.
7. Penulis belum melakukan impor. [review.json](review.json) mencatat checksum yang dapat ditinjau sebelum pengelola utama melakukan impor dan pemeriksaan hasilnya.
