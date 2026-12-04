"""Editorial replacements bound to actual old answer and source position."""
from build import merged
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent
EDITS='''bahasa-inggris;1;80;Use your preferred name; keep passwords private.
bahasa-inggris;1;88;The offer is welcome; roles are not yet assigned.
bahasa-inggris;1;96;We guide visitors; sellers explain prices.
bahasa-inggris;1;100;He helped beginners before and now seeks club information.
bahasa-inggris;2;83;Today he arrived later than his usual breakfast time.
bahasa-inggris;3;79;She contributes quietly through questions and notes.
bahasa-inggris;3;84;The park has more benches; the courtyard has cover but closes at five.
bahasa-inggris;4;75;Test the whole display from the viewing line.
bahasa-inggris;5;83;After an error and more practice, she finished despite nerves.
bahasa-inggris;5;97;They chose a light use, not an untested heavy load.
bahasa-inggris;6;79;Use the north gate; the five-o'clock closing still applies.
bahasa-inggris;7;63;It turns a specific criticism into a personal judgement.
bahasa-inggris;7;72;The missing key in the opening connects to its keeper at the end.
bahasa-inggris;7;75;The next sentence leads me to a different reading.
bahasa-inggris;7;79;We have agreed on equal time, despite having made no decision.
bahasa-inggris;7;89;Does the entrance photo make the viewpoint clear to readers?
bahasa-inggris;7;94;A slow opening may still provide useful background.
bahasa-inggris;7;98;I support the aim; one label still needs improvement.
bahasa-inggris;8;80;His source section is prepared but not yet rehearsed aloud.
bahasa-inggris;8;83;The intended reference among several things is unclear.
bahasa-inggris;8;91;Quote with a source, or paraphrase faithfully and cite it.
pendidikan-pancasila;1;34;pembahasan, penyusunan kompromi, lalu pengesahan.
pendidikan-pancasila;1;44;B dapat memberi analisis arsip yang terlacak.
pendidikan-pancasila;1;50;Agar kaitan tindakan dan fungsi nilai jelas.
pendidikan-pancasila;1;82;Popularitas tidak memastikan asal ucapan.
pendidikan-pancasila;1;87;Proses mendengar dan dampak keputusan juga penting.
pendidikan-pancasila;1;88;sejarah dapat dipahami dan nilainya diterapkan.
pendidikan-pancasila;1;90;Mutu proses dan perlindungan kepentingan juga penting.
pendidikan-pancasila;1;92;kami menyesuaikan cara sambil menjaga akses anggota.
pendidikan-pancasila;1;93;jarak kartu belum tentu berskala hari.
pendidikan-pancasila;1;94;Isi dan status naskah tetap perlu ditelusuri.
pendidikan-pancasila;1;96;jawab dengan konteks tahap dan rujukan naskah.
pendidikan-pancasila;1;99;Nilai diteladani pada konteks, bukan peran sejarah, yang berbeda.
pendidikan-pancasila;1;100;sejarah perlu tepat dan nilainya perlu diwujudkan.
pendidikan-pancasila;2;70;Perlu dasar aturan, kewenangan, dan proses layak.
pendidikan-pancasila;2;76;waktu kesiapan alat dan hambatan penerimaan.
pendidikan-pancasila;2;78;Ada upaya mematuhi dan kesempatan mencari solusi.
pendidikan-pancasila;2;90;batasi penyebaran dan tindak lanjuti perbaikannya.
pendidikan-pancasila;2;94;kejadian, alasan tindakan, dan kesempatan klarifikasi.
pendidikan-pancasila;2;97;terapkan kriteria; kedekatan bukan alasan prioritas.
pendidikan-pancasila;2;99;Keputusan dapat ditinjau tanpa membuka rincian pribadi.
pendidikan-pancasila;3;64;buat tenggat, petugas cadangan, dan tindak lanjut.
pendidikan-pancasila;3;82;Yang disesuaikan akses baca, bukan hasil kegiatan.
pendidikan-pancasila;3;88;keterangan waktu dan kejadian yang dapat diperiksa.
pendidikan-pancasila;3;90;koreksi tuduhan dan perbaiki proses pelaporan.
pendidikan-pancasila;3;93;kriteria, prosedur, dan jumlah paket secara umum.
pendidikan-pancasila;3;95;martabat dan dukungan akses belajar yang sesuai.
pendidikan-pancasila;3;99;proporsional terhadap fakta dan aturan yang layak.
pendidikan-pancasila;4;65;papan variasi sapaan dengan arti dan sumber.
pendidikan-pancasila;4;74;apa perbedaan aturan dan konteks pemakaiannya.
pendidikan-pancasila;4;89;laporan dipahami bersama dan sumber dihormati.
pendidikan-pancasila;5;70;B saat ini memenuhi tiga kriteria yang disepakati.
pendidikan-pancasila;5;71;kesempatan memahami dan menanggapi belum memadai.
pendidikan-pancasila;5;72;ringkas pembuka dan beri waktu pembandingan.
pendidikan-pancasila;5;73;komponen biaya dan kesebandingan angkanya.
pendidikan-pancasila;5;81;alasan dan prosedur penggunaan tambahan waktu berbeda.
pendidikan-pancasila;5;85;bahas kebutuhan, dampak waktu, dan alternatif.
pendidikan-pancasila;5;88;berikan latihan, dukungan, dan pembagian terbuka.
pendidikan-pancasila;5;98;jejak usul awal, penggabungan, dan kriterianya.
pendidikan-pancasila;5;100;nilai isi dan proses, bukan bentuk awal semata.
pendidikan-pancasila;6;44;Keterbatasan sarana bukan ukuran martabat warga.
pendidikan-pancasila;6;45;bahasa bersama tetap memberi ruang istilah daerah.
pendidikan-pancasila;6;70;uji jadwal sesuai kebutuhan dan kapasitas operator.
pendidikan-pancasila;6;72;konektivitas layanan bagi kebutuhan berbagai wilayah.
pendidikan-pancasila;6;76;kepentingan antardaerah tetap saling terkait.
pendidikan-pancasila;6;79;Pengalaman dan istilah daerah tetap diakomodasi.
pendidikan-pancasila;6;80;catat hambatan untuk memperbaiki pertukaran berikutnya.
pendidikan-pancasila;6;86;perkiraan terbaru dan dukungan selama penundaan.
pendidikan-pancasila;6;88;rencana, penanggung jawab, dan kabar perubahan.
pendidikan-pancasila;6;89;Kontribusi perlu sesuai peran dan keselamatan.
pendidikan-pancasila;6;90;konfirmasi batas kepada pengelola.
pendidikan-pancasila;6;92;kami mengamati aman dan melaporkan temuan.
pendidikan-pancasila;6;96;tanggung jawab dan hubungan baik menjaga ikatan bangsa.
pendidikan-pancasila;6;97;Kecocokan dan penggunaan bantuan juga perlu ditinjau.
pendidikan-pancasila;6;100;kami bekerja sama sesuai kebutuhan penerima.
pendidikan-pancasila;7;37;Dampak dan keberatan korban tetap relevan.
pendidikan-pancasila;7;43;Data itu tak terkait tujuan pembagian peran.
pendidikan-pancasila;7;52;buka peran menurut minat, karya, dan kebutuhan belajar.
pendidikan-pancasila;7;55;Cara berbeda dapat memenuhi tujuan kontribusi.
pendidikan-pancasila;7;60;Kesalahan dapat diperbaiki sebelum hasil final.
pendidikan-pancasila;7;64;alasan asal daerah bertentangan dengan kriteria tugas.
pendidikan-pancasila;7;68;rencanakan akses dan jalur menyampaikan kebutuhan.
pendidikan-pancasila;7;70;ejekan terjadi meski isi dipahami dan diminta berhenti.
pendidikan-pancasila;7;71;batasi penyebaran dan cari bantuan sekolah.
pendidikan-pancasila;7;80;Nama saja tak memastikan identitas dan kebutuhan.
pendidikan-pancasila;7;81;giliran memungkinkan akses tanpa syarat gawai pribadi.
pendidikan-pancasila;7;82;tinjau kapasitas dan perbarui giliran secara terbuka.
pendidikan-pancasila;7;84;Kesempatan setara bukan kepastian hasil identik.
pendidikan-pancasila;7;85;isi, dampak, konteks, dan permintaan berhenti.
pendidikan-pancasila;7;93;kontribusi terbuka tanpa syarat identitas tak relevan.
pendidikan-pancasila;7;95;hormati batas jawaban dan fokuskan tujuan kegiatan.
pendidikan-pancasila;7;98;prosedur dan koreksi tanpa rincian pribadi.
pendidikan-pancasila;7;99;Koreksi mengikuti bukti dan kriteria konsisten.
pendidikan-pancasila;7;100;kriteria, data, dan peninjauan menjaga kesempatan setara.
pendidikan-pancasila;8;62;Hambatan bisa berasal dari petugas atau pencatatan.
pendidikan-pancasila;8;66;hasil taman, catatan kerja, dan pembagian peran.
pendidikan-pancasila;8;86;dokumentasikan jalur tanpa identitas tak diperlukan.
pendidikan-pancasila;8;94;minta penilaian dua lokasi dan catat hasilnya.
pendidikan-pancasila;8;98;ukur konsisten, catat pengunjung, dan ukur massa bila perlu.
ips;1;41;Penjahit kegiatan ekonomi; menjemput peran keluarga.
ips;1;44;Melewati tempat belum berarti beraktivitas di dalamnya.
ips;1;60;Memberi konteks penggunaan yang tak tampak di foto.
ips;1;64;verifikasi waktu dan lokasi foto.
ips;1;68;lokasi berubah; proses perpindahan belum jelas.
ips;1;81;dampak pada seluruh warga belum diperiksa.
ips;1;82;waktu, biaya, keamanan, dan akses pengguna.
ips;1;86;dua tahap berurutan dengan makna pembukaan berbeda.
ips;1;91;kebutuhan, pendapatan, biaya, dan pengalaman sebelum-sesudah.
ips;1;93;tambah waktu amati dan sumber pengguna atau pengelola.
ips;1;95;Bangunan berbeda dari sistem peran dan aturan.
ips;1;100;fungsi berubah; proses dan dampak masih ditelusuri.
ips;2;78;Lahan tidak menentukan pekerjaan setiap penduduk.
ips;2;79;riwayat lahan dan data kegiatan warga.
ips;2;80;geografi memengaruhi, bukan menyeragamkan semua pilihan.
ips;2;94;ikuti arahan dan sumber resmi, tanpa uji di area bahaya.
ips;3;32;Sumber ada tetapi tidak cukup untuk semua penggunaan.
ips;3;61;nilai kebutuhan tersisa dan prioritas penggunaan tambahan.
ips;3;64;memilih alokasi sumber terbatas menurut prioritas.
ips;3;67;Biaya peluang bukan penjumlahan semua alternatif.
ips;3;69;pastikan perpanjangan atau akses pengganti.
ips;3;72;akses dapat menggantikan kepemilikan dengan syarat jelas.
ips;3;74;Layanan juga dapat memakai bahan yang habis.
ips;3;78;uji desain hemat bahan atau tambahan stok yang pasti.
ips;3;84;prioritas mengikuti tujuan, kondisi, dan keterbatasan.
ips;3;86;kesepakatan biaya serta pembagian buku.
ips;3;91;Agar alasan alokasi dapat dipahami dan ditinjau.
ips;3;96;teknologi menambah pilihan dengan manfaat dan hambatan.
ips;3;98;Biaya peluang adalah alternatif terbaik yang dilepas.
ips;4;64;bukti pengolahan bahan, bukan penjualan kembali.
ips;4;65;tiga kegiatan terhubung dari produksi hingga penggunaan.
ips;4;68;pilihan pengolahan yang layak dan dampak waktunya.
ips;4;79;ditelaah bersama pasokan, permintaan, dan biaya.
ips;4;80;sesuaikan pasokan layak dan kabarkan kapasitas nyata.
ips;4;89;penjualan, penerimaan, biaya, dan stok tersisa.
ips;4;93;periksa jejak pesanan, produksi, dan pengantaran.
ips;4;96;perencanaan jumlah memakai informasi calon permintaan.
ips;4;99;fungsi, mutu, dan minat beli pada harga yang disebut.
ips;4;100;strategi berbeda, hasil penjualan belum tersedia.
ips;5;49;pengendalian sosial melalui arahan perilaku.
ips;5;51;atur pengembalian sambil menjaga giliran berikutnya.
ips;5;60;amati alur dengan pendamping tanpa memperbaiki listrik.
ips;5;63;Jumlah pesan belum menjamin pemahaman.
ips;5;66;Organisasi pelaku terstruktur; lembaga pola norma-peran.
ips;5;72;keluarga salah satu lingkungan belajar nilai dan peran.
ips;5;73;tinjau kriteria dan kejadian yang sebanding.
ips;5;76;aturan mengoordinasikan kepentingan serta ruang pasar.
ips;5;82;Konflik tertentu tidak menentukan seluruh hubungan.
ips;5;84;pengelola membantu penyesuaian lewat prosedur.
ips;5;88;fungsi norma perlu dibandingkan dengan praktiknya.
ips;5;92;teknologi membawa manfaat dan hambatan interaksi.
ips;5;100;peran dan prosedur memenuhi kebutuhan bersama.
ips;6;31;Tanpa tulisan tetap ada pengetahuan dan hubungan sosial.
ips;6;36;laporkan tanpa memindahkan temuan sembarangan.
ips;6;41;Budidaya mengelola pangan, bukan sekadar hasil liar.
ips;6;42;Waktu tiap situs perlu diperiksa tersendiri.
ips;6;47;sesuai kemungkinan tumpang tindih teknologi.
ips;6;63;praaksara diteliti dari bukti nontertulis dan konteks.
ips;6;68;kategori serta hubungan temuan perlu pemeriksaan.
ips;6;71;lapisan, gangguan, posisi, dan penanggalan yang sesuai.
ips;6;72;urutan relatif dengan asumsi, bukan tahun pasti benda.
ips;6;74;Kegiatan itu memerlukan pengetahuan dan keterampilan.
ips;6;75;uji jejak pakai dan penjelasan alternatif.
ips;6;78;Cara hidup bukan peringkat martabat manusia.
ips;6;85;asal bahan, pola bentuk, waktu, dan konteks.
ips;6;87;Bahan berbeda dapat tetap memenuhi fungsi berbeda.
ips;6;88;ada petunjuk pembuatan, luas keahlian masih diteliti.
ips;6;89;Tradisi dapat berbeda waktu dan bertumpang tindih.
ips;6;92;ikuti pengelola tanpa merusak atau memindahkan benda.
ips;6;94;umur, proses timbunan, jejak pakai, dan lingkungan lama.
ips;6;97;bedakan foto benda asli dan replika pembelajaran.
ips;6;100;bukti, batas tafsir, dan pelestarian konteks diperlukan.
ips;7;69;jelaskan adaptasi dan konteks sebelum menilai.
ips;7;70;kesaksian perajin dan contoh karya bertanggal.
ips;7;74;peserta mempraktikkan serta menjelaskan pembelajaran.
ips;7;76;beberapa perubahan tercatat bersamaan.
ips;7;78;bandingkan periode, sumber pengunjung, dan dampak warga.
ips;7;81;kemiripan ada, jalur pengaruh belum pasti.
ips;7;83;riwayat istilah dan karya dari sumber yang diperiksa.
ips;7;90;pelestarian perlu ketepatan dan penghormatan pelaku.
ips;7;92;Batas administrasi dapat tertukar dengan batas budaya.
ips;8;65;data pagi masukan awal, cakupan lain perlu dilengkapi.
ips;8;68;kondisi jalur, hambatan, biaya, dan pilihan solusi.
ips;8;70;profil kebutuhan berbeda; prioritas masih dibahas.
ips;8;78;total dan pengunjung turun, rata-rata tetap.
ips;8;79;amati hari sebanding beserta pengunjung dan kondisi.
ips;8;83;waktu, praktik aturan, dan pengalaman pihak terkait.
ips;8;84;bahas waktu dan kendali suara bersama pihak terdampak.
ips;8;90;petakan kondisi tanpa menuduh pelaku tanpa bukti.
ips;8;93;jaga beban sampah sebanding dan bedakan pendamping.
ips;8;96;keselamatan dan kebutuhan siswa yang belum terjangkau.
ips;8;97;Kelayakan dan dampak tetap perlu diperiksa.
ips;8;99;buka jalur atau waktu lain dengan isi sebanding.'''
files={};changes=[]
for line in EDITS.splitlines():
 s,n,no,replacement=line.split(';',3);q=merged(s,int(n))[int(no)-1];assert'existing'not in q;p=HERE.parents[1]/q['source']['authoring_file'];ls=files.setdefault(p,p.read_text().splitlines());i=q['source']['line']-1;parts=ls[i].split('|');assert parts[2]==q['answer'];parts[2]=replacement;assert len(set(parts[2:6]))==4;(ls.__setitem__(i,'|'.join(parts)));changes.append({'subject':s,'material':int(n),'number':int(no),'question':q['prompt'].split('\n')[-1],'before':q['answer'],'after':replacement,'reason':'Ringkas pilihan tanpa mengubah fungsi atau kondisi kunci.'})
for p,ls in files.items():p.write_text('\n'.join(ls)+'\n')
(HERE/'CHOICE-EDITS.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n');print('Editorial choice edits',len(changes))
