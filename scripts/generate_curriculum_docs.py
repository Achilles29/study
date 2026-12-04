#!/usr/bin/env python3
"""Generate the Project Pintar annual curriculum maps from reviewed topic outlines.

The maps are an editorial sequence derived from the national phase CP. They are
not a reproduction of government-mandated, grade-specific chapter lists.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "docs" / "kurikulum"
STRUCTURE = "https://kurikulum.kemendikdasmen.go.id/file/1752637369_manage_file.pdf"
CP = "https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf"

# Each outline has eight ordered units: four per semester. A unit is
# "topic :: observable learning evidence".
plans = {}


def add(grade, subject, outline, status="Wajib", note=""):
    units = [item.strip() for item in outline.split("\n") if item.strip()]
    if len(units) != 8 or any(" :: " not in item for item in units):
        raise ValueError(f"{grade}/{subject}: exactly 8 'topic :: evidence' units required")
    plans[(grade, subject)] = (status, note, [tuple(item.split(" :: ", 1)) for item in units])


def topics(grade, subject, outline, status="Wajib", note=""):
    units = [item.strip() for item in outline.split(";") if item.strip()]
    if len(units) != 8:
        raise ValueError(f"{grade}/{subject}: exactly 8 units required, got {len(units)}")
    plans[(grade, subject)] = (status, note, [(item, "") for item in units])


add(1, "Matematika", """
Bilangan 0–10 dan banyak benda :: Menghitung, membandingkan, dan menjelaskan banyak benda konkret.
Bilangan sampai 20 :: Membaca, menulis, mengurutkan, dan memecah bilangan dengan benda atau gambar.
Penjumlahan sampai 20 :: Menyelesaikan cerita penggabungan dan memeriksa hasil dengan alat konkret.
Pengurangan sampai 20 :: Menyelesaikan cerita pengambilan serta menjelaskan hubungan dengan penjumlahan.
Pola gambar dan bilangan :: Melanjutkan pola sederhana dan menyebutkan aturannya.
Bangun datar dan benda ruang :: Mengelompokkan bentuk menurut ciri yang tampak dan posisi benda.
Panjang, berat, dan waktu awal :: Membandingkan dengan satuan tidak baku dan membaca urutan kegiatan harian.
Data gambar sederhana :: Mengumpulkan data kelas, membuat piktogram, dan menjawab pertanyaan dari data.
""")
add(2, "Matematika", """
Nilai tempat sampai 100 :: Membaca, membandingkan, dan mengurai puluhan serta satuan.
Penjumlahan dan pengurangan sampai 100 :: Memilih strategi hitung dan memeriksa jawaban dengan cara lain.
Perkalian sebagai kelompok sama banyak :: Menyatakan susunan benda dalam kalimat penjumlahan berulang.
Pembagian sebagai berbagi sama banyak :: Membagi benda konkret serta menjelaskan sisa bila ada.
Pecahan setengah dan seperempat :: Menunjukkan bagian sama besar dari keseluruhan konkret.
Pola, kesetaraan, dan kalimat matematika :: Menemukan nilai yang hilang dalam kesetaraan sederhana.
Bangun, posisi, pengukuran, dan waktu :: Mengenali ciri bentuk serta mengukur panjang dan lama kegiatan.
Data dan diagram gambar :: Menyajikan hasil pengamatan serta membandingkan kategori.
""")
add(3, "Matematika", """
Bilangan cacah sampai 10.000 :: Menjelaskan nilai tempat, mengurutkan, dan membulatkan secara wajar.
Operasi bilangan cacah :: Menyelesaikan masalah empat operasi dengan model atau strategi tertulis.
Kelipatan dan faktor awal :: Menemukan kelipatan serta faktor suatu bilangan dengan susunan benda.
Pecahan satuan dan pecahan senilai :: Menunjukkan, membandingkan, dan menggambar pecahan sederhana.
Pola bilangan dan hubungan operasi :: Melanjutkan pola serta menentukan bilangan yang belum diketahui.
Pengukuran panjang, massa, dan waktu :: Memilih satuan baku serta mengubah satuan yang dekat.
Bangun datar, keliling, dan luas awal :: Mengidentifikasi ciri serta menghitung keliling dan luas dengan petak.
Data tabel dan diagram batang :: Membaca, membuat, dan menafsirkan data sederhana.
""")
add(4, "Matematika", """
Bilangan besar dan operasi campuran :: Menguraikan nilai tempat dan menjelaskan urutan perhitungan.
Faktor, kelipatan, dan bilangan prima :: Mendaftar faktor dan kelipatan serta mengenali bilangan prima.
Pecahan senilai dan perbandingan :: Membandingkan pecahan dengan model dan penyebut yang sesuai.
Desimal dan hubungan dengan pecahan :: Menyatakan persepuluhan serta perseratusan dalam konteks ukuran.
Pola dan kalimat matematika :: Menemukan aturan pola serta menyelesaikan kesetaraan satu langkah.
Sudut, garis, dan bangun datar :: Mengukur sudut dan menghubungkan sifat sisi serta sudut.
Keliling, luas, dan satuan :: Menyelesaikan masalah ukuran bangun datar dengan satuan tepat.
Data dan interpretasi diagram :: Menyajikan data dan menjelaskan kesimpulan yang didukung data.
""")
add(5, "Matematika", """
Bilangan cacah dan operasi bersusun :: Menyelesaikan masalah bilangan besar dan memperkirakan kewajaran hasil.
KPK dan penerapannya :: Menentukan kelipatan persekutuan terkecil untuk jadwal atau kejadian berulang.
FPB dan penerapannya :: Menentukan faktor persekutuan terbesar untuk pembagian sama banyak.
Operasi pecahan :: Menggunakan pecahan senilai untuk penjumlahan dan pengurangan.
Desimal dan persentase awal :: Menghubungkan pecahan, desimal, dan persen sederhana.
Bangun datar, sudut, dan luas :: Memilih rumus atau strategi berdasarkan bentuk yang diketahui.
Bangun ruang dan jaring-jaring :: Mengenali sifat, menggambar jaring-jaring, dan membandingkan volume kubus satuan.
Data serta peluang sederhana :: Menafsirkan tabel atau diagram dan membedakan mungkin, pasti, tidak mungkin.
""")
add(6, "Matematika", """
Bilangan, KPK, dan FPB dalam masalah :: Memilih operasi dan menjelaskan alasan memakai KPK atau FPB.
Pecahan, desimal, dan persen :: Menghitung serta membandingkan berbagai bentuk bilangan rasional sederhana.
Rasio dan skala :: Menyelesaikan perbandingan senilai dan membaca skala pada denah.
Pola serta hubungan variabel :: Menyatakan aturan pola dalam kalimat matematika sederhana.
Keliling dan luas gabungan :: Memecah bangun, menghitung ukuran, dan memeriksa satuannya.
Volume kubus dan balok :: Menghitung volume melalui kubus satuan dan perkalian ukuran rusuk.
Koordinat dan bangun ruang :: Menentukan posisi pada peta petak dan mengenali representasi ruang.
Data, rata-rata, dan peluang awal :: Menyajikan data, membandingkan ukuran pemusatan, dan menilai kemungkinan.
""")
add(7, "Matematika", """
Bilangan bulat dan rasional :: Mengurutkan, mengoperasikan, dan menaksir hasil dalam konteks.
Rasio, skala, dan proporsi :: Memodelkan perbandingan senilai atau berbalik nilai secara tepat.
Aljabar dan bentuk ekuivalen :: Menyusun ekspresi, mengelompokkan suku sejenis, dan menilai substitusi.
Persamaan serta pertidaksamaan linear :: Menentukan solusi dan memeriksanya dalam cerita nyata.
Garis, sudut, dan segitiga :: Menalar hubungan sudut dan sifat bangun datar.
Keliling serta luas bangun datar :: Memecah bentuk kompleks dan menjaga satuan.
Penyajian data :: Membuat tabel atau diagram dan menafsirkan variasi data.
Peluang empiris dan teoretis awal :: Membandingkan frekuensi percobaan dengan kemungkinan yang dihitung.
""")
add(8, "Matematika", """
Bilangan berpangkat dan bentuk akar awal :: Menggunakan sifat bilangan untuk menyederhanakan perhitungan.
Relasi, fungsi, dan grafik :: Menyatakan aturan hubungan dalam tabel, rumus, dan grafik.
Persamaan garis lurus :: Menafsirkan gradien serta titik potong dalam konteks.
Sistem persamaan linear dua variabel :: Memodelkan dan memeriksa solusi dua hubungan linear.
Teorema Pythagoras :: Menghitung panjang yang belum diketahui dan menjelaskan syarat penerapannya.
Transformasi geometri :: Menggambar bayangan translasi, refleksi, rotasi, dan dilatasi sederhana.
Bangun ruang sisi datar :: Menghitung luas permukaan dan volume melalui jaring-jaring.
Statistika dan peluang :: Menafsirkan pusat data, sebaran sederhana, dan peluang kejadian.
""")
add(9, "Matematika", """
Eksponen dan bentuk akar :: Menyederhanakan bentuk serta menilai besaran dalam konteks.
Persamaan kuadrat :: Menentukan akar dengan faktorisasi atau strategi lain yang sesuai.
Fungsi kuadrat :: Menghubungkan bentuk aljabar, grafik, dan situasi maksimum atau minimum.
Kesebangunan dan kekongruenan :: Membuktikan kesesuaian bentuk serta memakai perbandingan sisi.
Lingkaran dan bangun ruang sisi lengkung :: Menghitung panjang, luas, luas permukaan, dan volume.
Transformasi serta koordinat :: Menjelaskan posisi dan perubahan bentuk pada bidang Kartesius.
Analisis data :: Memilih representasi dan menafsirkan pusat serta sebaran data.
Peluang gabungan sederhana :: Menghitung ruang sampel dan membedakan kejadian yang mungkin.
""")
add(10, "Matematika", """
Sifat bilangan berpangkat :: Menggeneralisasi pangkat bulat dan pecahan serta memeriksa hasil operasi.
Persamaan dan fungsi eksponensial :: Menyelesaikan persamaan berbasis sama dan memodelkan pertumbuhan atau peluruhan.
Sistem pertidaksamaan linear dua variabel :: Memodelkan kendala serta daerah solusi dalam konteks.
Persamaan dan fungsi kuadrat :: Membandingkan bentuk aljabar, akar termasuk imajiner, dan grafik.
Trigonometri segitiga siku-siku :: Menggunakan rasio trigonometri untuk jarak atau tinggi.
Sebaran data dan pilihan diagram :: Menghitung jangkauan interkuartil serta membaca histogram, dot plot, dan box plot.
Hubungan dua variabel :: Menafsirkan diagram pencar dan membedakan korelasi dari sebab-akibat.
Evaluasi laporan statistik :: Memeriksa pilihan grafik, ringkasan data, dan kesimpulan dalam laporan media.
""")
add(11, "Matematika", """
Barisan aritmetika dan geometri :: Menjelaskan aturan suku dan menerapkannya pada pola kontekstual.
Deret dan jumlah berhingga :: Menghitung jumlah deret serta memeriksa kewajaran hasil.
Bunga tunggal dan bunga majemuk :: Membandingkan pertumbuhan nilai dengan asumsi serta satuan waktu jelas.
Anuitas dan keputusan keuangan :: Memodelkan cicilan atau investasi dan menyelidiki pengaruh suku bunga.
Komposisi dan invers fungsi :: Menentukan fungsi balik pada domain yang memungkinkan.
Transformasi fungsi :: Menafsirkan perubahan grafik fungsi linear, kuadrat, dan eksponensial.
Lingkaran dan unsur-unsurnya :: Menalar hubungan sudut, busur, dan garis singgung.
Asosiasi data bivariat :: Membandingkan data kategorikal atau numerik serta membedakan asosiasi dari sebab-akibat.
""")
add(12, "Matematika", """
Pemodelan keuangan lanjutan :: Membandingkan bunga dan anuitas serta risiko asumsi model.
Fungsi dalam situasi nyata :: Memilih model linear, kuadrat, atau eksponensial dan menilai batas pemakaiannya.
Lingkaran dalam masalah geometri :: Menghubungkan unsur lingkaran untuk menentukan ukuran yang belum diketahui.
Data bivariat dan garis kecocokan terbaik :: Menyelidiki asosiasi serta memperkirakan model linear dari data numerik.
Peluang kejadian majemuk :: Menyusun ruang sampel dan menentukan frekuensi harapan.
Kejadian saling bebas dan saling lepas :: Menguji perbedaan konsep dan menghitung peluangnya.
Peluang bersyarat, permutasi, dan kombinasi :: Memilih metode pencacahan serta menafsirkan syarat kejadian.
Proyek akhir matematika :: Menyajikan model, data, asumsi, perhitungan, dan refleksi perbaikan.
""")

# Language, citizenship, and health: grade-specific annual progressions.
for grade, outline in {
    1: "Menyimak cerita dan instruksi singkat; Berbicara tentang diri dan lingkungan; Mengenal bunyi, huruf, dan suku kata; Membaca kata serta kalimat sederhana; Menulis huruf dan kata terbaca; Memahami informasi pada gambar dan teks pendek; Menceritakan kembali urutan peristiwa; Menulis kalimat tentang pengalaman",
    2: "Menyimak cerita dan menemukan tokoh; Berbicara sopan dan bertanya untuk klarifikasi; Membaca lancar teks pendek; Memahami petunjuk dan informasi sehari-hari; Menulis kalimat dengan ejaan awal; Menyusun paragraf pengalaman; Membedakan fakta sederhana dan pendapat; Menceritakan kembali bacaan secara runtut",
    3: "Menemukan ide pokok teks narasi; Membaca dan menulis teks deskripsi; Bertanya serta melaporkan hasil wawancara sederhana; Menulis petunjuk atau prosedur; Membaca puisi dan memahami pilihan kata; Menyusun cerita pengalaman runtut; Menyampaikan pendapat dengan alasan; Merevisi ejaan dan urutan paragraf",
    4: "Membaca teks informasi dan menemukan gagasan utama; Mendeskripsikan objek berdasarkan pengamatan; Menulis prosedur dengan langkah jelas; Membaca cerita dan menganalisis tokoh serta alur; Menyimak paparan dan mencatat informasi; Menulis laporan pengamatan; Berdiskusi dengan alasan dan tanggapan sopan; Menyunting tulisan serta mempresentasikannya",
    5: "Membandingkan informasi dari dua teks; Menulis narasi dengan alur serta sudut pandang; Menelaah teks eksplanasi sederhana; Menulis laporan hasil pengamatan; Mengidentifikasi klaim dan bukti dalam teks; Berpidato singkat dengan struktur jelas; Mengapresiasi puisi dan karya sastra; Menyunting tulisan untuk pembaca tertentu",
    6: "Membaca kritis teks informasi dan sumbernya; Merangkum gagasan pokok tanpa mengubah makna; Menulis eksplanasi sebab-akibat; Menyusun teks persuasif dengan alasan; Menganalisis cerita dan pesan; Diskusi serta presentasi berbasis data; Menulis laporan atau ulasan bacaan; Proyek literasi dengan revisi dan refleksi",
    7: "Teks deskripsi dan rincian pengamatan; Cerita fantasi dan hubungan sebab-akibat; Teks prosedur dan ketepatan langkah; Teks berita serta verifikasi fakta; Puisi rakyat dan unsur bahasa; Surat pribadi serta surat resmi; Teks tanggapan dengan alasan; Presentasi hasil membaca dan revisi tulisan",
    8: "Teks laporan hasil observasi; Iklan, slogan, dan pesan persuasif; Artikel populer berbasis sumber; Teks eksplanasi dan hubungan sebab-akibat; Puisi modern dan interpretasi; Drama serta dialog; Teks ulasan karya; Diskusi dan penyuntingan naskah",
    9: "Teks laporan percobaan; Pidato persuasif dan bukti; Cerpen serta sudut pandang; Teks tanggapan kritis; Diskusi isu publik dengan sumber; Teks inspiratif dan biografi; Sintesis beberapa bacaan; Portofolio menulis dan berbicara",
    10: "Teks laporan hasil observasi kritis; Teks eksposisi dan argumentasi; Teks anekdot serta konteks sosial; Hikayat dan cerpen dalam konteks; Negosiasi dengan kepentingan berbeda; Biografi dan verifikasi sumber; Puisi serta pertunjukan; Karya tulis multimodal dan revisi",
    11: "Teks prosedur kompleks dan keberterimaan; Teks eksplanasi isu aktual; Argumentasi dengan bukti dan sanggahan; Cerpen serta konteks pengarang; Resensi atau ulasan kritis; Proposal kegiatan atau penelitian; Presentasi dan debat akademik; Portofolio publikasi serta revisi",
    12: "Membaca kritis lintas sumber; Esai argumentatif dan sintesis bukti; Teks editorial dan bias; Apresiasi novel atau drama; Laporan penelitian sederhana; Presentasi temuan dan tanya jawab; Penyuntingan naskah untuk khalayak; Proyek literasi akhir dan refleksi",
}.items(): topics(grade, "Bahasa Indonesia", outline)

for grade, outline in {
    1: "Simbol dan bunyi sila Pancasila; Aturan kelas dan keluarga; Identitas diri serta teman; Kebiasaan saling menghormati; Hak dan kewajiban sederhana; Kerja sama menjaga kelas; Perbedaan sebagai hal wajar; Musyawarah memilih kegiatan kelas",
    2: "Makna sederhana sila Pancasila; Aturan bersama dan alasannya; Hak serta kewajiban di rumah; Hak serta kewajiban di sekolah; Keragaman bahasa dan kebiasaan; Gotong royong di lingkungan; Musyawarah dan keputusan; Menjaga simbol serta ruang bersama",
    3: "Pancasila dalam tindakan sehari-hari; Norma di rumah dan sekolah; Hak, kewajiban, serta tanggung jawab; Identitas dan keragaman budaya; Musyawarah dalam kelompok; Kerja sama lintas perbedaan; Mengenal wilayah tempat tinggal; Proyek aturan kelas yang adil",
    4: "Sejarah dan makna nilai Pancasila; Konstitusi dan aturan sederhana; Hak serta kewajiban warga sekolah; Keberagaman agama dan budaya; Bhinneka Tunggal Ika dalam praktik; Musyawarah serta keputusan adil; Wilayah Indonesia dan persatuan; Proyek kepedulian lingkungan bersama",
    5: "Nilai tiap sila dalam kasus nyata; Norma dan aturan yang disepakati; Hak anak serta tanggung jawab; Keragaman dan anti perundungan; Musyawarah dengan alasan; Gotong royong dan kepedulian sosial; NKRI dan kehidupan antardaerah; Proyek pemecahan masalah bersama",
    6: "Pancasila sebagai dasar hidup bersama; Undang-Undang Dasar dan aturan turunan awal; Hak, kewajiban, dan keadilan; Menghormati perbedaan identitas; Keputusan demokratis dan inklusif; Persatuan dalam keberagaman; Wilayah serta kedaulatan Indonesia; Aksi warga sekolah dan refleksi",
    7: "Sejarah perumusan Pancasila; Norma dan tata kehidupan; Hak serta kewajiban warga; Bhinneka Tunggal Ika; Musyawarah dan pengambilan keputusan; Wilayah NKRI serta wawasan kebangsaan; Kesetaraan dan anti diskriminasi; Proyek partisipasi di sekolah",
    8: "Kedudukan Pancasila; Konstitusi dan aturan negara; Lembaga serta tata kelola sederhana; Hak asasi dan tanggung jawab; Keragaman serta persatuan; Kebebasan berpendapat yang bertanggung jawab; Partisipasi warga; Studi kasus keputusan publik",
    9: "Pancasila dan tantangan kebangsaan; UUD 1945 serta sistem hukum; Demokrasi dan pemilu; Hak asasi serta penyelesaian konflik; Keragaman di ruang digital; NKRI dalam hubungan global; Partisipasi sosial; Proyek advokasi masalah lokal",
    10: "Gagasan pendiri bangsa tentang Pancasila; Pancasila sebagai dasar negara; Konstitusi dan norma; Hak serta kewajiban warga negara; Bhinneka Tunggal Ika dan identitas; Persatuan dan kewargaan digital; Musyawarah dalam isu publik; Proyek tindakan kebangsaan",
    11: "Pancasila dalam kebijakan publik; Kedudukan dan perubahan konstitusi; Sistem pemerintahan Indonesia; Hak asasi manusia dan kasus; Demokrasi serta partisipasi; Keberagaman dan konflik sosial; Peran warga di tingkat lokal; Analisis usulan kebijakan",
    12: "Pancasila menghadapi perubahan sosial; Konstitusi, hukum, dan keadilan; Pemerintahan serta pengawasan publik; Hak asasi dan tanggung jawab global; Demokrasi di ruang digital; Persatuan dalam hubungan internasional; Partisipasi warga yang etis; Proyek kewargaan dan refleksi",
}.items(): topics(grade, "Pendidikan Pancasila", outline)

for grade, outline in {
    1: "Gerak lokomotor aman; Gerak nonlokomotor dan keseimbangan; Lempar tangkap benda ringan; Permainan sederhana beraturan; Gerak berirama; Kebersihan tubuh; Pilihan makan serta minum sehat; Istirahat dan keselamatan bermain",
    2: "Variasi berjalan, berlari, dan melompat; Keseimbangan serta kelincahan; Melempar dan menangkap; Permainan kerja sama; Gerak berirama berpasangan; Kebugaran dasar; Kebersihan diri dan lingkungan; Keselamatan serta sikap sportif",
    3: "Kombinasi gerak dasar; Permainan bola kecil modifikasi; Permainan bola besar modifikasi; Senam dan keseimbangan; Gerak berirama; Kebugaran dan denyut nadi awal; Gizi seimbang serta kebersihan; Aturan aman dan sportivitas",
    4: "Kombinasi lokomotor dan manipulatif; Permainan bola kecil; Permainan bola besar; Atletik dasar; Senam lantai sederhana; Aktivitas ritmik; Kebugaran dan pemanasan; Kesehatan tubuh serta pencegahan cedera",
    5: "Strategi permainan beregu sederhana; Teknik dasar bola besar; Teknik dasar bola kecil; Lari, lompat, serta lempar; Senam dan keselamatan alat; Aktivitas ritmik; Latihan kebugaran terukur; Gizi, kebersihan, serta pengelolaan emosi",
    6: "Variasi gerak dalam permainan; Taktik sederhana bola besar; Keterampilan bola kecil; Atletik dan pencatatan kemajuan; Senam dan gerak berirama; Rencana kebugaran pribadi; Kesehatan reproduksi sesuai usia; Pencegahan risiko dan pertolongan awal sederhana",
    7: "Pemanasan serta gerak dasar; Permainan bola besar dan kerja sama; Permainan bola kecil; Atletik dan teknik aman; Senam lantai; Aktivitas gerak berirama; Kebugaran serta pengukuran diri; Gizi, kesehatan, dan keselamatan",
    8: "Strategi sederhana permainan bola besar; Keterampilan permainan bola kecil; Atletik dan evaluasi teknik; Bela diri atau aktivitas alternatif aman; Senam dan keseimbangan; Aktivitas ritmik berkelompok; Program kebugaran dan intensitas; Kesehatan remaja serta keputusan aman",
    9: "Taktik permainan beregu; Variasi permainan bola kecil; Atletik dan performa diri; Bela diri atau aktivitas alternatif; Rangkaian senam; Aktivitas ritmik; Program kebugaran mandiri; Pencegahan cedera serta kesehatan remaja",
    10: "Taktik gerak permainan beregu; Keterampilan permainan individual; Atletik dan analisis gerak; Senam serta keselamatan; Aktivitas ritmik; Perencanaan kebugaran; Gizi dan kesehatan remaja; Pertolongan awal serta risiko aktivitas",
    11: "Strategi permainan dan kepemimpinan tim; Analisis teknik gerak; Aktivitas atletik dan target pribadi; Senam atau aktivitas alternatif; Aktivitas ritmik kreatif; Program kebugaran berbasis data; Kesehatan fisik serta mental; Keselamatan dan pencegahan cedera",
    12: "Adaptasi taktik permainan; Evaluasi teknik dan kemajuan; Aktivitas kebugaran berkelanjutan; Pilihan aktivitas rekreasi sehat; Senam atau gerak ritmik; Rencana kesehatan pribadi; Keputusan aman terkait zat adiktif; Proyek gaya hidup aktif",
}.items(): topics(grade, "PJOK", outline)

for grade, outline in {
    1: "Sapaan dan perkenalan lisan; Benda serta warna di kelas; Angka dan usia; Keluarga dan teman; Instruksi kelas sederhana; Hewan serta benda sekitar; Lagu dan cerita bergambar; Dialog singkat tentang diri",
    2: "Sapaan dan ungkapan sopan; Angka, waktu, dan hari; Kegiatan harian; Tempat di sekolah; Makanan dan minuman; Deskripsi benda sederhana; Cerita gambar dengan kalimat pendek; Percakapan berpasangan",
    3: "Identitas dan keluarga; Rutinitas harian; Benda serta tempat sekolah; Hobi dan kesukaan; Deskripsi orang atau hewan; Petunjuk arah sederhana; Membaca teks pendek bergambar; Menulis pesan singkat",
    4: "Menceritakan kegiatan sehari-hari; Bertanya dan menjawab waktu; Mendeskripsikan tempat; Makanan dan kebiasaan sehat; Hobi serta kemampuan; Cerita pengalaman pendek; Membaca teks fungsional sederhana; Presentasi lisan singkat",
    5: "Kegiatan dan jadwal; Deskripsi orang serta tempat; Petunjuk dan arah; Pengalaman masa lalu sederhana; Rencana kegiatan; Membaca teks informasi pendek; Menulis paragraf pendek; Percakapan dan proyek kelompok",
    6: "Interaksi dan ungkapan pendapat; Deskripsi lokasi serta peristiwa; Petunjuk dan prosedur; Cerita lampau sederhana; Rencana masa depan; Membandingkan informasi dua teks; Menulis pesan atau cerita pendek; Presentasi multimodal sederhana",
    7: "Greetings and self-introduction; Daily activities and routines; Describing people and places; Instructions and procedures; Short stories and retelling; Notices and messages; Giving opinions politely; Short oral and written project",
    8: "Personal experiences and recounts; Descriptions and comparisons; Plans and invitations; Instructions and safety messages; Narrative reading; Opinions with reasons; Short factual reports; Presentation and revision",
    9: "Experiences and reflection; Explanations of processes; Information from multiple texts; Opinions and simple arguments; Stories and characters; Notices and digital messages; Interviews and presentations; Writing portfolio",
    10: "Self-identity and future goals; Descriptive and recount texts; Narrative texts and viewpoints; Procedure and explanation texts; Opinions with supporting reasons; Reading factual sources; Multimodal presentation; Writing revision and feedback",
    11: "Analytical exposition; Discussion with more than one view; Report and explanation texts; Literary interpretation; Formal and informal correspondence; Presenting evidence orally; Critical reading of digital media; Extended writing and revision",
    12: "Critical reading across sources; Argument and rebuttal; Academic and workplace communication; Literary response; Research summary in English; Presentation and question handling; Multimodal publication; Final language portfolio",
}.items():
    status = "Pengayaan/opsional menurut kesiapan sekolah" if grade <= 2 else "Wajib"
    topics(grade, "Bahasa Inggris", outline, status, "Bahasa Inggris kelas 1–2 adalah pengayaan Project Pintar; struktur nasional mulai mencantumkannya sebagai mata pelajaran wajib pada kelas 3." if grade <= 2 else "")

for grade, outline in {
    3: "Keterampilan mengamati dan bertanya; Ciri makhluk hidup dan kebutuhan; Bagian tumbuhan serta fungsinya; Benda dan perubahan wujud sehari-hari; Energi, cahaya, dan bunyi sekitar; Keluarga serta peran anggota; Peta sederhana lingkungan sekolah; Kegiatan ekonomi dan lingkungan setempat",
    4: "Proses inkuiri dan pencatatan data; Sistem tubuh dan kebiasaan sehat; Daur hidup serta pelestarian makhluk hidup; Gaya, gerak, dan energi; Perubahan materi serta pemanfaatannya; Peta dan bentang alam Indonesia; Keberagaman budaya serta interaksi sosial; Kebutuhan, kegiatan ekonomi, dan sumber daya",
    5: "Metode pengamatan dan bukti; Organ tubuh manusia dan kesehatan; Ekosistem serta hubungan antarmakhluk hidup; Cahaya, bunyi, dan energi; Bumi, cuaca, serta perubahan lingkungan; Letak dan keragaman wilayah Indonesia; Peristiwa sejarah Indonesia; Produksi, distribusi, konsumsi, dan keberlanjutan",
    6: "Perencanaan penyelidikan sederhana; Sistem organ dan kesehatan remaja; Adaptasi dan keseimbangan ekosistem; Listrik, magnet, dan energi alternatif; Tata surya serta perubahan bumi; Sejarah kemerdekaan dan kehidupan bangsa; Globalisasi serta keragaman budaya; Kegiatan ekonomi, sumber daya, dan aksi lingkungan",
}.items(): topics(grade, "IPAS", outline)

for grade, outline in {
    7: "Hakikat sains dan keselamatan laboratorium; Pengukuran serta ketidakpastian; Klasifikasi makhluk hidup; Ekologi dan interaksi organisme; Zat dan perubahan fisika atau kimia; Suhu, kalor, dan pemuaian; Gerak serta gaya; Bumi, tata surya, dan lingkungan",
    8: "Sel dan organisasi kehidupan; Sistem pencernaan dan nutrisi; Pernapasan, peredaran darah, dan ekskresi; Usaha, energi, serta pesawat sederhana; Tekanan pada zat; Getaran, gelombang, cahaya, dan bunyi; Unsur, senyawa, campuran, dan pemisahan; Penyelidikan lingkungan berbasis data",
    9: "Pertumbuhan, perkembangan, dan reproduksi; Pewarisan sifat dan bioteknologi; Listrik statis serta dinamis; Magnet dan penerapannya; Reaksi kimia serta perubahan lingkungan; Tanah, iklim, dan keberlanjutan; Teknologi dan dampaknya bagi kesehatan; Proyek inkuiri lintas konsep",
    10: "Metode ilmiah dan keselamatan; Pengukuran, satuan, dan data; Gerak, energi, dan perubahan iklim; Struktur materi serta reaksi kimia; Keanekaragaman dan klasifikasi; Ekosistem serta aliran energi; Bioteknologi dan dampaknya; Proyek inkuiri IPA terpadu",
}.items(): topics(grade, "IPA", outline)

for grade, outline in {
    7: "Identitas diri, keluarga, dan lingkungan; Peta serta kondisi geografis; Manusia dan kebutuhan; Kegiatan produksi, distribusi, konsumsi; Interaksi sosial dan lembaga; Perubahan masyarakat praaksara; Keragaman budaya Nusantara; Proyek masalah sosial lingkungan",
    8: "Letak strategis dan sumber daya Indonesia; Mobilitas penduduk serta lingkungan; Perdagangan antarwilayah; Aktivitas ekonomi dan pelaku usaha; Kerajaan Nusantara serta jaringan budaya; Kolonialisme dan perlawanan; Konflik serta integrasi sosial; Proyek analisis data wilayah",
    9: "Perubahan sosial dan globalisasi; Kerja sama ekonomi antarnegara; Pembangunan serta ketimpangan; Indonesia masa pergerakan nasional; Proklamasi dan awal kemerdekaan; Demokrasi serta perubahan politik; Tantangan lingkungan dan kependudukan; Proyek solusi berbasis bukti",
    10: "Peta, ruang, dan interaksi manusia-lingkungan; Dinamika litosfer, atmosfer, dan hidrosfer; Manusia, kelompok, dan lembaga sosial; Perubahan serta masalah sosial; Kelangkaan, pilihan, dan biaya peluang; Pasar dan perilaku ekonomi; Sejarah Indonesia dalam kajian sumber; Proyek IPS terpadu dan analisis bukti",
}.items(): topics(grade, "IPS", outline)

for grade, outline in {
    7: "Berpikir komputasional dan dekomposisi; Representasi data dan pola; Algoritma dan percabangan; Pemrograman visual; Sistem komputer; Jaringan dan internet; Keamanan, privasi, dan jejak digital; Proyek artefak digital sederhana",
    8: "Algoritma, pengulangan, dan pengujian; Struktur data sederhana; Pengolahan data dengan lembar kerja; Pemrograman teks atau visual lanjutan; Perangkat keras dan sistem operasi; Jaringan serta layanan internet; Dampak sosial dan etika digital; Proyek aplikasi kecil",
    9: "Pemodelan masalah dan efisiensi; Data serta visualisasi; Algoritma dan modularitas; Pemrograman serta debugging; Sistem komputer dan jaringan; Keamanan informasi; Dampak sosial otomasi; Proyek solusi digital yang diuji pengguna",
    10: "Berpikir komputasional dan desain algoritma; Representasi dan analisis data; Pemrograman terstruktur; Sistem komputer serta arsitektur; Jaringan dan internet; Keamanan siber serta privasi; Dampak sosial informatika; Proyek komputasi dengan dokumentasi",
    11: "Algoritma dan struktur data; Pemrograman modular; Basis data dan kualitas data; Pengembangan aplikasi; Jaringan serta keamanan; Etika dan dampak teknologi; Pengujian serta kolaborasi pengembangan; Proyek sistem informasi",
    12: "Analisis kebutuhan pengguna; Arsitektur aplikasi dan data; Algoritma serta optimasi; Implementasi dan integrasi; Pengujian serta keamanan; Aksesibilitas dan etika digital; Dokumentasi serta presentasi produk; Proyek akhir informatika",
}.items(): topics(grade, "Informatika", outline, "Wajib" if grade <= 10 else "Pilihan")

for grade, outline in {
    10: "Keterampilan berpikir sejarah; Sumber, bukti, dan kronologi; Asal-usul serta persebaran manusia; Kehidupan praaksara Nusantara; Kerajaan Hindu-Buddha dan jejaring budaya; Kerajaan Islam dan pertukaran; Kolonialisme serta perubahan masyarakat; Penulisan sejarah lokal berbasis sumber",
    11: "Sejarah sebagai penyelidikan; Kolonialisme dan perlawanan; Pergerakan nasional; Sumpah Pemuda dan identitas; Pendudukan Jepang; Proklamasi kemerdekaan; Mempertahankan kemerdekaan; Proyek sumber sejarah lokal",
    12: "Indonesia masa demokrasi parlementer; Demokrasi terpimpin; Orde Baru dan perubahan sosial; Reformasi serta demokratisasi; Indonesia dalam Perang Dingin; Hubungan internasional Indonesia; Sejarah lokal dan ingatan publik; Kajian sejarah kontemporer berbasis sumber",
}.items(): topics(grade, "Sejarah", outline)

for grade, outline in {
    5: "Berpikir komputasional tanpa gawai; Pola dan langkah algoritmik; Percabangan dalam kegiatan harian; Membuat program visual sederhana; Mengenal data dan kualitasnya; Apa itu kecerdasan artifisial; Privasi serta penggunaan aman; Proyek permainan atau cerita interaktif",
    6: "Memecah masalah nyata; Algoritma dan pengulangan; Pemrograman visual dengan kondisi; Data dan pelabelan sederhana; Pengenalan model AI dan kesalahannya; Mengevaluasi keluaran AI; Etika, privasi, dan hak cipta; Proyek solusi digital untuk sekolah",
    7: "Berpikir komputasional; Algoritma serta pemrograman visual; Data untuk menyelesaikan masalah; Cara kerja dasar sistem AI; Bias dan kesalahan keluaran; Prompt dan verifikasi informasi; Privasi, keamanan, dan etika; Proyek AI bertanggung jawab",
    8: "Dekomposisi masalah kompleks; Pemrograman dengan pengulangan; Pengumpulan dan pembersihan data; Pengenalan klasifikasi; Evaluasi akurasi sederhana; Bias data dan dampak sosial; Desain interaksi manusia-AI; Proyek prototipe dan uji coba",
    9: "Algoritma dan modularitas; Pemrograman berbasis data; Dataset dan visualisasi; Pembelajaran mesin konseptual; Evaluasi model serta kesalahan; Privasi dan kepemilikan data; AI generatif dan pemeriksaan fakta; Proyek solusi serta refleksi etika",
    10: "Algoritma dan pemodelan; Pemrograman untuk data; Dataset, representasi, dan kualitas; Dasar pembelajaran mesin; Evaluasi model dan bias; AI generatif serta batasan; Hukum, privasi, dan etika; Proyek AI dengan dokumentasi",
    11: "Perancangan sistem cerdas; Pengolahan data dan fitur; Klasifikasi atau prediksi; Metrik evaluasi dan validasi; Bias, fairness, dan keamanan; AI generatif serta pengujian; Desain solusi berpusat pada manusia; Proyek prototipe terukur",
    12: "Rumusan masalah dan dampak; Kurasi data yang sah; Implementasi prototipe AI; Evaluasi kinerja dan ketahanan; Privasi serta audit bias; Dokumentasi keputusan model; Uji pengguna dan iterasi; Proyek akhir AI bertanggung jawab",
}.items(): topics(grade, "Koding dan Kecerdasan Artifisial", outline, "Pilihan")

for grade, subject, outline in [
    (11,"Biologi","Sel dan bioproses; Transport membran serta metabolisme; Jaringan tumbuhan dan hewan; Sistem gerak; Sistem sirkulasi; Sistem pencernaan dan nutrisi; Sistem pernapasan serta ekskresi; Penyelidikan kesehatan berbasis bukti"),
    (12,"Biologi","Pertumbuhan dan perkembangan; Reproduksi dan kesehatan; Genetika serta pewarisan sifat; Mutasi serta variasi; Evolusi dan keanekaragaman; Bioteknologi serta bioetika; Ekologi dan keberlanjutan; Proyek biologi berbasis data"),
    (11,"Fisika","Pengukuran dan analisis data; Vektor dan gerak; Dinamika partikel; Usaha serta energi; Momentum dan impuls; Rotasi serta keseimbangan; Fluida statis dan dinamis; Proyek eksperimen mekanika"),
    (12,"Fisika","Getaran dan gelombang; Bunyi serta cahaya; Suhu dan termodinamika; Listrik statis; Rangkaian listrik; Magnet dan induksi; Fisika modern serta energi; Proyek eksperimen dan evaluasi model"),
    (11,"Kimia","Struktur atom dan sistem periodik; Ikatan dan bentuk molekul; Stoikiometri; Larutan serta konsentrasi; Termokimia; Laju reaksi; Kesetimbangan kimia; Proyek praktikum dan keselamatan"),
    (12,"Kimia","Asam, basa, dan pH; Hidrolisis serta larutan penyangga; Kelarutan dan hasil kali kelarutan; Elektrokimia; Kimia unsur; Senyawa karbon; Polimer dan kimia berkelanjutan; Proyek analisis kimia"),
    (11,"Geografi","Konsep dan pendekatan geografi; Peta, citra, serta SIG; Litosfer dan kebencanaan; Atmosfer dan iklim; Hidrosfer serta sumber air; Biosfer dan keanekaragaman; Sumber daya serta lingkungan; Proyek kajian wilayah"),
    (12,"Geografi","Kependudukan dan mobilitas; Desa, kota, dan interaksi; Ketimpangan serta pembangunan; Wilayah dan tata ruang; Globalisasi dan konektivitas; Perubahan iklim serta risiko bencana; Kerja sama antarwilayah; Proyek perencanaan ruang berbasis data"),
    (11,"Ekonomi","Kelangkaan dan pilihan; Permintaan, penawaran, dan pasar; Pelaku ekonomi dan pendapatan; Uang, bank, serta sistem pembayaran; Inflasi dan kebijakan moneter; Anggaran serta kebijakan fiskal; Koperasi dan badan usaha; Proyek literasi keuangan"),
    (12,"Ekonomi","Pertumbuhan serta pembangunan ekonomi; Pengangguran dan ketimpangan; Perdagangan internasional; Nilai tukar dan neraca pembayaran; Akuntansi dasar; Laporan keuangan sederhana; Kewirausahaan dan risiko; Proyek analisis masalah ekonomi"),
    (11,"Sosiologi","Interaksi dan tindakan sosial; Identitas serta kelompok sosial; Lembaga sosial; Konflik dan integrasi; Diferensiasi serta stratifikasi; Masalah sosial dan ketimpangan; Metode penelitian sosial; Proyek survei etis"),
    (12,"Sosiologi","Perubahan sosial; Globalisasi dan komunitas; Media digital serta perilaku sosial; Pemberdayaan masyarakat; Ketimpangan dan inklusi; Penelitian sosial lanjutan; Rancangan intervensi sosial; Evaluasi proyek masyarakat"),
    (11,"Antropologi","Manusia dan kebudayaan; Metode etnografi serta etika; Sistem kekerabatan; Bahasa serta simbol; Kepercayaan dan praktik budaya; Identitas dan keragaman; Perubahan budaya; Proyek observasi budaya lokal"),
    (12,"Antropologi","Antropologi ekonomi dan politik; Budaya populer; Migrasi serta diaspora; Teknologi dan budaya; Relasi kuasa dan representasi; Pelestarian warisan budaya; Penelitian etnografi kecil; Presentasi temuan secara etis"),
    (11,"Matematika Tingkat Lanjut","Polinomial, faktor, dan identitas; Matriks serta transformasi geometri; Trigonometri lingkaran satuan; Identitas serta aturan sinus dan cosinus; Fungsi rasional, akar, logaritma, nilai mutlak, dan piecewise; Vektor bidang serta pembuktian; Lingkaran, elips, dan garis singgung; Variabel acak serta distribusi binomial"),
    (12,"Matematika Tingkat Lanjut","Pemodelan dengan beragam fungsi; Laju perubahan serta konsep turunan; Turunan polinomial, eksponensial, dan trigonometri; Aplikasi turunan untuk sketsa, kecepatan, dan optimasi; Integral sebagai kebalikan turunan; Integral tentu serta luas; Distribusi normal dan nilai harapan; Proyek pemodelan matematika lanjutan"),
    (11,"Bahasa Indonesia Tingkat Lanjut","Membaca sastra lintas zaman; Analisis gaya bahasa; Esai analitis; Kritik sastra dengan bukti; Menulis cerita kreatif; Kajian teks ilmiah; Diskusi seminar; Portofolio karya dan revisi"),
    (12,"Bahasa Indonesia Tingkat Lanjut","Perbandingan karya sastra; Kritik budaya dan media; Esai penelitian; Menulis naskah panjang; Penyuntingan lanjutan; Presentasi akademik; Publikasi karya; Proyek literasi akhir"),
    (11,"Bahasa Inggris Tingkat Lanjut","Extended reading and inference; Analytical exposition; Discussion of contrasting views; Literary analysis; Academic listening and note-taking; Research-based writing; Debate and presentation; Revision portfolio"),
    (12,"Bahasa Inggris Tingkat Lanjut","Critical synthesis across texts; Academic argument and rebuttal; Literature in context; Research summary; Formal presentation; Intercultural communication; Editorial revision; Final language project"),
    (11,"Sejarah Tingkat Lanjut","Historiografi dan tafsir sumber; Kerajaan Nusantara dalam jejaring dunia; Kolonialisme dan ekonomi; Gerakan nasional dan organisasi; Perang dunia serta dampak regional; Revolusi kemerdekaan; Kajian arsip lokal; Penulisan argumen sejarah"),
    (12,"Sejarah Tingkat Lanjut","Perang Dingin dan dekolonisasi; Indonesia pascakemerdekaan; Orde Baru dalam sumber; Reformasi dan demokrasi; Sejarah sosial serta budaya; Ingatan publik dan kontroversi; Sejarah global kontemporer; Proyek historiografi mandiri"),
]: topics(grade, subject, outline, "Pilihan")

# Foreign languages are elective in phase F. These are annual planning maps,
# not claims of a nationally fixed CEFR level for each grade.
foreign = {
    "Bahasa Arab": ("Huruf Arab dan bunyi; Sapaan serta perkenalan; Keluarga dan identitas; Sekolah dan benda sekitar; Waktu serta kegiatan harian; Makanan dan pilihan; Deskripsi tempat; Dialog serta teks pendek", "Percakapan pengalaman; Kegiatan masa lalu; Rencana dan harapan; Teks informasi sederhana; Pendapat dan alasan; Budaya serta etika komunikasi; Presentasi singkat; Portofolio membaca dan menulis"),
    "Bahasa Jepang": ("Bunyi, hiragana, dan katakana; Salam serta perkenalan; Angka, waktu, dan jadwal; Keluarga serta teman; Benda dan tempat sekolah; Kegiatan harian; Makanan dan kesukaan; Dialog dan teks pendek", "Percakapan pengalaman; Petunjuk dan lokasi; Undangan serta rencana; Deskripsi budaya; Membaca teks praktis; Menulis pesan pendek; Presentasi tema pilihan; Portofolio komunikasi"),
    "Bahasa Jerman": ("Bunyi dan ejaan; Salam serta perkenalan; Angka dan waktu; Keluarga serta identitas; Sekolah dan benda; Kegiatan harian; Makanan dan hobi; Dialog sederhana", "Pengalaman dan rutinitas; Kota serta petunjuk arah; Undangan serta rencana; Deskripsi orang atau tempat; Membaca teks fungsional; Menulis pesan; Percakapan beralasan; Portofolio bahasa"),
    "Bahasa Korea": ("Hangeul dan bunyi; Salam serta perkenalan; Angka dan waktu; Keluarga serta teman; Sekolah dan tempat; Rutinitas harian; Makanan serta kesukaan; Dialog dan teks pendek", "Pengalaman sederhana; Arah dan transportasi; Rencana kegiatan; Deskripsi budaya; Membaca pesan praktis; Menulis pesan singkat; Presentasi tema pilihan; Portofolio komunikasi"),
    "Bahasa Mandarin": ("Pinyin dan nada; Salam serta perkenalan; Angka serta tanggal; Keluarga dan identitas; Sekolah dan benda; Kegiatan harian; Makanan serta kesukaan; Dialog dan aksara dasar", "Pengalaman sederhana; Lokasi dan arah; Undangan serta rencana; Deskripsi orang atau tempat; Membaca teks praktis; Menulis pesan pendek; Percakapan bertema; Portofolio komunikasi"),
    "Bahasa Prancis": ("Bunyi serta ejaan; Salam dan perkenalan; Angka serta waktu; Keluarga dan identitas; Sekolah serta tempat; Kegiatan harian; Makanan dan hobi; Dialog sederhana", "Pengalaman sederhana; Petunjuk dan lokasi; Undangan serta rencana; Deskripsi budaya; Membaca teks praktis; Menulis pesan; Percakapan dan presentasi; Portofolio bahasa"),
}
for subject, (first, second) in foreign.items():
    topics(11, subject, first, "Pilihan")
    topics(12, subject, second, "Pilihan")

# The arts are alternatives. A learner takes the strand available at school.
arts = {
    "Seni Musik": {
        1:"Bunyi sekitar dan sumbernya; Ketukan teratur; Lagu anak dan artikulasi; Kuat-lemah bunyi; Tinggi-rendah nada; Irama dengan tubuh; Bernyanyi bersama; Pertunjukan kecil dan apresiasi",
        2:"Pola irama pendek; Tempo cepat dan lambat; Dinamika sederhana; Lagu daerah anak; Alat musik sederhana; Bermain musik berkelompok; Membuat pola bunyi; Menanggapi penampilan teman",
        3:"Unsur irama dan melodi; Notasi sederhana; Lagu daerah dan maknanya; Teknik vokal awal; Alat musik ritmis; Kreasi pola musik; Ansambel sederhana; Refleksi pertunjukan",
        4:"Membaca pola notasi; Tempo dan dinamika; Ragam musik Nusantara; Teknik vokal serta alat; Motif melodi sederhana; Aransemen kelompok; Pertunjukan musik; Apresiasi dengan alasan",
        5:"Unsur musik dan ekspresi; Notasi serta frase; Musik daerah dan konteks; Teknik vokal atau instrumen; Komposisi pendek; Latihan ansambel; Pertunjukan dan dokumentasi; Kritik yang membangun",
        6:"Analisis irama dan melodi; Variasi tempo serta dinamika; Keragaman musik Nusantara; Teknik latihan mandiri; Aransemen sederhana; Kolaborasi ansambel; Pentas akhir; Evaluasi proses artistik",
        7:"Unsur dan struktur musik; Bunyi serta sumber suara; Musik tradisi setempat; Teknik vokal; Teknik instrumen; Komposisi motif pendek; Ansambel dan peran; Apresiasi pertunjukan",
        8:"Analisis karya musik; Musik Nusantara dan lintas budaya; Teknik bermain lanjutan; Notasi dan aransemen; Komposisi berdasarkan tema; Latihan kelompok; Pementasan; Ulasan karya berbasis unsur",
        9:"Gaya dan genre musik; Musik serta identitas budaya; Eksplorasi timbre; Aransemen kolaboratif; Komposisi dan revisi; Produksi atau perekaman sederhana; Pertunjukan publik; Kritik dan refleksi artistik",
        10:"Musik sebagai ekspresi; Analisis unsur dan bentuk; Tradisi serta musik kontemporer; Teknik vokal atau instrumen; Improvisasi; Komposisi bertema; Produksi pertunjukan; Evaluasi karya dan konteks",
        11:"Analisis gaya musik; Sejarah serta konteks karya; Teknik penampilan; Aransemen lanjutan; Komposisi orisinal; Kolaborasi produksi; Pertunjukan kurasi; Kritik musik yang argumentatif",
        12:"Riset musik dan audiens; Perancangan karya; Eksperimen bunyi; Produksi dan revisi; Kepemimpinan ansambel; Dokumentasi karya; Pementasan akhir; Refleksi serta portofolio",
    },
    "Seni Rupa": {
        1:"Garis dan bentuk sekitar; Warna dasar; Tekstur benda; Menggambar pengalaman; Kolase bahan aman; Bentuk dari kertas; Menceritakan karya; Pameran kelas",
        2:"Garis, warna, dan pola; Mengamati objek dekat; Menggambar ruang sederhana; Cetak dan kolase; Bentuk tiga dimensi; Motif dari lingkungan; Berbagi cerita karya; Pameran kecil",
        3:"Unsur rupa dan komposisi; Gambar pengamatan; Warna dan suasana; Motif hias daerah; Kolase serta cetak; Karya tiga dimensi; Proses revisi; Apresiasi karya teman",
        4:"Proporsi dan komposisi; Teknik gambar objek; Ragam hias Nusantara; Poster visual; Kerajinan rupa dari bahan sekitar; Bentuk tiga dimensi; Kurasi pameran; Ulasan karya berdasarkan unsur",
        5:"Pengamatan dan sketsa; Perspektif sederhana; Warna serta kontras; Seni rupa tradisi; Desain pesan visual; Patung atau konstruksi; Pameran dan label karya; Kritik yang sopan",
        6:"Analisis unsur dan prinsip rupa; Gambar ruang; Seni rupa lintas budaya; Desain poster informatif; Eksperimen media; Karya tiga dimensi; Portofolio proses; Pameran akhir",
        7:"Unsur dan prinsip rupa; Gambar pengamatan; Ragam hias; Tipografi serta poster; Eksperimen media; Karya tiga dimensi; Kurasi pameran; Apresiasi berbasis bukti",
        8:"Komposisi serta perspektif; Seni rupa daerah; Desain visual komunikasi; Fotografi atau gambar digital; Eksplorasi bahan; Karya bertema sosial; Pameran; Kritik dan revisi",
        9:"Gaya seni rupa; Identitas visual; Ilustrasi dan narasi; Seni rupa publik; Karya lintas media; Perancangan pameran; Dokumentasi proses; Refleksi atas audiens",
        10:"Kajian visual dan konteks; Unsur serta prinsip lanjut; Sketsa dan riset objek; Desain komunikasi; Eksperimen dua dimensi; Eksperimen tiga dimensi; Kurasi dan pameran; Kritik karya dengan alasan",
        11:"Sejarah dan konteks rupa; Kajian seniman atau tradisi; Riset visual; Perancangan karya; Eksperimen medium; Produksi serta revisi; Pameran kurasi; Kritik argumentatif",
        12:"Riset tema dan audiens; Konsep serta proposal karya; Eksperimen teknik; Produksi karya; Umpan balik dan revisi; Dokumentasi portofolio; Pameran akhir; Refleksi proses artistik",
    },
    "Seni Tari": {
        1:"Gerak tubuh dan ruang aman; Gerak mengikuti ketukan; Tinggi-rendah gerak; Meniru gerak alam; Ekspresi wajah sederhana; Gerak bersama teman; Rangkaian gerak pendek; Pertunjukan dan apresiasi",
        2:"Arah dan level gerak; Tempo serta irama; Gerak dari kegiatan harian; Motif tari daerah; Gerak berpasangan; Pola lantai sederhana; Rangkaian kelompok; Menanggapi penampilan",
        3:"Unsur ruang, waktu, tenaga; Eksplorasi gerak alam; Tari tradisi lokal; Pola lantai; Ekspresi serta karakter; Menyusun motif gerak; Latihan kelompok; Pertunjukan dan refleksi",
        4:"Analisis unsur tari; Ragam gerak Nusantara; Iringan dan tempo; Pola lantai berkelompok; Kreasi motif tari; Latihan dan revisi; Pementasan; Apresiasi berbasis unsur",
        5:"Gerak dan makna; Tari tradisi serta konteks; Teknik gerak aman; Iringan dan dinamika; Komposisi kelompok; Properti serta kostum aman; Pementasan; Ulasan karya",
        6:"Kajian tari daerah; Unsur gerak serta ekspresi; Eksplorasi musik pengiring; Perancangan koreografi; Kolaborasi latihan; Revisi gerak; Pementasan akhir; Refleksi proses",
        7:"Unsur tari; Tari tradisi setempat; Teknik dasar gerak; Pola lantai; Iringan dan ekspresi; Komposisi motif; Latihan kelompok; Pertunjukan serta apresiasi",
        8:"Analisis tari Nusantara; Teknik gerak lanjutan; Ruang serta dinamika; Perancangan koreografi; Musik dan properti; Latihan serta revisi; Pementasan; Ulasan berdasarkan konteks",
        9:"Tari dan identitas budaya; Kajian gaya tari; Eksperimen gerak; Komposisi tematik; Kolaborasi lintas seni; Produksi pertunjukan; Dokumentasi karya; Kritik dan refleksi",
        10:"Tari sebagai ekspresi; Kajian tradisi serta kontemporer; Teknik dan keselamatan; Eksplorasi ruang waktu tenaga; Koreografi bertema; Latihan dan produksi; Pertunjukan; Evaluasi artistik",
        11:"Analisis karya tari; Riset konteks budaya; Teknik gerak; Koreografi lanjutan; Eksperimen iringan; Kepemimpinan latihan; Pentas kurasi; Kritik argumentatif",
        12:"Riset tema serta audiens; Konsep koreografi; Eksperimen gerak; Produksi dan revisi; Pengaturan panggung; Dokumentasi karya; Pementasan akhir; Refleksi portofolio",
    },
    "Seni Teater": {
        1:"Bermain peran sederhana; Ekspresi wajah; Suara dan ucapan; Gerak tokoh; Cerita awal tengah akhir; Bermain peran berpasangan; Pentas mini; Menanggapi dengan sopan",
        2:"Tokoh dan perasaan; Dialog pendek; Improvisasi aman; Gerak serta ruang; Properti sederhana; Cerita berkelompok; Pentas kelas; Apresiasi peran teman",
        3:"Unsur cerita dan tokoh; Ekspresi suara; Gerak dan gestur; Improvisasi adegan; Naskah singkat; Latihan berkelompok; Pementasan; Refleksi proses",
        4:"Alur serta konflik sederhana; Membaca naskah; Penokohan; Ruang dan properti; Penyusunan adegan; Latihan serta revisi; Pentas; Ulasan berbasis unsur",
        5:"Analisis tokoh; Dialog dan intonasi; Improvisasi; Naskah dari cerita lokal; Tata panggung sederhana; Kolaborasi produksi; Pementasan; Kritik yang membangun",
        6:"Konteks cerita; Pengembangan karakter; Struktur naskah; Penyutradaraan awal; Latihan kelompok; Tata panggung aman; Pentas akhir; Portofolio serta refleksi",
        7:"Unsur teater; Tubuh dan vokal; Tokoh serta motivasi; Improvisasi; Naskah adegan; Tata panggung; Pementasan kelompok; Apresiasi karya",
        8:"Analisis naskah; Teknik peran; Konflik dan dialog; Penyutradaraan sederhana; Desain properti; Latihan serta revisi; Pentas; Ulasan pertunjukan",
        9:"Teater tradisi dan modern; Kajian tokoh; Penulisan naskah; Eksperimen bentuk pementasan; Kolaborasi produksi; Promosi serta dokumentasi; Pentas publik; Kritik dan refleksi",
        10:"Teater dan konteks; Analisis naskah; Teknik tubuh serta vokal; Rancangan karakter; Penyutradaraan; Produksi panggung; Pertunjukan; Evaluasi artistik",
        11:"Kajian teater Nusantara; Riset naskah; Pendalaman peran; Penulisan naskah; Konsep penyutradaraan; Produksi serta revisi; Pementasan kurasi; Kritik argumentatif",
        12:"Riset tema dan audiens; Proposal produksi; Pengembangan naskah; Latihan peran; Tata panggung serta teknis; Uji pentas dan revisi; Pertunjukan akhir; Portofolio serta refleksi",
    },
}
for subject, by_grade in arts.items():
    for grade, outline in by_grade.items():
        topics(grade, subject, outline, "Pilihan dalam kelompok Seni dan Budaya" if grade <= 6 or grade >= 11 else "Pilihan dalam kelompok Seni, Budaya, dan Prakarya")

craft_fields = {
    "Prakarya Budi Daya": ("tanaman atau hewan lokal", "media, bibit, dan perawatan", "pertumbuhan serta panen"),
    "Prakarya Kerajinan": ("bahan lokal", "alat, teknik, dan keselamatan", "fungsi serta estetika produk"),
    "Prakarya Rekayasa": ("masalah teknis sederhana", "alat, rancangan, dan perakitan", "fungsi serta uji produk"),
    "Prakarya Pengolahan": ("bahan pangan lokal", "kebersihan, teknik, dan penyimpanan", "mutu serta keamanan hasil"),
}
for grade in (7, 8, 9, 10):
    scale = {7:"dasar",8:"menengah",9:"mandiri",10:"lintas bidang"}[grade]
    for subject, (material, technique, outcome) in craft_fields.items():
        topics(grade, subject, f"Mengenal {material}; Kebutuhan dan peluang di lingkungan; Eksplorasi {technique}; Rancangan produk {scale}; Persiapan bahan serta keselamatan; Pembuatan dan pencatatan proses; Pengujian {outcome}; Perbaikan, presentasi, dan refleksi", "Pilihan dalam kelompok Seni, Budaya, dan Prakarya")
for grade in (11, 12):
    for subject, (material, technique, outcome) in craft_fields.items():
        name = subject.replace("Prakarya ", "Prakarya dan Kewirausahaan ")
        focus = "Uji pasar awal" if grade == 11 else "Pengembangan usaha"
        topics(grade, name, f"Identifikasi kebutuhan terkait {material}; Riset pasar dan pengguna; Perancangan nilai produk; Perhitungan biaya dan harga; Pembuatan prototipe dengan memperhatikan {technique}; Pengujian {outcome}; Pemasaran etis serta pencatatan transaksi; {focus} serta refleksi", "Pilihan")

# Religious education is separated by faith. These outlines are planning
# drafts; doctrinal detail must be checked by an educator of that tradition.
religions = {
    "Pendidikan Agama Islam dan Budi Pekerti": {
        1:"Huruf hijaiah dan harakat; Surah al-Fatihah; Allah sebagai Pencipta; Rukun iman awal; Akhlak kepada orang tua; Rukun Islam dan syahadat; Bersuci dan kebersihan; Kisah nabi sebagai teladan",
        2:"Huruf hijaiah bersambung; Surah pendek dan hadis kebersihan; Iman kepada malaikat; Asmaulhusna; Akhlak kepada diri dan teman; Salat fardu; Azan, ikamah, zikir, dan doa; Kisah nabi serta rasul",
        3:"Surah pendek dan pesan salat; Sifat Allah serta asmaulhusna; Iman kepada kitab Allah; Akhlak kepada orang tua; Puasa Ramadan; Salat Jumat; Kisah Nabi Muhammad sebelum kenabian; Praktik ibadah dan refleksi",
        4:"Ayat dan hadis tentang hubungan baik; Iman kepada rasul; Berbaik sangka kepada Allah; Akhlak kepada keluarga dan pendidik; Salat sunah; Balig dan tanggung jawab; Dakwah Nabi periode Makkah; Proyek kepedulian sesama",
        5:"Ayat dan hadis tentang keragaman; Asmaulhusna dan doa; Iman kepada hari akhir; Akhlak terhadap teman serta tetangga; Zakat, infak, dan sedekah; Halal dan haram dalam konsumsi; Nabi Muhammad periode Madinah; Praktik berbagi yang bertanggung jawab",
        6:"Surah serta hadis tentang keberagaman; Qada dan qadar; Tawakal serta ikhtiar; Akhlak kepada nonmuslim dan alam; Puasa sunah serta hadiah; Perilaku konsumsi halal; Khulafaurasyidin; Proyek merawat lingkungan",
        7:"Al-Qur'an dan hadis tentang iman; Rukun iman serta keteguhan hati; Ikhlas dan syukur; Ketentuan sujud serta salat; Ibadah dan keringanan; Peradaban Bani Umayyah; Toleransi dan kerja sama; Refleksi praktik ibadah",
        8:"Ayat serta hadis tentang ilmu; Akidah dan argumen keimanan; Cinta rasul dan husnuzan; Kewajiban terhadap jenazah; Haji serta umrah; Peradaban Abbasiyah dan Fatimiyah; Kasih sayang pada alam; Proyek literasi sejarah Islam",
        9:"Ayat serta hadis tentang sabar; Rukun iman dan penguatan akhlak; Toleransi serta cinta tanah air; Kurban dan akikah; Penyembelihan serta rukhsah; Peradaban Usmani, Syafawi, dan Mughal; Perbedaan mazhab dengan hormat; Proyek aksi sosial",
        10:"Ayat dan hadis tentang berlomba dalam kebaikan; Menjauhi pergaulan bebas serta zina; Keimanan dan cabang-cabangnya; Menghindari penyakit hati; Sumber hukum Islam; Lima prinsip dasar hukum Islam; Sejarah masuknya Islam ke Indonesia; Peran ulama dalam penyebaran Islam",
        11:"Al-Qur'an dan hadis tentang ilmu serta teknologi; Iman, Islam, dan ihsan; Menghindari penyakit sosial; Etika digital dalam Islam; Khotbah, tablig, dan dakwah; Muamalah yang bertanggung jawab; Tokoh ulama dunia; Kajian kasus etika",
        12:"Ayat dan hadis tentang memelihara kehidupan; Moderasi beragama; Cabang iman dan refleksi diri; Adab bermasyarakat; Munakahat sesuai CP; Mawaris sesuai CP; Organisasi Islam di Indonesia; Proyek akhir pengabdian",
    },
    "Pendidikan Agama Kristen dan Budi Pekerti": {
        1:"Allah menciptakan dan mengasihi; Diri sebagai ciptaan berharga; Keluarga dan kasih; Kisah Yesus tentang kasih; Doa serta syukur; Menghormati teman; Menjaga lingkungan; Berbagi dan membantu",
        2:"Kasih Allah dalam kehidupan; Kisah Alkitab sederhana; Teladan Yesus; Doa dan ibadah; Mengampuni serta berdamai; Kerja sama di sekolah; Menjaga ciptaan; Proyek tindakan kasih",
        3:"Allah memelihara ciptaan; Alkitab dan kisah iman; Yesus serta kabar baik; Doa dan ibadah bersama; Kejujuran; Menghargai perbedaan; Pelayanan di keluarga; Refleksi tindakan kasih",
        4:"Identitas sebagai anak Allah; Kisah tokoh Alkitab; Ajaran Yesus dalam relasi; Gereja sebagai persekutuan; Tanggung jawab pribadi; Damai dan keadilan; Pemeliharaan alam; Proyek pelayanan kelas",
        5:"Allah dan pertumbuhan iman; Alkitab sebagai sumber belajar; Hidup serta karya Yesus; Roh Kudus dan kehidupan; Kasih kepada sesama; Hak serta tanggung jawab; Gereja dan masyarakat; Proyek kepedulian",
        6:"Iman dan pilihan hidup; Kisah Alkitab serta pesan moral; Teladan pelayanan Yesus; Ibadah dan persekutuan; Pengampunan serta rekonsiliasi; Keragaman dalam masyarakat; Menjaga ciptaan; Refleksi proyek layanan",
        7:"Identitas diri dan iman; Alkitab serta penafsiran sesuai usia; Kasih Allah dan karya Yesus; Roh Kudus dalam hidup; Etika pertemanan; Gereja serta pelayanan; Keragaman agama; Proyek aksi kasih",
        8:"Iman dalam perubahan remaja; Ajaran Yesus dan keputusan; Ibadah serta pertumbuhan rohani; Kejujuran dan integritas; Keadilan dan damai; Pelayanan masyarakat; Tanggung jawab digital; Refleksi iman dan aksi",
        9:"Iman dan panggilan hidup; Teladan tokoh Alkitab; Gereja serta masyarakat; Kasih dalam konflik; Martabat manusia; Keadilan sosial; Pemeliharaan lingkungan; Proyek pelayanan remaja",
        10:"Iman Kristen dan identitas; Alkitab serta konteks; Yesus sebagai teladan; Hidup bergereja; Etika relasi; Kebinekaan dan dialog; Keadilan serta lingkungan; Proyek aksi sosial",
        11:"Iman serta pertanyaan kritis; Tafsir Alkitab bertanggung jawab; Gereja dan perubahan sosial; Kepemimpinan yang melayani; Martabat manusia; Media digital dan etika; Dialog lintas iman; Proyek pengabdian",
        12:"Iman dan rencana hidup; Kesaksian serta tanggung jawab; Gereja dan bangsa; Perdamaian serta rekonsiliasi; Keadilan sosial; Ciptaan dan keberlanjutan; Pelayanan sesuai kemampuan; Refleksi akhir perjalanan iman",
    },
    "Pendidikan Agama Katolik dan Budi Pekerti": {
        1:"Diri sebagai ciptaan Allah; Keluarga dan kasih; Kisah Yesus; Doa sederhana; Gereja sebagai keluarga iman; Menghormati teman; Menjaga ciptaan; Tindakan kasih harian",
        2:"Karunia diri serta sesama; Kitab Suci dan cerita iman; Yesus mengasihi anak-anak; Doa serta ibadat; Hidup jujur; Persahabatan dan pengampunan; Lingkungan sebagai anugerah; Proyek berbagi",
        3:"Allah menyertai manusia; Tokoh Kitab Suci; Yesus dan Kerajaan Allah; Doa serta liturgi; Gereja serta komunitas; Hati nurani awal; Menghargai perbedaan; Aksi kasih di sekolah",
        4:"Diri dan pertumbuhan iman; Kitab Suci serta tradisi Gereja; Hidup serta ajaran Yesus; Sakramen sesuai pembelajaran usia; Perintah kasih; Keadilan sederhana; Pelestarian ciptaan; Refleksi pelayanan",
        5:"Martabat manusia; Perjanjian dalam Kitab Suci; Yesus dan teladan pelayanan; Gereja sebagai umat Allah; Doa serta sakramen; Hati nurani dan pilihan; Solidaritas; Proyek kepedulian",
        6:"Identitas Katolik; Kitab Suci dan tradisi; Yesus serta pengorbanan; Kehidupan menggereja; Kebebasan dan tanggung jawab; Hidup bersama yang majemuk; Ekologi integral awal; Proyek aksi sosial",
        7:"Diri dan panggilan bertumbuh; Wahyu dan Kitab Suci; Yesus serta Kerajaan Allah; Gereja dan sakramen; Hati nurani; Persahabatan serta hormat; Kepedulian alam; Refleksi iman",
        8:"Martabat pribadi; Tradisi dan ajaran Gereja; Yesus sebagai teladan; Liturgi dan komunitas; Pilihan etis remaja; Keadilan serta solidaritas; Dialog keberagaman; Proyek pelayanan",
        9:"Iman dan identitas; Kitab Suci dalam hidup; Gereja dan perutusan; Relasi yang bertanggung jawab; Perdamaian serta pengampunan; Ajaran sosial Gereja awal; Keberlanjutan lingkungan; Proyek aksi kasih",
        10:"Manusia dan panggilan; Wahyu, Kitab Suci, tradisi; Pribadi serta karya Yesus; Gereja dan pelayanan; Hati nurani serta kebebasan; Kebinekaan dan dialog; Keadilan sosial; Proyek refleksi serta aksi",
        11:"Iman Katolik dan pertanyaan hidup; Tafsir Kitab Suci; Gereja di tengah dunia; Sakramen dan hidup umat; Etika relasi; Ajaran sosial Gereja; Perdamaian serta lingkungan; Proyek pengabdian",
        12:"Panggilan dan rencana hidup; Yesus serta perutusan; Gereja dan masyarakat; Kebebasan bertanggung jawab; Solidaritas dan martabat; Dialog lintas iman; Ekologi integral; Portofolio iman dan pelayanan",
    },
    "Pendidikan Agama Hindu dan Budi Pekerti": {
        1:"Hyang Widhi Wasa dan ciptaan; Diri serta keluarga; Cerita Weda sederhana; Doa dan bhakti; Perilaku jujur; Kebersihan diri; Menghormati sesama; Menjaga alam",
        2:"Hyang Widhi Wasa dan manifestasi; Ajaran Weda awal; Doa serta persembahyangan; Susila dalam keluarga; Tri Kaya Parisudha awal; Hari suci sesuai konteks; Hidup rukun; Aksi merawat lingkungan",
        3:"Weda sebagai sumber ajaran; Sraddha dan bhakti; Susila serta perilaku; Tri Hita Karana; Acara dan praktik ibadah; Cerita tokoh Hindu; Keragaman budaya Hindu; Proyek tindakan baik",
        4:"Kitab suci Weda; Hyang Widhi Wasa serta manifestasi; Panca Sraddha awal; Etika kepada keluarga; Praktik persembahyangan; Hari suci dan maknanya; Sejarah Hindu Nusantara; Menjaga keharmonisan alam",
        5:"Ajaran Weda dalam kehidupan; Sraddha dan tanggung jawab; Tri Kaya Parisudha; Ahimsa serta kepedulian; Acara dalam keluarga; Tempat suci serta etika; Sejarah Hindu Indonesia; Proyek harmoni sosial",
        6:"Penalaran dari ajaran Weda; Bhakti dan pelayanan; Susila serta keputusan; Dharma dalam hidup bersama; Acara dan kearifan lokal; Keragaman tradisi Hindu; Pelestarian alam; Refleksi praktik hidup",
        7:"Weda dan sumber ajaran; Panca Sraddha; Dharma serta susila; Tri Hita Karana; Praktik acara; Warisan Hindu Nusantara; Toleransi dalam masyarakat; Proyek pelayanan lingkungan",
        8:"Pembacaan ajaran Weda; Sraddha serta bhakti remaja; Etika pergaulan; Ahimsa dan kepedulian; Praktik ibadah; Sejarah perkembangan Hindu; Dialog keragaman; Proyek aksi dharma",
        9:"Weda dan penerapan nilai; Dharma serta tanggung jawab; Susila di ruang digital; Acara dan konteks lokal; Sejarah serta peradaban Hindu; Moderasi beragama; Keseimbangan manusia dan alam; Refleksi tindakan",
        10:"Kajian Weda; Sraddha dan bhakti; Susila serta integritas; Acara dalam kehidupan; Sejarah Hindu dan kebangsaan; Dharma serta keragaman; Lingkungan dan keberlanjutan; Proyek praktik baik",
        11:"Ajaran Weda dan penalaran; Sraddha dalam tantangan modern; Etika kepemimpinan; Ritual serta makna; Sejarah pemikiran Hindu; Dialog lintas agama; Keadilan serta alam; Proyek pengabdian",
        12:"Weda dan keputusan hidup; Bhakti serta pelayanan; Susila dan tanggung jawab; Acara serta kearifan lokal; Hindu dalam masyarakat dunia; Moderasi dan kebinekaan; Pelestarian ciptaan; Portofolio dharma",
    },
    "Pendidikan Agama Buddha dan Budi Pekerti": {
        1:"Buddha dan teladan kasih; Diri serta keluarga; Sikap hormat; Perbuatan baik; Cerita Jataka sederhana; Ketenangan dan perhatian; Menyayangi makhluk hidup; Menjaga lingkungan",
        2:"Triratna awal; Kisah kehidupan Buddha; Sila sederhana; Ucapan yang baik; Perhatian penuh sesuai usia; Ibadah serta hari suci; Berbagi dan menolong; Proyek kasih pada makhluk",
        3:"Buddha, Dharma, dan Sangha; Cerita Jataka; Sila dalam keseharian; Sebab akibat perbuatan; Ketenangan batin; Hari suci dan praktik; Menghormati perbedaan; Merawat alam",
        4:"Triratna dan keyakinan; Ajaran moral Buddha; Empat Kebenaran Mulia awal; Ucapan serta tindakan benar; Meditasi sesuai usia; Kegiatan vihara; Tokoh dan sejarah Buddha; Proyek kebajikan",
        5:"Dharma dalam kehidupan; Jalan Mulia Berunsur Delapan awal; Sila dan tanggung jawab; Kasih serta welas asih; Meditasi dan kesadaran; Keragaman tradisi Buddha; Menjaga lingkungan; Aksi pelayanan",
        6:"Kebijaksanaan dan sebab-akibat; Jalan Mulia dalam keputusan; Etika pertemanan; Praktik kesadaran; Sejarah Buddha di Nusantara; Dialog keragaman; Kepedulian pada semua makhluk; Refleksi hidup berkesadaran",
        7:"Triratna serta keyakinan; Ajaran Buddha dan penderitaan; Sila remaja; Welas asih; Meditasi serta perhatian; Perkembangan agama Buddha; Hubungan antarumat; Proyek kebajikan",
        8:"Dharma dan pilihan hidup; Jalan Mulia Berunsur Delapan; Etika digital; Perhatian penuh dan emosi; Tradisi serta hari suci; Kebijaksanaan dan dialog; Pelestarian alam; Proyek pelayanan",
        9:"Ajaran sebab-akibat; Sila dan integritas; Welas asih pada masyarakat; Meditasi dan refleksi; Buddhisme di Indonesia; Keberagaman keyakinan; Tanggung jawab lingkungan; Aksi sosial",
        10:"Kajian ajaran Buddha; Triratna serta identitas; Sila dalam kehidupan; Meditasi serta kebijaksanaan; Sejarah dan tradisi; Dialog keberagaman; Etika sosial serta alam; Proyek tindakan baik",
        11:"Dharma dan masalah kontemporer; Etika keputusan; Kesadaran serta keseimbangan; Komunitas dan pelayanan; Sejarah pemikiran Buddha; Keadilan serta welas asih; Keberlanjutan lingkungan; Kajian kasus",
        12:"Dharma sebagai panduan hidup; Kebijaksanaan dan tanggung jawab; Meditasi serta refleksi; Pelayanan bagi sesama; Tradisi dalam masyarakat majemuk; Dialog lintas iman; Kepedulian semua makhluk; Portofolio praktik baik",
    },
    "Pendidikan Agama Khonghucu dan Budi Pekerti": {
        1:"Tian sebagai Pencipta; Diri serta keluarga; Hormat kepada orang tua; Cerita teladan Nabi Kongzi; Kejujuran; Sopan santun; Menolong teman; Harmoni dengan alam",
        2:"Tian dan rasa syukur; Nabi Kongzi serta teladan; Bakti kepada keluarga; Ren atau cinta kasih; Li dalam tata krama; Doa serta ibadah; Hidup rukun; Aksi kebajikan",
        3:"Kitab suci Khonghucu awal; Tian dan keimanan; Nabi Kongzi; Xiao atau bakti; Ren serta kepedulian; Tata ibadah; Persahabatan; Menjaga lingkungan",
        4:"Ajaran Tian; Tokoh dan kitab suci; Lima kebajikan awal; Li dan kesusilaan; Bakti serta tanggung jawab; Hari suci; Keragaman masyarakat; Proyek hidup harmonis",
        5:"Keimanan kepada Tian; Ajaran Nabi Kongzi; Junzi dan pembinaan diri; Ren serta yi; Li dalam kehidupan; Sejarah Khonghucu; Keadilan dan kerukunan; Aksi menjaga alam",
        6:"Kitab suci serta refleksi; Zhong dan shu; Bakti dalam keluarga; Tanggung jawab warga; Ibadah dan budaya; Dialog keberagaman; Harmoni manusia dan alam; Proyek kebajikan",
        7:"Tian dan iman; Nabi Kongzi serta ajaran; Kitab suci dan pemaknaan; Ren serta yi; Li dan pergaulan; Pembinaan junzi; Kerukunan masyarakat; Proyek aksi kebajikan",
        8:"Keimanan dan integritas; Zhong serta shu; Bakti dan keluarga; Etika pertemanan; Ibadah serta hari suci; Sejarah perkembangan Khonghucu; Toleransi; Harmoni lingkungan",
        9:"Ajaran kitab suci; Junzi dan pengendalian diri; Kesusilaan digital; Keadilan dan tanggung jawab; Tradisi ibadah; Khonghucu dan kebangsaan; Dialog lintas iman; Proyek pelayanan",
        10:"Tian serta makna hidup; Kitab suci dan penalaran; Teladan Nabi Kongzi; Ren serta kebajikan; Li dan etika sosial; Tradisi serta sejarah; Kebinekaan; Proyek harmoni",
        11:"Keimanan dalam perubahan zaman; Junzi dan kepemimpinan; Zhong dan shu dalam konflik; Etika digital; Ibadah serta budaya; Khonghucu dalam masyarakat; Keadilan dan alam; Proyek pengabdian",
        12:"Tian dan panggilan hidup; Bakti serta tanggung jawab; Ren, yi, dan li; Pembinaan diri berkelanjutan; Tradisi dalam keragaman; Moderasi beragama; Harmoni manusia dan alam; Portofolio kebajikan",
    },
}
for subject, by_grade in religions.items():
    for grade, outline in by_grade.items():
        topics(grade, subject, outline, "Wajib sesuai agama peserta didik", "Rancangan topik agama memerlukan telaah pendidik yang kompeten pada tradisi ini sebelum diubah menjadi kursus atau soal.")

for grade in range(1, 13):
    context = "komunitas sekitar" if grade <= 3 else ("wilayah dan provinsi" if grade <= 6 else "daerah serta hubungan antardaerah")
    topics(grade, "Muatan Lokal", f"Menentukan potensi {context}; Bahasa atau ekspresi lokal sesuai keputusan sekolah; Cerita dan sejarah lokal; Seni budaya atau prakarya setempat; Lingkungan serta sumber daya lokal; Wawancara sumber yang berizin; Proyek bersama komunitas; Presentasi dan refleksi manfaat lokal", "Jika diselenggarakan", "Isi dan bentuk muatan lokal ditetapkan oleh satuan pendidikan atau pemerintah daerah. Delapan butir ini adalah kerangka perencanaan, bukan daftar materi nasional.")

# The specific provision for students who adhere to indigenous belief systems is
# governed separately, so this is a planning placeholder rather than doctrine.
for grade in range(1, 13):
    topics(grade, "Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa", "Menetapkan sumber ajaran bersama pendidik penghayat; Mengenal identitas dan komunitas kepercayaan; Kisah serta teladan dari tradisi yang diikuti; Nilai budi pekerti dalam keluarga; Praktik yang sesuai usia dan komunitas; Hubungan hormat dengan sesama; Tanggung jawab kepada lingkungan; Proyek atau refleksi sesuai ketentuan layanan", "Layanan sesuai ketentuan tersendiri", "Kerangka ini belum memuat ajaran suatu kepercayaan tertentu. Isi ajar harus disusun bersama pendidik penghayat dan ketentuan layanan yang berlaku; jangan diterbitkan sebagai kursus generik.")

# In class X, history is a component of integrated IPS rather than a separate
# mandatory timetable subject. The app has a separate history course, hence a
# matching enrichment map with its official structural position noted.
status, _, units = plans[(10, "Sejarah")]
plans[(10, "Sejarah")] = ("Komponen IPS / pengayaan terpisah", "Sejarah kelas 10 merupakan muatan IPS dalam struktur nasional; berkas ini memudahkan pemetaan kursus Sejarah Project Pintar.", units)


def stage(grade):
    return "SD" if grade <= 6 else ("SMP" if grade <= 9 else "SMA")


def class_number(grade):
    return grade if grade <= 6 else (grade - 6 if grade <= 9 else grade - 9)


def phase(grade):
    if grade <= 2: return "A"
    if grade <= 4: return "B"
    if grade <= 6: return "C"
    if grade <= 9: return "D"
    if grade == 10: return "E"
    return "F"


def slug(text):
    from unicodedata import normalize
    import re
    plain = normalize("NFKD", text).encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", "-", plain).strip("-")


def folder(grade):
    return f"kelas-{grade:02d}-{stage(grade).lower()}"


def annual_jp(grade, subject):
    """Intracurricular/co-curricular annual hours from the 2025 structure."""
    short_year = grade in (6, 9, 12)
    if subject == "Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa":
        return "mengikuti ketentuan layanan tersendiri; bukan tambahan otomatis pada total JP."
    if subject == "Muatan Lokal":
        return f"paling banyak {64 if short_year else 72} JP/tahun bila berdiri sendiri; dapat pula diintegrasikan."
    if subject == "Bahasa Inggris" and grade <= 2:
        return "tidak memiliki alokasi wajib pada struktur kelas 1–2 SD."
    if subject == "Sejarah" and grade == 10:
        return "tercakup dalam alokasi IPS kelas 10; tidak dihitung lagi sebagai mapel terpisah."

    if grade <= 6:
        values = {
            "Pendidikan Pancasila": (128 if short_year else 144, 32 if short_year else 36),
            "Bahasa Indonesia": ({1:252, 2:288, 3:216, 4:216, 5:216, 6:192}[grade], 32 if short_year else 36),
            "Matematika": ({1:144, 2:180, 3:180, 4:180, 5:180, 6:160}[grade], 32 if short_year else 36),
            "IPAS": (160 if short_year else 180, 32 if short_year else 36),
            "PJOK": (96 if short_year else 108, 32 if short_year else 36),
            "Bahasa Inggris": (64 if short_year else 72, 0),
        }
        if subject.startswith("Pendidikan Agama "):
            result = (96, 32) if short_year else (108, 36)
        elif subject.startswith("Seni "):
            result = (96, 32) if short_year else (108, 36)
        elif subject == "Koding dan Kecerdasan Artifisial":
            result = (64, 0) if short_year else (72, 0)
        else:
            result = values[subject]
    elif grade <= 9:
        values = {
            "Pendidikan Pancasila": (64, 32) if short_year else (72, 36),
            "Bahasa Indonesia": (160, 32) if short_year else (180, 36),
            "Matematika": (128, 32) if short_year else (144, 36),
            "IPA": (128, 32) if short_year else (144, 36),
            "IPS": (96, 32) if short_year else (108, 36),
            "Bahasa Inggris": (96, 32) if short_year else (108, 36),
            "PJOK": (64, 32) if short_year else (72, 36),
            "Informatika": (64, 32) if short_year else (72, 36),
        }
        if subject.startswith("Pendidikan Agama ") or subject.startswith(("Seni ", "Prakarya ")):
            result = (64, 32) if short_year else (72, 36)
        elif subject == "Koding dan Kecerdasan Artifisial":
            result = (64, 0) if short_year else (72, 0)
        else:
            result = values[subject]
    elif grade == 10:
        values = {"Pendidikan Pancasila":(72,0), "Bahasa Indonesia":(108,36), "Matematika":(108,36),
                  "IPA":(216,108), "IPS":(288,144), "Bahasa Inggris":(108,0), "PJOK":(72,36),
                  "Informatika":(72,0)}
        if subject.startswith("Pendidikan Agama "):
            result = (72, 36)
        elif subject.startswith(("Seni ", "Prakarya ")) or subject == "Koding dan Kecerdasan Artifisial":
            result = (72, 0)
        else:
            result = values[subject]
    else:
        values = {"Pendidikan Pancasila":(64,0) if short_year else (72,0),
                  "Bahasa Indonesia":(96,32) if short_year else (108,36),
                  "Matematika":(96,32) if short_year else (108,36),
                  "Bahasa Inggris":(96,0) if short_year else (108,0),
                  "PJOK":(64,32) if short_year else (72,36),
                  "Sejarah":(64,0) if short_year else (72,0)}
        if subject.startswith("Pendidikan Agama "):
            result = (64, 32) if short_year else (72, 36)
        elif subject.startswith("Seni ") or subject.startswith("Prakarya dan Kewirausahaan "):
            result = (64, 0) if short_year else (72, 0)
        elif subject in values:
            result = values[subject]
        else:
            result = (160, 0) if short_year else (180, 0)
    intra, co = result
    return f"{intra} JP intrakurikuler" + (f" + {co} JP kokurikuler" if co else "") + " per tahun; JP adalah alokasi kelompok mapel/pilihan terkait."


def main():
    ROOT.mkdir(parents=True, exist_ok=True)
    for (grade, subject), (status, note, units) in sorted(plans.items()):
        target_dir = ROOT / folder(grade)
        target_dir.mkdir(exist_ok=True)
        if subject == "Bahasa Inggris" and grade <= 2:
            reference_line = "pengayaan awal sebelum CP Bahasa Inggris Fase B; rancangan satu tahun ajaran."
        elif subject == "Muatan Lokal":
            reference_line = "kerangka muatan lokal dalam struktur kurikulum; isi ditetapkan daerah/sekolah."
        elif subject == "Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa":
            reference_line = "ketentuan layanan pendidikan kepercayaan tersendiri; kerangka perencanaan satu tahun."
        else:
            reference_line = f"CP Fase {phase(grade)}; rancangan satu tahun ajaran."
        order_line = ("Kerangka Project Pintar yang harus diisi sesuai ketentuan daerah, sekolah, atau layanan terkait."
                      if subject in ("Muatan Lokal", "Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa")
                      else "Rancangan Project Pintar; CP nasional tidak menentukan bab baku per kelas atau semester.")
        lines = [f"# {subject} — Kelas {class_number(grade)} {stage(grade)}", "",
                 f"1. **Status:** {status}", f"2. **Acuan:** {reference_line}",
                 f"3. **Rentang:** dua semester; acuan struktur {32 if grade in (6, 9, 12) else 36} minggu pembelajaran per tahun.",
                 f"4. **Alokasi:** {annual_jp(grade, subject)}",
                 f"5. **Urutan:** {order_line}", ""]
        if note:
            lines += [note, ""]
        for semester, batch in ((1, units[:4]), (2, units[4:])):
            lines += [f"## Semester {semester}", ""]
            for position, (title, evidence) in enumerate(batch, 1):
                lines.append(f"{position}. **{title}.**" + (f" {evidence}" if evidence else ""))
            lines.append("")
        if subject in ("Muatan Lokal", "Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa"):
            alignment = "Urutan dan isi disesuaikan dengan keputusan daerah/sekolah serta ketentuan layanan yang berlaku."
        elif subject == "Bahasa Inggris" and grade <= 2:
            alignment = "Pembelajaran disesuaikan dengan kesiapan murid dan tidak menggeser fondasi literasi Bahasa Indonesia; CP Bahasa Inggris resmi dimulai pada Fase B."
        else:
            alignment = "Urutan dapat disesuaikan dengan kalender, kemampuan awal, dan kurikulum operasional sekolah tanpa menghilangkan capaian fase."
        lines += ["## Penggunaan", "", "1. Guru atau penulis kursus memecah tiap topik menjadi beberapa sesi, contoh, latihan, dan pembahasan sesuai kebutuhan murid.",
                  f"2. {alignment}",
                  "3. Asesmen akhir topik memakai tugas atau soal yang benar-benar menguji kemampuan yang dibahas; pembahasan menjelaskan alasan, bukan hanya kunci.",
                  "", "## Rujukan resmi", "", f"1. [Struktur kurikulum, Permendikdasmen 13/2025]({STRUCTURE})."]
        if subject not in ("Muatan Lokal", "Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa"):
            lines.append(f"2. [Capaian Pembelajaran, Keputusan BSKAP 046/H/KR/2025 Lampiran II]({CP}).")
        lines.append("")
        (target_dir / f"{slug(subject)}.md").write_text("\n".join(lines), encoding="utf-8")

    intro = ["# Peta kurikulum tahunan Project Pintar", "",
             "Dokumen ini memetakan **kelas 1 SD sampai kelas 3 SMA (kelas 12)**. Setiap folder berisi satu berkas Markdown untuk satu mata pelajaran atau pilihan. Setiap berkas membagi rancangan topik menjadi semester 1 dan 2 dengan daftar bernomor, tanpa tabel.", "",
             "Nama folder memakai nomor kelas nasional: `kelas-07-smp` berarti kelas 1 SMP, dan `kelas-10-sma` berarti kelas 1 SMA.", "",
             "## Dasar dan batas penggunaan", "",
             "1. Acuan struktur mata pelajaran ialah Permendikdasmen Nomor 13 Tahun 2025, sedangkan ruang lingkup kompetensi ialah CP Keputusan BSKAP Nomor 046/H/KR/2025 Lampiran II.",
             "2. CP nasional ditetapkan per **fase**, bukan daftar bab per kelas. Pembagian kelas dan semester di sini adalah rancangan editorial Project Pintar untuk satu tahun ajaran, bukan kutipan urutan wajib dari pemerintah.",
             "3. Fase A = kelas 1–2 SD; B = 3–4 SD; C = 5–6 SD; D = 7–9 SMP; E = 10 SMA; F = 11–12 SMA.",
             "4. Pendidikan agama diikuti sesuai agama peserta didik. Enam berkas agama adalah alternatif, bukan enam mapel yang harus diambil setiap siswa. Naskah ajar dan soal agama perlu telaah pendidik dari tradisi terkait.",
             "5. Seni adalah pilihan cabang. SMP dan kelas 10 SMA memilih satu cabang Seni atau Prakarya yang disediakan sekolah. Kelas 11–12 SMA memilih satu cabang Seni; Prakarya dan Kewirausahaan merupakan pilihan tersendiri.",
             "6. Koding dan Kecerdasan Artifisial adalah pilihan mulai kelas 5 SD. Informatika kelas 11–12 SMA adalah pilihan. Bahasa Inggris kelas 1–2 SD di sini adalah pengayaan; struktur nasional mencantumkan Bahasa Inggris sebagai wajib mulai kelas 3 SD.",
             "7. Kelas 10 SMA memuat IPA (Fisika, Kimia, Biologi) dan IPS (Sosiologi, Ekonomi, Sejarah, Geografi). Sekolah dapat mengatur muatan secara terpadu, blok, atau paralel; dokumen Sejarah kelas 10 adalah peta komponen IPS untuk kursus Project Pintar.",
             "8. Kelas 11–12 SMA tidak mengharuskan seorang siswa mengambil seluruh pilihan. Sekolah membuka paling sedikit tujuh pilihan; siswa memilih empat sampai lima sesuai aturan dan ketersediaan.",
             "9. Muatan lokal tidak mempunyai satu daftar topik nasional. Berkasnya adalah kerangka yang harus diisi sesuai keputusan daerah/sekolah. Layanan pendidikan kepercayaan mengikuti ketentuan tersendiri; berkasnya bukan naskah ajar doktrinal. Sekolah juga dapat membuka pilihan SMA lain sesuai sumber daya yang tersedia.",
             "10. Struktur memakai asumsi 36 minggu per tahun pada kelas 1–5 SD, 7–8 SMP, 10–11 SMA; 32 minggu pada kelas 6 SD, 9 SMP, dan 12 SMA.",
             "11. Berkas ini adalah **peta isi**, belum menjadi modul ajar lengkap, soal, atau pembahasan. Pemeriksaan sumber dan kelayakan pedagogis tetap diperlukan sebelum publikasi materi.",
             "12. Peta ini dihasilkan dari `scripts/generate_curriculum_docs.py`; perubahan urutan dan topik sebaiknya dilakukan di sumber tersebut lalu digenerasi ulang agar seluruh kelas tetap konsisten.",
             "", "## Jalur pengayaan", "",
             "Peta tambahan disimpan terpisah agar tidak tertukar dengan mata pelajaran inti: [pengayaan SD](pengayaan-sd/README.md), [pengayaan SMP](pengayaan-smp/README.md), dan [pengayaan SMA](pengayaan-sma/README.md). Daftar materi bank soal untuk kelas 2–12, termasuk pengayaan, tercatat di [progres bank soal](bank-soal-progres.md).", "",
             "## Kelas dan berkas", ""]
    for grade in range(1, 13):
        subjects = sorted(subject for (g, subject) in plans if g == grade)
        intro += [f"### Kelas {class_number(grade)} {stage(grade)}", "", f"{len(subjects)} berkas:", ""]
        intro += [f"{n}. [{subject}]({folder(grade)}/{slug(subject)}.md) — {plans[(grade, subject)][0]}." for n, subject in enumerate(subjects, 1)]
        intro.append("")
    intro += ["## Sumber", "", f"1. [Permendikdasmen Nomor 13 Tahun 2025]({STRUCTURE}).", f"2. [Keputusan BSKAP Nomor 046/H/KR/2025 Lampiran II]({CP}).", "3. [Panduan mata pelajaran resmi Kemendikdasmen](https://kurikulum.kemendikdasmen.go.id/panduan-mapel).", ""]
    (ROOT / "README.md").write_text("\n".join(intro), encoding="utf-8")
    print(f"Generated {len(plans)} subject files in {len(set(g for g, _ in plans))} grade folders")


if __name__ == "__main__":
    main()
