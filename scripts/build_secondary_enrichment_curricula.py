#!/usr/bin/env python3
"""Write Project Pintar's grade-specific secondary enrichment maps."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "docs/kurikulum"
SOURCES = {
    "cp": "https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf",
    "smp": "https://pusatprestasinasional.kemendikdasmen.go.id/uploads/lampiran_pengumuman/Surat%20Pengajuan%20tim%20Panitia%20Daerah%20rilis.pdf",
    "sma": "https://pusatprestasinasional.kemendikdasmen.go.id/uploads/lampiran_pengumuman/Surat%20Pengajuan%20tim%20Panitia%20Daerah%20rilis.pdf",
}

TRACKS = {
    "matematika-olimpiade": ("Pengayaan Matematika dan Penalaran Olimpiade", "Memperdalam strategi, pembuktian, dan pemecahan masalah matematika yang tidak rutin."),
    "sains-olimpiade-ipa": ("Pengayaan Sains dan Penalaran Olimpiade IPA", "Menggabungkan konsep IPA, data eksperimen, dan alasan ilmiah dalam masalah baru."),
    "sosial-olimpiade-ips": ("Pengayaan Sosial dan Penalaran Olimpiade IPS", "Membaca bukti sejarah, ruang, masyarakat, dan ekonomi tanpa mengandalkan hafalan trivia."),
    "informatika-kompetitif": ("Pengayaan Informatika Kompetitif", "Melatih algoritma, data, pengujian, dan pemecahan masalah komputasional secara bertahap."),
    "logika-dan-riset": ("Pengayaan Logika dan Riset", "Melatih pertanyaan, bukti, penalaran, dan komunikasi temuan melalui investigasi yang etis."),
    "sains-olimpiade": ("Pengayaan Sains Olimpiade", "Menghubungkan fisika, kimia, dan biologi melalui model, eksperimen, dan soal lintas konsep."),
    "bumi-antariksa-geografi": ("Pengayaan Bumi, Antariksa, dan Geografi", "Menggunakan observasi, peta, data, dan model untuk membaca sistem bumi serta antariksa."),
    "ekonomi-dan-data-sosial": ("Pengayaan Ekonomi dan Data Sosial", "Menalar keputusan ekonomi dan gejala sosial dengan data, asumsi, serta bukti yang dapat diperiksa."),
}

TOPICS = {
    "kelas-07-smp": {
        "matematika-olimpiade": [
            "Pola bilangan dan alasan aturan|Menjelaskan mengapa pola berlanjut, lalu menguji aturan tandingan pada contoh kecil.",
            "Faktor, kelipatan, dan pengelompokan|Menyelesaikan pembagian kelompok dengan faktorisasi dan memeriksa semua kemungkinan.",
            "Pecahan dan perbandingan tak langsung|Membandingkan beberapa cara menyatakan bagian serta menilai langkah hitung yang sah.",
            "Sudut, garis, dan susunan bentuk|Menelusuri hubungan sudut tanpa bergantung pada tampilan gambar yang menipu.",
            "Pencacahan teratur|Membuat daftar kemungkinan yang lengkap untuk susunan, pilihan, dan lintasan pendek.",
            "Peluang dari percobaan sederhana|Membedakan banyak kejadian yang mungkin dari frekuensi pada percobaan kecil.",
            "Contoh lawan dan pembuktian awal|Mencari contoh yang menggugurkan aturan dan menyusun alasan yang berlaku umum.",
            "Masalah campuran dan refleksi strategi|Memilih strategi dari beberapa cabang matematika dan menjelaskan pemeriksaan jawaban.",
        ],
        "sains-olimpiade-ipa": [
            "Pengukuran dan ketelitian data|Membedakan hasil ukur dari taksiran serta mengenali pengaruh alat dan pengulangan.",
            "Keanekaragaman dan pengelompokan makhluk hidup|Membandingkan ciri yang relevan untuk membuat dan merevisi klasifikasi.",
            "Jaring hubungan dalam ekosistem|Menelusuri akibat perubahan satu populasi tanpa menganggap hubungan sebab-akibat selalu tunggal.",
            "Zat, campuran, dan pemisahan|Memilih cara memisahkan bahan dari sifatnya lalu menyebut batas metode.",
            "Suhu dan perpindahan kalor|Menguji prediksi perubahan suhu pada bahan dan keadaan yang berbeda.",
            "Gaya, gerak, dan data lintasan|Menafsirkan jarak serta waktu untuk membandingkan pengaruh dorongan dan gesekan.",
            "Cuaca, air, dan lingkungan sekitar|Mencari hubungan yang dapat didukung oleh pengamatan cuaca dan siklus air.",
            "Merancang percobaan yang adil|Menentukan variabel, pembanding, dan cara mencatat hasil sebelum menarik kesimpulan.",
        ],
        "sosial-olimpiade-ips": [
            "Peta, skala, dan arah|Membandingkan rute serta jarak dengan membaca simbol dan skala secara cermat.",
            "Interaksi antarruang|Menjelaskan arus barang dan manusia dari kondisi wilayah yang berbeda.",
            "Jejak waktu dan sumber sejarah|Menyusun urutan peristiwa sambil membedakan sumber langsung dan tafsir.",
            "Penduduk dan persebarannya|Menggunakan tabel penduduk untuk membahas kepadatan dan kebutuhan wilayah.",
            "Kebutuhan, pilihan, dan pasar lokal|Menimbang biaya peluang pada keputusan rumah tangga yang sederhana.",
            "Keragaman budaya dalam bukti|Membaca praktik budaya secara hormat tanpa menyamaratakan satu kelompok.",
            "Risiko bencana dan keputusan ruang|Memilih tindakan dari peta bahaya, kondisi permukiman, dan sumber daya.",
            "Investigasi sosial setempat|Merumuskan pertanyaan, mengumpulkan bukti, dan membatasi kesimpulan sesuai data.",
        ],
        "informatika-kompetitif": [
            "Data sebagai simbol dan urutan|Mewakili informasi dengan aturan yang jelas lalu memeriksa apakah data dapat dipulihkan.",
            "Memecah masalah menjadi langkah|Mengubah tugas sehari-hari menjadi instruksi yang dapat diuji orang lain.",
            "Percabangan dan kasus batas|Menyusun keputusan jika-maka serta mencari masukan yang luput dari aturan.",
            "Pengulangan dan jejak eksekusi|Menelusuri perubahan nilai dalam perulangan pendek tanpa harus memakai komputer.",
            "Kesalahan program dan pengujian|Membandingkan keluaran yang diharapkan dengan keluaran nyata untuk menemukan sebabnya.",
            "Tabel, daftar, dan pencarian|Memilih cara menyimpan dan menemukan data kecil secara sistematis.",
            "Keamanan serta etika data|Menilai penggunaan data pribadi, izin, dan sumber karya dalam produk digital.",
            "Tantangan algoritma terpadu|Menyelesaikan masalah baru dengan algoritma, uji contoh, dan penjelasan kompleksitas awal.",
        ],
        "logika-dan-riset": [
            "Pengamatan, dugaan, dan fakta|Memisahkan apa yang terlihat dari kesimpulan yang masih perlu diuji.",
            "Aturan dan pengecualian|Menggunakan syarat jika-maka sambil mencari kasus yang tidak memenuhi aturan.",
            "Pertanyaan yang dapat diteliti|Mengubah rasa ingin tahu menjadi pertanyaan dengan data yang mungkin dikumpulkan.",
            "Sumber dan keandalan bukti|Membandingkan asal, waktu, serta cara memperoleh dua informasi.",
            "Tabel hasil dan pola|Mencatat data sederhana lalu memisahkan pola nyata dari kebetulan kecil.",
            "Klaim dan alasan|Menulis kesimpulan yang terikat pada bukti serta menyebut hal yang belum diketahui.",
            "Perbedaan pendapat yang sehat|Menguji alasan orang lain secara sopan tanpa menyerang orangnya.",
            "Presentasi investigasi mini|Menyampaikan metode, hasil, keterbatasan, dan perbaikan yang akan dicoba.",
        ],
    },
    "kelas-08-smp": {
        "matematika-olimpiade": [
            "Aljabar sebagai pola umum|Membentuk relasi dari pola gambar dan memeriksa apakah rumus berlaku untuk kasus baru.",
            "Bilangan bulat dan sisa pembagian|Menggunakan pola sisa untuk menyaring kemungkinan tanpa mencoba semuanya.",
            "Perbandingan berlapis|Menangani rasio yang berubah setelah penambahan atau pemindahan bagian.",
            "Segitiga dan kesebangunan awal|Menemukan panjang yang belum diketahui dari hubungan bentuk, bukan perkiraan visual.",
            "Prinsip pencacahan dan penghindaran hitung ganda|Mengelompokkan pilihan yang tumpang tindih agar tidak terlewat atau terhitung dua kali.",
            "Peluang bersyarat sederhana|Membedakan ruang kemungkinan sebelum dan sesudah satu informasi diketahui.",
            "Ketaksamaan dan batas nilai|Menentukan batas terkuat yang dapat dibuktikan dari syarat suatu masalah.",
            "Pembuktian dan soal gabungan|Menyajikan solusi lengkap serta membandingkan dua pendekatan yang sama-sama sah.",
        ],
        "sains-olimpiade-ipa": [
            "Sel dan organisasi kehidupan|Mengaitkan struktur sel dengan fungsi jaringan melalui bukti pengamatan.",
            "Sistem organ dan keseimbangan tubuh|Menalar akibat perubahan satu proses pada proses tubuh yang terkait.",
            "Tekanan dan fluida sederhana|Memprediksi akibat perubahan luas, kedalaman, atau keadaan zat dari model yang sesuai.",
            "Cahaya, bunyi, dan gelombang|Menjelaskan hasil percobaan pantulan atau getaran dengan diagram dan data.",
            "Listrik dan rangkaian|Membandingkan rangkaian sederhana serta menguji prediksi saat satu komponen berubah.",
            "Reaksi dan perubahan zat|Membedakan bukti reaksi dari perubahan fisik dan mengendalikan kondisi percobaan.",
            "Bumi, cuaca, dan dampak manusia|Menghubungkan seri data lingkungan dengan mekanisme yang masuk akal.",
            "Data eksperimen dan ketidakpastian|Menilai pengulangan, pencilan, serta kesimpulan yang didukung pengukuran.",
        ],
        "sosial-olimpiade-ips": [
            "Perdagangan dan jaringan wilayah|Membaca hubungan produksi, transportasi, serta harga dari peta dan tabel.",
            "Perubahan politik dan sumber sejarah|Membandingkan dua narasi peristiwa dengan melihat asal dan tujuan sumber.",
            "Mobilitas sosial|Menjelaskan peluang dan hambatan tanpa menyimpulkan nasib seseorang dari satu ciri.",
            "Lembaga sosial dan keputusan bersama|Menganalisis peran aturan serta kepentingan berbeda dalam satu kasus.",
            "Permintaan, penawaran, dan perubahan harga|Membaca perubahan pasar sederhana tanpa mengabaikan faktor lain.",
            "Peta tematik dan data wilayah|Menggabungkan beberapa peta untuk menguji hipotesis tentang ruang.",
            "Bias dalam angka sosial|Memeriksa definisi, penyebut, dan kelompok yang tidak tampak pada sebuah grafik.",
            "Studi kasus sejarah dan ekonomi|Menyusun penjelasan berbukti dari beberapa jenis sumber yang saling melengkapi.",
        ],
        "informatika-kompetitif": [
            "Pengurutan dan pencarian|Membandingkan langkah dua algoritma pada daftar yang berukuran berbeda.",
            "Representasi bilangan dan teks|Menjelaskan perubahan informasi saat aturan penyandian atau kapasitas dibatasi.",
            "Fungsi dan modul program|Memecah solusi menjadi bagian yang dapat diuji terpisah.",
            "Daftar bertingkat dan tabel|Memilih struktur data untuk grid, jadwal, dan pasangan nilai.",
            "Graf sebagai hubungan|Memodelkan rute dan keterhubungan melalui simpul serta sisi sederhana.",
            "Simulasi dan kasus tepi|Menguji algoritma dengan masukan kosong, berulang, terbesar, dan terkecil.",
            "Jejak digital dan keamanan|Menilai risiko izin aplikasi, kata sandi, dan berbagi data.",
            "Tantangan strategi efisien|Membandingkan solusi benar yang berbeda jumlah langkahnya.",
        ],
        "logika-dan-riset": [
            "Sebab, akibat, dan faktor pengganggu|Membedakan hubungan yang diamati dari penyebab yang telah terbukti.",
            "Pengambilan sampel|Menilai apakah cara memilih responden mewakili kelompok yang diteliti.",
            "Percobaan dengan pembanding|Merancang kontrol dan menahan variabel yang dapat memengaruhi hasil.",
            "Membaca grafik secara kritis|Memeriksa skala, satuan, dan bagian data yang tidak ditampilkan.",
            "Menelusuri sumber primer|Mencari bukti yang paling dekat dengan kejadian dan mencatat asalnya.",
            "Argumen dan contoh lawan|Menguji klaim umum dengan kasus yang mungkin menyangkalnya.",
            "Etika wawancara dan privasi|Meminta persetujuan serta menyimpan jawaban tanpa membuka identitas pribadi.",
            "Laporan dengan keterbatasan|Menyampaikan hasil, ketidakpastian, dan langkah pemeriksaan berikutnya.",
        ],
    },
    "kelas-09-smp": {
        "matematika-olimpiade": [
            "Bilangan dan kongruensi elementer|Menggunakan sisa pembagian untuk membuktikan mustahil atau menemukan pola solusi.",
            "Persamaan bilangan bulat|Mencari semua pasangan yang memenuhi syarat dengan pembatasan yang jelas.",
            "Fungsi dan perubahan nilai|Membaca hubungan masukan-keluaran serta menguji perilaku di batas domain.",
            "Lingkaran dan geometri bukti|Merangkai sifat sudut dan panjang menjadi penalaran bertahap.",
            "Kombinatorika dan invarians|Mencari besaran yang tetap ketika suatu susunan diubah berulang kali.",
            "Peluang dan nilai harapan awal|Membandingkan permainan sederhana melalui daftar kemungkinan yang lengkap.",
            "Optimasi dengan kendala|Mencari hasil terbaik dan membuktikan tidak ada hasil yang lebih baik.",
            "Simulasi olimpiade dan ulasan solusi|Menguji ketepatan, kejelasan bukti, serta pilihan strategi dalam soal terpadu.",
        ],
        "sains-olimpiade-ipa": [
            "Pewarisan sifat dan variasi|Memisahkan pola keturunan dari pengaruh lingkungan dalam data sederhana.",
            "Reaksi kimia dan kekekalan|Menafsirkan massa serta bukti reaksi dari percobaan yang terkontrol.",
            "Energi dan transformasinya|Melacak perpindahan energi dalam sistem dengan beberapa tahap.",
            "Interaksi ekosistem dan manusia|Memprediksi akibat intervensi dengan menyebut asumsi dan batas model.",
            "Listrik, magnet, dan teknologi|Menerapkan rangkaian serta medan sederhana pada rancangan alat.",
            "Bumi dan antariksa dasar|Membedakan pola gerak tampak, musim, dan perubahan lingkungan dari bukti observasi.",
            "Model lintas konsep dan data|Memadukan grafik, tabel, serta konsep dari lebih dari satu cabang IPA.",
            "Eksperimen terbuka dan telaah hasil|Merancang uji, menilai galat, dan mempertahankan kesimpulan yang terbatas.",
        ],
        "sosial-olimpiade-ips": [
            "Perubahan ekonomi antardaerah|Membandingkan pertumbuhan, ketimpangan, dan biaya dari data wilayah.",
            "Sejarah perubahan masyarakat|Mengurutkan sebab yang saling terkait tanpa menyederhanakan peristiwa menjadi satu tokoh.",
            "Kerja sama dan persaingan global|Menganalisis pilihan negara atau kelompok dari kepentingan serta bukti.",
            "Migrasi dan kota|Menilai dampak perpindahan penduduk bagi asal dan tujuan.",
            "Sumber daya dan keberlanjutan|Membandingkan keputusan penggunaan sumber daya dengan akibat jangka panjang.",
            "Geografi manusia dan bencana|Menggabungkan peta bahaya, kepadatan, serta akses bantuan untuk menilai risiko.",
            "Klaim statistik dalam berita|Memeriksa ukuran, periode, dan pembanding sebelum menerima kesimpulan.",
            "Kajian terpadu berbasis bukti|Menulis jawaban argumentatif dari sumber sejarah, peta, dan data ekonomi.",
        ],
        "informatika-kompetitif": [
            "Efisiensi algoritma|Memperkirakan pertumbuhan langkah saat ukuran masukan bertambah.",
            "Struktur data untuk masalah nyata|Memilih daftar, himpunan, antrean, atau peta sesuai operasi yang dibutuhkan.",
            "Lintasan pada graf|Mencari rute yang memenuhi kendala sambil memeriksa kemungkinan buntu.",
            "Strategi lokal dan pembuktian|Menguji kapan pilihan terbaik saat ini membawa hasil terbaik keseluruhan.",
            "Submasalah berulang|Mencatat hasil antara agar perhitungan tidak dikerjakan ulang.",
            "Simulasi dan pengujian otomatis|Membuat kasus uji kecil yang dapat menemukan kesalahan tersembunyi.",
            "Batas AI dan integritas solusi|Mengevaluasi keluaran alat bantu serta mengakui sumber dan proses sendiri.",
            "Latihan kompetisi bertahap|Menyelesaikan soal baru, membaca batas waktu, dan menjelaskan kompleksitas solusi.",
        ],
        "logika-dan-riset": [
            "Pertanyaan, hipotesis, dan prapendaftaran|Menetapkan rencana pengujian sebelum melihat hasil agar kesimpulan tidak dipilih belakangan.",
            "Data hilang dan pencilan|Menentukan kapan nilai perlu diperiksa tanpa menghapus data yang tidak disukai.",
            "Korelasi dan penjelasan alternatif|Membuat beberapa mekanisme yang mungkin untuk pola yang sama.",
            "Membaca studi dan metode|Menilai apakah desain kajian dapat menjawab pertanyaannya.",
            "Replikasi sederhana|Mengulang pengukuran atau analisis untuk memeriksa kestabilan hasil.",
            "Komunikasi ketidakpastian|Menyatakan tingkat keyakinan sesuai bukti, bukan kepastian palsu.",
            "Etika penelitian remaja|Menjaga persetujuan, keselamatan, privasi, serta hak narasumber.",
            "Proposal dan presentasi riset|Menyatukan pertanyaan, metode, hasil awal, batasan, dan rencana perbaikan.",
        ],
    },
}

TOPICS.update({
    "kelas-10-sma": {
        "matematika-olimpiade": [
            "Pembuktian dan bahasa matematika|Membedakan contoh, dugaan, dan bukti yang berlaku untuk semua kasus.",
            "Teori bilangan dasar|Memakai faktor, sisa, dan paritas untuk menyaring solusi bilangan bulat.",
            "Fungsi dan komposisi awal|Melacak perubahan keluaran ketika aturan fungsi diterapkan berurutan.",
            "Geometri segitiga dan lingkaran|Membangun alasan dari kesebangunan, sudut, dan konstruksi sederhana.",
            "Pencacahan dengan kasus|Membagi masalah menjadi kasus yang saling lepas dan lengkap.",
            "Ketaksamaan elementer|Mencari batas nilai dan menguji kapan batas itu dapat dicapai.",
            "Peluang diskret|Menentukan ruang sampel secara jelas sebelum menghitung peluang kejadian.",
            "Ulasan solusi olimpiade awal|Menulis solusi yang dapat diperiksa serta membandingkan dua pembuktian.",
        ],
        "sains-olimpiade": [
            "Pengukuran, satuan, dan model|Menilai galat data dan memilih model yang cukup sederhana untuk menjelaskan pengamatan.",
            "Gerak dan gaya dalam sistem|Menggambar gaya serta menafsirkan grafik gerak tanpa mencampur besaran.",
            "Partikel, ikatan, dan sifat zat|Menghubungkan susunan partikel dengan perubahan sifat dan reaktivitas.",
            "Sel dan aliran materi|Menjelaskan perubahan pada sel dari struktur serta mekanisme perpindahan zat.",
            "Energi lintas disiplin|Melacak energi pada proses fisika, kimia, dan biologi dengan batas sistem yang jelas.",
            "Ekologi dan perubahan lingkungan|Menggunakan data populasi serta faktor abiotik untuk menguji penjelasan.",
            "Rancangan eksperimen terkontrol|Memilih variabel, pengulangan, alat, dan cara menilai hasil yang menyimpang.",
            "Masalah sains terpadu|Menyelesaikan kasus baru dengan grafik, satuan, model, dan alasan kausal.",
        ],
        "bumi-antariksa-geografi": [
            "Koordinat, peta, dan skala|Menguji ketelitian representasi ruang serta menghitung jarak pada peta.",
            "Batuan dan proses geologi|Membaca bukti perubahan bumi dari lapisan, struktur, dan siklus batuan.",
            "Atmosfer dan data cuaca|Menafsirkan perubahan suhu, tekanan, angin, dan hujan dari seri pengamatan.",
            "Air permukaan dan bawah tanah|Menelusuri aliran air serta pengaruh penggunaan lahan terhadap risiko.",
            "Langit dan gerak tampak|Membedakan rotasi, revolusi, dan sudut pandang pengamat dalam pola langit.",
            "Citra dan data spasial|Memilih informasi yang dapat dan tidak dapat disimpulkan dari peta tematik.",
            "Bahaya geologi dan iklim|Membandingkan risiko dengan menggabungkan ancaman, paparan, dan kapasitas.",
            "Investigasi bumi dan antariksa|Menyusun penjelasan dari beberapa jenis data serta menguji alternatifnya.",
        ],
        "ekonomi-dan-data-sosial": [
            "Pilihan di bawah kelangkaan|Menjelaskan biaya peluang dari keputusan individu dan kelompok.",
            "Permintaan, penawaran, dan insentif|Menganalisis perubahan pasar sambil menyatakan asumsi faktor lain tetap.",
            "Data harga dan kesejahteraan|Membedakan perubahan nilai nominal dari perubahan daya beli sederhana.",
            "Pelaku ekonomi dan arus barang|Memetakan hubungan rumah tangga, usaha, dan pemerintah dalam kasus lokal.",
            "Rata-rata dan penyebaran data sosial|Memeriksa apakah satu angka ringkasan menyembunyikan variasi penting.",
            "Eksternalitas lingkungan|Membandingkan manfaat pribadi dengan biaya yang ditanggung masyarakat.",
            "Sumber statistik dan definisi|Memeriksa unit, periode, serta metode sebelum menggabungkan dua dataset.",
            "Studi kasus ekonomi berbukti|Menyusun rekomendasi yang menjelaskan manfaat, biaya, dan ketidakpastian.",
        ],
        "informatika-kompetitif": [
            "Model input dan output|Menerjemahkan cerita masalah ke format data dan hasil yang dapat diuji.",
            "Kompleksitas waktu dasar|Membandingkan algoritma dari banyak operasi saat masukan membesar.",
            "Array, string, dan indeks|Mengelola urutan data serta mencegah kesalahan batas indeks.",
            "Pencarian dan pengurutan|Memilih metode yang sesuai untuk data acak atau yang sudah terurut.",
            "Rekursi dan jejak pemanggilan|Menjelaskan kasus dasar serta perubahan ukuran masalah pada setiap langkah.",
            "Graf dan keterhubungan|Memodelkan jaringan lalu mencari lintasan yang memenuhi syarat.",
            "Kasus uji dan pembuktian algoritma|Membuat contoh kecil, kasus batas, dan alasan mengapa prosedur benar.",
            "Tantangan pemrograman terpadu|Menyelesaikan soal baru sambil menilai ketepatan serta biaya komputasi.",
        ],
        "logika-dan-riset": [
            "Pertanyaan yang operasional|Mengubah isu luas menjadi variabel dan hasil yang dapat diukur.",
            "Argumen deduktif serta induktif|Menilai apa yang pasti mengikuti premis dan apa yang masih dugaan.",
            "Kualitas sumber dan sitasi|Menelusuri bukti primer, tanggal, serta konteks klaim.",
            "Sampling dan bias seleksi|Merancang sampel yang sesuai dengan populasi serta menyebut keterbatasannya.",
            "Percobaan dan pengamatan|Memilih desain yang dapat memisahkan efek perlakuan dari faktor pengganggu.",
            "Visualisasi data yang jujur|Menggunakan skala, satuan, dan pembanding tanpa menyesatkan pembaca.",
            "Etika, privasi, dan keterbukaan metode|Melindungi peserta sambil mencatat proses yang dapat direplikasi.",
            "Laporan investigasi awal|Menghubungkan pertanyaan, metode, data, kesimpulan, dan langkah lanjut.",
        ],
    },
    "kelas-11-sma": {
        "matematika-olimpiade": [
            "Kongruensi dan persamaan bilangan bulat|Menemukan semua solusi dengan pembatasan serta bukti kelengkapan.",
            "Polinom dan akar|Menggunakan identitas dan sifat akar untuk menyederhanakan masalah yang tampak rumit.",
            "Fungsi dan ketaksamaan lanjut|Menguji domain, monotonisitas, serta syarat kesamaan pada suatu batas.",
            "Geometri transformasi|Menggunakan simetri, rotasi, dan kesebangunan untuk memperoleh hubungan baru.",
            "Kombinatorika bijeksi|Menghitung objek melalui pasangan satu-satu dengan representasi lain.",
            "Invarians dan ekstremal|Membuktikan sesuatu tidak mungkin atau menentukan keadaan paling ujung.",
            "Peluang bersyarat dan harapan|Membandingkan strategi dengan ruang sampel yang berubah setelah informasi baru.",
            "Pembuktian soal campuran|Menulis solusi olimpiade lengkap dan mengkritik celah dalam argumen.",
        ],
        "sains-olimpiade": [
            "Dinamika dan energi mekanik|Memilih hukum yang tepat pada sistem bertahap dan memeriksa satuan.",
            "Listrik, medan, dan rangkaian|Memprediksi perubahan arus atau beda potensial dari model rangkaian.",
            "Stoikiometri serta kesetimbangan awal|Menelusuri jumlah zat dan membedakan kondisi awal dari akhir reaksi.",
            "Struktur molekul dan sifat|Membandingkan sifat zat dari ikatan serta interaksi antarpartikel.",
            "Genetika dan ekspresi sifat|Menafsirkan persilangan dengan memperhatikan asumsi dan variasi data.",
            "Fisiologi serta regulasi|Menghubungkan beberapa organ dalam respons terhadap perubahan lingkungan.",
            "Eksperimen dan analisis galat|Menggunakan pengulangan, grafik, dan ketidakpastian untuk menilai model.",
            "Studi kasus lintas fisika-kimia-biologi|Menyatukan mekanisme yang berbeda tanpa mencampur istilah atau besaran.",
        ],
        "bumi-antariksa-geografi": [
            "Tektonik dan bukti sejarah bumi|Menafsirkan peta gempa, batuan, dan struktur untuk menguji model lempeng.",
            "Cuaca ekstrem dan dinamika atmosfer|Membaca profil tekanan serta kelembapan dengan batas prediksi yang jelas.",
            "Laut dan interaksi iklim|Mengaitkan arus, suhu permukaan, dan variabilitas curah hujan.",
            "Bintang, cahaya, dan jarak|Menggunakan pengamatan terang serta spektrum sebagai petunjuk sifat objek.",
            "Orbit dan sistem tata surya|Membandingkan periode, posisi, dan sudut pandang dalam model gerak.",
            "Sistem informasi geografis dasar|Menggabungkan lapisan data untuk memilih lokasi atau menilai risiko.",
            "Perubahan lahan dan hidrologi|Menguji pengaruh penggunaan lahan pada aliran serta kerentanan banjir.",
            "Telaah data bumi-antariksa|Menyusun penjelasan dari waktu, lokasi, serta ketidakpastian pengukuran.",
        ],
        "ekonomi-dan-data-sosial": [
            "Elastisitas dan respons pasar|Membandingkan dampak perubahan harga berdasarkan konteks dan data.",
            "Biaya produksi dan keputusan usaha|Menilai pilihan produksi dari biaya tambahan dan batas sumber daya.",
            "Inflasi dan ukuran ekonomi|Membedakan pergerakan harga, output, serta kesejahteraan kelompok.",
            "Kebijakan fiskal serta moneter awal|Menelusuri tujuan, saluran pengaruh, dan kemungkinan efek samping.",
            "Ketimpangan dan mobilitas|Membaca sebaran pendapatan tanpa menyembunyikan kelompok yang tertinggal.",
            "Survei dan kualitas data|Menguji metode pengambilan sampel, pertanyaan, serta kemungkinan bias jawaban.",
            "Perdagangan dan keunggulan komparatif|Menjelaskan manfaat serta biaya distribusi dari pertukaran antardaerah.",
            "Debat kebijakan berbasis bukti|Menyusun argumen dengan asumsi, data pembanding, dan batas kesimpulan.",
        ],
        "informatika-kompetitif": [
            "Struktur data dan operasi|Memilih stack, queue, heap, atau peta untuk kebutuhan yang berbeda.",
            "Graf dan penelusuran|Membuktikan keterjangkauan atau mencari lintasan dengan BFS dan DFS.",
            "Strategi greedy dan kontra contoh|Menilai kapan pilihan lokal dapat dibuktikan optimal.",
            "Pemrograman dinamis awal|Mendefinisikan state dan hubungan antar submasalah sebelum menulis kode.",
            "Pencarian biner pada jawaban|Menggunakan sifat monoton untuk mempersempit ruang kemungkinan.",
            "Analisis kompleksitas dan memori|Menguji apakah solusi sesuai batas waktu serta kapasitas data.",
            "Pengujian sistematis|Membuat generator kasus kecil dan membandingkan hasil dengan solusi sederhana.",
            "Simulasi kompetisi menengah|Membaca kendala, memilih algoritma, dan menjelaskan kebenaran implementasi.",
        ],
        "logika-dan-riset": [
            "Model sebab-akibat|Menggambar hubungan variabel dan mencari jalur pengganggu yang mungkin.",
            "Hipotesis serta desain pembanding|Menetapkan prediksi dan pengukuran sebelum mengumpulkan data.",
            "Statistik deskriptif dan ketidakpastian|Membaca pusat, sebaran, serta ukuran sampel secara bersamaan.",
            "Kajian pustaka yang kritis|Mencatat kesepakatan, perbedaan, dan celah dari beberapa sumber primer.",
            "Replikasi dan uji kepekaan|Memeriksa apakah hasil bertahan saat asumsi atau cara analisis diubah.",
            "Data kualitatif dan kode tematik|Menyusun kategori tanpa menghilangkan suara atau konteks responden.",
            "Etika serta keselamatan penelitian|Menilai risiko, persetujuan, privasi, dan cara menghentikan penelitian.",
            "Proposal penelitian terbuka|Menjelaskan metode, sumber daya, indikator keberhasilan, dan kemungkinan kegagalan.",
        ],
    },
    "kelas-12-sma": {
        "matematika-olimpiade": [
            "Teori bilangan terpadu|Menggabungkan faktorisasi, kongruensi, dan konstruksi untuk membuktikan solusi.",
            "Persamaan fungsional|Menguji masukan khusus lalu membangun aturan yang memenuhi semua syarat.",
            "Ketaksamaan tajam|Mencari batas terbaik dan mengidentifikasi kondisi kesamaannya.",
            "Geometri olimpiade lanjut|Memilih koordinat, transformasi, atau geometri klasik sesuai struktur soal.",
            "Kombinatorika konstruktif|Membuktikan ada atau tidak ada susunan dengan invarians dan hitungan.",
            "Peluang dan proses bertahap|Menilai kejadian bersyarat atau nilai harapan dari beberapa tahap.",
            "Strategi penanganan soal terbuka|Memecah masalah yang belum dikenal menjadi klaim kecil yang dapat diuji.",
            "Simulasi penuh serta revisi bukti|Menyunting solusi agar lengkap, ringkas, dan tahan terhadap contoh lawan.",
        ],
        "sains-olimpiade": [
            "Sistem fisika bertahap|Menghubungkan momentum, energi, medan, dan batas model pada kasus baru.",
            "Gelombang serta optik berbasis data|Menafsirkan pola percobaan sebelum memilih persamaan yang relevan.",
            "Termodinamika dan laju reaksi|Membedakan kecenderungan proses dari kecepatannya berdasarkan kondisi.",
            "Kesetimbangan serta analisis kimia|Menghitung keadaan yang konsisten dengan massa, muatan, dan data ukur.",
            "Evolusi dan genetika populasi awal|Menilai perubahan frekuensi sifat dengan asumsi yang dinyatakan jelas.",
            "Sistem fisiologi terintegrasi|Menelusuri dampak gangguan satu jalur pada respons organisme.",
            "Analisis eksperimen kompleks|Mengkritik desain, grafik, serta alternatif penjelasan pada data lintas disiplin.",
            "Simulasi soal sains terbuka|Menulis solusi yang memuat model, hitungan, pemeriksaan, dan keterbatasan.",
        ],
        "bumi-antariksa-geografi": [
            "Dinamika interior bumi|Menggabungkan bukti seismik, tektonik, dan batuan untuk menilai riwayat geologi.",
            "Iklim dan variabilitas|Memisahkan tren jangka panjang dari variasi musiman serta tahunan dalam data.",
            "Sistem pesisir dan laut|Memprediksi perubahan garis pantai dari gelombang, sedimen, dan aktivitas manusia.",
            "Astrofisika pengamatan awal|Menafsirkan spektrum, kecerlangan, dan jarak dengan memeriksa asumsi.",
            "Gerak orbit dan waktu pengamatan|Menyusun prediksi posisi objek dari model serta lokasi pengamat.",
            "Analisis spasial multi kriteria|Menimbang beberapa peta dengan ketidakpastian dan tujuan yang dinyatakan.",
            "Mitigasi risiko majemuk|Menguji pilihan tindakan saat ancaman geologi, iklim, dan sosial bertemu.",
            "Studi kasus bumi-antariksa terpadu|Menyampaikan kesimpulan berbukti dan alternatif yang masih mungkin.",
        ],
        "ekonomi-dan-data-sosial": [
            "Pertumbuhan serta produktivitas|Membedakan kenaikan output dari peningkatan kesejahteraan per orang.",
            "Perdagangan internasional|Menilai perubahan tarif, kurs, dan distribusi manfaat pada beberapa pelaku.",
            "Pasar tenaga kerja|Menganalisis upah, keterampilan, serta hambatan masuk dengan data yang relevan.",
            "Kebijakan publik dan evaluasi|Membedakan perubahan setelah kebijakan dari perubahan yang disebabkan kebijakan.",
            "Keuangan publik dan keberlanjutan|Menimbang manfaat program, biaya, waktu, serta siapa yang membayar.",
            "Ketimpangan, wilayah, dan lingkungan|Menggabungkan data ekonomi dengan peta serta indikator sosial.",
            "Klaim kausal pada dataset|Mencari faktor pengganggu, seleksi sampel, dan penjelasan alternatif.",
            "Kajian kebijakan terintegrasi|Menyusun rekomendasi dengan skenario, risiko, dan bukti yang dapat diperiksa.",
        ],
        "informatika-kompetitif": [
            "Graf berbobot dan lintasan|Memilih algoritma lintasan terpendek serta membuktikan syarat penggunaannya.",
            "Pemrograman dinamis lanjut|Merancang state, transisi, dan optimasi memori pada masalah bertahap.",
            "Struktur data untuk pembaruan cepat|Membandingkan pendekatan ketika data sering berubah dan sering ditanya.",
            "Algoritma string|Mencari pola teks secara benar dan efisien pada masukan besar.",
            "Geometri komputasional awal|Mewakili titik dan garis sambil menangani batas serta kasus segaris.",
            "Pembuktian dan kompleksitas|Menjelaskan invarians algoritma serta batas waktu terburuknya.",
            "Audit solusi dan kasus jebakan|Menyusun uji yang mengungkap asumsi tersembunyi atau overflow.",
            "Simulasi kompetisi penuh|Menyelesaikan rangkaian soal dengan catatan strategi dan revisi solusi.",
        ],
        "logika-dan-riset": [
            "Merumuskan kontribusi penelitian|Menjelaskan pertanyaan yang belum dijawab serta alasan pentingnya.",
            "Desain penelitian yang dapat diaudit|Mendokumentasikan sampel, alat, keputusan analisis, dan perubahan rencana.",
            "Analisis data serta alternatif|Menguji apakah temuan bertahan pada spesifikasi atau subkelompok berbeda.",
            "Klaim kausal dan batasnya|Membedakan bukti eksperimen, kuasi eksperimen, serta korelasi observasional.",
            "Reproduksibilitas hasil|Menyimpan data yang aman dan langkah analisis agar dapat diulang.",
            "Penulisan ilmiah yang jernih|Menyusun abstrak, metode, hasil, pembahasan, dan sitasi tanpa melebihkan temuan.",
            "Telaah sejawat dan perbaikan|Menjawab kritik dengan bukti atau revisi yang terbuka.",
            "Presentasi akhir dan refleksi|Mempertahankan kesimpulan, mengakui keterbatasan, serta mengusulkan riset berikutnya.",
        ],
    },
})


def main():
    count = 0
    by_level = {"smp": [], "sma": []}
    for grade, tracks in TOPICS.items():
        stage = "Fase D" if grade.endswith("smp") else "Fase E" if grade.startswith("kelas-10") else "Fase F"
        level = "SMP" if grade.endswith("smp") else "SMA"
        folder = ROOT / ("pengayaan-smp" if level == "SMP" else "pengayaan-sma") / grade
        folder.mkdir(parents=True, exist_ok=True)
        number = int(grade.split("-")[1])
        for slug, topics in tracks.items():
            if len(topics) != 8 or len({item.split("|", 1)[0] for item in topics}) != 8:
                raise ValueError(f"Expected eight distinct topics in {grade}/{slug}")
            title, purpose = TRACKS[slug]
            lines = [f"# {title} — Kelas {number} {level}", "",
                     "1. **Status:** Pengayaan Project Pintar; bukan mata pelajaran wajib baru dan bukan pengganti CP nasional.",
                     f"2. **Tahap:** {stage}; rancangan satu tahun ajaran untuk kelas {number}.",
                     f"3. **Tujuan:** {purpose}",
                     "4. **Bentuk:** delapan materi dalam dua semester; soal dan pembahasannya disusun per materi setelah kurasi.",
                     "5. **Prinsip:** tantangan meningkat lewat strategi dan bukti; tiap soal tetap diperiksa agar sesuai usia, prasyarat, dan materi.", ""]
            for semester in (1, 2):
                lines.extend([f"## Semester {semester}", ""])
                for index in range((semester - 1) * 4, semester * 4):
                    name, scope = topics[index].split("|", 1)
                    lines.append(f"{index + 1}. **{name}.** {scope}")
                lines.append("")
            lines.extend(["## Capaian jalur pengayaan", "",
                          "1. Murid menyelesaikan masalah baru dengan strategi yang dapat dijelaskan dan diperiksa.",
                          "2. Murid mengaitkan kesimpulan dengan bukti serta menyatakan asumsi dan keterbatasannya.",
                          "3. Murid memperbaiki solusi setelah menerima umpan balik atau menemukan contoh lawan.", "",
                          "## Acuan", "",
                          f"- [Capaian Pembelajaran 2025]({SOURCES['cp']}) sebagai rujukan fase dan prasyarat.",
                          f"- [Informasi OSN {level} 2026]({SOURCES[level.lower()]}) sebagai konteks pembinaan talenta; unit ini bukan salinan silabus lomba.",
                          "- Kurikulum inti Project Pintar pada `docs/kurikulum/kelas-*` sebagai peta prasyarat.", "",
                          "Pembagian per kelas dan semester adalah rancangan editorial Project Pintar. Cakupan lomba dapat berubah; cocokkan silabus resmi tahun berjalan sebelum pembinaan kompetisi.", ""])
            (folder / f"{slug}.md").write_text("\n".join(lines), encoding="utf-8")
            by_level[level.lower()].append((grade, slug, title))
            count += 1
    for level, documents in by_level.items():
        root = ROOT / f"pengayaan-{level}"
        heading = "SMP" if level == "smp" else "SMA"
        lines = [f"# Kurikulum pengayaan {heading} Project Pintar", "",
                 "Dokumen dalam jalur ini adalah rancangan pengayaan Project Pintar. Isinya melengkapi mata pelajaran inti pada `docs/kurikulum/kelas-*`, tidak menggantikan CP nasional dan tidak mengubah status mata pelajaran wajib atau pilihan.", "",
                 "Setiap kelas mempunyai materi terpisah per jalur, delapan materi per jalur: empat pada setiap semester. Kesulitan kompetisi dibangun melalui penalaran, bukti, pengujian kasus, dan masalah baru. Peta ini tidak mengklaim sebagai silabus resmi OSN.", "",
                 "## Peta dokumen", ""]
        for grade, slug, title in documents:
            lines.append(f"- [Kelas {int(grade.split('-')[1])} {heading} — {title}]({grade}/{slug}.md)")
        lines.extend(["", "## Rujukan", "",
                      f"- [Capaian Pembelajaran 2025]({SOURCES['cp']}).",
                      f"- [Cabang OSN 2026 untuk SD, SMP, dan SMA]({SOURCES[level]}).", "",
                      "Cakupan tiap tahun lomba perlu dicek kembali pada panduan resminya. Pengayaan informatika dan riset di sini adalah jalur keterampilan tambahan; bidang OSN SMP 2026 adalah Matematika, IPA, dan IPS, sedangkan bidang SMA 2026 mencakup Matematika, Fisika, Kimia, Informatika/Komputer, Biologi, Astronomi, Ekonomi, Kebumian, dan Geografi.", ""])
        (root / "README.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {count} secondary enrichment curriculum documents")


if __name__ == "__main__":
    main()
