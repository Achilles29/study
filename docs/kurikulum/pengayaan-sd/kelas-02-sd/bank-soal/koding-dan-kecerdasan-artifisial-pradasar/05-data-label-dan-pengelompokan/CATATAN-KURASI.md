# Catatan kurasi

1. Seluruh 100 soal, 400 opsi, kunci, dan pembahasan CSV awal dibaca sekali. Dua gambar dibuka dan dicocokkan dengan tiga rujukannya.
2. Soal80/81/83/84/88/92/93/95 diganti untuk menambah penalaran;89/99 diperjelas. Sepuluh set yang berubah dibaca ulang seluruh opsi, kunci, dan pembahasannya. Posisi kiri/kanan81 dan jumlah berkas99 diperjelas lagi lalu dibaca ulang.
3. verify.py memeriksa16aspek terhingga: batas minimum pengujian, perubahan label, pencocokan ciri, cakupan, jumlah kemungkinan benar, pertukaran, suara model, dan deduksi.
4. Audit struktural lolos100soal dengan komposisi30/30/40, empat opsi berbeda, dan gambar tersedia. Audit ini tidak menggantikan pembacaan semantik.
5. Kriteria pelabelan, aturan seri, salinan identik, dan operasi yang dihitung dinyatakan dalam soal agar hasil tunggal.
