# Status kurasi teks final

1. Teks terbaru berada pada [teks-final.json](teks-final.json), berstatus **teks siap untuk pembuatan audio**. Seratus set akhir telah dibaca; 26 set perubahan dibaca ulang lengkap. Lihat [review teks](review-teks-final.json).
2. Berkas `draf-mudah.md`, `draf-sedang.md`, `draf-sulit.md`, CSV draf, dan rekaman/manifest lama adalah versi historis, bukan pengganti JSON final. Kurasi ini tidak mengubah audio lama atau mengklaim telah mendengarkannya.
3. Root mengelola pembuatan suara, penilaian transkripsi/kata penting/isi, dan impor; keterbatasan pendengaran manual dinyatakan jujur. Teks siap tidak berarti semua rekaman siap dipakai.

Riwayat di bawah mempertahankan catatan keadaan draf sebelum penguatan teks final.

---

# Catatan kurasi — menyimak cerita dan menemukan tokoh

Status: **draf, belum siap diimpor**.

Tersedia 30 naskah awal mudah, 30 naskah awal sedang, dan 40 naskah awal berlabel sulit. Pemeriksaan pertama membetulkan pertanyaan yang menanyakan pemilik padahal pilihan berupa nama hewan, memperjelas tokoh yang mengucapkan kalimat tentang label, serta mengganti ungkapan yang seolah-olah tokoh meminum botol.

Masih diperlukan peninjauan ulang kunci dan pembahasan, penguatan kesulitan pada kelompok sedang dan sulit, serta peninjauan pengulangan makna dan variasi cerita. Beberapa butir sulit masih hanya meminta menemukan informasi yang dinyatakan langsung, sehingga labelnya belum membuktikan tingkat olimpiade. Banyak butir awal sama-sama meminta identitas pelaku secara langsung sehingga belum boleh dianggap selesai hanya karena berjumlah 60.

Naskah cerita perlu tersedia melalui suara atau dibacakan oleh guru; pada awal penyusunan, bank soal latihan hanya mendukung teks dan gambar. Jangan mengklaim teks yang terlihat saja sebagai asesmen menyimak atau membuat berkas siap impor sebelum mekanisme penyampaian cerita dapat dipakai dan diuji.

Audit awal `scripts/audit_sd2_bahasa_menyimak_draft.py` memeriksa 100 nomor, empat pilihan berbeda, bagian naskah, pertanyaan, kunci, dan pembahasan; tidak menemukan kemiripan teks cerita minimal 75%. Audit teks tidak dapat mendeteksi seluruh pengulangan makna dan tidak memvalidasi kunci atau tingkat kesulitan.

Pembacaan berikutnya memperjelas rujukan tas Nenek, siapa yang menyerahkan kartu kepada petugas, serta identitas penerima kartu ulang tahun. Beberapa butir sulit yang tadinya hanya menanyakan fakta tunggal diubah untuk menghubungkan kepemilikan, waktu, atau dua peran tokoh; beberapa bentuk pertanyaan yang sama juga diganti. Masih perlu pemeriksaan kunci, kesamaan makna, dan tingkat kesulitan untuk keseluruhan materi.

Tindak lanjut 10 November: beberapa pertanyaan mudah dan sedang divariasikan untuk menautkan tokoh, tindakan, dan benda; sejumlah soal sulit meminta penggabungan dua peran. Diperjelas bahwa Ayah benar-benar menulis alamat, Ibu benar-benar mencuci apel, dan botol dikembalikan kepada pemiliknya. Sebuah pemutar soal telah disiapkan dan diuji untuk sumber audio lokal, jalur HTTP serta rentang byte; kompatibilitas dengan penanda gambar diuji kembali. Sebanyak 100 rekaman suara sintetis bahasa Indonesia dihasilkan dari naskah yang sama dan disimpan di `rekaman/`; setiap MP3 didekode, durasi dan sinyalnya diperiksa, dan hash-nya dicocokkan dengan naskah, pilihan, kunci, serta pembahasan. **Keterbatasan:** belum ada pemeriksaan pendengaran manusia terhadap kejelasan pengucapan seluruh rekaman, dan isi masih memerlukan kurasi tingkat sulit serta kesamaan makna. Karena itu materi tetap draf dan belum diimpor.

Pemeriksaan lanjutan memperjelas bahwa kertas dan buku benar-benar milik tokoh yang disebut, serta mengubah beberapa pertanyaan sulit agar menghubungkan dua informasi. Lima rekaman sintetis dicoba dengan pengenal ucapan otomatis; sebagian hasil berbeda cukup jauh dari naskah. Pengenal ucapan dapat keliru dan hasil ini bukan bukti pasti pelafalan salah, tetapi juga tidak membuktikan rekaman mudah dipahami. Rekaman belum diperiksa dengan mendengarkan; jangan impor atau aktifkan sebelum kejelasannya ditinjau dan tingkat sulitnya selesai dikurasi.

Kurasi berikutnya memperjelas penerima nasihat dan kejadian pulang bersama; beberapa pertanyaan diubah agar hubungan tindakan dan tokoh lebih jelas. Versi rekaman kedua memakai Piper `id_ID-news_tts-medium` dan telah dicocokkan dengan naskah serta lolos pemeriksaan berkas. Transkripsi otomatis seluruh 100 rekaman diperiksa terhadap naskah. Dua naskah direvisi dan rekamannya diuji ulang karena nama penting tidak dikenali sesuai naskah. Pada hasil akhir, 14 transkripsi cocok seluruh kata setelah penyamaan huruf besar dan tanda baca; masih ada perbedaan lain yang memerlukan penilaian. Perbedaan dapat timbul dari pengenal suara, dan kecocokan tidak membuktikan kualitas suara. Rincian per butir tersedia di `audit-transkripsi-piper.json` dan `tinjau-audio.html`; hasil ini tidak menggantikan mendengarkan rekaman.
