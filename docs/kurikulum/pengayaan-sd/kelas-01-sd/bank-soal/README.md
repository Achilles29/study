# Bank Soal Pengayaan SD Kelas 1

Paket ini disusun per jalur dan per unit materi yang tercantum dalam [kurikulum pengayaan kelas 1](../README.md). Setiap topik ditargetkan berisi 100 soal pilihan ganda: 30 mudah, 30 sedang, dan 40 sulit. Tingkat sulit menguji penalaran lebih dalam dengan konsep yang tetap sesuai kelas 1; soal tidak mengambil materi abstrak dari kelas lebih tinggi.

## Cakupan paket

1. `pengayaan-sains-olimpiade-ipa/` — pengamatan, makhluk hidup, benda, cuaca, gerak, dan penyelidikan sederhana.
2. `pengayaan-sosial-olimpiade-ips/` — keluarga, komunitas, ruang, waktu, kebutuhan, dan kegiatan ekonomi.
3. `informatika-dan-literasi-digital/` — perangkat, informasi, data sederhana, privasi, dan keamanan.
4. `logika-dan-berpikir-kritis/` — pola, petunjuk, bukti, data, alasan, dan keputusan.
5. `koding-dan-kecerdasan-artifisial-pradasar/` — algoritma tanpa perangkat, pola, pengujian, pengantar AI, dan keselamatan.

## Status paket

Paket sudah lengkap: 8 topik untuk tiap jalur, total 40 topik dan 4.000 soal. Setiap topik berisi 100 soal dengan pembagian 30 mudah, 30 sedang, dan 40 sulit.

- [Pengayaan Sains/IPA](./pengayaan-sains-olimpiade-ipa/) — 8 topik, 800 soal.
- [Pengayaan Sosial/IPS](./pengayaan-sosial-olimpiade-ips/) — 8 topik, 800 soal.
- [Informatika dan Literasi Digital](./informatika-dan-literasi-digital/) — 8 topik, 800 soal.
- [Logika dan Berpikir Kritis](./logika-dan-berpikir-kritis/) — 8 topik, 800 soal.
- [Koding dan Kecerdasan Artifisial Pradasar](./koding-dan-kecerdasan-artifisial-pradasar/) — 8 topik, 800 soal.

Setiap folder topik memiliki petunjuk, audit, dan `impor.csv`. Kurasi ulang menemukan lalu membetulkan kunci/opsi yang tidak cocok, petunjuk yang ambigu, perhitungan atau urutan yang keliru, pengulangan dekat, soal sulit yang terlalu langsung, serta gambar yang tidak cocok atau terpotong. Spot-check independen atas butir yang diubah tidak menemukan masalah material tersisa. Audit akhir untuk 40 topik menemukan 0 masalah struktur/aset dan pemeriksaan awal impor memberi 0 peringatan. Berkas ini disiapkan untuk ditinjau; belum ada soal yang diimpor ke aplikasi.

Setiap folder topik berisi `impor.csv`, `README.md`, `audit.json`, dan folder `gambar/` jika soal menggunakan ilustrasi. CSV memakai kolom impor bank Project Pintar. Topik dipisah di berkas agar mudah ditinjau; aplikasi saat ini menyimpan mapel/kelas, sehingga topik dengan kode mapel yang sama dapat tampil sebagai satu kumpulan di aplikasi.

## Dasar riset dan batas materi

1. Materi pengayaan Sains dan Sosial kelas 1 disusun sebagai fondasi praolimpiade yang konkret dan tidak mengklaim sebagai daftar kompetensi wajib atau kisi-kisi OSN kelas 1. OSN SD/MI/Sederajat 2025 memiliki cabang Matematika, IPA, dan IPS serta menguji teori dan pengamatan/eksplorasi. Gunakan panduan tahun berjalan untuk pembinaan lomba.
2. Capaian nasional Fase A menjadi batas perkembangan untuk keterampilan awal. Pengayaan menambah pengamatan, alasan, dan pemecahan masalah tanpa menuntut pengetahuan prasyarat kelas lebih tinggi.
3. Koding dan Kecerdasan Artifisial adalah jalur pradasar di kelas 1. Aktivitas tidak meminta siswa memakai layanan AI publik, membuat akun, atau memberikan data pribadi.

## Rujukan

1. [Capaian Pembelajaran 2025, Keputusan BSKAP 046/H/KR/2025](https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf).
2. [Panduan Mata Pelajaran IPAS, Kemendikdasmen 2025](https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/7.%20Final%20Panduan%20Mata%20Pelajaran%20IPAS_03_10_2025_Revisi%204.pdf).
3. [Panduan OSN SD/MI/Sederajat 2025, BPTI](https://pusatprestasinasional.kemdikbud.go.id/uploads/lampiran/Panduan%20OSN%20SD%20Tahun%202025...pdf).
4. [Arah Kebijakan Pembelajaran Koding dan Kecerdasan Artifisial, Kemendikdasmen](https://kurikulum.kemendikdasmen.go.id/service/download.php?id=117&kategori=rujukan).
