# Melempar dan menangkap — kelas 2 SD

1. Materi 3, semester 1; PJOK Fase A. CSV memakai master `penjaskes`, kelas `sd_2`.
2. Ada 100 soal: 30 mudah, 30 sedang, 40 sulit. Soal sulit menggabungkan aturan, bukti, urutan, batas, atau alternatif.
3. Baca [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), periksa [CSV impor](impor.csv), serta [gambar sasaran](gambar/sasaran-tiga-zona.png). Satu PNG dipakai tujuh soal; penanda T tepat pada garis batas zona C.
4. [Riset](RESEARCH.md) menjelaskan sumber primer teknik gerak, CP, serta batas penggunaan simulasi. [Rekaman kurasi](review.json) memuat satu pembacaan nyata 100 set/400 opsi dan pembacaan ulang 17 set berubah.
5. Pemeriksaan terarah `python verify_models.py` meluluskan 36 model berhingga. Empat sulit kualitatif diperiksa manual; model tidak menggantikan penilaian bahasa, keamanan, atau semantik.
6. Impor terpusat oleh pengelola utama. Penulis tidak menulis database. Berkas sumber `naskah.txt`, pembangun dan SVG disertakan untuk peninjauan; jangan membangun ulang paket yang sudah terbit.
