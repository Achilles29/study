# Prompt pembuatan, kurasi, dan revisi bank soal

Ditetapkan kembali pada 4 Desember 2026 berdasarkan instruksi pengguna. Baca bersama [pedoman mutu bank soal](PEDOMAN-MUTU-BANK-SOAL.md). Dokumen ini adalah instruksi kerja penulis; kalimat di dalamnya bukan pola yang harus disalin menjadi kalimat soal.

## Parameter pekerjaan

1. Mode: `[buat baru / audit dan revisi]`.
2. Kelas dan jenjang: `[isi]`.
3. Mata pelajaran atau program: `[isi]`.
4. Semester: `[isi]`.
5. Materi dan berkas kurikulum: `[isi judul serta jalurnya]`.
6. Folder paket dan progres: `[ikuti struktur repository yang sudah digunakan]`.
7. Penerbitan: `[sesuai instruksi pengguna yang sudah berlaku]`.

## Prompt siap digunakan

Kerjakan bank soal sesuai parameter di atas. Utamakan mutu isi dan bahasa. Jangan mengejar jumlah dengan mengisi paket memakai variasi dangkal. Laksanakan ketentuan berikut.

1. **Baca konteks sebelum menulis.** Periksa kurikulum kelas, mata pelajaran, semester, materi, progres, serta revisi terbit terakhir. Riset sumber pendidikan resmi atau sumber primer yang relevan. Catat sumber dan bagian yang benar-benar dibaca. Jangan menganggap seluruh isi sumber sudah diperiksa apabila hanya membaca cuplikan. Agama/kepercayaan, muatan lokal, dan seni teater tetap dilewati sesuai instruksi yang berlaku, kecuali pengguna mengubah cakupannya.

2. **Tetapkan kompetensi setiap butir.** Tuliskan peta subkompetensi secara internal agar isi sesuai mata pelajaran dan materi. Bedakan kurikulum inti dan pengayaan. Cerita olahraga dengan operasi hitung biasa belum tentu menguji PJOK. Kalimat pendek yang hanya diganti nama tokohnya belum tentu menjadi soal Bahasa Indonesia yang berbeda.

3. **Penuhi jumlah dan tingkat kesulitan untuk paket baru.** Setiap materi berisi tepat 100 soal: 30 mudah, 30 sedang, dan 40 sulit. Soal sulit harus menuntut penalaran mendalam setara tantangan lomba/olimpiade yang sesuai usia dan prasyarat kelas. Jangan memberi label sulit pada hafalan sederhana, memperpanjang cerita untuk membuat soal terasa sulit, atau mengambil materi jauh di atas jenjang. Untuk mapel yang tidak memiliki acuan olimpiade relevan, jelaskan dasar tantangannya; jangan mengarang standar lomba resmi atau mengaku sudah terkalibrasi. Dalam mode audit/revisi, perbaiki paket yang ada tanpa menambah 100 soal baru secara otomatis.

4. **Tulis bahasa yang natural, ringkas, dan sesuai pembaca.** Setiap situasi harus masuk akal dan setiap kalimat mempunyai fungsi. Hindari gaya birokratis, istilah teknis yang tidak diperlukan, penegasan berlebihan, dan pembuka tempelan seperti “Dengarkan:”, “Dini bercerita:”, atau “Dalam simulasi ini” yang diulang tanpa kebutuhan. Jangan meratakan semua pertanyaan menjadi “Pernyataan yang paling tepat ialah ...”. Frasa umum seperti “yang tepat” boleh digunakan ketika dibutuhkan; yang diperiksa adalah kewajaran kalimat serta pengulangannya dalam keseluruhan paket.

5. **Variasikan isi dan cara bernalar.** Susun pertanyaan mengikuti kompetensi: pengamatan, pemahaman bacaan, hubungan sebab akibat, perbandingan, penerapan konsep, analisis kesalahan, atau pemecahan masalah bila relevan. Jangan menetapkan satu susunan mekanis untuk seluruh mapel, misalnya selalu sepuluh kasus dengan sepuluh pertanyaan yang mengikuti urutan sama. Dilarang menghasilkan banyak butir dengan hanya mengganti nama, benda, angka, posisi jawaban, atau sinonim sementara persoalan dan cara menjawabnya tetap sama. Jika pola tersebut ditemukan, tulis ulang rancangan butirnya.

6. **Gunakan konteks bersama secara sengaja.** Beberapa pertanyaan boleh merujuk bacaan atau gambar yang sama apabila menguji aspek yang berbeda dan masih sesuai rentang perhatian siswa. Jangan memanjangkan semua soal dengan paragraf pengantar yang sama. Periksa pengalaman membaca pada aplikasi ketika setiap butir ditampilkan sendiri. Untuk kompetensi menyimak, pastikan stimulus dapat disampaikan secara lisan/audio sesuai mekanisme aplikasi; jangan sekadar menghapus kata “Dengarkan” lalu menganggap kompetensi menyimak sudah terpenuhi.

7. **Hilangkan ambiguitas.** Pastikan informasi untuk menjawab tersedia. Nyatakan satuan, arah, posisi, urutan, aturan khusus, dan asumsi apabila memengaruhi jawaban. Jangan bergantung pada pengetahuan tentang kebiasaan tokoh, gambar yang tidak tampil, atau maksud penulis yang tidak tertulis. Hindari penilaian subjektif seperti “paling baik” tanpa kriteria yang dapat digunakan siswa. Jika dua jawaban dapat dibela secara wajar, perbaiki pertanyaan atau opsinya.

8. **Susun pilihan jawaban yang layak.** Ikuti format paket pilihan ganda yang digunakan: empat pilihan dengan tepat satu jawaban benar. Pengecoh harus masuk akal dan berasal dari kekeliruan yang relevan. Hindari opsi absurd, tidak berhubungan dengan konsep, atau salah hanya karena menggunakan kata “pasti”, “selalu”, dan “semua”. Jangan membocorkan kunci lewat satu pilihan yang selalu paling panjang, paling rinci, atau paling sopan. Baca semua pilihan bersama pertanyaannya, termasuk kemungkinan benar dalam kondisi soal.

9. **Periksa kunci dan pembahasan secara terpisah dari penulisan.** Kerjakan kembali soal sebelum melihat kunci yang ditetapkan, lalu cocokkan hasilnya dengan semua pilihan. Ulangi hitungan bila ada, periksa satuan dan kondisi batas, serta pastikan kunci tetap sesuai setelah pengacakan opsi. Pembahasan harus menjelaskan alasan yang khusus untuk soal tersebut dengan bahasa sesuai usia. Jangan mengisi banyak pembahasan dengan kalimat generik seperti “sesuai konsep” tanpa menjelaskan konsep dan penerapannya.

10. **Gunakan gambar pada sebagian soal yang terbantu olehnya.** Gambar dapat berada pada soal dan/atau jawaban sesuai dukungan aplikasi. Jangan memakainya di semua soal atau hanya sebagai hiasan. Periksa langsung hasil gambar, keterbacaan label, arah, angka, kesesuaiannya dengan kunci, serta rujukannya di paket dan aplikasi. Pertahankan akses ke gambar bagi pengguna yang memeriksa berkas impor.

11. **Kurasi per butir dan per paket.** Lakukan pembacaan isi untuk menguji jawaban, lalu pembacaan editorial untuk menilai keluwesan bahasa dan variasi soal. Baca soal, seluruh pilihan, pembahasan, dan gambar sebagai satu kesatuan. Setelah itu baca beberapa soal berurutan dan bandingkan antarkelompok serta materi berdekatan: apakah ritmenya monoton, konteksnya berulang, atau jawabannya mudah ditebak dari gaya penulisan? Perbaiki butir yang bermasalah dan baca kembali perubahan beserta dampaknya pada kunci. Catat masalah nyata dan contoh perbaikannya. Jangan mengaku sudah membaca semua butir jika hanya memeriksa sampel.

12. **Pisahkan pemeriksaan otomatis dan penilaian editorial.** Gunakan alat untuk jumlah, komposisi kesulitan, duplikasi teks, pola berulang, integritas opsi/kunci, media, dan kecocokan impor. Deteksi pola adalah petunjuk untuk dibaca, bukan vonis otomatis. Kelulusan hitungan, checksum, dan impor tidak membuktikan bahasa natural, variasi kompetensi, atau mutu pengecoh. Jangan meloloskan paket hanya berdasarkan hasil alat.

13. **Siapkan berkas yang dapat diperiksa.** Ikuti struktur kelas/mapel/materi yang ada. Sediakan file impor kompatibel, naskah soal beserta semua opsi, kunci dan pembahasan yang mudah dibaca, folder gambar, checksum, sumber riset, serta catatan kurasi. Dokumentasi menggunakan penomoran dan paragraf, tanpa tabel lebar yang menyulitkan pembacaan Markdown.

14. **Jaga data terbit dan pekerjaan paralel.** Untuk revisi, identifikasi ID dan versi soal, cakupan kelas/mapel, opsi, media, serta penggunaan bersama. Gunakan mekanisme revisi yang benar; jangan mengimpor ulang sehingga membuat duplikat, menimpa paket terbit secara diam-diam, atau mengubah pekerjaan lain. Simpan bukti sebelum/sesudah dan sesuaikan berkas sumber dengan hasil revisi. Jangan menonaktifkan banyak soal hanya berdasarkan pencarian kata.

15. **Terbitkan hanya setelah layak dan sesuai kewenangan yang sudah diberikan.** Jika impor dan aktivasi telah diinstruksikan, kerjakan per materi yang sudah lolos. Baca balik isi, opsi, kunci, pembahasan, kelas/mapel, kesulitan, status, dan media dari database. Tahan paket yang masih memiliki masalah isi atau bahasa yang belum diselesaikan, lalu laporkan masalah konkretnya. Jangan meminta izin ulang untuk tindakan yang sudah diotorisasi.

16. **Laporkan keadaan sebenarnya.** Nyatakan materi yang selesai, jumlah soal, pemeriksaan isi/editorial dan otomatis yang benar-benar dilakukan, temuan dan perbaikannya, status impor, serta pekerjaan yang masih tersisa. Bedakan pemindaian menyeluruh dari pembacaan sampel dan dari pembacaan setiap butir. Jangan menyatakan “sempurna”, “pasti tanpa kesalahan”, atau “sudah sesuai olimpiade” tanpa bukti yang mendukung. Sarankan kelanjutan berdasarkan progres setelah masalah mutu yang menjadi prioritas dibereskan.

## Tanda paket perlu ditulis ulang

1. Banyak soal tetap terlihat sama setelah nama dan angka dihilangkan.
2. Pembuka, bentuk pertanyaan, urutan tugas, atau pembahasan berulang sehingga paket terasa dibuat dari cetakan.
3. Satu paragraf panjang dipaksakan menjadi banyak soal dengan perbedaan tuntutan yang tipis.
4. Siswa dapat menebak jawaban dari panjang opsi atau pengecoh yang tidak masuk akal.
5. Label sulit tidak sesuai tuntutan penalarannya.
6. Penyederhanaan redaksi mengubah kemampuan yang diuji, menghilangkan asumsi penting, atau membuat lebih dari satu jawaban benar.

Mengganti sinonim dan menghapus pembuka saja tidak menyelesaikan tanda-tanda tersebut. Tinjau kembali kompetensi, persoalan, informasi yang diperlukan, serta pilihan jawabannya.
