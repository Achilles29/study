# Ansambel sederhana — Seni Musik kelas 3 SD

1. Materi 07, semester 2. [impor.csv](impor.csv) memuat 100 butir: 30 mudah, 30 sedang, 40 sulit; seluruhnya mempunyai empat opsi, kunci, dan pembahasan.
2. [naskah.txt](naskah.txt) menyimpan kunci di kolom ketiga sebelum pengacakan. Kode kelas `sd_3`, mapel `seni-musik`; soal sulit memakai tingkat `advanced`, lainnya `basic`.
3. Fokusnya hubungan antarbagian: ketukan dan giliran, pandangan pada isyarat, pembagian alat/peran, keseimbangan, koordinasi gabungan, serta diagnosis dari data latihan. [RESEARCH.md](RESEARCH.md) mencatat dasar Fase B dan batas pengayaan.
4. Tiga putaran kurasi mencakup lingkup/semester, penyelesaian ulang seluruh kunci dan syarat, serta keterbacaan/duplikasi/pengecoh. Dua soal sedang yang terlalu mirip hitungan pendahuluan diganti; soal sulit yang semula hanya membaca satu masalah ditulis ulang menjadi gabungan dua hasil uji.
5. [verify.py](verify.py) memeriksa 37 model terbatas berupa penugasan, irisan waktu, jadwal, pertukaran tugas, dan jumlah revisi. Hasil itu membantu pemeriksaan kunci tertentu, bukan pengukuran kesulitan psikometrik atau bukti kemampuan praktik.
6. Penjelasan tidak mengandalkan nomor urut opsi sebelum pengacakan. Semua data tersedia dalam teks; tidak ada gambar/audio yang belum disertakan.
7. Penulis belum mengimpor ke basis data. Pengelola utama meninjau checksum pada [review.json](review.json) sebelum impor dan pemeriksaan hasilnya.

8. Setelah review pusat, butir 64/71/88 diganti: menunggu frasa pertanyaan lengkap setelah pengulangan, memeriksa respons terhadap acuan yang terlalu awal, dan menyelidiki hubungan pasangan yang bermasalah tanpa langsung menyalahkan satu pemain. Pendengar tetap pada perbandingan 75 dibuat eksplisit.
